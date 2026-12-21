# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ARB-STD-014\_Technical\_Baseline\_Records\_r5.pdf

[Open the file](inputs/ARB-STD-014_Technical_Baseline_Records_r5.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
ARB-STD-014 r5 | Internal
Page 1
COTEAU RANCH & HOME STORES, INC.
Technical Baseline Records
Standard
ARB-STD-014, revision 5
Owner
Architecture Review Board (ARB)
Approved
W. Holmes, Chair, 9 September 2025
Review due
September 2026
1. Purpose
A Technical Baseline Record states how a customer-facing system is built and how it performed over a defined
period. It is the document of reference for capacity, circuit, database and browser support decisions until the
next record is issued. Decisions taken by the ARB, Network Services, Database Administration, Infrastructure
Finance and the web development group cite the record, not the monitoring tools.
2. When a record is issued
Quarterly for the storefront, and in addition within three weeks of a declared event. Records are numbered
TBR-yyyy-mm by month of the reporting period.
3. Who issues it
The web development group prepares the record. Homer Wells (Web Infrastructure), Thuy Bishop (Database
Administration), Daniel Parker (Network Services) and Amanda Taylor (Digital Analytics) supply source data.
4. Required content
Section
Content
4.1 Summary
Not more than one page. Findings a reader needs if nothing else is read, including any decision the
ARB has asked the record to inform.
4.2 System in service
Components, capacity, versions, and vendor support status of each version at the issue date and
over the following six months.
4.3 Server load
Normal busy hour and event load for the web tier, by host where hosts differ. CPU, load, worker use,
and request outcomes.
4.4 Bandwidth
Edge and origin delivery, cache effectiveness, and circuit use on the basis on which it is billed, with
what drives it.
4.5 Database performance
Throughput, connections, memory efficiency, replication, lock activity, and the statements that
account for the most database time.
4.6 Browsers and devices
Share of customer sessions and orders by device class and browser, page speed by device class,
and the support list that follows from section 6.
4.7 Comparison
Movement since the previous record on the principal measures, and restatement of any previous
figure that is being changed, with the reason.
4.8 Limits of the data
Gaps, exclusions and anything the sources cannot show.
5. Conventions
5.1 Times are given in Central Time. 5.2 Each figure carries its unit, the period it covers and its source file. 5.3
Declared event days are reported separately from normal operation. 5.4 The normal busy hour is the clock hour
with the highest mean origin request rate over the reporting period, event days excluded. 5.5 Device and
browser shares describe customers. Automated traffic is excluded, and the volume excluded is stated. 5.6 LCP
bands follow the published Core Web Vitals thresholds: good up to 2.5 seconds, poor above 4.0 seconds.

--- page 2 of 2 ---
ARB-STD-014 r5 | Internal
Page 2
6. Browser support list
Level
Share of customer sessions
Commitment
A, full
2 percent or more
Every function and layout works; defects are corrected in the
current release
B, functional
0.5 percent to under 2 percent
Browse, cart and checkout work; layout may differ
C, none
Under 0.5 percent
No commitment
The list is kept by browser and device class. Exceptions are recorded in the baseline record with the reason.
7. Form
A Word document of not more than twelve pages, excluding appendices, with a supporting workbook in which
the reported figures can be traced to source. Charts are used where a trend or an event is described. The record
is written for a mixed readership: finance and merchandising members of the ARB read it as well as engineers.
8. Retention
Records are permanent. Source extracts are retained for thirteen months. Monitoring data is subject to the
retention settings of each tool.
```

## CR-2291\_Web\_Tier\_Expansion.docx

[Open the file](inputs/CR-2291_Web_Tier_Expansion.docx) · Word document, 38 KB

Coteau Ranch & Home Stores, Inc.

**Change Request CR-2291: Web tier expansion for the Chick Days second wave**

| **Submitted by**      | Homer Wells, Manager, Web Infrastructure                    |
|-----------------------|-------------------------------------------------------------|
| **Date**              | 13 February 2026                                            |
| **Class**             | Capital and standard change                                 |
| **For decision**      | Architecture Review Board, 24 February 2026                 |
| **Needed in service** | Wednesday 11 March 2026 (change freeze exception requested) |

#### 1. Background

The first wave of Chick Days reservations opened at 08:00 on Saturday 7 February. All six web hosts reached their PHP worker limit at 08:02 and customers received time-out errors for more than an hour. The second wave opens at 08:00 on Saturday 14 March. Merchandising has set the second-wave allotment at 10,200 reservations, against 6,400 in the first, and expects customer demand to rise in about the same proportion.

#### 2. What happened on 7 February

| **Time (CT)** | **Event**                                                                                     |
|---------------|-----------------------------------------------------------------------------------------------|
| **07:50**     | On-call bridge opened (H. Wells, T. Bishop, D. Parker)                                        |
| **08:00**     | First wave opens                                                                              |
| **08:02**     | Worker limit reached on web01 to web06; 504 errors begin to be reported by stores             |
| **08:20**     | T. Bishop captures InnoDB status on the primary                                               |
| **08:31**     | Workers raised from 60 to 80 per host as an emergency change. 504 errors drop sharply at once |
| **09:10**     | Worker use and errors back to normal levels                                                   |
| **09:30**     | Bridge closed                                                                                 |

#### 3. Assessment

The event was the heaviest load the storefront has carried. Edge delivery peaked at 894 Mbps, against 742 Mbps on Black Friday, an increase of 20 percent. Origin requests peaked at 237 per second, against 214. The web tier had no free workers for 65 minutes, and the 33 percent increase in workers at 08:31 restored service. The tier is therefore too small for the second wave, and the remedy that worked on the day should be extended.

#### 4. Options

| **Option** | **Description**                                                                                                                                       | **Cost**                          | **Lead time**                                               | **Submitter's view**                               |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|-------------------------------------------------------------|----------------------------------------------------|
| **A**      | Four further web hosts (web07 to web10), 16 vCPU, same build, 80 workers each. Pool rises from 480 to 800 workers. No other configuration is altered. | \$68,400 capital; \$1,150 a month | Hosts on site 4 March, in rotation 11 March                 | Recommended                                        |
| **B**      | Replace the primary database host with a 32 vCPU, 256 GB model.                                                                                       | \$41,900 capital                  | Cut-over 8 March, 40 minutes of downtime                    | Second choice. Primary CPU reached only 64 percent |
| **C**      | Switch on the CDN vendor's waiting room for the Chick Days pages. Visitors are held on a vendor page and admitted at a set number per minute.         | None; in the current subscription | Three working days, vendor console only                     | Not recommended. Makes customers wait              |
| **D**      | Rework the reservation transaction in the storefront application.                                                                                     | Internal labor                    | 15 working days from approval, including regression testing | Not assessed. A code release                       |

#### 5. Recommendation

Approve Option A. With ten hosts the site will have two-thirds more workers than it had at 09:00 on 7 February, which is sufficient for a wave of 10,200 reservations.

#### 6. Review

| **Reviewer**                             | **Comment**                                                                           |
|------------------------------------------|---------------------------------------------------------------------------------------|
| **Daniel Parker, Network Services**      | No objection. Rack space and switch ports are available in C15.                       |
| **Thuy Bishop, Database Administration** | Not yet reviewed. Data supplied to the web development group for the baseline record. |
| **Ann Castillo, Infrastructure Finance** | Funds available in the first-quarter capital reserve if the ARB approves.             |
| **Folake Sandoval, Merchandising**       | The date of 14 March is fixed with the hatcheries and printed in the spring flyer.    |

## TBR-2025-11\_Storefront\_Baseline.pdf

[Open the file](inputs/TBR-2025-11_Storefront_Baseline.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
TBR-2025-11 | Internal
Page 1
COTEAU RANCH & HOME STORES, INC.
Technical Baseline Record: Storefront
Record
TBR-2025-11
Reporting period
Monday 17 November to Sunday 30 November 2025
Declared event
Black Friday, 28 November 2025
Issued
14 January 2026, under ARB-STD-014 r5
Prepared by
Web development group (D. Parker and A. Taylor contributing)
Source data
Zabbix, CDN analytics and carrier portal, exported 12 January 2026
1. Summary
The storefront carried the Black Friday event without interruption. Peak load on the day was 214 origin requests
per second and 742 Mbps at the edge, the highest the site had recorded. Web server CPU peaked at 49.2
percent. Fewer than one request in a thousand returned an error.
Billed circuit use for November was 641 Mbps against a commitment of 300 Mbps. The increase over the
commitment reflects growth in visitor traffic. Infrastructure Finance should plan for a commitment of 700 Mbps at
the July 2026 renewal.
Phones account for four sessions in five. Tablets have fallen to under one percent and the separate tablet layout
may be retired at the next redesign.
2. System in service
Tier
Configuration
Web
Six hosts: web01-web04 (16 vCPU), web05-web06 (8 vCPU). PHP-FPM, 60 workers per host, 360 in total
Database
MySQL 8.0.36. One primary, two replicas, 16 vCPU and 128 GB each. max_connections 500
Load balancer
HAProxy, active and standby
Delivery
Commercial CDN in front of all storefront traffic
Circuit
SFD-7714, 1 Gbps port, 300 Mbps commitment
3. Server load
Measure
Normal busy hour (20:00-21:00)
Black Friday peak
Origin requests per second
81
214
Web CPU, mean of six hosts
19.6%
49.2%
Busy PHP workers, all hosts
19 of 360
49 of 360
Requests answered with 5xx
0.04%
0.04%
4. Bandwidth
Measure
Normal busy hour
Black Friday peak
Edge delivery
226 Mbps
742 Mbps
Origin delivery to CDN
20 Mbps
54 Mbps
Cache hit ratio, by requests
88.6%
91.2%
Circuit SFD-7714, November, 95th percentile outbound
641 Mbps
(month)

--- page 2 of 3 ---
TBR-2025-11 | Internal
Page 2
5. Database performance
Measure
Normal busy hour
Black Friday peak
Statements per second, primary
1,810
4,660
Connections, primary
30 of 500
60 of 500
Primary CPU
20.6%
47.9%
Buffer pool hit ratio
99.93%
99.91%
Replica delay
under 1 s
2 s
The catalog listing query with attribute filters accounted for 36 percent of statement time. No lock activity of note
was recorded.
6. Browsers and devices
Device class
Share of sessions
Phone
77.8%
Desktop and laptop
21.3%
Tablet
0.9%
Operating system
Share of sessions
Comment
iOS
47.9%
iOS 18 in the great majority
Android 10
24.6%
Largest Android version; Android 11 to 16 together 4.1%
Windows 10
14.6%
No Windows 11 sessions recorded
macOS 10.15 (Catalina)
7.4%
No later macOS recorded
Other
1.4%
Pages met the good LCP threshold on 73 percent of measured page views.
Support list: Level A for Safari, Chrome, Edge and Samsung Internet; Level B for Firefox.

--- page 3 of 3 ---
TBR-2025-11 | Internal
Page 3
Appendix A. Black Friday, Friday 28 November 2025
Sources: CDN analytics; Zabbix items web.cpu, db.threads_connected, db.cpu.
Hour from
(CT)
Origin
requests/s
Edge Mbps
Web CPU %
(mean of hosts)
DB
connections
DB CPU %
5xx % of origin
requests
00:00
58
196
14.5
25
15.9
0.03
01:00
34
116
9.2
20
11.0
0.04
02:00
22
74
6.5
17
8.5
0.05
03:00
18
63
5.6
16
7.7
0.06
04:00
21
73
6.3
17
8.3
0.04
05:00
47
162
12.0
23
13.6
0.04
06:00
92
310
22.0
33
22.9
0.03
07:00
141
476
32.9
44
32.9
0.07
08:00
181
634
41.8
52
41.1
0.06
09:00
203
699
46.7
57
45.6
0.06
10:00
214
742
49.2
60
47.9
0.04
11:00
209
718
48.0
58
46.8
0.04
12:00
198
685
45.6
56
44.6
0.06
13:00
186
653
42.9
53
42.1
0.07
14:00
171
573
39.6
50
39.1
0.05
15:00
160
555
37.2
48
36.8
0.05
16:00
158
532
36.7
47
36.4
0.05
17:00
163
546
37.8
48
37.4
0.07
18:00
171
600
39.6
50
39.1
0.05
19:00
182
618
42.0
53
41.3
0.07
20:00
188
649
43.4
54
42.5
0.07
21:00
167
586
38.7
49
38.2
0.05
22:00
121
414
28.5
39
28.8
0.05
23:00
74
253
18.0
29
19.2
0.04
Prepared under ARB-STD-014. Accepted by the ARB 20 January 2026 (W. Holmes).
```

## cdn\_edge\_5min\_2026-02-02\_2026-02-15.csv

[Open the file](inputs/cdn_edge_5min_2026-02-02_2026-02-15.csv) · CSV table, 265 KB

| ts\_utc | edge\_requests | edge\_cache\_hits | edge\_bytes | origin\_requests | origin\_bytes | edge\_4xx | edge\_5xx |
|---|---|---|---|---|---|---|---|
| 2026-02-02T06:00:00Z | 64919 | 57923 | 2519573724 | 6996 | 215701274 | 330 | 0 |
| 2026-02-02T06:05:00Z | 57660 | 51174 | 2210709245 | 6486 | 208768773 | 414 | 2 |
| 2026-02-02T06:10:00Z | 53446 | 47392 | 2056409730 | 6054 | 187573401 | 284 | 2 |
| 2026-02-02T06:15:00Z | 50744 | 44987 | 1944718338 | 5757 | 182830852 | 339 | 5 |
| 2026-02-02T06:20:00Z | 45522 | 40317 | 1756247319 | 5205 | 163944943 | 262 | 3 |
| 2026-02-02T06:25:00Z | 41599 | 36857 | 1588394759 | 4742 | 147792395 | 222 | 1 |
| 2026-02-02T06:30:00Z | 40045 | 35721 | 1531397397 | 4324 | 132424527 | 259 | 1 |
| 2026-02-02T06:35:00Z | 39734 | 35470 | 1522104508 | 4264 | 136536887 | 184 | 2 |
| 2026-02-02T06:40:00Z | 36329 | 32219 | 1375117104 | 4110 | 129093580 | 241 | 2 |
| 2026-02-02T06:45:00Z | 35812 | 31897 | 1378475385 | 3915 | 120349780 | 226 | 1 |
| 2026-02-02T06:50:00Z | 33787 | 30153 | 1285807719 | 3634 | 115145902 | 200 | 1 |
| 2026-02-02T06:55:00Z | 31102 | 27585 | 1193993694 | 3517 | 108799350 | 221 | 2 |
| 2026-02-02T07:00:00Z | 29118 | 25799 | 1112851554 | 3319 | 106924232 | 205 | 1 |
| 2026-02-02T07:05:00Z | 27501 | 24321 | 1047550169 | 3180 | 102359371 | 153 | 1 |
| 2026-02-02T07:10:00Z | 26454 | 23473 | 1023096363 | 2981 | 94510899 | 182 | 2 |
| 2026-02-02T07:15:00Z | 25483 | 22602 | 960921741 | 2881 | 87596397 | 157 | 1 |
| 2026-02-02T07:20:00Z | 24759 | 22010 | 947109490 | 2749 | 88134823 | 135 | 2 |
| 2026-02-02T07:25:00Z | 24825 | 22144 | 966378348 | 2681 | 83679376 | 164 | 2 |
| 2026-02-02T07:30:00Z | 23593 | 20976 | 908429378 | 2617 | 83732060 | 145 | 2 |
| 2026-02-02T07:35:00Z | 22462 | 19934 | 882437350 | 2528 | 75657155 | 133 | 2 |
| 2026-02-02T07:40:00Z | 21497 | 19016 | 811681282 | 2481 | 78240210 | 115 | 1 |
| 2026-02-02T07:45:00Z | 21263 | 18856 | 836911161 | 2407 | 74391259 | 131 | 0 |
| 2026-02-02T07:50:00Z | 21205 | 18865 | 816746342 | 2340 | 73069470 | 127 | 2 |
| 2026-02-02T07:55:00Z | 19618 | 17375 | 765097774 | 2243 | 72170256 | 117 | 2 |
| 2026-02-02T08:00:00Z | 19605 | 17387 | 756388980 | 2218 | 68785870 | 111 | 0 |
| 2026-02-02T08:05:00Z | 19369 | 17217 | 756786614 | 2152 | 68389270 | 115 | 0 |
| 2026-02-02T08:10:00Z | 18881 | 16789 | 741119211 | 2092 | 63794044 | 116 | 1 |
| 2026-02-02T08:15:00Z | 17598 | 15620 | 659928555 | 1978 | 61211047 | 106 | 2 |
| 2026-02-02T08:20:00Z | 17103 | 15155 | 646296836 | 1948 | 61076205 | 101 | 2 |
| 2026-02-02T08:25:00Z | 17531 | 15645 | 664675917 | 1886 | 59215509 | 110 | 1 |
| 2026-02-02T08:30:00Z | 15532 | 13765 | 608823209 | 1767 | 55266217 | 106 | 0 |
| 2026-02-02T08:35:00Z | 14959 | 13219 | 582961828 | 1740 | 54989830 | 80 | 2 |
| 2026-02-02T08:40:00Z | 15748 | 14037 | 611614169 | 1711 | 54950323 | 110 | 1 |
| 2026-02-02T08:45:00Z | 14691 | 12956 | 563213602 | 1735 | 54686158 | 88 | 0 |
| 2026-02-02T08:50:00Z | 14955 | 13284 | 578024094 | 1671 | 51771085 | 93 | 1 |
| 2026-02-02T08:55:00Z | 15721 | 14004 | 594121303 | 1717 | 53938784 | 86 | 1 |
| 2026-02-02T09:00:00Z | 15371 | 13668 | 601838256 | 1703 | 53347138 | 88 | 2 |
| 2026-02-02T09:05:00Z | 15216 | 13549 | 586908123 | 1667 | 52541878 | 96 | 1 |
| 2026-02-02T09:10:00Z | 14740 | 13032 | 562289031 | 1708 | 52256021 | 90 | 1 |
| 2026-02-02T09:15:00Z | 14437 | 12758 | 560510274 | 1679 | 53531568 | 82 | 1 |
| 2026-02-02T09:20:00Z | 14915 | 13240 | 581633760 | 1675 | 52721094 | 98 | 3 |
| 2026-02-02T09:25:00Z | 14037 | 12462 | 539318639 | 1575 | 48859801 | 101 | 3 |
| 2026-02-02T09:30:00Z | 13674 | 12122 | 525196545 | 1552 | 48136219 | 94 | 1 |
| 2026-02-02T09:35:00Z | 14036 | 12430 | 532828517 | 1606 | 50745371 | 85 | 1 |
| 2026-02-02T09:40:00Z | 13877 | 12287 | 535021606 | 1590 | 52386728 | 90 | 1 |
| 2026-02-02T09:45:00Z | 14258 | 12625 | 549701608 | 1633 | 51464461 | 87 | 1 |
| 2026-02-02T09:50:00Z | 14565 | 12932 | 566000586 | 1633 | 51451200 | 89 | 1 |
| 2026-02-02T09:55:00Z | 15025 | 13349 | 581831992 | 1676 | 53262719 | 96 | 0 |
| 2026-02-02T10:00:00Z | 16188 | 14412 | 628077748 | 1776 | 55427179 | 114 | 1 |
| 2026-02-02T10:05:00Z | 16706 | 14872 | 645342067 | 1834 | 57391064 | 111 | 0 |
| 2026-02-02T10:10:00Z | 16726 | 14849 | 637585168 | 1877 | 60511245 | 94 | 0 |
| 2026-02-02T10:15:00Z | 16791 | 14874 | 639177111 | 1917 | 58921753 | 92 | 1 |
| 2026-02-02T10:20:00Z | 16976 | 15076 | 663463096 | 1900 | 61825142 | 110 | 1 |
| 2026-02-02T10:25:00Z | 17419 | 15495 | 676050767 | 1924 | 62713557 | 115 | 0 |
| 2026-02-02T10:30:00Z | 17376 | 15434 | 672411720 | 1942 | 62040962 | 111 | 0 |
| 2026-02-02T10:35:00Z | 19670 | 17482 | 771753946 | 2188 | 71510920 | 123 | 1 |
| 2026-02-02T10:40:00Z | 21263 | 18890 | 824290939 | 2373 | 75915418 | 95 | 0 |
| 2026-02-02T10:45:00Z | 23209 | 20619 | 914587830 | 2590 | 82329643 | 160 | 1 |
| 2026-02-02T10:50:00Z | 25533 | 22685 | 961810527 | 2848 | 90200307 | 141 | 1 |

… (3,973 more rows in the original file)

## circuit\_SFD-7714\_5min\_2026-01-01\_2026-02-15.csv

[Open the file](inputs/circuit_SFD-7714_5min_2026-01-01_2026-02-15.csv) · CSV table, 412 KB

| ts\_utc | in\_mbps | out\_mbps |
|---|---|---|
| 2026-01-01T06:00:00Z | 2.41 | 7.19 |
| 2026-01-01T06:05:00Z | 2.67 | 6.67 |
| 2026-01-01T06:10:00Z | 2.68 | 6.85 |
| 2026-01-01T06:15:00Z | 2.33 | 6.35 |
| 2026-01-01T06:20:00Z | 2.67 | 5.99 |
| 2026-01-01T06:25:00Z | 2.55 | 5.97 |
| 2026-01-01T06:30:00Z | 2.7 | 5.69 |
| 2026-01-01T06:35:00Z | 2.51 | 5.94 |
| 2026-01-01T06:40:00Z | 2.43 | 5.57 |
| 2026-01-01T06:45:00Z | 2.19 | 5.56 |
| 2026-01-01T06:50:00Z | 2.07 | 5.22 |
| 2026-01-01T06:55:00Z | 2.37 | 5.17 |
| 2026-01-01T07:00:00Z | 2.59 | 5.3 |
| 2026-01-01T07:05:00Z | 2.51 | 5.37 |
| 2026-01-01T07:10:00Z | 2.34 | 5.2 |
| 2026-01-01T07:15:00Z | 2.44 | 4.64 |
| 2026-01-01T07:20:00Z | 2.24 | 5.06 |
| 2026-01-01T07:25:00Z | 2.65 | 4.52 |
| 2026-01-01T07:30:00Z | 1.97 | 4.64 |
| 2026-01-01T07:35:00Z | 2.22 | 4.61 |
| 2026-01-01T07:40:00Z | 2.55 | 4.77 |
| 2026-01-01T07:45:00Z | 2.16 | 4.32 |
| 2026-01-01T07:50:00Z | 2.39 | 4.69 |
| 2026-01-01T07:55:00Z | 2.12 | 4.41 |
| 2026-01-01T08:00:00Z | 2.45 | 4.22 |
| 2026-01-01T08:05:00Z | 2.19 | 4.22 |
| 2026-01-01T08:10:00Z | 9.87 | 643.22 |
| 2026-01-01T08:15:00Z | 10.23 | 654.28 |
| 2026-01-01T08:20:00Z | 9.82 | 646.01 |
| 2026-01-01T08:25:00Z | 10.05 | 644.37 |
| 2026-01-01T08:30:00Z | 10.02 | 644.07 |
| 2026-01-01T08:35:00Z | 9.83 | 644.2 |
| 2026-01-01T08:40:00Z | 9.92 | 642.6 |
| 2026-01-01T08:45:00Z | 10.4 | 659.56 |
| 2026-01-01T08:50:00Z | 10.0 | 636.35 |
| 2026-01-01T08:55:00Z | 9.8 | 636.63 |
| 2026-01-01T09:00:00Z | 9.65 | 635.11 |
| 2026-01-01T09:05:00Z | 9.86 | 634.46 |
| 2026-01-01T09:10:00Z | 10.05 | 644.39 |
| 2026-01-01T09:15:00Z | 10.14 | 628.14 |
| 2026-01-01T09:20:00Z | 10.25 | 646.88 |
| 2026-01-01T09:25:00Z | 9.59 | 623.43 |
| 2026-01-01T09:30:00Z | 9.86 | 657.68 |
| 2026-01-01T09:35:00Z | 9.7 | 640.9 |
| 2026-01-01T09:40:00Z | 10.0 | 639.43 |
| 2026-01-01T09:45:00Z | 10.34 | 655.81 |
| 2026-01-01T09:50:00Z | 9.33 | 614.94 |
| 2026-01-01T09:55:00Z | 10.29 | 654.74 |
| 2026-01-01T10:00:00Z | 9.61 | 639.04 |
| 2026-01-01T10:05:00Z | 9.71 | 633.94 |
| 2026-01-01T10:10:00Z | 9.76 | 635.53 |
| 2026-01-01T10:15:00Z | 10.22 | 634.49 |
| 2026-01-01T10:20:00Z | 9.77 | 633.81 |
| 2026-01-01T10:25:00Z | 10.41 | 638.07 |
| 2026-01-01T10:30:00Z | 10.2 | 637.06 |
| 2026-01-01T10:35:00Z | 9.9 | 634.07 |
| 2026-01-01T10:40:00Z | 1.94 | 4.22 |
| 2026-01-01T10:45:00Z | 2.55 | 4.16 |
| 2026-01-01T10:50:00Z | 2.42 | 4.28 |

… (13,189 more rows in the original file)

## db\_primary\_status\_5min\_2026-02-02\_2026-02-15.csv

[Open the file](inputs/db_primary_status_5min_2026-02-02_2026-02-15.csv) · CSV table, 385 KB

| ts\_utc | uptime\_s | questions | slow\_queries | threads\_connected | threads\_running | innodb\_row\_lock\_waits | innodb\_row\_lock\_time\_ms | innodb\_row\_lock\_current\_waits | innodb\_bp\_read\_requests | innodb\_bp\_reads | cpu\_pct | iowait\_pct | replica1\_lag\_s | replica2\_lag\_s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-02T06:00:00Z | 327000 | 402382160 | 212 | 16 | 5 | 1847 | 22188 | 0 | 134779418262 | 85050529 | 9.1 | 0.7 | 0 | 0 |
| 2026-02-02T06:05:00Z | 327300 | 402541188 | 214 | 16 | 4 | 1858 | 22254 | 0 | 134832937842 | 85077965 | 8.4 | 0.7 | 0 | 0 |
| 2026-02-02T06:10:00Z | 327600 | 402689244 | 214 | 15 | 4 | 1862 | 22331 | 0 | 134880859886 | 85108916 | 7.1 | 0.7 | 0 | 0 |
| 2026-02-02T06:15:00Z | 327900 | 402830665 | 214 | 17 | 5 | 1869 | 22408 | 0 | 134927114284 | 85135650 | 8.5 | 0.7 | 0 | 0 |
| 2026-02-02T06:20:00Z | 328200 | 402961624 | 214 | 17 | 5 | 1875 | 22474 | 0 | 134969183330 | 85162186 | 8.0 | 1.0 | 0 | 0 |
| 2026-02-02T06:25:00Z | 328500 | 403078336 | 214 | 15 | 4 | 1882 | 22507 | 0 | 135008242181 | 85184832 | 7.1 | 0.6 | 0 | 0 |
| 2026-02-02T06:30:00Z | 328800 | 403190298 | 214 | 15 | 5 | 1885 | 22540 | 0 | 135042749637 | 85210371 | 6.3 | 0.7 | 0 | 0 |
| 2026-02-02T06:35:00Z | 329100 | 403300686 | 214 | 14 | 3 | 1887 | 22584 | 0 | 135078924284 | 85230822 | 6.3 | 0.9 | 0 | 0 |
| 2026-02-02T06:40:00Z | 329400 | 403405844 | 214 | 16 | 4 | 1890 | 22606 | 0 | 135112815138 | 85253217 | 6.6 | 0.7 | 0 | 0 |
| 2026-02-02T06:45:00Z | 329700 | 403509631 | 214 | 14 | 4 | 1895 | 22672 | 0 | 135145257614 | 85270915 | 6.5 | 0.6 | 0 | 0 |
| 2026-02-02T06:50:00Z | 330000 | 403605331 | 214 | 15 | 2 | 1899 | 22683 | 0 | 135176618134 | 85289594 | 5.6 | 0.7 | 0 | 0 |
| 2026-02-02T06:55:00Z | 330300 | 403701471 | 214 | 16 | 4 | 1899 | 22694 | 0 | 135206849454 | 85305995 | 6.8 | 0.8 | 1 | 0 |
| 2026-02-02T07:00:00Z | 330600 | 403790709 | 214 | 14 | 3 | 1902 | 22716 | 0 | 135233978057 | 85324645 | 6.2 | 0.8 | 0 | 0 |
| 2026-02-02T07:05:00Z | 330900 | 403875463 | 214 | 14 | 4 | 1903 | 22760 | 0 | 135261063613 | 85341005 | 7.0 | 0.8 | 0 | 0 |
| 2026-02-02T07:10:00Z | 331200 | 403956428 | 215 | 15 | 4 | 1907 | 22804 | 0 | 135286064628 | 85357955 | 5.7 | 0.8 | 0 | 0 |
| 2026-02-02T07:15:00Z | 331500 | 404036841 | 215 | 13 | 3 | 1909 | 22848 | 0 | 135310814474 | 85375715 | 4.9 | 0.8 | 0 | 0 |
| 2026-02-02T07:20:00Z | 331800 | 404114102 | 215 | 15 | 3 | 1912 | 22870 | 0 | 135334086414 | 85391809 | 6.4 | 0.7 | 0 | 0 |
| 2026-02-02T07:25:00Z | 332100 | 404190233 | 215 | 13 | 4 | 1915 | 22881 | 0 | 135356885379 | 85408522 | 4.7 | 0.6 | 0 | 0 |
| 2026-02-02T07:30:00Z | 332400 | 404263468 | 216 | 13 | 5 | 1916 | 22914 | 0 | 135379436982 | 85423669 | 6.2 | 0.8 | 0 | 0 |
| 2026-02-02T07:35:00Z | 332700 | 404334841 | 216 | 14 | 2 | 1920 | 22947 | 0 | 135400913523 | 85437231 | 5.4 | 0.8 | 0 | 0 |
| 2026-02-02T07:40:00Z | 333000 | 404406365 | 216 | 15 | 3 | 1923 | 22969 | 0 | 135422504447 | 85451554 | 5.9 | 0.8 | 0 | 0 |
| 2026-02-02T07:45:00Z | 333300 | 404477247 | 216 | 15 | 3 | 1928 | 22980 | 0 | 135443920018 | 85464409 | 6.1 | 1.0 | 0 | 0 |
| 2026-02-02T07:50:00Z | 333600 | 404544054 | 216 | 15 | 3 | 1928 | 23002 | 0 | 135463673984 | 85479434 | 5.0 | 0.6 | 0 | 0 |
| 2026-02-02T07:55:00Z | 333900 | 404609132 | 217 | 13 | 3 | 1928 | 23013 | 0 | 135483790308 | 85491904 | 5.5 | 0.7 | 1 | 0 |
| 2026-02-02T08:00:00Z | 334200 | 404675606 | 217 | 13 | 2 | 1930 | 23057 | 0 | 135503104251 | 85506931 | 5.7 | 0.8 | 0 | 0 |
| 2026-02-02T08:05:00Z | 334500 | 404738995 | 218 | 13 | 3 | 1930 | 23090 | 0 | 135521432994 | 85518358 | 6.2 | 0.9 | 0 | 0 |
| 2026-02-02T08:10:00Z | 334800 | 404799955 | 219 | 15 | 3 | 1932 | 23112 | 1 | 135540156535 | 85529717 | 5.7 | 0.7 | 0 | 105 |
| 2026-02-02T08:15:00Z | 335100 | 404861302 | 219 | 14 | 4 | 1933 | 23123 | 0 | 135557866075 | 85542484 | 5.2 | 0.7 | 0 | 121 |
| 2026-02-02T08:20:00Z | 335400 | 404920261 | 219 | 13 | 4 | 1933 | 23134 | 0 | 135576145649 | 85552773 | 5.2 | 0.8 | 0 | 115 |
| 2026-02-02T08:25:00Z | 335700 | 404980197 | 220 | 12 | 4 | 1934 | 23167 | 0 | 135593258858 | 85563424 | 5.0 | 0.7 | 0 | 113 |
| 2026-02-02T08:30:00Z | 336000 | 405036285 | 222 | 14 | 4 | 1935 | 23211 | 0 | 135609438854 | 85575082 | 4.2 | 0.6 | 0 | 114 |
| 2026-02-02T08:35:00Z | 336300 | 405092047 | 227 | 14 | 4 | 1935 | 23222 | 0 | 135625714879 | 85586017 | 5.8 | 0.7 | 1 | 60 |
| 2026-02-02T08:40:00Z | 336600 | 405146864 | 228 | 14 | 5 | 1937 | 23244 | 0 | 135641303124 | 85596726 | 5.2 | 0.8 | 0 | 96 |
| 2026-02-02T08:45:00Z | 336900 | 405203529 | 230 | 13 | 5 | 1939 | 23266 | 0 | 135656475858 | 85607204 | 6.4 | 0.7 | 0 | 104 |
| 2026-02-02T08:50:00Z | 337200 | 405257785 | 231 | 12 | 5 | 1939 | 23288 | 0 | 135672057006 | 85617748 | 4.2 | 0.9 | 0 | 69 |
| 2026-02-02T08:55:00Z | 337500 | 405313950 | 232 | 13 | 5 | 1940 | 23332 | 0 | 135688277268 | 85628317 | 4.6 | 0.9 | 0 | 118 |
| 2026-02-02T09:00:00Z | 337800 | 405370214 | 232 | 12 | 4 | 1941 | 23365 | 0 | 135703561042 | 85638248 | 5.5 | 0.6 | 0 | 156 |
| 2026-02-02T09:05:00Z | 338100 | 405425172 | 233 | 13 | 2 | 1943 | 23365 | 0 | 135718914123 | 85648454 | 5.3 | 0.8 | 0 | 63 |
| 2026-02-02T09:10:00Z | 338400 | 405479265 | 233 | 14 | 3 | 1944 | 23365 | 0 | 135734852827 | 85659697 | 4.5 | 0.9 | 0 | 93 |
| 2026-02-02T09:15:00Z | 338700 | 405534183 | 234 | 14 | 4 | 1948 | 23420 | 0 | 135750286728 | 85669104 | 5.4 | 0.8 | 0 | 96 |
| 2026-02-02T09:20:00Z | 339000 | 405587987 | 235 | 13 | 4 | 1951 | 23442 | 0 | 135765578889 | 85681679 | 5.1 | 0.6 | 0 | 178 |
| 2026-02-02T09:25:00Z | 339300 | 405640452 | 235 | 13 | 3 | 1952 | 23453 | 0 | 135780286383 | 85690218 | 5.1 | 0.8 | 0 | 123 |
| 2026-02-02T09:30:00Z | 339600 | 405690732 | 236 | 13 | 3 | 1955 | 23453 | 0 | 135794967705 | 85699927 | 5.2 | 0.8 | 0 | 45 |
| 2026-02-02T09:35:00Z | 339900 | 405743053 | 237 | 12 | 3 | 1956 | 23453 | 0 | 135809798168 | 85711013 | 4.6 | 1.0 | 0 | 184 |
| 2026-02-02T09:40:00Z | 340200 | 405794889 | 237 | 14 | 5 | 1956 | 23464 | 0 | 135824564627 | 85721424 | 5.9 | 0.9 | 0 | 61 |
| 2026-02-02T09:45:00Z | 340500 | 405849150 | 237 | 14 | 5 | 1956 | 23464 | 0 | 135838840292 | 85730968 | 4.9 | 0.8 | 0 | 33 |
| 2026-02-02T09:50:00Z | 340800 | 405903988 | 238 | 13 | 3 | 1957 | 23475 | 0 | 135854103438 | 85740657 | 5.1 | 0.7 | 0 | 80 |
| 2026-02-02T09:55:00Z | 341100 | 405958465 | 239 | 14 | 4 | 1961 | 23486 | 0 | 135869065789 | 85750361 | 5.0 | 0.7 | 0 | 164 |
| 2026-02-02T10:00:00Z | 341400 | 406013610 | 240 | 12 | 4 | 1963 | 23508 | 0 | 135885411851 | 85760877 | 6.6 | 0.7 | 0 | 72 |
| 2026-02-02T10:05:00Z | 341700 | 406071849 | 240 | 12 | 4 | 1964 | 23519 | 0 | 135901715586 | 85772192 | 5.5 | 0.9 | 0 | 112 |
| 2026-02-02T10:10:00Z | 342000 | 406129544 | 240 | 13 | 5 | 1965 | 23563 | 0 | 135918326061 | 85783355 | 4.8 | 0.7 | 0 | 95 |
| 2026-02-02T10:15:00Z | 342300 | 406187769 | 240 | 14 | 2 | 1967 | 23574 | 0 | 135936064553 | 85794273 | 5.5 | 0.8 | 0 | 50 |
| 2026-02-02T10:20:00Z | 342600 | 406246389 | 243 | 12 | 2 | 1969 | 23574 | 0 | 135953422854 | 85805506 | 5.9 | 0.8 | 0 | 235 |
| 2026-02-02T10:25:00Z | 342900 | 406304970 | 245 | 13 | 3 | 1970 | 23585 | 0 | 135970940372 | 85816631 | 4.4 | 0.7 | 0 | 87 |
| 2026-02-02T10:30:00Z | 343200 | 406365596 | 248 | 12 | 3 | 1971 | 23585 | 0 | 135988407638 | 85828240 | 5.8 | 0.9 | 0 | 106 |
| 2026-02-02T10:35:00Z | 343500 | 406430996 | 251 | 13 | 3 | 1971 | 23596 | 0 | 136007923682 | 85841253 | 6.2 | 0.8 | 0 | 120 |
| 2026-02-02T10:40:00Z | 343800 | 406499468 | 251 | 14 | 4 | 1972 | 23629 | 0 | 136028880635 | 85856081 | 6.1 | 0.7 | 0 | 140 |
| 2026-02-02T10:45:00Z | 344100 | 406574806 | 252 | 14 | 5 | 1974 | 23651 | 0 | 136051138496 | 85870303 | 5.7 | 0.8 | 0 | 35 |
| 2026-02-02T10:50:00Z | 344400 | 406654596 | 252 | 15 | 5 | 1978 | 23695 | 1 | 136074846201 | 85885890 | 5.8 | 0.9 | 0 | 68 |

… (3,973 more rows in the original file)

## db\_statement\_digest\_crh-db01.xlsx

[Open the file](inputs/db_statement_digest_crh-db01.xlsx) · Excel workbook, 19 KB

**Sheet: snapshot\_0202**

| performance\_schema.events\_statements\_summary\_by\_digest |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Host: crh-db01 (primary), MySQL 8.0.36.  Captured 2026-02-02 06:00:00 UTC by T. Bishop.  Uptime: 327000 s |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SCHEMA\_NAME | DIGEST | DIGEST\_TEXT | COUNT\_STAR | SUM\_TIMER\_WAIT | MIN\_TIMER\_WAIT | AVG\_TIMER\_WAIT | MAX\_TIMER\_WAIT | SUM\_LOCK\_TIME | SUM\_ROWS\_EXAMINED | SUM\_ROWS\_SENT | SUM\_CREATED\_TMP\_DISK\_TABLES | SUM\_NO\_INDEX\_USED | FIRST\_SEEN |
| crh\_shop | 98d6962a55b34f708216b5d99388292a | SELECT \`p\` . \`id\` , \`p\` . \`sku\` , \`p\` . \`name\` , \`pr\` . \`price\` , COUNT ( \* ) OVER ( ) FROM \`product\` \`p\` JOIN \`product\_attribute\` \`pa\` ON \`pa\` . \`product\_id\` = \`p\` . \`id\` JOIN \`price\` \`pr\` ON \`pr\` . \`product\_id\` = \`p\` . \`id\` WHERE \`pa\` . \`attribute\_id\` IN (...) AND \`pa\` . \`value\_id\` IN (...) GROUP … | 1489398 | 2.553584729627162e+17 | 30861143316 | 171450796202 | 2259829296874 | 29787960000000 | 60634227468 | 54589201 | 1489398 | 0 | 2026-01-29 11:10:38 |
| crh\_shop | 4c84c65c65527c6bae10f361cf99077b | SELECT \`s\` . \`store\_id\` , \`s\` . \`on\_hand\` - \`s\` . \`reserved\` AS \`avail\` FROM \`store\_stock\` \`s\` JOIN \`store\` \`st\` ON \`st\` . \`id\` = \`s\` . \`store\_id\` WHERE \`s\` . \`product\_id\` = ? AND \`st\` . \`region\_id\` = ? | 9774233 | 1.3386914001594e+17 | 2465302924 | 13696127360 | 341556995380 | 195484660000000 | 11640769967 | 107577680 | 0 | 0 | 2026-01-29 11:10:48 |
| crh\_shop | ceb5178f3a4c93ff427433f88afa08c2 | SELECT \`id\` , \`name\` , \`url\_key\` FROM \`product\` WHERE \`name\` LIKE ? ORDER BY \`search\_weight\` DESC LIMIT ? | 595421 | 6.997352798777528e+16 | 21153494817 | 117519415653 | 2090981836738 | 11908420000000 | 58086042897 | 4767152 | 0 | 595421 | 2026-01-29 11:10:36 |
| crh\_shop | c2821300ff517eefc190d9a8da0c60aa | SELECT \* FROM \`price\_rule\` WHERE \`active\` = ? AND \`starts\_at\` &lt;= NOW ( ) AND \`ends\_at\` &gt;= NOW ( ) AND \`product\_group\_id\` = ? | 43812004 | 4.788333144444403e+16 | 196726898 | 1092927213 | 33619070070 | 478833314444440 | 3224217716 | 134837743 | 0 | 0 | 2026-01-29 11:11:28 |
| crh\_shop | 36f61b5bdb512833b8edaf35b0c2aad8 | SELECT \* FROM \`product\` WHERE \`id\` = ? | 62411830 | 2.497505247746163e+16 | 72029764 | 400165360 | 9882315207 | 249750524774616 | 61884836 | 62678507 | 0 | 0 | 2026-01-29 11:11:27 |
| crh\_shop | db87da8e96f76ee5690421c02595a523 | SELECT \`ci\` . \* , \`p\` . \`name\` , \`p\` . \`weight\` FROM \`cart\_item\` \`ci\` JOIN \`product\` \`p\` ON \`p\` . \`id\` = \`ci\` . \`product\_id\` WHERE \`ci\` . \`cart\_id\` = ? | 19476171 | 1.702110526718387e+16 | 157310127 | 873945154 | 23667486052 | 170211052671838 | 115974510 | 60815635 | 0 | 0 | 2026-01-29 11:11:22 |
| crh\_shop | 2a35351645d0ac23e161748dbf7d8857 | UPDATE \`customer\_session\` SET \`last\_seen\_at\` = NOW ( ) , \`payload\` = ? WHERE \`token\` = ? | 7533398 | 1.579164228007959e+16 | 377319187 | 2096217706 | 69922620325 | 150667960000000 | 7518591 | 0 | 0 | 0 | 2026-01-29 11:11:08 |
| crh\_shop | e16aa9b2b8c894b1a6a927ec8f7e3b16 | SELECT \* FROM \`customer\_session\` WHERE \`token\` = ? LIMIT ? | 16668562 | 1.497347517404676e+16 | 161695143 | 898306355 | 20050863133 | 149734751740467 | 16724389 | 16704904 | 0 | 0 | 2026-01-29 11:11:16 |
| crh\_shop | b1968468d5836b5f529fb2bb674b45d4 | SELECT \`c\` . \`id\` , \`c\` . \`name\` , \`c\` . \`url\_key\` , \`c\` . \`parent\_id\` FROM \`category\` \`c\` WHERE \`c\` . \`visible\` = ? ORDER BY \`c\` . \`position\` | 5681506 | 1.103212182556893e+16 | 349516823 | 1941760129 | 65634564731 | 110321218255689 | 2383591811 | 2203539760 | 0 | 0 | 2026-01-29 11:10:42 |
| crh\_shop | 9e7741f4128c585ecdc349a126eb51d2 | SELECT \* FROM \`media\_asset\` WHERE \`product\_id\` = ? ORDER BY \`position\` | 27934916 | 1.062962583482247e+16 | 68492514 | 380513971 | 10550094598 | 106296258348224 | 136930845 | 136581142 | 0 | 0 | 2026-01-29 11:10:26 |
| crh\_shop | 5b8b1cedce634117c26713d3b6998db9 | INSERT INTO \`store\_stock\` ( \`product\_id\` , \`store\_id\` , \`on\_hand\` , \`updated\_at\` ) VALUES (...) /\* , ... \*/ ON DUPLICATE KEY UPDATE \`on\_hand\` = VALUES ( \`on\_hand\` ) | 174561 | 1.039521935817415e+16 | 10719115291 | 59550640510 | 1400055596681 | 3491220000000 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:19 |
| crh\_shop | a4a074be5066725c5a126b95be262ed9 | SELECT AVG ( \`rating\` ) , COUNT ( \* ) FROM \`product\_review\` WHERE \`product\_id\` = ? AND \`approved\` = ? | 10743073 | 1.01579448885001e+16 | 170196188 | 945534381 | 30584813133 | 101579448885000 | 322053176 | 10797731 | 0 | 0 | 2026-01-29 11:10:43 |
| crh\_shop | 50dcc8ff9fdd946a31a9479a3aa2477a | SELECT \`value\` FROM \`config\` WHERE \`scope\` = ? AND \`path\` = ? | 83632042 | 9336079620111780 | 20093905 | 111632807 | 3216735092 | 93360796201117 | 84168705 | 82263436 | 0 | 0 | 2026-01-29 11:11:12 |
| crh\_shop | 00ba4d1aca1046c53bef198e1572cbfd | SELECT \`o\` . \`store\_id\` , DATE ( \`o\` . \`created\_at\` ) , SUM ( \`oi\` . \`qty\` \* \`oi\` . \`price\` ) FROM \`sales\_order\` \`o\` JOIN \`sales\_order\_item\` \`oi\` ON \`oi\` . \`order\_id\` = \`o\` . \`id\` WHERE \`o\` . \`created\_at\` &gt;= ? GROUP BY \`o\` . \`store\_id\` , DATE ( \`o\` . \`created\_at\` ) | 91 | 3752380088539829 | 7422290285023 | 41234946027910 | 65975913644656 | 1820000000 | 1693065450 | 185857 | 91 | 91 | 2026-01-29 11:48:47 |
| crh\_shop | 3027f829277cdea9972ce08f844da624 | SELECT \* FROM \`promotion\_banner\` WHERE \`starts\_at\` &lt;= NOW ( ) AND \`ends\_at\` &gt;= NOW ( ) | 3837156 | 2693310940310153 | 126342522 | 701902904 | 16572128000 | 26933109403101 | 246432428 | 14835719 | 0 | 3837156 | 2026-01-29 11:11:27 |
| crh\_shop | 3dda1fce6ceacfd2dd8ea932881d0acc | SELECT \* FROM \`cms\_block\` WHERE \`identifier\` = ? AND \`active\` = ? | 9488542 | 2315032936417300 | 43916750 | 243981945 | 9187957039 | 23150329364172 | 9528235 | 9376119 | 0 | 0 | 2026-01-29 11:10:58 |
| crh\_shop | 79663c1d3b43ceaf9ee728e501c64b57 | COMMIT | 1379701 | 1721083600386789 | 224537815 | 1247432306 | 31559408783 | 17210836003867 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:54 |
| crh\_shop | 609dcb515dc958095ff42f70981a96b5 | SELECT \* FROM \`store\` WHERE \`id\` = ? | 12703985 | 1493576471090306 | 21162160 | 117567556 | 3067991194 | 14935764710903 | 12768380 | 12931610 | 0 | 0 | 2026-01-29 11:11:22 |
| crh\_shop | 2aed600d441c8898b43763690f8d04ff | SELECT \* FROM \`sales\_order\` WHERE \`customer\_id\` = ? ORDER BY \`created\_at\` DESC LIMIT ? | 275311 | 948351189619147 | 620037754 | 3444654189 | 56661656025 | 5506220000000 | 5973431 | 2484947 | 0 | 0 | 2026-01-29 11:11:08 |
| crh\_shop | 3b06034c2ddc86bb5865c1796590958c | INSERT INTO \`cart\_item\` ( \`cart\_id\` , \`product\_id\` , \`qty\` , \`store\_id\` , \`created\_at\` ) VALUES (...) | 336835 | 873362394064451 | 466712874 | 2592849300 | 72989501306 | 6736700000000 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:19 |
| crh\_shop | 671f8b12a5b722670f1d6645bfc6ea0b | INSERT INTO \`search\_log\` ( \`term\` , \`results\` , \`created\_at\` ) VALUES (...) | 535388 | 831496996473064 | 279553257 | 1553073652 | 33920491869 | 8314969964730 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:02 |
| crh\_shop | c4de988f44a8bcd72c1e576e89dcbd77 | SELECT \`sku\` , \`on\_hand\` FROM \`erp\_stock\_staging\` WHERE \`batch\_id\` = ? AND \`processed\` = ? LIMIT ? | 34882 | 777610513225716 | 4012668206 | 22292601147 | 701442489236 | 697640000000 | 175379310 | 34758843 | 0 | 0 | 2026-01-29 11:10:54 |
| crh\_shop | 5fd133ad310c15abe02c013fee987f3f | SET NAMES ? | 15722913 | 658273486484091 | 7536086 | 41867145 | 1032457413 | 6582734864840 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:55 |
| crh\_shop | 6dc16c1d8c093286dd911bb1cdd0d2d0 | SELECT \`r\` . \`to\_url\` FROM \`url\_redirect\` \`r\` WHERE \`r\` . \`from\_url\` = ? | 2759147 | 579398172155844 | 37798519 | 209991773 | 6113923551 | 5793981721558 | 2746087 | 0 | 0 | 0 | 2026-01-29 11:10:36 |
| crh\_shop | 6767676524bb68783caab173fb715636 | UPDATE \`cart\_item\` SET \`qty\` = ? WHERE \`id\` = ? | 129767 | 291795165855095 | 404749511 | 2248608397 | 74067241609 | 2595340000000 | 128105 | 0 | 0 | 0 | 2026-01-29 11:10:29 |
| crh\_shop | bf371fa47bafba92f978b07cf74992e8 | DELETE FROM \`cart\_item\` WHERE \`id\` = ? | 100738 | 216184021533488 | 386280488 | 2146002715 | 43974661639 | 2014760000000 | 100546 | 0 | 0 | 0 | 2026-01-29 11:10:38 |
| crh\_shop | 80e028655281642c8ebf153ae19af301 | SELECT \* FROM \`customer\_address\` WHERE \`customer\_id\` = ? | 307016 | 134153070255946 | 78652424 | 436957911 | 9022066851 | 1341530702559 | 606781 | 601062 | 0 | 0 | 2026-01-29 11:10:12 |
| crh\_shop | 7c37a1d1ada36f7a0aed13d34bfdb260 | SELECT \* FROM \`customer\` WHERE \`email\` = ? | 255958 | 127806541817052 | 89878720 | 499326224 | 15862332603 | 1278065418170 | 253803 | 254788 | 0 | 0 | 2026-01-29 11:10:47 |
| crh\_shop | 829b2db9c69ebda6cfe7f776ec271920 | SELECT \`id\` , \`breed\` , \`hatch\_week\` , \`min\_qty\` FROM \`chick\_breed\` WHERE \`season\_id\` = ? AND \`active\` = ? | 186898 | 120189152884540 | 115753231 | 643073510 | 21621604775 | 1201891528845 | 8036131 | 6991382 | 0 | 0 | 2026-01-29 11:10:57 |
| crh\_shop | 38f6250ba0bd93c53e7b392909bd4355 | SELECT \`id\` FROM \`outbound\_email\` WHERE \`status\` = ? AND \`attempts\` &lt; ? ORDER BY \`id\` LIMIT ? | 62104 | 88393003921848 | 256195103 | 1423306130 | 47468474246 | 883930039218 | 3010510 | 708488 | 0 | 0 | 2026-01-29 11:10:40 |
| crh\_shop | ba2a1eb28907ac2ce0ea0a31ba85413c | SELECT \* FROM \`tax\_rate\` WHERE \`postcode\` = ? AND \`active\` = ? | 204599 | 79997237011532 | 70379144 | 390995249 | 7969367418 | 799972370115 | 422515 | 199788 | 0 | 0 | 2026-01-29 11:10:35 |
| crh\_shop | c694dd4d8f76a81fe0ca5c11301c3b1d | START TRANSACTION | 1453564 | 76348582404810 | 9454516 | 52525091 | 1389439947 | 763485824048 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:23 |
| crh\_shop | 6d6dd7d6d1705db48dcc552e6bc36868 | INSERT INTO \`sales\_order\_item\` ( \`order\_id\` , \`product\_id\` , \`qty\` , \`price\` ) VALUES (...) /\* , ... \*/ | 10191 | 52826811839308 | 933061145 | 5183673029 | 168458779111 | 203820000000 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:18 |
| crh\_shop | 0e440c59701836ff71ce54e42ab8fa01 | UPDATE \`outbound\_email\` SET \`status\` = ? , \`sent\_at\` = NOW ( ) WHERE \`id\` = ? | 24146 | 47083583429956 | 350991676 | 1949953757 | 29042620582 | 470835834299 | 24430 | 0 | 0 | 0 | 2026-01-29 11:10:28 |
| crh\_shop | b823d3a9629b168a00e8cfc4789fa708 | INSERT INTO \`sales\_order\` ( \`customer\_id\` , \`store\_id\` , \`total\` , \`status\` , \`created\_at\` ) VALUES (...) | 9263 | 44308276286841 | 861005044 | 4783361360 | 95821748096 | 185260000000 | 0 | 0 | 0 | 0 | 2026-01-29 11:10:39 |
| crh\_shop | 69547740f3d534682605628a16f69e3d | SELECT \`season\_id\` , \`allotted\_qty\` - \`reserved\_qty\` AS \`remaining\` FROM \`chick\_allotment\_season\` WHERE \`season\_id\` = ? | 91653 | 27611816120203 | 54227651 | 301264728 | 2942769504 | 276118161202 | 93900 | 93416 | 0 | 0 | 2026-01-29 11:10:43 |
| crh\_shop | 57914aa961e4e03b56e33324e33118d3 | INSERT INTO \`chick\_reservation\` ( \`season\_id\` , \`customer\_id\` , \`store\_id\` , \`breed\_id\` , \`qty\` , \`erp\_hold\_ref\` , \`status\` , \`created\_at\` ) VALUES (...) | 22 | 50599999999 | 919999999 | 2300000000 | 17019999999 | 880000000 | 0 | 0 | 0 | 0 | 2026-01-29 20:50:11 |
| crh\_shop | a235919e70e7d1a78c7e7ca430749d10 | UPDATE \`chick\_allotment\_season\` SET \`reserved\_qty\` = \`reserved\_qty\` + ? , \`updated\_at\` = NOW ( ) WHERE \`season\_id\` = ? | 22 | 41800000000 | 760000000 | 1900000000 | 14060000000 | 880000000 | 22 | 0 | 0 | 0 | 2026-01-29 17:00:50 |
| crh\_shop | 24b560f7a85edafa1747e965815a9a5e | UPDATE \`chick\_reservation\` SET \`status\` = ? WHERE \`id\` = ? | 3 | 6000000000 | 800000000 | 2000000000 | 14800000000 | 120000000 | 3 | 0 | 0 | 0 | 2026-01-30 09:02:02 |

**Sheet: snapshot\_0216**

| performance\_schema.events\_statements\_summary\_by\_digest |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Host: crh-db01 (primary), MySQL 8.0.36.  Captured 2026-02-16 06:00:00 UTC by T. Bishop.  Uptime: 500100 s |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SCHEMA\_NAME | DIGEST | DIGEST\_TEXT | COUNT\_STAR | SUM\_TIMER\_WAIT | MIN\_TIMER\_WAIT | AVG\_TIMER\_WAIT | MAX\_TIMER\_WAIT | SUM\_LOCK\_TIME | SUM\_ROWS\_EXAMINED | SUM\_ROWS\_SENT | SUM\_CREATED\_TMP\_DISK\_TABLES | SUM\_NO\_INDEX\_USED | FIRST\_SEEN |
| crh\_shop | 98d6962a55b34f708216b5d99388292a | SELECT \`p\` . \`id\` , \`p\` . \`sku\` , \`p\` . \`name\` , \`pr\` . \`price\` , COUNT ( \* ) OVER ( ) FROM \`product\` \`p\` JOIN \`product\_attribute\` \`pa\` ON \`pa\` . \`product\_id\` = \`p\` . \`id\` JOIN \`price\` \`pr\` ON \`pr\` . \`product\_id\` = \`p\` . \`id\` WHERE \`pa\` . \`attribute\_id\` IN (...) AND \`pa\` . \`value\_id\` IN (...) GROUP … | 2313507 | 3.835897708498598e+17 | 29844802178 | 165804456545 | 5407305545231 | 46270140000000 | 91982570428 | 86284069 | 2313507 | 0 | 2026-02-10 11:06:05 |
| crh\_shop | 4c84c65c65527c6bae10f361cf99077b | SELECT \`s\` . \`store\_id\` , \`s\` . \`on\_hand\` - \`s\` . \`reserved\` AS \`avail\` FROM \`store\_stock\` \`s\` JOIN \`store\` \`st\` ON \`st\` . \`id\` = \`s\` . \`store\_id\` WHERE \`s\` . \`product\_id\` = ? AND \`st\` . \`region\_id\` = ? | 15351748 | 2.112578562555618e+17 | 2477008750 | 13761159723 | 233583461837 | 307034960000000 | 17975138752 | 172170849 | 0 | 0 | 2026-02-10 11:05:14 |
| crh\_shop | ceb5178f3a4c93ff427433f88afa08c2 | SELECT \`id\` , \`name\` , \`url\_key\` FROM \`product\` WHERE \`name\` LIKE ? ORDER BY \`search\_weight\` DESC LIMIT ? | 940816 | 1.088177581917203e+17 | 20819370072 | 115663167071 | 2459086318339 | 18816320000000 | 90514727723 | 7608610 | 0 | 940816 | 2026-02-10 11:06:01 |
| crh\_shop | c2821300ff517eefc190d9a8da0c60aa | SELECT \* FROM \`price\_rule\` WHERE \`active\` = ? AND \`starts\_at\` &lt;= NOW ( ) AND \`ends\_at\` &gt;= NOW ( ) AND \`product\_group\_id\` = ? | 70280391 | 7.558392246208661e+16 | 193583243 | 1075462463 | 20469125757 | 755839224620866 | 5220307399 | 212235132 | 0 | 0 | 2026-02-10 11:06:10 |
| crh\_shop | 36f61b5bdb512833b8edaf35b0c2aad8 | SELECT \* FROM \`product\` WHERE \`id\` = ? | 102806348 | 4.402408392938403e+16 | 77080212 | 428223400 | 9701994944 | 440240839293840 | 99437502 | 99250458 | 0 | 0 | 2026-02-10 11:05:10 |
| crh\_shop | db87da8e96f76ee5690421c02595a523 | SELECT \`ci\` . \* , \`p\` . \`name\` , \`p\` . \`weight\` FROM \`cart\_item\` \`ci\` JOIN \`product\` \`p\` ON \`p\` . \`id\` = \`ci\` . \`product\_id\` WHERE \`ci\` . \`cart\_id\` = ? | 31276188 | 2.604277004336033e+16 | 149880752 | 832670849 | 23909754083 | 260427700433603 | 190368514 | 94223717 | 0 | 0 | 2026-02-10 11:05:37 |
| crh\_shop | 2a35351645d0ac23e161748dbf7d8857 | UPDATE \`customer\_session\` SET \`last\_seen\_at\` = NOW ( ) , \`payload\` = ? WHERE \`token\` = ? | 11727137 | 2.396263748363196e+16 | 367802878 | 2043349325 | 59426781210 | 234542740000000 | 11954472 | 0 | 0 | 0 | 2026-02-10 11:05:20 |
| crh\_shop | e16aa9b2b8c894b1a6a927ec8f7e3b16 | SELECT \* FROM \`customer\_session\` WHERE \`token\` = ? LIMIT ? | 25375207 | 2.359278825609969e+16 | 167356344 | 929757469 | 31613075681 | 235927882560996 | 25161111 | 25498499 | 0 | 0 | 2026-02-10 11:05:55 |
| crh\_shop | b1968468d5836b5f529fb2bb674b45d4 | SELECT \`c\` . \`id\` , \`c\` . \`name\` , \`c\` . \`url\_key\` , \`c\` . \`parent\_id\` FROM \`category\` \`c\` WHERE \`c\` . \`visible\` = ? ORDER BY \`c\` . \`position\` | 9025542 | 1.75771150407218e+16 | 350547447 | 1947485817 | 50965311078 | 175771150407218 | 3738895773 | 3482272821 | 0 | 0 | 2026-02-10 11:05:18 |
| crh\_shop | 9e7741f4128c585ecdc349a126eb51d2 | SELECT \* FROM \`media\_asset\` WHERE \`product\_id\` = ? ORDER BY \`position\` | 44864416 | 1.696462937440059e+16 | 68063591 | 378131064 | 10024390643 | 169646293744005 | 216132998 | 223849838 | 0 | 0 | 2026-02-10 11:06:15 |
| crh\_shop | 5b8b1cedce634117c26713d3b6998db9 | INSERT INTO \`store\_stock\` ( \`product\_id\` , \`store\_id\` , \`on\_hand\` , \`updated\_at\` ) VALUES (...) /\* , ... \*/ ON DUPLICATE KEY UPDATE \`on\_hand\` = VALUES ( \`on\_hand\` ) | 279601 | 1.686614837629075e+16 | 10857996601 | 60322203340 | 727421458514 | 5592020000000 | 0 | 0 | 0 | 0 | 2026-02-10 11:06:00 |
| crh\_shop | a4a074be5066725c5a126b95be262ed9 | SELECT AVG ( \`rating\` ) , COUNT ( \* ) FROM \`product\_review\` WHERE \`product\_id\` = ? AND \`approved\` = ? | 16459458 | 1.488013848068058e+16 | 162728622 | 904047902 | 20943588322 | 148801384806805 | 522475471 | 16483749 | 0 | 0 | 2026-02-10 11:06:24 |
| crh\_shop | 50dcc8ff9fdd946a31a9479a3aa2477a | SELECT \`value\` FROM \`config\` WHERE \`scope\` = ? AND \`path\` = ? | 125081706 | 1.414717105958583e+16 | 20358618 | 113103438 | 3320325034 | 141471710595858 | 121532723 | 125465911 | 0 | 0 | 2026-02-10 11:06:15 |
| crh\_shop | 00ba4d1aca1046c53bef198e1572cbfd | SELECT \`o\` . \`store\_id\` , DATE ( \`o\` . \`created\_at\` ) , SUM ( \`oi\` . \`qty\` \* \`oi\` . \`price\` ) FROM \`sales\_order\` \`o\` JOIN \`sales\_order\_item\` \`oi\` ON \`oi\` . \`order\_id\` = \`o\` . \`id\` WHERE \`o\` . \`created\_at\` &gt;= ? GROUP BY \`o\` . \`store\_id\` , DATE ( \`o\` . \`created\_at\` ) | 130 | 5476412749454416 | 7582725345398 | 42126251918880 | 67402003070208 | 2600000000 | 2410347145 | 264146 | 130 | 130 | 2026-02-10 11:40:51 |
| crh\_shop | 3027f829277cdea9972ce08f844da624 | SELECT \* FROM \`promotion\_banner\` WHERE \`starts\_at\` &lt;= NOW ( ) AND \`ends\_at\` &gt;= NOW ( ) | 5820923 | 4106267551629280 | 126977827 | 705432377 | 16944826281 | 41062675516292 | 365946819 | 23769535 | 0 | 5820923 | 2026-02-10 11:06:22 |
| crh\_shop | 3dda1fce6ceacfd2dd8ea932881d0acc | SELECT \* FROM \`cms\_block\` WHERE \`identifier\` = ? AND \`active\` = ? | 14830120 | 3537905621107064 | 42941190 | 238562170 | 3942093668 | 35379056211070 | 15111410 | 15028223 | 0 | 0 | 2026-02-10 11:05:58 |
| crh\_shop | 79663c1d3b43ceaf9ee728e501c64b57 | COMMIT | 2186933 | 2982222073418519 | 245457896 | 1363654978 | 47529459901 | 29822220734185 | 0 | 0 | 0 | 0 | 2026-02-10 11:05:32 |
| crh\_shop | 609dcb515dc958095ff42f70981a96b5 | SELECT \* FROM \`store\` WHERE \`id\` = ? | 19998625 | 2355308734079302 | 21199236 | 117773533 | 3168213104 | 23553087340793 | 19967991 | 19496984 | 0 | 0 | 2026-02-10 11:05:21 |
| crh\_shop | 2aed600d441c8898b43763690f8d04ff | SELECT \* FROM \`sales\_order\` WHERE \`customer\_id\` = ? ORDER BY \`created\_at\` DESC LIMIT ? | 443928 | 1533509259244154 | 621793774 | 3454409857 | 49602830947 | 8878560000000 | 9955587 | 3919029 | 0 | 0 | 2026-02-10 11:06:21 |
| crh\_shop | 3b06034c2ddc86bb5865c1796590958c | INSERT INTO \`cart\_item\` ( \`cart\_id\` , \`product\_id\` , \`qty\` , \`store\_id\` , \`created\_at\` ) VALUES (...) | 579267 | 1519436334409583 | 472145901 | 2623032788 | 26803045805 | 11585340000000 | 0 | 0 | 0 | 0 | 2026-02-10 11:06:10 |
| crh\_shop | 671f8b12a5b722670f1d6645bfc6ea0b | INSERT INTO \`search\_log\` ( \`term\` , \`results\` , \`created\_at\` ) VALUES (...) | 799934 | 1283796460442902 | 288878036 | 1604877977 | 19645607678 | 12837964604429 | 0 | 0 | 0 | 0 | 2026-02-10 11:06:14 |
| crh\_shop | c4de988f44a8bcd72c1e576e89dcbd77 | SELECT \`sku\` , \`on\_hand\` FROM \`erp\_stock\_staging\` WHERE \`batch\_id\` = ? AND \`processed\` = ? LIMIT ? | 57402 | 1244167330214753 | 3901434086 | 21674633814 | 749900864939 | 1148040000000 | 290976202 | 58917848 | 0 | 0 | 2026-02-10 11:05:18 |
| crh\_shop | 6dc16c1d8c093286dd911bb1cdd0d2d0 | SELECT \`r\` . \`to\_url\` FROM \`url\_redirect\` \`r\` WHERE \`r\` . \`from\_url\` = ? | 4691021 | 982959928264837 | 37717329 | 209540722 | 5342453665 | 9829599282648 | 4615528 | 0 | 0 | 0 | 2026-02-10 11:06:06 |
| crh\_shop | 5fd133ad310c15abe02c013fee987f3f | SET NAMES ? | 24183802 | 919617776540875 | 6844713 | 38026186 | 1082470290 | 9196177765408 | 0 | 0 | 0 | 0 | 2026-02-10 11:05:02 |
| crh\_shop | 6767676524bb68783caab173fb715636 | UPDATE \`cart\_item\` SET \`qty\` = ? WHERE \`id\` = ? | 209382 | 451898503394029 | 388484829 | 2158249053 | 20037950658 | 4187640000000 | 205589 | 0 | 0 | 0 | 2026-02-10 11:06:28 |
| crh\_shop | bf371fa47bafba92f978b07cf74992e8 | DELETE FROM \`cart\_item\` WHERE \`id\` = ? | 151142 | 328733632396549 | 391499740 | 2174998560 | 22666504542 | 3022840000000 | 151605 | 0 | 0 | 0 | 2026-02-10 11:05:47 |
| crh\_shop | 80e028655281642c8ebf153ae19af301 | SELECT \* FROM \`customer\_address\` WHERE \`customer\_id\` = ? | 462274 | 216980904972733 | 84487907 | 469377263 | 12946679999 | 2169809049727 | 944837 | 898753 | 0 | 0 | 2026-02-10 11:05:08 |
| crh\_shop | 7c37a1d1ada36f7a0aed13d34bfdb260 | SELECT \* FROM \`customer\` WHERE \`email\` = ? | 390349 | 196158644487494 | 90453814 | 502521191 | 11307849955 | 1961586444874 | 393107 | 378155 | 0 | 0 | 2026-02-10 11:06:27 |
| crh\_shop | 829b2db9c69ebda6cfe7f776ec271920 | SELECT \`id\` , \`breed\` , \`hatch\_week\` , \`min\_qty\` FROM \`chick\_breed\` WHERE \`season\_id\` = ? AND \`active\` = ? | 292094 | 175702661000310 | 108275003 | 601527799 | 19181732409 | 1757026610003 | 13244178 | 11264061 | 0 | 0 | 2026-02-10 11:05:25 |
| crh\_shop | 38f6250ba0bd93c53e7b392909bd4355 | SELECT \`id\` FROM \`outbound\_email\` WHERE \`status\` = ? AND \`attempts\` &lt; ? ORDER BY \`id\` LIMIT ? | 102316 | 143406440608396 | 252288589 | 1401603274 | 37845907233 | 1434064406083 | 5111363 | 1223766 | 0 | 0 | 2026-02-10 11:06:12 |
| crh\_shop | ba2a1eb28907ac2ce0ea0a31ba85413c | SELECT \* FROM \`tax\_rate\` WHERE \`postcode\` = ? AND \`active\` = ? | 292066 | 115404362572651 | 71123599 | 395131109 | 10734841506 | 1154043625726 | 580427 | 293609 | 0 | 0 | 2026-02-10 11:05:22 |
| crh\_shop | c694dd4d8f76a81fe0ca5c11301c3b1d | START TRANSACTION | 2182893 | 107556719087537 | 8869060 | 49272556 | 702985337 | 1075567190875 | 0 | 0 | 0 | 0 | 2026-02-10 11:05:26 |
| crh\_shop | 6d6dd7d6d1705db48dcc552e6bc36868 | INSERT INTO \`sales\_order\_item\` ( \`order\_id\` , \`product\_id\` , \`qty\` , \`price\` ) VALUES (...) /\* , ... \*/ | 15380 | 80778075724294 | 945387102 | 5252150567 | 193774044655 | 307600000000 | 0 | 0 | 0 | 0 | 2026-02-10 11:05:51 |
| crh\_shop | b823d3a9629b168a00e8cfc4789fa708 | INSERT INTO \`sales\_order\` ( \`customer\_id\` , \`store\_id\` , \`total\` , \`status\` , \`created\_at\` ) VALUES (...) | 15525 | 73710181945278 | 854610805 | 4747837806 | 71629248536 | 310500000000 | 0 | 0 | 0 | 0 | 2026-02-10 11:05:55 |
| crh\_shop | 0e440c59701836ff71ce54e42ab8fa01 | UPDATE \`outbound\_email\` SET \`status\` = ? , \`sent\_at\` = NOW ( ) WHERE \`id\` = ? | 35845 | 70493213628370 | 353990192 | 1966612181 | 62894385457 | 704932136283 | 35463 | 0 | 0 | 0 | 2026-02-10 11:05:54 |
| crh\_shop | 69547740f3d534682605628a16f69e3d | SELECT \`season\_id\` , \`allotted\_qty\` - \`reserved\_qty\` AS \`remaining\` FROM \`chick\_allotment\_season\` WHERE \`season\_id\` = ? | 152628 | 43462029555041 | 51256422 | 284757905 | 3190701735 | 434620295550 | 155272 | 152081 | 0 | 0 | 2026-02-10 11:06:03 |
| crh\_shop | 24b560f7a85edafa1747e965815a9a5e | UPDATE \`chick\_reservation\` SET \`status\` = ? WHERE \`id\` = ? | 412 | 824000000000 | 800000000 | 2000000000 | 14800000000 | 16480000000 | 412 | 0 | 0 | 0 | 2026-02-10 20:20:20 |
| crh\_shop | a235919e70e7d1a78c7e7ca430749d10 | UPDATE \`chick\_allotment\_season\` SET \`reserved\_qty\` = \`reserved\_qty\` + ? , \`updated\_at\` = NOW ( ) WHERE \`season\_id\` = ? | 37 | 70300000000 | 760000000 | 1900000000 | 14060000000 | 1480000000 | 37 | 0 | 0 | 0 | 2026-02-11 15:59:37 |
| crh\_shop | 15d8c26d056284f06c0d8bac2a5dffe5 | SELECT \`season\_id\` , \`allotted\_qty\` , \`reserved\_qty\` FROM \`chick\_allotment\_season\` WHERE \`season\_id\` = ? FOR UPDATE | 37 | 22200000000 | 240000000 | 600000000 | 4440000000 | 1480000000 | 37 | 37 | 0 | 0 | 2026-02-11 14:23:55 |

## innodb\_status\_crh-db01\_2026-02-07\_0820.txt

[Open the file](inputs/innodb_status_crh-db01_2026-02-07_0820.txt) · text, 23 KB

```
mysql> SHOW ENGINE INNODB STATUS\G
*************************** 1. row ***************************
  Type: InnoDB
  Name: 
Status: 
=====================================
2026-02-07 08:20:14 140233918334528 INNODB MONITOR OUTPUT
=====================================
Per second averages calculated from the last 22 seconds
-----------------
BACKGROUND THREAD
-----------------
srv_master_thread loops: 771204 srv_active, 0 srv_shutdown, 14022 srv_idle
srv_master_thread log flush and writes: 0
----------
SEMAPHORES
----------
OS WAIT ARRAY INFO: reservation count 4418820
OS WAIT ARRAY INFO: signal count 6120733
RW-shared spins 0, rounds 0, OS waits 0
RW-excl spins 0, rounds 0, OS waits 0
RW-sx spins 0, rounds 0, OS waits 0
------------
TRANSACTIONS
------------
Trx id counter 88412288
Purge done for trx's n:o < 88412074 undo n:o < 0 state: running but idle
History list length 61
LIST OF TRANSACTIONS FOR EACH SESSION:
---TRANSACTION 88412088, ACTIVE 47 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5537686, OS thread handle 140230851960878, query id 912456731 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 47 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412088 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412101, ACTIVE 44 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5534952, OS thread handle 140230726016425, query id 912465438 10.20.4.11 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 44 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412101 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412106, ACTIVE 43 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5538149, OS thread handle 140230722185109, query id 912468345 10.20.4.11 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 43 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412106 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412107, ACTIVE 43 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5539247, OS thread handle 140230312446379, query id 912468352 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 43 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412107 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412120, ACTIVE 40 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5531457, OS thread handle 140230132792375, query id 912477059 10.20.4.14 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 40 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412120 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412121, ACTIVE 40 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5531595, OS thread handle 140230661132989, query id 912477066 10.20.4.15 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 40 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412121 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412141, ACTIVE 35 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5533428, OS thread handle 140230507552618, query id 912491573 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 35 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412141 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412146, ACTIVE 34 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536426, OS thread handle 140230628625415, query id 912494480 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 34 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412146 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412155, ACTIVE 32 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5534543, OS thread handle 140230151845501, query id 912500287 10.20.4.16 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 32 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412155 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412156, ACTIVE 32 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5538007, OS thread handle 140230460347653, query id 912500294 10.20.4.12 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 32 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412156 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412165, ACTIVE 30 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536423, OS thread handle 140230540716780, query id 912506101 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 30 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412165 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412166, ACTIVE 30 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5533300, OS thread handle 140230295324425, query id 912506108 10.20.4.12 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 30 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412166 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412170, ACTIVE 29 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536208, OS thread handle 140230737182290, query id 912509015 10.20.4.12 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 29 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412170 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412175, ACTIVE 28 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536828, OS thread handle 140230662293169, query id 912511922 10.20.4.16 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 28 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412175 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412180, ACTIVE 27 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536417, OS thread handle 140230392918873, query id 912514829 10.20.4.11 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 27 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412180 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412185, ACTIVE 26 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536706, OS thread handle 140230481710486, query id 912517736 10.20.4.11 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 26 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412185 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412190, ACTIVE 25 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5534753, OS thread handle 140230827887986, query id 912520643 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 25 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412190 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412195, ACTIVE 24 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5539209, OS thread handle 140230664309875, query id 912523550 10.20.4.16 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 24 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412195 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412196, ACTIVE 24 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5536421, OS thread handle 140230507217448, query id 912523557 10.20.4.15 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 24 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412196 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412216, ACTIVE 19 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5534102, OS thread handle 140230231023045, query id 912538064 10.20.4.14 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 19 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412216 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412217, ACTIVE 19 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5535050, OS thread handle 140230220929421, query id 912538071 10.20.4.13 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 19 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412217 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412222, ACTIVE 18 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5537189, OS thread handle 140230816896861, query id 912540978 10.20.4.11 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 18 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412222 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412227, ACTIVE 17 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5532866, OS thread handle 140230145851052, query id 912543885 10.20.4.14 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 17 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412227 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412232, ACTIVE 16 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5539240, OS thread handle 140230629952044, query id 912546792 10.20.4.14 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 16 SEC FOR THIS LOCK TO BE GRANTED:
RECORD LOCKS space id 412 page no 4 n bits 72 index PRIMARY of table `crh_shop`.`chick_allotment_season` trx id 88412232 lock_mode X locks rec but not gap waiting
Record lock, heap no 3 PHYSICAL RECORD: n_fields 7; compact format; info bits 0
 0: len 5; hex 3230323653; asc 2026S;;
 1: len 6; hex 000005450f84; asc    E  ;;
------------------
---TRANSACTION 88412245, ACTIVE 13 sec starting index read
mysql tables in use 1, locked 1
LOCK WAIT 2 lock struct(s), heap size 1128, 1 row lock(s)
MySQL thread id 5532804, OS thread handle 140230308967123, query id 912555499 10.20.4.16 shop_app statistics
SELECT season_id, allotted_qty, reserved_qty FROM chick_allotment_season WHERE season_id = '2026S' FOR UPDATE
------- TRX HAS BEEN WAITING 13 SEC FOR THIS LOCK TO BE GRANTED:

… (the rest is in the original file)
```

## launch\_event\_2026-02-07\_1min.csv

[Open the file](inputs/launch_event_2026-02-07_1min.csv) · CSV table, 12 KB

| time\_ct | lb\_requests | lb\_2xx\_3xx | lb\_4xx | lb\_499 | lb\_504 | browse\_p95\_ms\_completed | reserve\_posts | reserve\_first\_attempts | reserve\_2xx | reserve\_409 | reserve\_499 | reserve\_504 | reservations\_committed | fpm\_active | fpm\_listen\_queue |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-02-07 07:30 | 3280 | 3240 | 36 | 4 | 0 | 445 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 |
| 2026-02-07 07:31 | 3371 | 3333 | 37 | 1 | 0 | 435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 14 | 0 |
| 2026-02-07 07:32 | 3479 | 3438 | 38 | 3 | 0 | 450 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 0 |
| 2026-02-07 07:33 | 3504 | 3464 | 38 | 2 | 0 | 424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 0 |
| 2026-02-07 07:34 | 3674 | 3631 | 40 | 3 | 0 | 430 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 0 |
| 2026-02-07 07:35 | 3700 | 3659 | 40 | 1 | 0 | 442 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 16 | 0 |
| 2026-02-07 07:36 | 4070 | 4022 | 44 | 4 | 0 | 412 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 |
| 2026-02-07 07:37 | 4062 | 4014 | 44 | 4 | 0 | 394 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 |
| 2026-02-07 07:38 | 4322 | 4272 | 47 | 3 | 0 | 429 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 |
| 2026-02-07 07:39 | 4033 | 3986 | 44 | 3 | 0 | 447 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 |
| 2026-02-07 07:40 | 4200 | 4150 | 46 | 4 | 0 | 456 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 17 | 0 |
| 2026-02-07 07:41 | 4412 | 4361 | 48 | 3 | 0 | 442 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 |
| 2026-02-07 07:42 | 4300 | 4248 | 47 | 5 | 0 | 471 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 18 | 0 |
| 2026-02-07 07:43 | 4503 | 4449 | 49 | 5 | 0 | 440 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 |
| 2026-02-07 07:44 | 4615 | 4559 | 50 | 6 | 0 | 419 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 |
| 2026-02-07 07:45 | 4700 | 4643 | 51 | 6 | 0 | 446 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 |
| 2026-02-07 07:46 | 4751 | 4695 | 52 | 4 | 0 | 415 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 19 | 0 |
| 2026-02-07 07:47 | 5067 | 5009 | 55 | 3 | 0 | 422 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 0 |
| 2026-02-07 07:48 | 4819 | 4762 | 53 | 4 | 0 | 384 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | 0 |
| 2026-02-07 07:49 | 5103 | 5043 | 56 | 4 | 0 | 438 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 0 |
| 2026-02-07 07:50 | 5406 | 5341 | 59 | 6 | 0 | 433 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
| 2026-02-07 07:51 | 5287 | 5224 | 58 | 5 | 0 | 426 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 0 |
| 2026-02-07 07:52 | 5424 | 5357 | 59 | 8 | 0 | 458 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
| 2026-02-07 07:53 | 5748 | 5678 | 63 | 7 | 0 | 435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 |
| 2026-02-07 07:54 | 5652 | 5584 | 62 | 6 | 0 | 447 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 |
| 2026-02-07 07:55 | 5526 | 5461 | 60 | 5 | 0 | 424 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 0 |
| 2026-02-07 07:56 | 5864 | 5792 | 64 | 8 | 0 | 418 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 |
| 2026-02-07 07:57 | 6025 | 5954 | 66 | 5 | 0 | 412 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 |
| 2026-02-07 07:58 | 5642 | 5577 | 62 | 3 | 0 | 405 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 23 | 0 |
| 2026-02-07 07:59 | 5920 | 5850 | 65 | 5 | 0 | 439 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 24 | 0 |
| 2026-02-07 08:00 | 15850 | 10903 | 178 | 469 | 4300 | 1900 | 955 | 947 | 88 | 0 | 52 | 815 | 88 | 135 | 552 |
| 2026-02-07 08:01 | 14795 | 9065 | 166 | 548 | 5016 | 21881 | 919 | 762 | 100 | 0 | 49 | 770 | 114 | 247 | 705 |
| 2026-02-07 08:02 | 14126 | 6178 | 159 | 770 | 7019 | 29800 | 852 | 702 | 71 | 0 | 46 | 735 | 99 | 359 | 1184 |
| 2026-02-07 08:03 | 13622 | 6592 | 154 | 689 | 6187 | 29800 | 771 | 586 | 68 | 0 | 49 | 654 | 104 | 360 | 1021 |
| 2026-02-07 08:04 | 12725 | 6360 | 143 | 609 | 5613 | 29408 | 747 | 530 | 57 | 0 | 35 | 655 | 103 | 359 | 1040 |
| 2026-02-07 08:05 | 12755 | 6886 | 144 | 560 | 5165 | 29546 | 691 | 394 | 51 | 0 | 30 | 610 | 104 | 360 | 915 |
| 2026-02-07 08:06 | 12539 | 6728 | 142 | 566 | 5103 | 28034 | 695 | 367 | 50 | 0 | 43 | 602 | 106 | 359 | 939 |
| 2026-02-07 08:07 | 12389 | 7132 | 140 | 515 | 4602 | 26485 | 648 | 314 | 51 | 0 | 42 | 555 | 106 | 360 | 808 |
| 2026-02-07 08:08 | 11667 | 6805 | 132 | 470 | 4260 | 25508 | 640 | 291 | 45 | 0 | 37 | 558 | 102 | 360 | 848 |
| 2026-02-07 08:09 | 11366 | 6655 | 128 | 454 | 4129 | 24720 | 638 | 272 | 44 | 0 | 36 | 558 | 100 | 359 | 781 |
| 2026-02-07 08:10 | 11430 | 7265 | 130 | 406 | 3629 | 22608 | 587 | 225 | 38 | 0 | 38 | 511 | 102 | 360 | 650 |
| 2026-02-07 08:11 | 11348 | 7460 | 129 | 369 | 3390 | 21156 | 567 | 236 | 41 | 0 | 27 | 499 | 102 | 360 | 656 |
| 2026-02-07 08:12 | 11112 | 7077 | 126 | 392 | 3517 | 23272 | 586 | 217 | 38 | 0 | 37 | 511 | 105 | 360 | 707 |
| 2026-02-07 08:13 | 11294 | 7407 | 128 | 376 | 3383 | 18893 | 569 | 202 | 38 | 0 | 34 | 497 | 103 | 359 | 620 |
| 2026-02-07 08:14 | 10846 | 7518 | 123 | 322 | 2883 | 18168 | 539 | 176 | 43 | 0 | 33 | 463 | 102 | 359 | 579 |
| 2026-02-07 08:15 | 10704 | 7240 | 121 | 327 | 3016 | 19353 | 552 | 173 | 40 | 0 | 26 | 486 | 100 | 359 | 625 |
| 2026-02-07 08:16 | 11134 | 8112 | 127 | 288 | 2607 | 16625 | 511 | 155 | 38 | 0 | 27 | 446 | 103 | 359 | 443 |
| 2026-02-07 08:17 | 10844 | 7725 | 123 | 294 | 2702 | 17131 | 523 | 161 | 35 | 0 | 25 | 463 | 102 | 359 | 535 |
| 2026-02-07 08:18 | 10934 | 7566 | 124 | 322 | 2922 | 18764 | 540 | 141 | 45 | 0 | 29 | 466 | 109 | 359 | 587 |
| 2026-02-07 08:19 | 10658 | 7431 | 121 | 303 | 2803 | 17551 | 536 | 146 | 40 | 0 | 24 | 472 | 106 | 360 | 576 |
| 2026-02-07 08:20 | 10826 | 7626 | 123 | 300 | 2777 | 16729 | 530 | 151 | 42 | 0 | 23 | 465 | 96 | 360 | 536 |
| 2026-02-07 08:21 | 10593 | 7511 | 120 | 289 | 2673 | 17204 | 527 | 148 | 40 | 0 | 24 | 463 | 102 | 359 | 566 |
| 2026-02-07 08:22 | 10818 | 8044 | 123 | 264 | 2387 | 15698 | 501 | 131 | 37 | 0 | 27 | 437 | 101 | 359 | 462 |
| 2026-02-07 08:23 | 10680 | 7462 | 121 | 302 | 2795 | 18323 | 534 | 150 | 36 | 0 | 24 | 474 | 100 | 359 | 550 |
| 2026-02-07 08:24 | 11076 | 7918 | 126 | 299 | 2733 | 16543 | 521 | 143 | 37 | 0 | 26 | 458 | 104 | 359 | 520 |
| 2026-02-07 08:25 | 10737 | 7853 | 122 | 279 | 2483 | 15744 | 510 | 130 | 41 | 0 | 32 | 437 | 101 | 359 | 533 |
| 2026-02-07 08:26 | 11219 | 8489 | 128 | 256 | 2346 | 14803 | 491 | 123 | 39 | 0 | 22 | 430 | 101 | 360 | 408 |
| 2026-02-07 08:27 | 10703 | 7764 | 122 | 277 | 2540 | 16565 | 514 | 136 | 38 | 0 | 25 | 451 | 99 | 360 | 508 |
| 2026-02-07 08:28 | 10983 | 8128 | 125 | 273 | 2457 | 15045 | 503 | 141 | 40 | 0 | 28 | 435 | 100 | 359 | 474 |

… (121 more rows and more columns in the original file)

## rum\_user\_agents\_2026-02-02\_2026-02-15.csv

[Open the file](inputs/rum_user_agents_2026-02-02_2026-02-15.csv) · CSV table, 31 KB

| user\_agent | max\_touch\_points | viewport\_width\_mode | sessions | pageviews | orders | order\_value\_usd | lcp\_samples | lcp\_good | lcp\_needs\_improvement | lcp\_poor |
|---|---|---|---|---|---|---|---|---|---|---|
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 5 | 393 | 93588 | 461594 | 1442 | 106610.05 | 366748 | 292070 | 53768 | 20910 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 5 | 390 | 92807 | 449329 | 1468 | 110098.49 | 361595 | 291859 | 50209 | 19527 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 5 | 384 | 81689 | 389902 | 1145 | 80282.18 | 326291 | 201667 | 77266 | 47358 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 10 | 360 | 80590 | 376509 | 1107 | 74578.41 | 317620 | 194205 | 76517 | 46898 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Mobile Safari/537.36 | 5 | 412 | 75942 | 358871 | 1009 | 68913.47 | 301384 | 185027 | 72141 | 44216 |
| Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.7559.96 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) | 0 | 412 | 59333 | 58838 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 0 | 1536 | 49138 | 308294 | 1228 | 116667.43 | 265637 | 224912 | 27693 | 13032 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/29.0 Chrome/136.0.0.0 Mobile Safari/537.36 | 5 | 412 | 43130 | 198676 | 565 | 38464.64 | 165256 | 99409 | 40825 | 25022 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 0 | 1920 | 42298 | 261227 | 1018 | 99063.29 | 223077 | 188498 | 23513 | 11066 |
| Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36 CRHKiosk/3.2 | 10 | 1080 | 40874 | 310950 | 3887 | 461060.8 | 271876 | 185620 | 60379 | 25877 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.7 Mobile/15E148 Safari/604.1 | 5 | 393 | 40164 | 202153 | 656 | 46361.59 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Mobile/15E148 Safari/604.1 | 5 | 402 | 39815 | 193719 | 616 | 46005.71 | 149554 | 118613 | 22277 | 8664 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 | 5 | 390 | 35590 | 181230 | 553 | 41609.05 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 10 | 1366 | 34434 | 217657 | 882 | 84741.83 | 187171 | 156667 | 20742 | 9762 |
| Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 | 0 | 800 | 32401 | 31997 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 | 5 | 402 | 28911 | 141695 | 480 | 36009.14 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1 | 5 | 393 | 28780 | 141817 | 418 | 31526.78 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 \[FBAN/FBIOS;FBAV/545.0.0.33.107;FBBV/846001233;FBDV/iPhone13,2;FBMD/iPhone;FBSN/iOS;FBSV/18.6;FBSS/3;FBCR/;FBID/phone;FBLC/en\_US;FBOP/80\] | 5 | 390 | 28491 | 74025 | 144 | 8662.09 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.7 Mobile/15E148 Safari/604.1 | 5 | 402 | 26930 | 134355 | 400 | 28124.51 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/144.0.7559.95 Mobile/15E148 Safari/604.1 | 5 | 393 | 26836 | 133182 | 412 | 30545.67 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Mobile Safari/537.36 | 5 | 384 | 26742 | 125530 | 384 | 27231.38 | 101641 | 63357 | 23736 | 14548 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 17\_6\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.6 Mobile/15E148 Safari/604.1 | 5 | 390 | 26339 | 128073 | 402 | 29968.39 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (X11; Linux x86\_64) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/131.0.0.0 Safari/537.36 | 0 | 800 | 25822 | 28739 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 \[FBAN/FBIOS;FBAV/545.0.0.33.107;FBBV/846001233;FBDV/iPhone17,3;FBMD/iPhone;FBSN/iOS;FBSV/26.2;FBSS/3;FBCR/;FBID/phone;FBLC/en\_US;FBOP/80\] | 5 | 390 | 25513 | 66120 | 143 | 8748.45 | 48936 | 35693 | 9270 | 3973 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 \[FBAN/FBIOS;FBAV/545.0.0.33.107;FBBV/846001233;FBDV/iPhone17,3;FBMD/iPhone;FBSN/iOS;FBSV/18.5;FBSS/3;FBCR/;FBID/phone;FBLC/en\_US;FBOP/80\] | 5 | 390 | 22837 | 58428 | 111 | 6897.79 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.7499.169 Mobile Safari/537.36 (compatible; Googlebot/2.1; +http://www.google.com/bot.html) | 0 | 412 | 22690 | 23183 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1 | 5 | 390 | 22576 | 111217 | 355 | 25533.66 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_3\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.3 Mobile/15E148 Safari/604.1 | 5 | 390 | 22486 | 112325 | 364 | 27005.38 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36 | 10 | 360 | 21869 | 100347 | 323 | 22922.57 | 83166 | 51204 | 19816 | 12146 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.1 Mobile/15E148 Safari/604.1 | 5 | 393 | 20645 | 104137 | 318 | 23349.1 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1 | 5 | 402 | 20417 | 98489 | 305 | 22655.42 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Mobile Safari/537.36 | 10 | 360 | 20071 | 94373 | 279 | 19068.45 | 79065 | 48736 | 18803 | 11526 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1 | 5 | 390 | 19117 | 96177 | 299 | 21367.48 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 Edg/144.0.0.0 | 10 | 1536 | 19051 | 112845 | 501 | 49830.41 | 95092 | 79655 | 10497 | 4940 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1 | 5 | 390 | 18631 | 90281 | 313 | 22147.21 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm) Chrome/136.0.0.0 Safari/537.36 | 0 | 1280 | 17311 | 17291 | 0 | 0.0 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 15; SM-S921U Build/AP3A.240905.015.A2; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/144.0.7559.132 Mobile Safari/537.36 \[FB\_IAB/FB4A;FBAV/545.0.0.50.67;IABMV/1;\] | 5 | 412 | 17266 | 42009 | 84 | 4944.63 | 33788 | 18854 | 8960 | 5974 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Mobile Safari/537.36 | 5 | 412 | 17251 | 79921 | 261 | 17813.47 | 67789 | 41545 | 16271 | 9973 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 \[FBAN/FBIOS;FBAV/545.0.0.33.107;FBBV/846001233;FBDV/iPhone13,2;FBMD/iPhone;FBSN/iOS;FBSV/26.1;FBSS/3;FBCR/;FBID/phone;FBLC/en\_US;FBOP/80\] | 5 | 390 | 16876 | 44286 | 76 | 4645.34 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Safari/605.1.15 | 5 | 820 | 16496 | 103360 | 443 | 43401.75 | 88676 | 70364 | 12818 | 5494 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_1\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1 | 5 | 390 | 16169 | 79950 | 251 | 18907.7 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 0 | 1920 | 16068 | 99984 | 433 | 41852.24 | 85909 | 71934 | 9503 | 4472 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/402.0.848 Mobile/15E148 Safari/604.1 | 5 | 390 | 15489 | 54062 | 150 | 10515.82 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1 | 5 | 402 | 15359 | 73543 | 246 | 18369.52 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36 | 5 | 384 | 14865 | 69470 | 210 | 14287.53 | 57340 | 34880 | 13925 | 8535 |
| Mozilla/5.0 (Linux; Android 14; SM-A156U Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/144.0.7559.132 Mobile Safari/537.36 \[FB\_IAB/FB4A;FBAV/545.0.0.50.67;IABMV/1;\] | 5 | 412 | 14525 | 35980 | 71 | 4151.05 | 29391 | 15837 | 8132 | 5422 |
| Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Safari/605.1.15 | 5 | 1180 | 13758 | 92164 | 356 | 34966.52 | 79556 | 63092 | 11524 | 4940 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 17\_5\_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1 | 5 | 390 | 13629 | 68837 | 196 | 14582.27 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 15; SM-A166U Build/AP3A.240905.015.A2; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/144.0.7499.132 Mobile Safari/537.36 \[FB\_IAB/FB4A;FBAV/545.0.0.50.67;IABMV/1;\] | 5 | 412 | 13463 | 34362 | 70 | 4140.67 | 27483 | 14969 | 7508 | 5006 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0 | 0 | 1920 | 13352 | 81281 | 329 | 30912.83 | 66791 | 56430 | 6838 | 3523 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1 | 5 | 393 | 12827 | 60149 | 201 | 15106.38 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.7 Mobile/15E148 Safari/604.1 | 5 | 390 | 12764 | 62622 | 222 | 16422.23 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Macintosh; Intel Mac OS X 10\_15\_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36 | 0 | 1512 | 12742 | 75112 | 279 | 27347.51 | 65020 | 56803 | 5751 | 2466 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 412.0.0.18.80 (iPhone15,4; iOS 18\_7; en\_US; en; scale=3.00; 1179x2556) | 5 | 393 | 12718 | 29453 | 53 | 2858.09 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_3\_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 \[FBAN/FBIOS;FBAV/545.0.0.33.107;FBBV/846001233;FBDV/iPhone14,5;FBMD/iPhone;FBSN/iOS;FBSV/18.3.2;FBSS/3;FBCR/;FBID/phone;FBLC/en\_US;FBOP/80\] | 5 | 390 | 12445 | 33045 | 64 | 3834.66 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 16\_7\_12 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1 | 5 | 375 | 12123 | 59266 | 193 | 14320.05 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0 | 0 | 1920 | 11733 | 70922 | 313 | 29853.32 | 61271 | 51384 | 6723 | 3164 |
| Mozilla/5.0 (iPhone; CPU iPhone OS 18\_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.6 Mobile/15E148 Safari/604.1 | 5 | 402 | 11606 | 58004 | 187 | 14153.31 | 0 | 0 | 0 | 0 |
| Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Mobile Safari/537.36 | 5 | 412 | 11451 | 55661 | 162 | 10949.74 | 45732 | 28098 | 10933 | 6701 |

… (112 more rows in the original file)

## storefront\_environment\_register\_ENV-0031.xlsx

[Open the file](inputs/storefront_environment_register_ENV-0031.xlsx) · Excel workbook, 15 KB

**Sheet: Hosts**

| Storefront environment register |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Coteau Ranch &amp; Home Stores, Inc. - Web Infrastructure. Register no. ENV-0031, rev. 44, 16 February 2026 |   |   |   |   |   |   |
| Host | Role | Location | vCPU | Memory (GB) | In service | Notes |
| crh-lb01 | Load balancer (active), HAProxy | Sioux Falls colo, rack C14 | 4 | 16 | 2023-06-12 | Weights equal across web01-web06 |
| crh-lb02 | Load balancer (standby), HAProxy | Sioux Falls colo, rack C15 | 4 | 16 | 2023-06-12 | keepalived pair |
| web01 | Web / PHP-FPM | Sioux Falls colo, rack C14 | 16 | 64 | 2023-06-12 | Also runs the scheduled-task runner |
| web02 | Web / PHP-FPM | Sioux Falls colo, rack C14 | 16 | 64 | 2023-06-12 |   |
| web03 | Web / PHP-FPM | Sioux Falls colo, rack C14 | 16 | 64 | 2023-06-12 | Monitoring agent not reporting 5 Feb 14:20-17:55 CT; host remained in rotation |
| web04 | Web / PHP-FPM | Sioux Falls colo, rack C15 | 16 | 64 | 2023-06-12 |   |
| web05 | Web / PHP-FPM | Sioux Falls colo, rack C15 | 8 | 48 | 2024-10-02 | Re-used from intranet pool |
| web06 | Web / PHP-FPM | Sioux Falls colo, rack C15 | 8 | 48 | 2024-10-02 | Re-used from intranet pool |
| crh-db01 | MySQL primary | Sioux Falls colo, rack C14 | 16 | 128 | 2023-06-12 | All writes; storefront reads within a session |
| crh-db02 | MySQL replica 1 | Sioux Falls colo, rack C15 | 16 | 128 | 2023-06-12 | Catalog and search reads |
| crh-db03 | MySQL replica 2 | Sioux Falls colo, rack C15 | 16 | 128 | 2023-06-12 | Backup and reporting source |
| crh-cache01 | Redis | Sioux Falls colo, rack C14 | 4 | 32 | 2023-06-12 | Page fragments, queues |
| KSK (296 units) | In-store order kiosk, two per store | 148 stores | - | - | 2019-2021 | Image KSK-8.1 (Windows Embedded 8.1 Industry), touch screen; Chrome held at the image version; user agent suffix CRHKiosk. Owner: Store Systems |

**Sheet: Software**

| Component | Version in service | Hosts | Last updated |
|---|---|---|---|
| Ubuntu Server | 22.04.5 LTS | all servers | 2026-02-10 |
| HAProxy | 2.8.14 | crh-lb01, crh-lb02 | 2025-08-19 |
| nginx | 1.26.3 | web01-web06 | 2025-06-03 |
| PHP (FPM) | 8.1.34 | web01-web06 | 2026-01-06 |
| MySQL Community Server | 8.0.36 | crh-db01, crh-db02, crh-db03 | 2024-03-05 |
| Redis | 7.2.7 | crh-cache01 | 2025-03-11 |
| Storefront application | 26.2.1 | web01-web06 | 2026-02-03 |
| Kiosk shell | 3.2 (3.1 on 21 units) | KSK | 2023-02-21 |
| Chrome (kiosk) | 109.0.5414.120 | KSK | 2023-02-21 |

**Sheet: Configuration**

| Component | Parameter | Value | Source file |
|---|---|---|---|
| HAProxy | balance | roundrobin | haproxy.cfg |
| HAProxy | timeout connect | 5s | haproxy.cfg |
| HAProxy | timeout client | 35s | haproxy.cfg |
| HAProxy | timeout server | 30s | haproxy.cfg |
| HAProxy | option redispatch / retries | 0 | haproxy.cfg |
| nginx | worker\_connections | 4096 | nginx.conf |
| nginx | fastcgi\_read\_timeout | 120s | storefront.conf |
| PHP-FPM | pm | static | www.conf |
| PHP-FPM | pm.max\_children | 80 (per host) | www.conf |
| PHP-FPM | listen.backlog | 1024 | www.conf |
| PHP-FPM | request\_terminate\_timeout | 0 | www.conf |
| PHP-FPM | pools | www (all routes) | www.conf |
| PHP | memory\_limit | 256M | php.ini |
| PHP | opcache.memory\_consumption | 256 | php.ini |
| PHP | pdo persistent connections | off | database.php |
| MySQL (primary) | innodb\_buffer\_pool\_size | 96G | my.cnf |
| MySQL (primary) | max\_connections | 500 | my.cnf |
| MySQL (primary) | innodb\_lock\_wait\_timeout | 50 | my.cnf |
| MySQL (primary) | innodb\_deadlock\_detect | ON | my.cnf |
| MySQL (primary) | transaction\_isolation | READ-COMMITTED | my.cnf |
| MySQL (primary) | innodb\_flush\_log\_at\_trx\_commit | 1 | my.cnf |
| MySQL (primary) | long\_query\_time | 2 | my.cnf |
| Redis | maxmemory-policy | allkeys-lru | redis.conf |

**Sheet: Integrations**

| Interface | Counterpart | Method | Measured time | Purpose |
|---|---|---|---|---|
| ERP-02 stock feed | Harvest ERP | SFTP file, every 15 min | load about 40 s | Store stock on hand |
| ERP-07 availability hold | Harvest ERP | HTTPS, synchronous, called by the reservation service | mean 510 ms, 95th pct 640 ms (Jan 2026); timeout 10 s | Obtains the hatchery hold reference stored on each chick reservation |
| PAY-01 card authorization | Card processor | HTTPS, synchronous, called at checkout | mean 820 ms | Orders only; reservations are paid at pick-up |
| TAX-01 rate table | Tax vendor | Monthly file | - | Local rate table |
| EML-01 order mail | Mail relay | Queue | - | Confirmations, sent after the customer receives the confirmation page |
| CDN purge | CDN | API | under 2 s | Content publication |

**Sheet: Scheduled jobs**

| Job | Runs on | Schedule (CT) | Description | Typical duration |
|---|---|---|---|---|
| media-thumbs | web01 | 01:00 daily | Image derivatives for new catalog media | 35-40 min |
| full-copy-omaha | crh-db03 | 02:10 daily | Full logical dump of crh\_shop and full copy of the media library to the recovery site in Omaha, over circuit SFD-7714. Not throttled. | 2 h 30 min - 2 h 55 min |
| stock-import | web01 | every 15 min | Loads ERP-02 | 40 s |
| sales-rollup | web01 | hourly, :20 | Store sales summary (runs against the primary) | 41 s |
| search-reindex | crh-db02 | 05:30 daily | Rebuild suggestion weights | 12 min |
| log-rotate | all | 00:05 daily | Rotate and compress logs | 2 min |
| synthetic-check | external | every 2.5 min | Home, category, cart path; user agent suffix CRH-Synthetic | - |

**Sheet: Change log**

| Change | Date | Time (CT) | System | Description | By |
|---|---|---|---|---|---|
| CHG-20377 | 2026-01-06 | 05:00 | web01-web06 | PHP 8.1.34 installed, rolling | H. Wells |
| CHG-20386 | 2026-01-19 | 02:10 | crh-db03 | full-copy-omaha failed, storage maintenance at Omaha; not re-run | T. Bishop |
| CHG-20398 | 2026-01-29 | 05:10 | crh-db01 | Restart to apply my.cnf changes (buffer pool 80G to 96G) | T. Bishop |
| CHG-20402 | 2026-02-03 | 05:00 | web01-web06 | Storefront 26.2.1: Chick Days reservation pages | T. Washington |
| CHG-20405 | 2026-02-05 | 14:20 | web03 | Monitoring agent stopped after package upgrade; restarted 17:55 | H. Wells |
| CHG-20410 | 2026-02-07 | 08:00 | Storefront | Chick Days first wave opened to customers (allotment 6,400 reservations) | F. Sandoval |
| CHG-20411 | 2026-02-07 | 08:31 | web01-web06 | EMERGENCY: pm.max\_children 60 to 80, all hosts reloaded | H. Wells |
| CHG-20412 | 2026-02-07 | 09:07 | Storefront | First-wave allotment fully reserved; reservation page set to "sold out" | F. Sandoval |
| CHG-20418 | 2026-02-10 | 05:05 | crh-db01 | Restart for operating system security patches | T. Bishop |
| CHG-20423 | 2026-02-12 | 11:30 | CDN | Cache rule added for spring flyer PDF | T. Washington |
| FREEZE | 2026-03-06 | 17:00 | all production | Spring change freeze begins; ends 2026-03-23 06:00. Code releases are not permitted; vendor-console and configuration changes by ARB exception only | W. Holmes |

**Sheet: Circuit**

| Item | Detail |
|---|---|
| Circuit | SFD-7714, Ethernet, Sioux Falls colo to carrier. Serves the storefront racks only (C14, C15) |
| Port speed | 1 Gbps |
| Committed rate | 300 Mbps at \$2.10 per Mbps per month |
| Usage above commitment | \$2.65 per Mbps per month |
| Billing measure | 95th percentile of 5-minute samples, calendar month, Central Time, inbound and outbound measured separately and the greater billed. Samples are sorted, the top 5 percent discarded and the next highest billed. |
| Term | Renews 1 July 2026; commitment may be changed at renewal |
| Invoice contact | A. Castillo, Infrastructure Finance |

**Sheet: Data sources**

| File | Origin | Clock | Columns |
|---|---|---|---|
| cdn\_edge\_5min | CDN analytics API, 5-minute totals. The CDN keeps 5-minute data for 30 days and hourly data for 13 months. | UTC, interval start | edge\_bytes is sent to visitors; origin\_bytes is received by the CDN from Sioux Falls. All storefront traffic passes through the CDN. |
| web\_hosts\_5min | Zabbix. Item settings: history 31d, trends 365d. | UTC, interval start | 5-minute means per host. load1 is the Linux 1-minute load average. fpm\_active is busy PHP workers; fpm\_listen\_queue is requests waiting for a worker; fpm\_req\_per\_s is requests accepted by a worker. |
| db\_primary\_status | Zabbix and SHOW GLOBAL STATUS on crh-db01. Item settings: history 31d, trends 365d. | UTC, interval end for counters | questions, slow\_queries, innodb\_row\_lock\_waits, innodb\_row\_lock\_time\_ms, innodb\_bp\_\* are the server's own running counters. The rest are gauges. |
| circuit\_SFD-7714\_5min | Carrier portal | UTC, interval start | Megabits per second, 5-minute means, at the carrier port. out is leaving Sioux Falls. |
| launch\_event\_1min | HAProxy log, PHP-FPM status, crh\_shop.chick\_reservation | Central | One row per minute. HTTP outcomes are logged against the minute the request arrived. browse\_p95\_ms\_completed covers completed requests only. reserve\_\* are POST requests to /chicks/reserve; reserve\_first\_attempts counts each customer session once. reservations\_committed is rows committed in the … |
| rum\_user\_agents | Browser beacon on every page view, unsampled, grouped by user agent, touch points and usual viewport width | Period total 2-15 Feb (CT) | max\_touch\_points is navigator.maxTouchPoints. lcp\_\* are page-view counts by Largest Contentful Paint band (2.5 s and 4.0 s). |
| db\_statement\_digest | performance\_schema on crh-db01 | UTC | As named by MySQL |
| innodb\_status | SHOW ENGINE INNODB STATUS on crh-db01 | Central | As printed by MySQL |

## web\_hosts\_5min\_2026-02-02\_2026-02-15.csv

[Open the file](inputs/web_hosts_5min_2026-02-02_2026-02-15.csv) · CSV table, 1.3 MB

| ts\_utc | host | cpu\_pct | iowait\_pct | load1 | mem\_used\_pct | fpm\_active | fpm\_listen\_queue | fpm\_req\_per\_s |
|---|---|---|---|---|---|---|---|---|
| 2026-02-02T06:00:00Z | web01 | 5.4 | 0.4 | 1.14 | 34.0 | 1.1 | 0 | 3.8 |
| 2026-02-02T06:00:00Z | web02 | 5.5 | 0.3 | 1.16 | 34.8 | 1.0 | 0 | 3.8 |
| 2026-02-02T06:00:00Z | web03 | 5.6 | 0.5 | 1.15 | 34.5 | 1.2 | 0 | 3.8 |
| 2026-02-02T06:00:00Z | web04 | 5.5 | 0.2 | 1.08 | 34.2 | 1.1 | 0 | 3.9 |
| 2026-02-02T06:00:00Z | web05 | 9.6 | 0.4 | 0.97 | 41.5 | 1.0 | 0 | 4.0 |
| 2026-02-02T06:00:00Z | web06 | 9.2 | 0.2 | 0.94 | 41.3 | 1.1 | 0 | 3.9 |
| 2026-02-02T06:05:00Z | web01 | 5.2 | 0.4 | 1.04 | 35.0 | 1.0 | 0 | 3.6 |
| 2026-02-02T06:05:00Z | web02 | 5.0 | 0.4 | 1.07 | 35.0 | 1.1 | 0 | 3.6 |
| 2026-02-02T06:05:00Z | web03 | 5.1 | 0.3 | 1.03 | 34.8 | 1.1 | 0 | 3.5 |
| 2026-02-02T06:05:00Z | web04 | 5.1 | 0.2 | 0.99 | 35.3 | 1.1 | 0 | 3.6 |
| 2026-02-02T06:05:00Z | web05 | 9.1 | 0.3 | 0.91 | 41.0 | 1.1 | 0 | 3.7 |
| 2026-02-02T06:05:00Z | web06 | 8.8 | 0.5 | 0.88 | 40.9 | 1.1 | 0 | 3.6 |
| 2026-02-02T06:10:00Z | web01 | 4.9 | 0.4 | 0.98 | 33.6 | 0.9 | 0 | 3.4 |
| 2026-02-02T06:10:00Z | web02 | 4.8 | 0.3 | 0.93 | 34.1 | 1.0 | 0 | 3.3 |
| 2026-02-02T06:10:00Z | web03 | 5.2 | 0.3 | 1.1 | 34.4 | 1.0 | 0 | 3.4 |
| 2026-02-02T06:10:00Z | web04 | 5.0 | 0.3 | 0.93 | 35.0 | 1.0 | 0 | 3.4 |
| 2026-02-02T06:10:00Z | web05 | 8.2 | 0.3 | 0.86 | 42.0 | 1.0 | 0 | 3.4 |
| 2026-02-02T06:10:00Z | web06 | 8.4 | 0.3 | 0.81 | 41.8 | 1.0 | 0 | 3.3 |
| 2026-02-02T06:15:00Z | web01 | 4.7 | 0.2 | 0.99 | 35.0 | 0.9 | 0 | 3.2 |
| 2026-02-02T06:15:00Z | web02 | 4.8 | 0.3 | 1.02 | 35.0 | 1.0 | 0 | 3.2 |
| 2026-02-02T06:15:00Z | web03 | 5.1 | 0.2 | 1.02 | 34.8 | 0.9 | 0 | 3.3 |
| 2026-02-02T06:15:00Z | web04 | 4.7 | 0.3 | 0.93 | 35.4 | 1.0 | 0 | 3.1 |
| 2026-02-02T06:15:00Z | web05 | 8.1 | 0.2 | 0.81 | 41.8 | 0.9 | 0 | 3.2 |
| 2026-02-02T06:15:00Z | web06 | 7.7 | 0.3 | 0.76 | 41.3 | 1.0 | 0 | 3.1 |
| 2026-02-02T06:20:00Z | web01 | 4.5 | 0.1 | 0.9 | 35.4 | 0.9 | 0 | 2.9 |
| 2026-02-02T06:20:00Z | web02 | 4.6 | 0.3 | 0.9 | 34.7 | 0.8 | 0 | 2.9 |
| 2026-02-02T06:20:00Z | web03 | 4.6 | 0.4 | 0.96 | 34.7 | 0.9 | 0 | 3.0 |
| 2026-02-02T06:20:00Z | web04 | 4.4 | 0.2 | 0.9 | 34.3 | 0.9 | 0 | 2.8 |
| 2026-02-02T06:20:00Z | web05 | 7.3 | 0.2 | 0.64 | 41.3 | 0.9 | 0 | 2.9 |
| 2026-02-02T06:20:00Z | web06 | 7.5 | 0.2 | 0.77 | 41.5 | 0.9 | 0 | 2.9 |
| 2026-02-02T06:25:00Z | web01 | 4.3 | 0.6 | 0.85 | 34.4 | 0.8 | 0 | 2.7 |
| 2026-02-02T06:25:00Z | web02 | 4.2 | 0.3 | 0.85 | 35.4 | 0.8 | 0 | 2.6 |
| 2026-02-02T06:25:00Z | web03 | 4.3 | 0.1 | 0.82 | 33.9 | 0.8 | 0 | 2.7 |
| 2026-02-02T06:25:00Z | web04 | 4.1 | 0.0 | 0.78 | 34.6 | 0.9 | 0 | 2.6 |
| 2026-02-02T06:25:00Z | web05 | 7.2 | 0.6 | 0.73 | 41.4 | 0.8 | 0 | 2.7 |
| 2026-02-02T06:25:00Z | web06 | 7.3 | 0.3 | 0.72 | 41.5 | 0.8 | 0 | 2.8 |
| 2026-02-02T06:30:00Z | web01 | 4.1 | 0.2 | 0.88 | 35.0 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:30:00Z | web02 | 4.1 | 0.5 | 0.92 | 35.2 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:30:00Z | web03 | 4.1 | 0.4 | 0.77 | 34.1 | 0.8 | 0 | 2.5 |
| 2026-02-02T06:30:00Z | web04 | 4.1 | 0.3 | 0.88 | 34.6 | 0.8 | 0 | 2.5 |
| 2026-02-02T06:30:00Z | web05 | 6.4 | 0.3 | 0.7 | 41.0 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:30:00Z | web06 | 6.3 | 0.3 | 0.68 | 40.0 | 0.8 | 0 | 2.3 |
| 2026-02-02T06:35:00Z | web01 | 4.0 | 0.2 | 0.86 | 33.4 | 0.7 | 0 | 2.4 |
| 2026-02-02T06:35:00Z | web02 | 3.9 | 0.5 | 0.75 | 33.6 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:35:00Z | web03 | 4.2 | 0.4 | 0.8 | 34.7 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:35:00Z | web04 | 4.0 | 0.4 | 0.79 | 34.1 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:35:00Z | web05 | 6.4 | 0.4 | 0.72 | 40.0 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:35:00Z | web06 | 6.3 | 0.2 | 0.61 | 41.4 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:40:00Z | web01 | 3.9 | 0.3 | 0.85 | 32.9 | 0.7 | 0 | 2.3 |
| 2026-02-02T06:40:00Z | web02 | 3.9 | 0.4 | 0.86 | 34.3 | 0.7 | 0 | 2.3 |
| 2026-02-02T06:40:00Z | web03 | 4.0 | 0.3 | 0.83 | 34.5 | 0.8 | 0 | 2.3 |
| 2026-02-02T06:40:00Z | web04 | 3.8 | 0.2 | 0.78 | 34.0 | 0.8 | 0 | 2.3 |
| 2026-02-02T06:40:00Z | web05 | 6.3 | 0.4 | 0.62 | 40.7 | 0.8 | 0 | 2.4 |
| 2026-02-02T06:40:00Z | web06 | 5.8 | 0.4 | 0.61 | 41.2 | 0.8 | 0 | 2.3 |
| 2026-02-02T06:45:00Z | web01 | 4.0 | 0.2 | 0.73 | 34.1 | 0.7 | 0 | 2.2 |
| 2026-02-02T06:45:00Z | web02 | 3.9 | 0.2 | 0.77 | 34.4 | 0.7 | 0 | 2.2 |
| 2026-02-02T06:45:00Z | web03 | 3.9 | 0.4 | 0.73 | 33.3 | 0.8 | 0 | 2.2 |
| 2026-02-02T06:45:00Z | web04 | 3.7 | 0.2 | 0.79 | 34.5 | 0.7 | 0 | 2.2 |
| 2026-02-02T06:45:00Z | web05 | 5.6 | 0.2 | 0.61 | 41.5 | 0.7 | 0 | 2.1 |

… (24,090 more rows in the original file)
