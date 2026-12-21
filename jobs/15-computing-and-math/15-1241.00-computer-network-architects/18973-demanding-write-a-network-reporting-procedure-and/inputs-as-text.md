# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_WAN\_scorecard\_FY26Q1.eml

[Open the file](inputs/FW_WAN_scorecard_FY26Q1.eml) · email, 3 KB

```
From: Regina Schultz <r.schultz@harlowbendag.com>
To: Network Architecture <netarch@harlowbendag.com>
Date: Tue, 03 Feb 2026 07:52:11 -0600
Subject: FW: WAN scorecard FY26 Q1

The whole string, so you have what each of them asked for.

Regina

-----Original Message-----
From: Beverly Brooks
Sent: Monday, February 2, 2026 5:26 PM
To: Regina Schultz; Abebe West
Subject: RE: WAN scorecard FY26 Q1

There is no tool or license money before 1 November. Circuit upgrades are different, they run through operations budgets, and I can move on those if I get a circuit, a date and a reason. I cannot do anything with "bandwidth is tight."

Beverly Brooks
Finance, Delta Division

-----Original Message-----
From: Wei Day
Sent: Monday, February 2, 2026 4:48 PM
To: Regina Schultz
Cc: Abebe West; Emeka Flores
Subject: RE: WAN scorecard FY26 Q1

On one-minute polling: the engine is close to its limit. Anything polled every minute costs five polls per five minutes where it cost one. Past 12,000 it starts dropping polls without telling anyone. The database is also near its cap, so keeping five-minute data for years is not going to happen on this box. I have sent the config export. I can make template and interval changes in a normal change window, no cost.

Wei

-----Original Message-----
From: Abebe West
Sent: Monday, February 2, 2026 3:31 PM
To: Regina Schultz
Cc: Judy Bradley; Samuel Rodriguez; Beverly Brooks; Emeka Flores; Wei Day
Subject: RE: WAN scorecard FY26 Q1

Two things from me. I want one number I can take to the March board meeting. And we committed to four nines at the river terminals and data centers, so I want to see pass or fail on that every month. If that means polling everything once a minute, poll everything once a minute.

Also, this scorecard tells me we have had no capacity problem in two years. Judy tells me something else. Which is it?

Abebe West
Chief Information Officer

-----Original Message-----
From: Judy Bradley
Sent: Monday, February 2, 2026 1:17 PM
To: Abebe West
Cc: Regina Schultz; Samuel Rodriguez
Subject: RE: WAN scorecard FY26 Q1

Green again. We had trucks lined up to the highway at Drew and Blytheville in September because scale tickets took a minute each to post, and Rosedale's dock went out on a Sunday in January past the time we were promised. I do not care what a circuit did. I want to know whether my sites could work, and whether they will be able to work this harvest. Elevators start taking corn in mid August.

Judy Bradley
VP, Grain and River Operations

-----Original Message-----
From: Samuel Rodriguez
Sent: Monday, February 2, 2026 11:40 AM
To: Abebe West
Cc: Regina Schultz; Judy Bradley
Subject: RE: WAN scorecard FY26 Q1

Batesville was shut the day after Thanksgiving until late morning and this says green. On the other hand I do not need to hear about a store that was down at 2 a.m. Spring is 40 percent of my year and it starts in four weeks.

Samuel Rodriguez
VP, Farm Stores

-----Original Message-----
From: Natalie Ellis
Sent: Monday, February 2, 2026 10:55 AM
To: Abebe West; Judy Bradley; Samuel Rodriguez
Cc: Emeka Flores; Regina Schultz
Subject: WAN scorecard FY26 Q1

Attached is the WAN scorecard for FY26 Q1. Availability 99.69%, target 99.50%. No circuits over 80%.

Natalie Ellis
Network Operations Center
```

## NSC-07\_network\_services\_commitment\_revC.docx

[Open the file](inputs/NSC-07_network_services_commitment_revC.docx) · Word document, 37 KB

#### NSC-07: Network Services Commitment, Delta Division

Harlow Bend Ag Companies, Network Engineering, Hollandale, Mississippi  
Revision C, effective 22 September 2025. Owner: Regina Schultz. Agreed with Judy Bradley (Grain and River Operations) and Samuel Rodriguez (Farm Stores).

##### 1. What this covers

The wide area network serving the 40 Delta Division sites: two data centers, six river terminals, four mills, fourteen country elevators and fourteen farm stores. About 3,000 of the company's 7,300 people work at them. It does not cover wiring, wireless or desktop equipment inside a site.

##### 2. Tiers and targets

| Tier | Sites                         | Availability target per fiscal quarter |
|------|-------------------------------|----------------------------------------|
| 1    | Data centers, river terminals | 99.99%                                 |
| 2    | Mills, country elevators      | 99.9%                                  |
| 3    | Farm stores                   | 99.5%                                  |

The fiscal year starts on 1 November. Q1 is November to January. Targets apply to each site over its operating hours.

##### 3. Operating hours (Central time)

| Site type                                   | Hours                                                       |
|---------------------------------------------|-------------------------------------------------------------|
| Data centers, river terminals, mills        | All hours, every day                                        |
| Country elevators, 15 August to 15 November | All hours, every day                                        |
| Country elevators, rest of year             | Monday to Friday, 07:00 to 17:00, except company holidays   |
| Farm stores                                 | Monday to Saturday, 07:00 to 18:00, except company holidays |

Company holidays in FY26: 27 November 2025, 25 December 2025, 1 January 2026, 25 May, 3 July and 7 September 2026. The elevator harvest calendar ignores holidays.

##### 4. When a site counts as available

- A site is available when people there can reach business systems at either data center over at least one path. A data center is available when it can be reached from the WAN over at least one path.

- The cause does not matter to the count. Loss of power at the site, a carrier fault and our own mistakes all count the same. Reports may show cause separately.

- Planned work is not counted if the site was told at least five business days ahead. Only time inside the announced window is left out. Emergency work counts.

##### 5. Capacity

Circuits are planned so that busy-period use stays at or below 80% of the bandwidth we buy. Data centers, river terminals and mills share load across two paths. Losing one path must not slow the dock, scale house or plant systems. At other sites with a second path, that path is for scale ticketing, card payment and voice only until the primary returns.

##### 6. Reporting

Network Engineering reports against this commitment each month and closes each fiscal quarter. The method is to be set out in a separate procedure (not yet written; the NOC scorecard stands in for now). Raw data supporting each quarter is kept for 24 months.

## WAN\_scorecard\_FY26Q1\_sent\_20260202.pdf

[Open the file](inputs/WAN_scorecard_FY26Q1_sent_20260202.pdf) · PDF, 4 KB

```
Delta Division WAN Scorecard: FY26 Q1 (Nov 2025 to
Jan 2026)
Network Operations Center, Hollandale. Sent 2 February 2026.
WAN availability
Target
Status
Last quarter (FY25 Q4)
99.69%
99.50%
GREEN
99.58%
Circuits over 80% utilized
Highest, January
Status
0 of 62
BTV-A  11.3%
GREEN
0 of 62
Circuit
Avail %
Util % Jan
Circuit
Avail %
Util % Jan
HLD1-A
99.62
10.8
LOU-A
99.72
2.6
HLD1-B
99.81
10.8
ANG-A
99.55
2.2
MEM2-A
99.87
6.8
TAL-A
99.49
0.3
MEM2-B
99.87
4.6
EUD-A
99.50
2.7
GVL-A
99.84
8.1
DUM-A
99.72
4.7
GVL-B
99.79
7.5
DUM-B
99.72
0.2
ROS-A
99.65
1.4
MCG-A
99.78
1.3
ROS-B
99.59
1.4
MCG-B
99.57
0.1
HEL-A
99.86
1.7
BTV-A
99.93
11.3
HEL-B
99.88
1.6
BTV-B
99.94
0.2
LKP-A
99.83
0.8
HYT-A
99.73
3.8
LKP-B
99.88
0.8
HYT-B
99.61
0.2
OSC-A
99.80
2.6
PRT-A
99.86
5.4
OSC-B
99.95
2.7
CLK-A
99.78
4.4
VKS-A
99.83
2.9
BAT-A
97.83
0.5
VKS-B
99.82
3.0
YAZ-A
98.01
0.5
STG-A
99.72
2.5
RFK-A
99.94
2.9
STG-B
99.54
2.7
LEL-A
99.85
3.8
GWD-A
99.65
2.3
SHA-A
99.64
2.2
GWD-B
99.69
2.3
CHA-A
99.70
5.4
BLZ-A
99.72
1.1
LEX-A
99.34
5.8
BLZ-B
99.68
1.1
FOR-A
99.93
0.7
CLV-A
99.86
2.0
FOR-B
99.89
0.3
CLV-B
99.85
1.9
WYN-A
99.84
0.7
IND-A
99.87
0.7
BRK-A
99.66
3.6
IND-B
99.94
0.3
BRK-B
99.91
0.2
DRW-A
99.84
7.6
MON-A
99.75
0.4
RUL-A
99.86
0.7
MON-B
99.75
0.3
TUN-A
99.82
4.3
RAY-A
99.51
3.4
MRK-A
99.26
4.9
DYE-A
99.92
0.3
MRK-B
99.69
0.4
DYE-B
99.84
0.2
Source: NMS. Questions: n.ellis@harlowbendag.com
```

## carrier\_tickets\_FY26Q1.xlsx

[Open the file](inputs/carrier_tickets_FY26Q1.xlsx) · Excel workbook, 17 KB

**Sheet: Tickets**

| Carrier tickets, Delta Division WAN, FY26 Q1. Times are Central, as given by the carrier. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Carrier ticket | Carrier of record | NMS object | Carrier circuit ID | Opened (CT) | Impact start (CT) | Service restored (CT) | Closed (CT) | Class | Carrier resolution text |
| MSF880186 | MidSouth Fiber Partners | RAY-A | MSF-94/KRGS/396003 | 2025-10-31 21:17 | 2025-10-31 20:40 | 2025-11-01 08:50 | 2025-11-03 08:10 | Carrier fault | Fiber cut, I-20 frontage rd. |
| CSB559267 | Cablestream Business | LEL-A | CSB-49/KQGN/821296 | 2025-11-04 08:37 |   |   | 2025-11-06 08:57 | No trouble found | Customer reports slow. Tested clean, at or near purchased rate. |
| LUM7314462 | Lumenor Business | CLV-B | LUM-49/KQGN/499571 | 2025-11-04 09:48 | 2025-11-04 09:11 | 2025-11-04 10:39 | 2025-11-04 20:39 | Carrier fault | Edge card failure, replaced. |
| MSF880224 | MidSouth Fiber Partners | HLD1-B | MSF-86/KRGS/341447 | 2025-11-05 17:50 | 2025-11-05 17:12 | 2025-11-05 18:21 | 2025-11-07 18:41 | Carrier fault | Regen card replaced. |
| NGW10243 | Northgate Wireless | DYE-B | NGW-5556223 | 2025-11-06 18:24 | 2025-11-06 17:54 | 2025-11-06 20:53 | 2025-11-08 21:13 | Carrier fault | Sector down, backhaul. |
| CSB559337 | Cablestream Business | LEL-A | CSB-49/KQGN/821296 | 2025-11-07 16:55 | 2025-11-07 16:18 | 2025-11-07 16:47 | 2025-11-08 02:47 | Carrier fault | Ingress noise, tap replaced. |
| LUM7314475 | Lumenor Business | STG-B | LUM-55/KRGS/326307 | 2025-11-08 17:29 | 2025-11-08 17:11 | 2025-11-08 18:57 | 2025-11-09 19:57 | Carrier fault | Type II carrier fault, cleared. |
| LUM7314498 | Lumenor Business | OSC-A | LUM-50/LXFS/144723 | 2025-11-09 01:50 | 2025-11-09 01:16 | 2025-11-09 01:50 | 2025-11-11 02:10 | Carrier fault | Edge card failure, replaced. |
| MSF880278 | MidSouth Fiber Partners | VKS-B | MSF-20/LXFS/643849 | 2025-11-09 10:06 | 2025-11-09 09:32 | 2025-11-09 10:18 | 2025-11-12 11:38 | Carrier fault | Regen card replaced. |
| LUM7314551 | Lumenor Business | CLV-B | LUM-49/KQGN/499571 | 2025-11-10 00:16 | 2025-11-09 23:55 | 2025-11-10 00:29 | 2025-11-10 01:14 | Carrier fault | Type II carrier fault, cleared. |
| MSF880293 | MidSouth Fiber Partners | RAY-A | MSF-94/KRGS/396003 | 2025-11-10 06:53 | 2025-11-10 06:16 | 2025-11-10 06:52 | 2025-11-10 09:02 | Carrier fault | Core router reload, unplanned. |
| LUM7314560 | Lumenor Business | HYT-A | LUM-16/VLXP/326830 | 2025-11-10 10:22 | 2025-11-10 10:00 | 2025-11-10 11:09 | 2025-11-11 12:09 | Carrier fault | Cleared before dispatch. |
| MSF880323 | MidSouth Fiber Partners | HEL-B | MSF-94/KRGS/991255 | 2025-11-10 18:23 | 2025-11-10 18:02 | 2025-11-10 18:42 | 2025-11-11 04:42 | Carrier fault | Core router reload, unplanned. |
| TRTC40243 | TriRivers Telephone Cooperative | ANG-A | TRTC-25/KRGS/410351 | 2025-11-10 19:57 | 2025-11-10 19:30 | 2025-11-10 22:10 | 2025-11-12 22:30 | Carrier fault | Rectifier failure at Anguilla cabinet, batteries exhausted. |
| CSB559359 | Cablestream Business | CHA-A | CSB-96/KRGS/502186 | 2025-11-13 00:47 | 2025-11-13 00:21 | 2025-11-13 03:21 | 2025-11-14 04:21 | Carrier fault | Plant damage, storm. |
| MSF880355 | MidSouth Fiber Partners | CLV-A | MSF-64/KQGN/249853 | 2025-11-13 11:01 | 2025-11-13 10:29 | 2025-11-13 12:52 | 2025-11-13 15:02 | Carrier fault | Core router reload, unplanned. |
| TRTC40308 | TriRivers Telephone Cooperative | MRK-A | TRTC-70/KQGN/237286 | 2025-11-13 15:10 | 2025-11-13 14:40 | 2025-11-13 21:01 | 2025-11-14 07:01 | Carrier fault | Fiber cut by farm equipment, resplice. |
| LUM7314599 | Lumenor Business | HEL-A | LUM-37/KRGS/583900 | 2025-11-14 07:28 | 2025-11-14 06:57 | 2025-11-14 07:48 | 2025-11-15 08:48 | Carrier fault | Type II carrier fault, cleared. |
| CSB559363 | Cablestream Business | BLZ-A | CSB-24/KQGN/279502 | 2025-11-14 12:02 | 2025-11-14 11:41 | 2025-11-14 12:57 | 2025-11-17 14:17 | Carrier fault | Ingress noise, tap replaced. |
| MSF880424 | MidSouth Fiber Partners | HLD1-B | MSF-86/KRGS/341447 | 2025-11-14 19:05 | 2025-11-14 18:46 | 2025-11-14 20:06 | 2025-11-17 21:26 | Carrier fault | Core router reload, unplanned. |
| MSF880474 | MidSouth Fiber Partners | MCG-A | MSF-42/KQGN/999537 | 2025-11-15 12:48 | 2025-11-15 12:33 | 2025-11-15 16:22 | 2025-11-15 18:32 | Carrier fault | Cut by utility boring crew. |
| NGW10293 | Northgate Wireless | MON-B | NGW-5556706 | 2025-11-16 07:17 | 2025-11-16 06:53 | 2025-11-16 07:53 | 2025-11-17 08:53 | Carrier fault | Modem reset by carrier. |
| MSF880518 | MidSouth Fiber Partners | HEL-B | MSF-94/KRGS/991255 | 2025-11-16 08:13 | 2025-11-16 07:47 | 2025-11-16 08:48 | 2025-11-16 18:48 | Carrier fault | Core router reload, unplanned. |
| LUM7314635 | Lumenor Business | HYT-A | LUM-16/VLXP/326830 | 2025-11-16 08:21 | 2025-11-16 07:54 | 2025-11-16 08:30 | 2025-11-17 09:30 | Carrier fault | Edge card failure, replaced. |
| CSB559388 | Cablestream Business | MCG-B | CSB-56/KRGS/811274 | 2025-11-17 00:48 | 2025-11-17 00:17 | 2025-11-17 02:25 | 2025-11-18 03:25 | Carrier fault | Node outage, power. |
| LUM7314692 | Lumenor Business | GWD-A | LUM-30/LXFS/724340 | 2025-11-19 13:56 |   |   | 2025-11-20 14:56 | No trouble found | No trouble found. Counters show traffic passing. |
| MSF880570 | MidSouth Fiber Partners | VKS-B | MSF-20/LXFS/643849 | 2025-11-19 13:59 |   |   | 2025-11-19 16:09 | No trouble found | Tested clean end to end. No loss of signal logged. |
| TRTC40341 | TriRivers Telephone Cooperative | BLZ-B | TRTC-70/LXFS/185102 | 2025-11-19 14:02 |   |   | 2025-11-20 00:02 | No trouble found | Circuit up throughout, no alarms. Closed. |
| CSB559432 | Cablestream Business | MRK-B | CSB-86/KRGS/737570 | 2025-11-19 14:03 |   |   | 2025-11-19 16:13 | No trouble found | No trouble found. Counters show traffic passing. |
| LUM7314727 | Lumenor Business | IND-A | LUM-52/KRGS/648826 | 2025-11-19 14:07 |   |   | 2025-11-19 14:52 | No trouble found | Circuit up throughout, no alarms. Closed. |
| LUM7314757 | Lumenor Business | GVL-A | LUM-59/KQGN/754227 | 2025-11-19 14:08 |   |   | 2025-11-21 14:28 | No trouble found | No trouble found. Counters show traffic passing. |
| LUM7314768 | Lumenor Business | TUN-A | LUM-26/VLXP/828759 | 2025-11-19 14:19 | 2025-11-19 14:02 | 2025-11-19 14:44 | 2025-11-21 15:04 | Carrier fault | Maintenance tech opened wrong splice tray at Tunica hut. Restored. |
| TRTC40381 | TriRivers Telephone Cooperative | LOU-A | TRTC-62/KQGN/201170 | 2025-11-19 14:19 |   |   | 2025-11-20 00:19 | No trouble found | No trouble found. Counters show traffic passing. |
| TRTC40427 | TriRivers Telephone Cooperative | OSC-B | TRTC-44/KQGN/545860 | 2025-11-19 14:23 |   |   | 2025-11-21 14:43 | No trouble found | No trouble found. Counters show traffic passing. |
| MSF880581 | MidSouth Fiber Partners | TAL-A | MSF-32/KRGS/529784 | 2025-11-19 14:23 |   |   | 2025-11-20 15:23 | No trouble found | Tested clean end to end. No loss of signal logged. |
| CSB559500 | Cablestream Business | HYT-B | CSB-58/LXFS/453112 | 2025-11-19 14:24 |   |   | 2025-11-22 15:44 | No trouble found | Circuit up throughout, no alarms. Closed. |
| LUM7314814 | Lumenor Business | HYT-A | LUM-16/VLXP/326830 | 2025-11-19 14:27 |   |   | 2025-11-19 15:12 | No trouble found | Tested clean end to end. No loss of signal logged. |
| TRTC40495 | TriRivers Telephone Cooperative | OSC-B | TRTC-44/KQGN/545860 | 2025-11-20 05:35 | 2025-11-20 03:14 | 2025-11-20 03:22 | 2025-11-22 03:42 | Carrier fault - brief | Ring protection switch, Osceola ring. Traffic lost for duration. Self-cleared. |
| LUM7314849 | Lumenor Business | OSC-A | LUM-50/LXFS/144723 | 2025-11-20 08:12 | 2025-11-20 03:14 | 2025-11-20 03:22 | 2025-11-22 03:42 | Carrier fault - brief | Ring protection switch, Osceola ring. Traffic lost for duration. Self-cleared. |
| MSF880647 | MidSouth Fiber Partners | MEM2-A | MSF-41/KRGS/896789 | 2025-11-20 08:52 | 2025-11-20 08:22 | 2025-11-20 08:51 | 2025-11-20 09:36 | Carrier fault | Core router reload, unplanned. |
| CSB559563 | Cablestream Business | CHA-A | CSB-96/KRGS/502186 | 2025-11-20 11:07 | 2025-11-20 10:45 | 2025-11-20 11:35 | 2025-11-22 11:55 | Carrier fault | Node outage, power. |
| MSF880697 | MidSouth Fiber Partners | MEM2-A | MSF-41/KRGS/896789 | 2025-11-20 15:17 | 2025-11-20 14:59 | 2025-11-20 16:36 | 2025-11-22 16:56 | Carrier fault | Core router reload, unplanned. |
| TRTC40538 | TriRivers Telephone Cooperative | EUD-A | TRTC-28/KRGS/688215 | 2025-11-21 01:43 | 2025-11-21 01:21 | 2025-11-21 03:06 | 2025-11-21 03:51 | Carrier fault | Cleared on reset, port swapped. |
| CSB559603 | Cablestream Business | MRK-B | CSB-86/KRGS/737570 | 2025-11-21 03:12 | 2025-11-21 02:47 | 2025-11-21 03:27 | 2025-11-21 05:37 | Carrier fault | Node outage, power. |
| LUM7314881 | Lumenor Business | GVL-A | LUM-59/KQGN/754227 | 2025-11-21 14:55 | 2025-11-21 14:35 | 2025-11-21 16:14 | 2025-11-21 16:59 | Carrier fault | Type II carrier fault, cleared. |
| TRTC40589 | TriRivers Telephone Cooperative | LEX-A | TRTC-47/LXFS/888011 | 2025-11-22 03:26 | 2025-11-22 03:12 | 2025-11-22 03:58 | 2025-11-22 06:08 | Carrier fault | Cleared on reset, port swapped. |
| NGW10309 | Northgate Wireless | FOR-B | NGW-5554197 | 2025-11-22 15:32 | 2025-11-22 14:58 | 2025-11-22 16:49 | 2025-11-25 18:09 | Carrier fault | Modem reset by carrier. |
| TRTC40613 | TriRivers Telephone Cooperative | PRT-A | TRTC-61/LXFS/534178 | 2025-11-23 23:07 | 2025-11-23 22:51 | 2025-11-24 00:33 | 2025-11-26 00:53 | Carrier fault | Cleared on reset, port swapped. |
| MSF880760 | MidSouth Fiber Partners | GWD-B | MSF-32/KRGS/138862 | 2025-11-24 13:23 | 2025-11-24 13:05 | 2025-11-24 16:20 | 2025-11-26 16:40 | Customer side | Circuit clean to demarc. Customer equipment without power. Closed to customer. |
| LUM7314942 | Lumenor Business | GWD-A | LUM-30/LXFS/724340 | 2025-11-24 13:36 | 2025-11-24 13:05 | 2025-11-24 16:20 | 2025-11-27 17:40 | Customer side | Circuit clean to demarc. Customer equipment without power. Closed to customer. |
| CSB559670 | Cablestream Business | BAT-A | CSB-14/VLXP/856715 | 2025-11-26 16:41 | 2025-11-26 16:10 | 2025-11-28 11:30 | 2025-11-30 11:50 | Carrier fault | Mainline cut Hwy 6 W. Holiday crew, permit delay. |
| LUM7315007 | Lumenor Business | IND-A | LUM-52/KRGS/648826 | 2025-11-26 21:09 |   |   | 2025-11-26 21:54 | No trouble found | Customer reports slow. Tested clean, at or near purchased rate. |
| MSF880783 | MidSouth Fiber Partners | MEM2-A | MSF-41/KRGS/896789 | 2025-11-27 16:42 | 2025-11-27 16:12 | 2025-11-27 16:51 | 2025-11-30 18:11 | Carrier fault | Regen card replaced. |
| MSF880844 | MidSouth Fiber Partners | GWD-B | MSF-32/KRGS/138862 | 2025-11-27 21:55 | 2025-11-27 21:29 | 2025-11-27 22:32 | 2025-11-27 23:17 | Carrier fault | Core router reload, unplanned. |
| CSB559692 | Cablestream Business | DYE-A | CSB-58/LXFS/303918 | 2025-11-28 10:55 |   |   | 2025-11-28 13:05 | No trouble found | Customer reports slow. Tested clean, at or near purchased rate. |
| TRTC40658 | TriRivers Telephone Cooperative | MRK-A | TRTC-70/KQGN/237286 | 2025-11-28 23:43 | 2025-11-28 23:19 | 2025-11-29 02:38 | 2025-12-01 02:58 | Carrier fault | Fiber cut by farm equipment, resplice. |
| MSF880901 | MidSouth Fiber Partners | WYN-A | MSF-18/VLXP/818073 | 2025-11-29 01:03 | 2025-11-29 00:31 | 2025-11-29 02:23 | 2025-11-29 04:33 | Carrier fault | Core router reload, unplanned. |
| TRTC40683 | TriRivers Telephone Cooperative | ROS-B | TRTC-57/LXFS/815515 | 2025-11-29 18:59 | 2025-11-29 18:31 | 2025-11-29 21:42 | 2025-11-30 07:42 | Carrier fault | Fiber cut by farm equipment, resplice. |

… (100 more rows in the original file)

## how\_I\_build\_the\_WAN\_scorecard.docx

[Open the file](inputs/how_I_build_the_WAN_scorecard.docx) · Word document, 36 KB

#### How I build the WAN scorecard

Natalie Ellis, NOC, 30 January 2026. Written down for Emeka so someone can cover when I am out.

1.  Second or third working day: run the status events export from the NMS for the period. It comes out in UTC. I leave it that way.

2.  In Excel, pair each PATH_DOWN with the next PATH_UP for the same object. Anything without a pair I look up by hand. Takes about an hour and a half.

3.  Availability for a circuit = 1 minus down hours over total hours.

4.  Average all 62 circuits. That is the number at the top. Green is 99.5% or better.

5.  Run the saved report WAN monthly p95. Sort by util_pct. Anything over 80 goes in the red box. There has not been one since I took this over in May 2024.

6.  Paste last period's figures in next to it. Export to PDF, send to Abebe, Judy and Samuel.

7.  If somebody calls to argue, look at carrier tickets. I do not normally open them otherwise.

Total is about four hours, more if there was a bad week. I have the NMS read-only login, Excel, the ticket export from Amber and the ITSM export. I do not write scripts but I can run one if somebody gives it to me with instructions. I can give this six hours a month at most, the wallboard has to be covered.

## itsm\_changes\_incidents\_FY26Q1.xlsx

[Open the file](inputs/itsm_changes_incidents_FY26Q1.xlsx) · Excel workbook, 8 KB

**Sheet: Changes**

| Change | Type | Objects | Summary | Site notified (CT) | Window start (CT) | Window end (CT) | Actual start (CT) | Actual end (CT) | Close notes |
|---|---|---|---|---|---|---|---|---|---|
| CHG0048813 | Normal | HLD1-B | Edge optics swap | 2025-10-27 09:10 | 2025-11-09 01:00 | 2025-11-09 03:00 | 2025-11-09 01:20 | 2025-11-09 01:55 | No loss seen, traffic moved to A |
| CHG0048870 | Normal | LKP-A, LKP-B | Router code upgrade, rolling | 2025-11-03 14:22 | 2025-11-16 | 2025-11-16 04:00 | 2025-11-16 00:15 | 2025-11-16 02:40 | One path kept up throughout |
| CHG0048961 | Normal | CLV-A | Carrier card replacement | 2025-11-17 11:05 | 2025-12-06 22:00 | 2025-12-07 02:00 | 2025-12-06 22:10 | 2025-12-06 23:20 | Rescheduled by carrier, no loss |
| CHG0049018 | Normal | VKS-A, VKS-B | Edge cabinet power feed move, both paths down | 2025-12-02 10:40 | 2025-12-14 01:00 | 2025-12-14 03:00 | 2025-12-14 01:12 | 2025-12-14 02:34 | Complete |
| CHG0049102 | Standard | All elevators | Switch password rotation | 2025-12-05 08:00 | 2025-12-18 18:00 | 2025-12-18 22:00 | 2025-12-18 18:04 | 2025-12-18 20:31 | No service effect |
| CHG0049177 | Normal | ROS-A, ROS-B | Rosedale WAN edge pair replacement, both paths down | 2025-12-19 15:12 | 2026-01-11 | 2026-01-11 04:00 | 2026-01-11 00:14 | 2026-01-11 05:12 | Second unit would not boot. TAC case. Service back 05:12 |
| CHG0049233 | Emergency | DUM-A, DUM-B | Dumas edge router power supply failing, replaced in hours | 2026-01-14 09:31 | 2026-01-14 10:00 | 2026-01-14 11:30 | 2026-01-14 10:05 | 2026-01-14 11:09 | Manager told by phone 09:40. Emergency CAB approval |
| CHG0049240 | Normal | STG-A, STG-B | Stuttgart cutover to new MDF, both paths down | 2026-01-06 13:48 | 2026-01-18 02:00 | 2026-01-18 05:00 | 2026-01-18 02:08 | 2026-01-18 04:41 | Complete |
| CHG0049288 | Normal | MEM2-A | Colo cross-connect re-label | 2026-01-12 10:30 | 2026-01-25 01:00 | 2026-01-25 02:00 | 2026-01-25 01:05 | 2026-01-25 01:30 | No loss |

**Sheet: Incidents**

| Incident | Reported (CT) | Site | Priority | Short description | Work notes | Cause group |
|---|---|---|---|---|---|---|
| INC0317702 | 2025-11-10 19:58 | ANG | P2 | Anguilla elevator offline | Scale tickets handwritten from 19:30. Back 22:10. | Carrier |
| INC0318344 | 2025-11-19 13:41 | HLD1 | P1 | DC1 WAN edge pair down | Both HLD1 edge routers reloaded on the same software fault at 13:37. DC1 not reachable from the WAN until 14:31. SD-WAN moved sites to DC2 within a minute; scale ticketing, POS and voice ran from DC2. NOC wallboard went red for the whole division. Carrier calls opened by NOC, then stood down. | Network Engineering |
| INC0318351 | 2025-11-19 14:11 | TUN | P3 | Tunica elevator cannot reach anything, DC1 or DC2 | Manager called from mobile. Back 14:44. | Carrier |
| INC0318790 | 2025-11-24 13:12 | GWD | P2 | Greenwood oil mill, plant and network down | Plant main breaker. Network room UPS held 4 minutes. Back 16:20. | Facilities |
| INC0319655 | 2025-12-09 14:08 | HLD1 | P3 | NMS not collecting | POLL1 hung after a storage path fault. Restarted 14:05. No status or traffic collected 09:20 to 14:05. | Platforms |
| INC0319661 | 2025-12-09 10:20 | CLK | P3 | Clarksdale store down, registers offline | Store sold from paper. Back 12:47. | Carrier |
| INC0320418 | 2025-12-17 09:22 | MRK | P2 | Marks elevator down, both circuits | Pole line on Hwy 6. | Carrier |
| INC0321930 | 2026-01-06 16:55 | OSC | P3 | Osceola dock lost scale and radio for several minutes | Cleared before NOC looked. NMS green. Second one this quarter per terminal manager. | Carrier |
| INC0322207 | 2026-01-14 09:28 | DUM | P2 | Dumas edge router alarms | See CHG0049233. | Network Engineering |
| INC0322611 | 2026-01-20 09:05 | SHA | P3 | Shaw store in and out all day | See carrier ticket. Fixed mid afternoon. | Carrier |
| INC0322702 | 2026-01-21 07:04 | TAL | P2 | Tallulah elevator offline | Cut by parish ditch crew. | Carrier |

## nms\_config\_export\_20260202.json

[Open the file](inputs/nms_config_export_20260202.json) · JSON data, 4 KB

```
{
  "export": {
    "system": "NMS-POLL1.net.harlowbendag.com",
    "generated": "2026-02-02T14:22:07-06:00",
    "generated_by": "wday",
    "product_version": "2024.4.1"
  },
  "polling_engine": {
    "host": "NMS-POLL1",
    "location": "HLD1 data center, management VLAN 910",
    "uplink": "HLD1 WAN edge pair",
    "capacity_element_polls_per_300s": 12000,
    "current_element_polls_per_300s": 11832,
    "over_capacity_behavior": "polls are skipped, oldest first",
    "license": {
      "engines": 1,
      "expires": "2026-10-31"
    },
    "supported_intervals_s": [
      60,
      300,
      600,
      900
    ]
  },
  "poll_groups": [
    {
      "group": "ACCESS-PORTS",
      "elements": 7940,
      "interval_s": 300,
      "owner": "Desktop Services",
      "interval_locked_until": "2026-09-30 (port audit)"
    },
    {
      "group": "WIRELESS-AP",
      "elements": 1420,
      "interval_s": 300,
      "owner": "Desktop Services",
      "interval_locked_until": "2026-09-30 (port audit)"
    },
    {
      "group": "VOICE-GW-TRUNKS",
      "elements": 614,
      "interval_s": 300,
      "owner": "Voice"
    },
    {
      "group": "SERVER-HEALTH",
      "elements": 512,
      "interval_s": 300,
      "owner": "Platforms"
    },
    {
      "group": "SITE-SWITCH-CPU-MEM",
      "elements": 380,
      "interval_s": 300,
      "owner": "Network Engineering"
    },
    {
      "group": "UPS-ENVIRONMENT",
      "elements": 310,
      "interval_s": 300,
      "owner": "Facilities"
    },
    {
      "group": "DC-CORE",
      "elements": 94,
      "interval_s": 60,
      "owner": "Network Engineering"
    },
    {
      "group": "WAN-PATH-PROBE",
      "elements": 62,
      "interval_s": 300,
      "owner": "Network Engineering"
    },
    {
      "group": "WAN-IF-TRAFFIC",
      "elements": 62,
      "interval_s": 300,
      "owner": "Network Engineering"
    },
    {
      "group": "WAN-IF-ERRORS",
      "elements": 62,
      "interval_s": 300,
      "owner": "Network Engineering"
    }
  ],
  "device_templates": {
    "WAN-EDGE-A": {
      "snmp_version": "2c",
      "traffic_in_oid": "1.3.6.1.2.1.2.2.1.10",
      "traffic_out_oid": "1.3.6.1.2.1.2.2.1.16",
      "speed_oid": "1.3.6.1.2.1.2.2.1.5",
      "rate_method": "delta / interval, single rollover assumed on negative delta",
      "last_modified": "2019-03-04"
    },
    "WAN-EDGE-B": {
      "snmp_version": "2c",
      "traffic_in_oid": "1.3.6.1.2.1.31.1.1.1.6",
      "traffic_out_oid": "1.3.6.1.2.1.31.1.1.1.10",
      "speed_oid": "1.3.6.1.2.1.31.1.1.1.15",
      "rate_method": "delta / interval",
      "last_modified": "2023-08-22"
    }
  },
  "path_probe": {
    "type": "icmp",
    "source": "NMS-POLL1",
    "target": "site WAN address on each circuit",
    "down_after_consecutive_failures": 3,
    "up_after_consecutive_successes": 1,
    "event_time": "time the state change was written",
    "dependency_rules": [],
    "suppress_on_maintenance": false
  },
  "retention": {
    "detail_days": 100,
    "hourly_average_days": 800,
    "daily_average_days": 1830,
    "rollup_job": "nightly 02:15",
    "rollup_function": "mean"
  },
  "database": {
    "size_limit_gb": 500,
    "used_gb": 463,
    "detail_growth_gb_per_day": 1.9
  },
  "saved_reports": [
    {
      "name": "WAN monthly p95",
      "statistic": "95th percentile of stored samples, calendar month, Central time",
      "resolution": "finest available for each month at run time",
      "util_basis": "max(in,out) / interface speed",
      "last_run": "2026-02-02T14:05:31-06:00"
    },
    {
      "name": "WAN hourly average",
      "statistic": "mean of samples in hour, UTC",
      "range": "FY26 Q1",
      "last_run": "2026-02-02T14:09:48-06:00"
    }
  ]
}
```

## nms\_status\_events\_20251030\_20260202.csv

[Open the file](inputs/nms_status_events_20251030_20260202.csv) · CSV table, 71 KB

| event\_id | event\_time\_utc | object | site | event | severity | detail |
|---|---|---|---|---|---|---|
| 8814210 | 2025-10-30T20:09:35Z | MRK-B | MRK | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814215 | 2025-10-31T02:39:31Z | BLZ-B | BLZ | LATENCY\_HIGH | Warning | Round trip 301 ms, threshold 120 ms |
| 8814219 | 2025-10-31T09:44:59Z | HEL-B | HEL | LATENCY\_HIGH | Warning | Round trip 377 ms, threshold 120 ms |
| 8814226 | 2025-10-31T11:06:11Z | CLK-A | CLK | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814227 | 2025-11-01T01:51:26Z | RAY-A | RAY | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814228 | 2025-11-01T12:41:03Z | MEM2-B | MEM2 | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814237 | 2025-11-01T12:46:03Z | MEM2-B | MEM2 | PATH\_UP | Clear | Path probe: responding |
| 8814239 | 2025-11-01T13:51:25Z | RAY-A | RAY | PATH\_UP | Clear | Path probe: responding |
| 8814248 | 2025-11-01T20:18:07Z | GVL-A | GVL | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814254 | 2025-11-01T21:38:07Z | GVL-A | GVL | PATH\_UP | Clear | Path probe: responding |
| 8814255 | 2025-11-02T00:58:31Z | DYE-A | DYE | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814256 | 2025-11-02T01:08:30Z | DYE-A | DYE | PATH\_UP | Clear | Path probe: responding |
| 8814259 | 2025-11-02T01:26:50Z | SHA-A | SHA | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814265 | 2025-11-02T03:56:50Z | SHA-A | SHA | PATH\_UP | Clear | Path probe: responding |
| 8814270 | 2025-11-02T19:19:18Z | LEX-A | LEX | CONFIG\_SAVED | Info | Running configuration saved by svc-backup |
| 8814275 | 2025-11-02T19:23:38Z | HLD1-B | HLD1 | LOSS\_WARN | Warning | Probe loss 20% in one cycle |
| 8814278 | 2025-11-02T21:19:38Z | TAL-A | TAL | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814284 | 2025-11-03T01:00:18Z | ROS-B | ROS | CONFIG\_SAVED | Info | Running configuration saved by svc-backup |
| 8814286 | 2025-11-03T01:03:01Z | RUL-A | RUL | LATENCY\_HIGH | Warning | Round trip 284 ms, threshold 120 ms |
| 8814288 | 2025-11-03T05:44:33Z | BAT-A | BAT | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814291 | 2025-11-03T06:04:33Z | BAT-A | BAT | PATH\_UP | Clear | Path probe: responding |
| 8814298 | 2025-11-03T23:42:42Z | BRK-B | BRK | LATENCY\_HIGH | Warning | Round trip 199 ms, threshold 120 ms |
| 8814303 | 2025-11-04T12:19:23Z | LKP-B | LKP | LOSS\_WARN | Warning | Probe loss 20% in one cycle |
| 8814307 | 2025-11-04T15:21:29Z | CLV-B | CLV | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814316 | 2025-11-04T16:41:29Z | CLV-B | CLV | PATH\_UP | Clear | Path probe: responding |
| 8814320 | 2025-11-04T18:34:22Z | MEM2-B | MEM2 | LOSS\_WARN | Warning | Probe loss 20% in one cycle |
| 8814325 | 2025-11-05T01:07:53Z | DYE-A | DYE | LOSS\_WARN | Warning | Probe loss 20% in one cycle |
| 8814333 | 2025-11-05T03:33:14Z | LEL-A | LEL | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814342 | 2025-11-05T04:53:12Z | LEL-A | LEL | PATH\_UP | Clear | Path probe: responding |
| 8814343 | 2025-11-05T15:04:50Z | CLK-A | CLK | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814346 | 2025-11-05T18:11:19Z | SHA-A | SHA | LATENCY\_HIGH | Warning | Round trip 440 ms, threshold 120 ms |
| 8814355 | 2025-11-05T23:22:13Z | HLD1-B | HLD1 | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814358 | 2025-11-06T00:22:12Z | HLD1-B | HLD1 | PATH\_UP | Clear | Path probe: responding |
| 8814365 | 2025-11-06T09:37:54Z | MRK-A | MRK | LATENCY\_HIGH | Warning | Round trip 361 ms, threshold 120 ms |
| 8814370 | 2025-11-06T16:18:50Z | GWD-B | GWD | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814376 | 2025-11-06T16:53:49Z | GWD-B | GWD | PATH\_UP | Clear | Path probe: responding |
| 8814377 | 2025-11-06T19:53:38Z | DUM-A | DUM | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814384 | 2025-11-06T20:03:38Z | DUM-A | DUM | PATH\_UP | Clear | Path probe: responding |
| 8814393 | 2025-11-07T00:08:21Z | DYE-B | DYE | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814396 | 2025-11-07T01:29:04Z | LKP-A | LKP | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814405 | 2025-11-07T02:53:20Z | DYE-B | DYE | PATH\_UP | Clear | Path probe: responding |
| 8814412 | 2025-11-07T03:10:04Z | SHA-A | SHA | LATENCY\_HIGH | Warning | Round trip 230 ms, threshold 120 ms |
| 8814419 | 2025-11-07T07:18:52Z | MCG-A | MCG | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814426 | 2025-11-07T15:36:44Z | HEL-A | HEL | LOSS\_WARN | Warning | Probe loss 20% in one cycle |
| 8814430 | 2025-11-07T21:37:19Z | CHA-A | CHA | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814432 | 2025-11-07T22:28:14Z | LEL-A | LEL | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814435 | 2025-11-07T22:48:13Z | LEL-A | LEL | PATH\_UP | Clear | Path probe: responding |
| 8814440 | 2025-11-07T22:49:38Z | OSC-B | OSC | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814447 | 2025-11-08T03:44:04Z | RUL-A | RUL | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814456 | 2025-11-08T06:24:41Z | CLK-A | CLK | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814463 | 2025-11-08T07:39:42Z | CLK-A | CLK | PATH\_UP | Clear | Path probe: responding |
| 8814472 | 2025-11-08T14:22:37Z | OSC-B | OSC | LATENCY\_HIGH | Warning | Round trip 121 ms, threshold 120 ms |
| 8814474 | 2025-11-08T23:22:59Z | STG-B | STG | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814478 | 2025-11-09T00:57:58Z | STG-B | STG | PATH\_UP | Clear | Path probe: responding |
| 8814484 | 2025-11-09T05:04:04Z | MCG-A | MCG | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814491 | 2025-11-09T07:26:47Z | OSC-A | OSC | PATH\_DOWN | Critical | Path probe: no response (3 of 3) |
| 8814492 | 2025-11-09T07:51:46Z | OSC-A | OSC | PATH\_UP | Clear | Path probe: responding |
| 8814494 | 2025-11-09T07:57:04Z | BRK-B | BRK | LOSS\_WARN | Warning | Probe loss 40% in one cycle |
| 8814499 | 2025-11-09T13:35:01Z | VKS-A | VKS | CONFIG\_SAVED | Info | Running configuration saved by svc-backup |

… (772 more rows in the original file)

## nms\_traffic\_hourly\_avg\_FY26Q1.csv

[Open the file](inputs/nms_traffic_hourly_avg_FY26Q1.csv) · CSV table, 1.2 MB

| hour\_utc | HLD1-A\_in | HLD1-A\_out | HLD1-B\_in | HLD1-B\_out | MEM2-A\_in | MEM2-A\_out | MEM2-B\_in | MEM2-B\_out | GVL-A\_in | GVL-A\_out | GVL-B\_in | GVL-B\_out | ROS-A\_in | ROS-A\_out | ROS-B\_in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-11-01T05:00Z | 55.4 | 87.7 | 36.5 | 63.8 | 22.1 | 38.5 | 15.0 | 26.5 | 41.5 | 20.0 | 41.9 | 25.3 | 3.3 | 5.8 | 2.6 |
| 2025-11-01T06:00Z | 56.5 | 93.3 | 37.9 | 66.9 | 21.7 | 38.0 | 14.9 | 24.9 | 34.1 | 19.6 | 39.7 | 23.0 | 3.9 | 6.9 | 3.1 |
| 2025-11-01T07:00Z | 51.2 | 89.2 | 35.1 | 61.7 | 20.9 | 38.9 | 14.0 | 25.4 | 37.7 | 18.3 | 41.7 | 19.5 | 3.9 | 6.1 | 2.8 |
| 2025-11-01T08:00Z | 52.1 | 98.8 | 35.9 | 67.5 | 20.9 | 40.2 | 14.1 | 25.8 | 53.8 | 17.7 | 39.1 | 21.7 | 3.1 | 5.0 | 3.1 |
| 2025-11-01T09:00Z | 53.5 | 90.3 | 35.2 | 67.9 | 21.2 | 41.1 | 14.3 | 26.5 | 45.1 | 16.4 | 40.8 | 22.6 | 3.9 | 6.0 | 3.2 |
| 2025-11-01T10:00Z | 51.7 | 84.9 | 34.0 | 71.2 | 20.9 | 41.0 | 13.3 | 27.6 | 48.9 | 16.5 | 41.6 | 21.1 | 4.1 | 5.3 | 3.5 |
| 2025-11-01T11:00Z | 68.5 | 35.3 | 47.6 | 80.8 | 28.0 | 47.3 | 19.0 | 33.5 | 56.3 | 21.2 | 56.5 | 30.2 | 4.8 | 9.7 | 4.6 |
| 2025-11-01T12:00Z | 92.6 | 53.3 | 64.8 | 39.8 | 43.9 | 80.5 | 18.6 | 33.0 | 74.1 | 32.8 | 71.3 | 38.1 | 6.5 | 9.6 | 4.8 |
| 2025-11-01T13:00Z | 53.2 | 72.8 | 73.4 | 20.9 | 44.8 | 75.5 | 28.3 | 54.2 | 81.8 | 34.6 | 79.6 | 37.7 | 7.3 | 13.7 | 7.9 |
| 2025-11-01T14:00Z | 85.5 | 67.8 | 67.1 | 29.7 | 42.5 | 89.0 | 29.4 | 56.3 | 57.4 | 34.6 | 79.5 | 38.7 | 7.1 | 12.4 | 5.0 |
| 2025-11-01T15:00Z | 76.0 | 66.8 | 65.4 | 25.8 | 41.9 | 78.3 | 27.5 | 51.8 | 78.3 | 36.4 | 63.9 | 37.1 | 6.0 | 11.1 | 5.5 |
| 2025-11-01T16:00Z | 70.9 | 60.0 | 69.4 | 24.8 | 41.0 | 82.6 | 28.8 | 57.4 | 59.7 | 41.8 | 76.8 | 35.1 | 6.1 | 12.8 | 5.0 |
| 2025-11-01T17:00Z | 74.6 | 74.8 | 70.2 | 25.3 | 41.9 | 79.3 | 28.0 | 56.3 | 95.5 | 40.8 | 70.9 | 39.2 | 8.5 | 13.9 | 5.5 |
| 2025-11-01T18:00Z | 79.9 | 78.8 | 74.4 | 19.1 | 44.3 | 79.6 | 29.0 | 54.3 | 75.0 | 44.2 | 76.1 | 39.0 | 10.2 | 14.6 | 6.9 |
| 2025-11-01T19:00Z | 87.9 | 81.7 | 72.9 | 21.6 | 44.3 | 85.9 | 28.9 | 54.8 | 65.2 | 43.6 | 75.0 | 42.1 | 8.7 | 14.0 | 9.3 |
| 2025-11-01T20:00Z | 98.9 | 78.5 | 70.1 | 17.8 | 39.8 | 81.7 | 27.5 | 54.2 | 18.3 | 4.4 | 49.2 | 79.3 | 6.9 | 11.4 | 5.6 |
| 2025-11-01T21:00Z | 78.7 | 73.2 | 72.9 | 38.1 | 45.0 | 86.6 | 30.7 | 57.0 | 30.6 | 15.5 | 82.0 | 65.7 | 6.8 | 14.9 | 7.4 |
| 2025-11-01T22:00Z | 81.1 | 89.9 | 70.9 | 27.8 | 43.6 | 85.3 | 28.6 | 54.4 | 69.4 | 41.7 | 62.9 | 38.9 | 7.4 | 14.8 | 8.9 |
| 2025-11-01T23:00Z | 87.4 | 70.9 | 68.0 | 30.2 | 38.1 | 74.1 | 25.9 | 48.2 | 78.7 | 38.6 | 76.0 | 43.8 | 7.7 | 11.3 | 7.2 |
| 2025-11-02T00:00Z | 78.0 | 49.2 | 65.8 | 72.8 | 40.7 | 70.1 | 28.2 | 46.3 | 61.6 | 38.3 | 79.3 | 41.4 | 6.0 | 13.0 | 6.5 |
| 2025-11-02T01:00Z | 78.5 | 39.3 | 56.7 | 98.4 | 35.5 | 58.3 | 23.1 | 39.9 | 55.3 | 34.1 | 53.7 | 31.3 | 5.7 | 11.3 | 4.7 |
| 2025-11-02T02:00Z | 74.5 | 32.1 | 49.9 | 97.4 | 29.6 | 55.2 | 20.1 | 37.9 | 52.2 | 27.1 | 58.3 | 23.1 | 5.7 | 12.4 | 4.2 |
| 2025-11-02T03:00Z | 63.4 | 57.7 | 42.9 | 87.2 | 27.5 | 50.2 | 17.7 | 33.1 | 57.1 | 24.5 | 49.2 | 23.5 | 5.0 | 7.4 | 3.9 |
| 2025-11-02T04:00Z | 54.1 | 76.5 | 35.9 | 70.4 | 21.9 | 40.9 | 14.1 | 28.3 | 44.3 | 17.4 | 45.9 | 22.3 | 3.7 | 8.4 | 3.2 |
| 2025-11-02T05:00Z | 52.1 | 88.0 | 35.8 | 67.1 | 20.0 | 40.8 | 14.1 | 27.3 | 41.5 | 17.2 | 45.6 | 19.1 | 3.5 | 6.1 | 2.6 |
| 2025-11-02T06:00Z | 52.9 | 85.7 | 35.4 | 62.7 | 21.5 | 37.3 | 14.4 | 25.6 | 35.0 | 17.2 | 42.2 | 18.6 | 3.6 | 7.2 | 2.7 |
| 2025-11-02T07:00Z | 52.8 | 97.4 | 37.0 | 64.2 | 21.1 | 39.3 | 14.5 | 25.3 | 38.5 | 18.2 | 43.8 | 20.5 | 3.6 | 6.3 | 3.6 |
| 2025-11-02T08:00Z | 52.1 | 99.3 | 34.8 | 61.3 | 21.9 | 37.5 | 14.4 | 25.7 | 42.0 | 19.2 | 39.1 | 18.6 | 3.7 | 6.2 | 3.5 |
| 2025-11-02T09:00Z | 54.0 | 79.5 | 37.3 | 63.8 | 21.6 | 41.4 | 14.7 | 27.8 | 52.9 | 20.8 | 43.5 | 20.0 | 3.1 | 6.7 | 3.2 |
| 2025-11-02T10:00Z | 53.4 | 64.6 | 37.4 | 69.2 | 22.7 | 40.4 | 15.0 | 26.5 | 48.1 | 17.7 | 47.9 | 18.7 | 2.6 | 6.8 | 3.7 |
| 2025-11-02T11:00Z | 55.5 | 96.6 | 36.2 | 67.3 | 22.1 | 41.2 | 14.9 | 25.9 | 45.2 | 17.8 | 41.3 | 22.9 | 3.1 | 6.3 | 3.3 |
| 2025-11-02T12:00Z | 70.5 | 48.1 | 48.1 | 79.5 | 27.5 | 49.4 | 19.5 | 33.0 | 65.5 | 24.1 | 42.4 | 28.2 | 3.3 | 8.4 | 4.5 |
| 2025-11-02T13:00Z | 88.0 | 37.7 | 59.3 | 83.7 | 35.6 | 60.9 | 24.1 | 42.8 | 61.5 | 31.2 | 55.9 | 35.3 | 5.2 | 9.8 | 5.3 |
| 2025-11-02T14:00Z | 81.2 | 63.4 | 68.9 | 69.5 | 40.3 | 70.6 | 27.7 | 47.5 | 72.8 | 34.1 | 72.2 | 45.7 | 7.7 | 11.6 | 6.4 |
| 2025-11-02T15:00Z | 88.3 | 67.6 | 65.3 | 32.3 | 38.7 | 73.6 | 26.5 | 49.8 | 72.2 | 38.2 | 75.3 | 38.3 | 6.8 | 11.0 | 9.4 |
| 2025-11-02T16:00Z | 91.2 | 58.7 | 71.4 | 39.2 | 38.9 | 73.7 | 25.9 | 50.4 | 75.6 | 48.1 | 64.8 | 37.8 | 6.2 | 11.2 | 8.5 |
| 2025-11-02T17:00Z | 99.2 | 73.5 | 64.9 | 45.6 | 38.4 | 78.4 | 25.5 | 47.5 | 81.1 | 37.0 | 60.4 | 36.2 | 5.6 | 10.7 | 6.7 |
| 2025-11-02T18:00Z | 97.9 | 62.1 | 60.0 | 46.7 | 38.0 | 69.4 | 25.4 | 45.4 | 69.3 | 35.5 | 54.9 | 30.5 | 6.5 | 10.6 | 6.1 |
| 2025-11-02T19:00Z | 95.4 | 61.8 | 62.8 | 35.3 | 39.2 | 77.9 | 25.4 | 52.5 | 73.7 | 30.5 | 65.6 | 37.0 | 6.5 | 14.2 | 6.0 |
| 2025-11-02T20:00Z | 96.0 | 46.6 | 68.8 | 30.4 | 38.2 | 80.6 | 25.7 | 56.6 | 59.8 | 42.2 | 59.9 | 31.9 | 6.7 | 11.8 | 6.4 |
| 2025-11-02T21:00Z | 88.0 | 70.1 | 68.6 | 41.4 | 40.8 | 81.8 | 27.8 | 53.7 | 41.7 | 40.2 | 69.2 | 43.0 | 8.9 | 14.2 | 5.3 |
| 2025-11-02T22:00Z | 98.4 | 67.1 | 67.2 | 48.4 | 40.1 | 83.1 | 27.4 | 56.3 | 57.4 | 30.3 | 62.1 | 43.7 | 7.6 | 14.7 | 5.2 |
| 2025-11-02T23:00Z | 88.4 | 71.6 | 61.3 | 21.3 | 36.1 | 79.7 | 25.0 | 56.3 | 72.9 | 26.9 | 76.5 | 33.9 | 8.0 | 10.3 | 5.6 |
| 2025-11-03T00:00Z | 90.9 | 69.0 | 64.3 | 26.3 | 36.9 | 85.1 | 25.4 | 58.5 | 67.1 | 31.3 | 67.6 | 40.2 | 8.7 | 10.8 | 5.6 |
| 2025-11-03T01:00Z | 88.9 | 76.1 | 58.6 | 40.0 | 35.6 | 76.4 | 24.6 | 51.6 | 77.3 | 27.2 | 62.2 | 39.8 | 6.7 | 9.0 | 6.5 |
| 2025-11-03T02:00Z | 78.6 | 49.3 | 59.9 | 63.2 | 34.7 | 72.0 | 24.5 | 45.1 | 70.8 | 27.4 | 70.2 | 28.5 | 6.2 | 11.1 | 4.7 |
| 2025-11-03T03:00Z | 74.3 | 33.6 | 49.7 | 98.8 | 29.1 | 58.6 | 20.2 | 39.1 | 54.1 | 27.2 | 63.9 | 29.8 | 4.6 | 10.1 | 5.0 |
| 2025-11-03T04:00Z | 63.2 | 41.7 | 42.7 | 85.8 | 26.2 | 52.4 | 18.0 | 34.1 | 57.6 | 27.1 | 51.3 | 22.7 | 3.2 | 7.0 | 3.4 |
| 2025-11-03T05:00Z | 56.3 | 73.1 | 37.2 | 74.6 | 22.7 | 42.4 | 15.5 | 28.1 | 56.6 | 21.1 | 32.5 | 22.2 | 2.6 | 5.7 | 3.5 |
| 2025-11-03T06:00Z | 49.0 | 82.3 | 34.5 | 65.3 | 20.0 | 42.0 | 13.3 | 26.3 | 45.7 | 21.0 | 38.9 | 14.8 | 3.1 | 6.8 | 3.1 |
| 2025-11-03T07:00Z | 47.8 | 79.3 | 32.1 | 65.0 | 18.9 | 39.2 | 12.6 | 26.1 | 43.2 | 19.5 | 37.6 | 13.0 | 3.3 | 6.0 | 3.4 |
| 2025-11-03T08:00Z | 49.1 | 86.9 | 32.6 | 64.0 | 19.5 | 38.3 | 13.1 | 26.0 | 34.0 | 17.5 | 46.3 | 14.0 | 3.1 | 6.0 | 3.3 |
| 2025-11-03T09:00Z | 51.8 | 83.6 | 34.7 | 65.4 | 21.0 | 40.1 | 14.4 | 26.5 | 43.6 | 16.0 | 40.7 | 17.5 | 2.5 | 6.1 | 4.0 |
| 2025-11-03T10:00Z | 54.3 | 94.5 | 36.4 | 66.9 | 22.3 | 39.8 | 14.8 | 25.9 | 40.5 | 22.2 | 39.2 | 16.8 | 3.0 | 6.4 | 4.1 |
| 2025-11-03T11:00Z | 53.5 | 88.0 | 35.2 | 63.2 | 20.7 | 38.5 | 14.2 | 26.7 | 34.6 | 20.6 | 40.4 | 17.4 | 3.7 | 6.1 | 3.3 |
| 2025-11-03T12:00Z | 72.3 | 40.5 | 48.3 | 89.7 | 28.6 | 50.3 | 19.4 | 34.5 | 52.2 | 23.5 | 61.7 | 26.6 | 3.9 | 7.5 | 4.4 |
| 2025-11-03T13:00Z | 88.2 | 69.8 | 65.1 | 46.8 | 40.3 | 73.1 | 26.7 | 47.3 | 57.4 | 38.6 | 71.6 | 29.2 | 4.8 | 10.3 | 5.4 |
| 2025-11-03T14:00Z | 62.1 | 62.7 | 80.3 | 29.0 | 46.6 | 87.3 | 31.4 | 60.6 | 67.1 | 43.4 | 77.9 | 36.6 | 7.4 | 13.0 | 9.2 |
| 2025-11-03T15:00Z | 74.0 | 74.9 | 78.0 | 32.2 | 44.8 | 88.4 | 30.8 | 57.5 | 77.5 | 36.5 | 67.9 | 34.2 | 6.6 | 14.4 | 6.9 |

… (2,150 more rows and more columns in the original file)

## nms\_traffic\_monthly\_p95\_202401\_202601.csv

[Open the file](inputs/nms_traffic_monthly_p95_202401_202601.csv) · CSV table, 57 KB

| month | circuit | if\_speed\_mbps | in\_p95\_mbps | out\_p95\_mbps | util\_pct | shaper\_drop\_pct |
|---|---|---|---|---|---|---|
| 2024-01 | HLD1-A | 1000 | 76.39 | 92.21 | 9.2 | 0.04 |
| 2024-02 | HLD1-A | 1000 | 77.08 | 92.37 | 9.2 | 0.01 |
| 2024-03 | HLD1-A | 1000 | 85.09 | 92.29 | 9.2 | 0.04 |
| 2024-04 | HLD1-A | 1000 | 90.24 | 90.87 | 9.1 | 0.03 |
| 2024-05 | HLD1-A | 1000 | 89.8 | 89.14 | 9.0 | 0.01 |
| 2024-06 | HLD1-A | 1000 | 85.94 | 92.47 | 9.2 | 0.03 |
| 2024-07 | HLD1-A | 1000 | 86.93 | 88.8 | 8.9 | 0.01 |
| 2024-08 | HLD1-A | 1000 | 93.3 | 91.48 | 9.3 | 0.03 |
| 2024-09 | HLD1-A | 1000 | 91.02 | 95.65 | 9.6 | 0.01 |
| 2024-10 | HLD1-A | 1000 | 89.85 | 91.14 | 9.1 | 0.04 |
| 2024-11 | HLD1-A | 1000 | 94.0 | 93.68 | 9.4 | 0.02 |
| 2024-12 | HLD1-A | 1000 | 87.35 | 90.76 | 9.1 | 0.01 |
| 2025-01 | HLD1-A | 1000 | 82.26 | 91.99 | 9.2 | 0.03 |
| 2025-02 | HLD1-A | 1000 | 83.93 | 90.08 | 9.0 | 0.01 |
| 2025-03 | HLD1-A | 1000 | 90.67 | 91.31 | 9.1 | 0.03 |
| 2025-04 | HLD1-A | 1000 | 96.75 | 90.34 | 9.7 | 0.03 |
| 2025-05 | HLD1-A | 1000 | 95.13 | 91.15 | 9.5 | 0.02 |
| 2025-06 | HLD1-A | 1000 | 91.8 | 91.49 | 9.2 | 0.02 |
| 2025-07 | HLD1-A | 1000 | 92.54 | 90.98 | 9.3 | 0.03 |
| 2025-08 | HLD1-A | 1000 | 97.49 | 90.09 | 9.7 | 0.0 |
| 2025-09 | HLD1-A | 1000 | 87.22 | 86.73 | 8.7 | 0.01 |
| 2025-10 | HLD1-A | 1000 | 89.2 | 77.28 | 8.9 | 0.04 |
| 2025-11 | HLD1-A | 1000 | 110.26 | 110.09 | 11.0 | 0.03 |
| 2025-12 | HLD1-A | 1000 | 99.94 | 106.59 | 10.7 | 0.01 |
| 2026-01 | HLD1-A | 1000 | 93.8 | 107.69 | 10.8 | 0.04 |
| 2024-01 | HLD1-B | 1000 | 50.97 | 91.34 | 9.1 | 0.03 |
| 2024-02 | HLD1-B | 1000 | 51.14 | 92.24 | 9.2 | 0.03 |
| 2024-03 | HLD1-B | 1000 | 56.84 | 96.88 | 9.7 | 0.03 |
| 2024-04 | HLD1-B | 1000 | 60.45 | 92.87 | 9.3 | 0.02 |
| 2024-05 | HLD1-B | 1000 | 60.09 | 94.48 | 9.4 | 0.02 |
| 2024-06 | HLD1-B | 1000 | 57.27 | 97.52 | 9.8 | 0.01 |
| 2024-07 | HLD1-B | 1000 | 57.83 | 96.93 | 9.7 | 0.01 |
| 2024-08 | HLD1-B | 1000 | 62.97 | 93.11 | 9.3 | 0.02 |
| 2024-09 | HLD1-B | 1000 | 87.76 | 89.96 | 9.0 | 0.03 |
| 2024-10 | HLD1-B | 1000 | 89.97 | 88.96 | 9.0 | 0.0 |
| 2024-11 | HLD1-B | 1000 | 75.43 | 91.02 | 9.1 | 0.02 |
| 2024-12 | HLD1-B | 1000 | 58.03 | 96.77 | 9.7 | 0.03 |
| 2025-01 | HLD1-B | 1000 | 54.6 | 97.31 | 9.7 | 0.01 |
| 2025-02 | HLD1-B | 1000 | 55.74 | 96.05 | 9.6 | 0.02 |
| 2025-03 | HLD1-B | 1000 | 61.02 | 92.71 | 9.3 | 0.0 |
| 2025-04 | HLD1-B | 1000 | 65.84 | 89.84 | 9.0 | 0.04 |
| 2025-05 | HLD1-B | 1000 | 64.97 | 92.81 | 9.3 | 0.01 |
| 2025-06 | HLD1-B | 1000 | 62.14 | 91.54 | 9.2 | 0.02 |
| 2025-07 | HLD1-B | 1000 | 62.52 | 91.12 | 9.1 | 0.0 |
| 2025-08 | HLD1-B | 1000 | 68.17 | 92.97 | 9.3 | 0.03 |
| 2025-09 | HLD1-B | 1000 | 94.32 | 86.91 | 9.4 | 0.03 |
| 2025-10 | HLD1-B | 1000 | 96.2 | 86.0 | 9.6 | 0.02 |
| 2025-11 | HLD1-B | 1000 | 87.37 | 107.64 | 10.8 | 0.04 |
| 2025-12 | HLD1-B | 1000 | 66.89 | 109.5 | 10.9 | 0.02 |
| 2026-01 | HLD1-B | 1000 | 63.59 | 107.7 | 10.8 | 0.01 |
| 2024-01 | MEM2-A | 1000 | 30.45 | 55.15 | 5.5 | 0.04 |
| 2024-02 | MEM2-A | 1000 | 30.77 | 56.27 | 5.6 | 0.03 |
| 2024-03 | MEM2-A | 1000 | 34.24 | 62.93 | 6.3 | 0.04 |
| 2024-04 | MEM2-A | 1000 | 36.23 | 67.95 | 6.8 | 0.01 |
| 2024-05 | MEM2-A | 1000 | 36.14 | 67.0 | 6.7 | 0.02 |
| 2024-06 | MEM2-A | 1000 | 34.37 | 62.36 | 6.2 | 0.0 |
| 2024-07 | MEM2-A | 1000 | 34.41 | 64.07 | 6.4 | 0.02 |
| 2024-08 | MEM2-A | 1000 | 37.72 | 70.25 | 7.0 | 0.0 |
| 2024-09 | MEM2-A | 1000 | 52.43 | 102.24 | 10.2 | 0.01 |

… (1,491 more rows in the original file)

## wan\_inventory\_delta\_division.xlsx

[Open the file](inputs/wan_inventory_delta_division.xlsx) · Excel workbook, 14 KB

**Sheet: Sites**

| Delta Division WAN: sites in scope of NSC-07 (40) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site code | Site name | State | Site type | Tier | Operating hours | Cost center | Headcount | Paths | Path design |
| HLD1 | Hollandale HQ / Data Center 1 | MS | Data center | 1 | 24x7 | 6518 | 349 | 2 | Active/active |
| MEM2 | Memphis colocation / Data Center 2 | TN | Data center | 1 | 24x7 | 4238 | 311 | 2 | Active/active |
| GVL | Greenville river terminal | MS | River terminal | 1 | 24x7 | 6658 | 109 | 2 | Active/active |
| ROS | Rosedale river terminal | MS | River terminal | 1 | 24x7 | 1070 | 85 | 2 | Active/active |
| HEL | Helena river terminal | AR | River terminal | 1 | 24x7 | 6821 | 161 | 2 | Active/active |
| LKP | Lake Providence river terminal | LA | River terminal | 1 | 24x7 | 5839 | 162 | 2 | Active/active |
| OSC | Osceola river terminal | AR | River terminal | 1 | 24x7 | 4166 | 104 | 2 | Active/active |
| VKS | Vicksburg river terminal | MS | River terminal | 1 | 24x7 | 3812 | 127 | 2 | Active/active |
| STG | Stuttgart rice mill | AR | Mill | 2 | 24x7 | 5275 | 257 | 2 | Active/active |
| GWD | Greenwood cottonseed oil mill | MS | Mill | 2 | 24x7 | 7827 | 224 | 2 | Active/active |
| BLZ | Belzoni feed mill | MS | Mill | 2 | 24x7 | 4788 | 172 | 2 | Active/active |
| CLV | Cleveland rice mill | MS | Mill | 2 | 24x7 | 7688 | 364 | 2 | Active/active |
| IND | Indianola elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 6661 | 17 | 2 | Active/standby |
| DRW | Drew elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 7551 | 37 | 1 | Single path |
| RUL | Ruleville elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 1059 | 33 | 1 | Single path |
| TUN | Tunica elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 2840 | 35 | 1 | Single path |
| MRK | Marks elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 9219 | 44 | 2 | Active/standby |
| LOU | Louise elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 9712 | 20 | 1 | Single path |
| ANG | Anguilla elevator | MS | Elevator | 2 | NSC-07 s.3, elevator calendar | 4317 | 32 | 1 | Single path |
| TAL | Tallulah elevator | LA | Elevator | 2 | NSC-07 s.3, elevator calendar | 1021 | 25 | 1 | Single path |
| EUD | Eudora elevator | AR | Elevator | 2 | NSC-07 s.3, elevator calendar | 9554 | 22 | 1 | Single path |
| DUM | Dumas elevator | AR | Elevator | 2 | NSC-07 s.3, elevator calendar | 6087 | 26 | 2 | Active/standby |
| MCG | McGehee elevator | AR | Elevator | 2 | NSC-07 s.3, elevator calendar | 3742 | 38 | 2 | Active/standby |
| BTV | Blytheville elevator | AR | Elevator | 2 | NSC-07 s.3, elevator calendar | 9374 | 33 | 2 | Active/standby |
| HYT | Hayti elevator | MO | Elevator | 2 | NSC-07 s.3, elevator calendar | 8276 | 20 | 2 | Active/standby |
| PRT | Portageville elevator | MO | Elevator | 2 | NSC-07 s.3, elevator calendar | 4363 | 39 | 1 | Single path |
| CLK | Clarksdale farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 5323 | 22 | 1 | Single path |
| BAT | Batesville farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 7829 | 12 | 1 | Single path |
| YAZ | Yazoo City farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 8668 | 9 | 1 | Single path |
| RFK | Rolling Fork farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 9700 | 14 | 1 | Single path |
| LEL | Leland farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 5710 | 21 | 1 | Single path |
| SHA | Shaw farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 4281 | 7 | 1 | Single path |
| CHA | Charleston farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 1337 | 10 | 1 | Single path |
| LEX | Lexington farm store | MS | Farm store | 3 | NSC-07 s.3, store calendar | 2722 | 17 | 1 | Single path |
| FOR | Forrest City farm store | AR | Farm store | 3 | NSC-07 s.3, store calendar | 6038 | 22 | 2 | Active/standby |
| WYN | Wynne farm store | AR | Farm store | 3 | NSC-07 s.3, store calendar | 2238 | 9 | 1 | Single path |
| BRK | Brinkley farm store | AR | Farm store | 3 | NSC-07 s.3, store calendar | 1523 | 17 | 2 | Active/standby |
| MON | Monticello farm store | AR | Farm store | 3 | NSC-07 s.3, store calendar | 1955 | 7 | 2 | Active/standby |
| RAY | Rayville farm store | LA | Farm store | 3 | NSC-07 s.3, store calendar | 7828 | 15 | 1 | Single path |
| DYE | Dyersburg farm store | TN | Farm store | 3 | NSC-07 s.3, store calendar | 5910 | 7 | 2 | Active/standby |

**Sheet: Circuits**

| Delta Division WAN: circuits (62) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| NMS object | Site code | Role | Carrier of record | Underlying carrier (last mile) | Carrier circuit ID | Contract bandwidth (Mbps) | Handoff port (Mbps) | NMS device template | Bandwidth change lead time (calendar days from signed order) | In service |
| HLD1-A | HLD1 | Path A | Lumenor Business | Lumenor Business | LUM-61/LXFS/309794 | 1000 | 1000 | WAN-EDGE-A | 60 | 2021-07 |
| HLD1-B | HLD1 | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-86/KRGS/341447 | 500 | 1000 | WAN-EDGE-A | 60 | 2020-03 |
| MEM2-A | MEM2 | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-41/KRGS/896789 | 1000 | 1000 | WAN-EDGE-B | 60 | 2018-10 |
| MEM2-B | MEM2 | Path B | Lumenor Business | Lumenor Business | LUM-21/VLXP/864444 | 500 | 1000 | WAN-EDGE-B | 60 | 2016-07 |
| GVL-A | GVL | Path A | Lumenor Business | Lumenor Business | LUM-59/KQGN/754227 | 200 | 1000 | WAN-EDGE-A | 90 | 2016-01 |
| GVL-B | GVL | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-72/KRGS/542120 | 200 | 1000 | WAN-EDGE-A | 120 | 2021-09 |
| ROS-A | ROS | Path A | Lumenor Business | Lumenor Business | LUM-88/KRGS/931116 | 50 | 1000 | WAN-EDGE-B | 150 | 2019-09 |
| ROS-B | ROS | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-57/LXFS/815515 | 50 | 1000 | WAN-EDGE-B | 180 | 2020-03 |
| HEL-A | HEL | Path A | Lumenor Business | Lumenor Business | LUM-37/KRGS/583900 | 100 | 1000 | WAN-EDGE-A | 120 | 2023-01 |
| HEL-B | HEL | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-94/KRGS/991255 | 100 | 1000 | WAN-EDGE-A | 120 | 2022-04 |
| LKP-A | LKP | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-82/VLXP/186995 | 50 | 1000 | WAN-EDGE-B | 120 | 2019-02 |
| LKP-B | LKP | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-77/KQGN/591823 | 50 | 1000 | WAN-EDGE-B | 180 | 2023-03 |
| OSC-A | OSC | Path A | Lumenor Business | TriRivers Telephone Cooperative | LUM-50/LXFS/144723 | 100 | 1000 | WAN-EDGE-B | 120 | 2020-05 |
| OSC-B | OSC | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-44/KQGN/545860 | 100 | 1000 | WAN-EDGE-B | 150 | 2021-02 |
| VKS-A | VKS | Path A | Lumenor Business | Lumenor Business | LUM-36/VLXP/660264 | 200 | 1000 | WAN-EDGE-B | 90 | 2019-09 |
| VKS-B | VKS | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-20/LXFS/643849 | 200 | 1000 | WAN-EDGE-B | 90 | 2018-12 |
| STG-A | STG | Path A | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-35/LXFS/153810 | 100 | 1000 | WAN-EDGE-B | 120 | 2021-11 |
| STG-B | STG | Path B | Lumenor Business | Lumenor Business | LUM-55/KRGS/326307 | 100 | 1000 | WAN-EDGE-B | 90 | 2017-12 |
| GWD-A | GWD | Path A | Lumenor Business | Lumenor Business | LUM-30/LXFS/724340 | 50 | 1000 | WAN-EDGE-A | 150 | 2017-12 |
| GWD-B | GWD | Path B | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-32/KRGS/138862 | 50 | 1000 | WAN-EDGE-A | 90 | 2018-03 |
| BLZ-A | BLZ | Path A | Cablestream Business | Cablestream Business | CSB-24/KQGN/279502 | 50 | 1000 | WAN-EDGE-B | 90 | 2018-09 |
| BLZ-B | BLZ | Path B | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-70/LXFS/185102 | 50 | 1000 | WAN-EDGE-B | 120 | 2017-01 |
| CLV-A | CLV | Path A | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-64/KQGN/249853 | 100 | 1000 | WAN-EDGE-A | 60 | 2022-03 |
| CLV-B | CLV | Path B | Lumenor Business | Lumenor Business | LUM-49/KQGN/499571 | 100 | 1000 | WAN-EDGE-A | 90 | 2021-12 |
| IND-A | IND | Primary | Lumenor Business | Lumenor Business | LUM-52/KRGS/648826 | 50 | 1000 | WAN-EDGE-B | 120 | 2019-10 |
| IND-B | IND | Standby | Cablestream Business | Cablestream Business | CSB-61/KRGS/925455 | 20 | 100 | WAN-EDGE-B | 30 | 2018-06 |
| DRW-A | DRW | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-17/KRGS/564490 | 20 | 100 | WAN-EDGE-A | 150 | 2016-06 |
| RUL-A | RUL | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-42/LXFS/965215 | 30 | 1000 | WAN-EDGE-B | 180 | 2022-04 |
| TUN-A | TUN | Primary | Lumenor Business | Lumenor Business | LUM-26/VLXP/828759 | 30 | 100 | WAN-EDGE-A | 120 | 2020-03 |
| MRK-A | MRK | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-70/KQGN/237286 | 30 | 100 | WAN-EDGE-B | 150 | 2017-03 |
| MRK-B | MRK | Standby | Cablestream Business | TriRivers Telephone Cooperative | CSB-86/KRGS/737570 | 15 | 100 | WAN-EDGE-B | 30 | 2023-11 |
| LOU-A | LOU | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-62/KQGN/201170 | 20 | 100 | WAN-EDGE-A | 180 | 2016-04 |
| ANG-A | ANG | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-25/KRGS/410351 | 20 | 100 | WAN-EDGE-A | 180 | 2022-11 |
| TAL-A | TAL | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-32/KRGS/529784 | 20 | 1000 | WAN-EDGE-B | 150 | 2017-04 |
| EUD-A | EUD | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-28/KRGS/688215 | 20 | 100 | WAN-EDGE-A | 150 | 2023-12 |
| DUM-A | DUM | Primary | Lumenor Business | Lumenor Business | LUM-50/LXFS/936727 | 30 | 100 | WAN-EDGE-B | 120 | 2017-03 |
| DUM-B | DUM | Standby | Northgate Wireless | Northgate Wireless | NGW-5553832 | 10 | 100 | WAN-EDGE-B | 30 | 2018-08 |
| MCG-A | MCG | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-42/KQGN/999537 | 50 | 1000 | WAN-EDGE-B | 120 | 2021-05 |
| MCG-B | MCG | Standby | Cablestream Business | Cablestream Business | CSB-56/KRGS/811274 | 20 | 100 | WAN-EDGE-B | 30 | 2021-10 |
| BTV-A | BTV | Primary | Lumenor Business | Lumenor Business | LUM-19/VLXP/111690 | 30 | 100 | WAN-EDGE-A | 90 | 2016-10 |
| BTV-B | BTV | Standby | Northgate Wireless | Northgate Wireless | NGW-5559595 | 10 | 100 | WAN-EDGE-A | 30 | 2022-01 |
| HYT-A | HYT | Primary | Lumenor Business | Lumenor Business | LUM-16/VLXP/326830 | 30 | 100 | WAN-EDGE-B | 90 | 2020-03 |
| HYT-B | HYT | Standby | Cablestream Business | Cablestream Business | CSB-58/LXFS/453112 | 15 | 100 | WAN-EDGE-B | 30 | 2018-01 |
| PRT-A | PRT | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-61/LXFS/534178 | 20 | 100 | WAN-EDGE-A | 210 | 2020-09 |
| CLK-A | CLK | Primary | Cablestream Business | Cablestream Business | CSB-57/KQGN/290028 | 20 | 100 | WAN-EDGE-A | 60 | 2020-05 |
| BAT-A | BAT | Primary | Cablestream Business | Cablestream Business | CSB-14/VLXP/856715 | 25 | 1000 | WAN-EDGE-B | 60 | 2017-08 |
| YAZ-A | YAZ | Primary | Cablestream Business | Cablestream Business | CSB-61/LXFS/341392 | 25 | 1000 | WAN-EDGE-B | 60 | 2022-02 |
| RFK-A | RFK | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-49/KRGS/785101 | 15 | 100 | WAN-EDGE-A | 120 | 2016-06 |
| LEL-A | LEL | Primary | Cablestream Business | Cablestream Business | CSB-49/KQGN/821296 | 20 | 100 | WAN-EDGE-A | 45 | 2018-10 |
| SHA-A | SHA | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-50/KRGS/901105 | 10 | 100 | WAN-EDGE-A | 120 | 2021-06 |
| CHA-A | CHA | Primary | Cablestream Business | Cablestream Business | CSB-96/KRGS/502186 | 15 | 100 | WAN-EDGE-A | 60 | 2021-01 |
| LEX-A | LEX | Primary | TriRivers Telephone Cooperative | TriRivers Telephone Cooperative | TRTC-47/LXFS/888011 | 10 | 100 | WAN-EDGE-A | 120 | 2022-05 |
| FOR-A | FOR | Primary | Cablestream Business | Cablestream Business | CSB-20/LXFS/541564 | 20 | 1000 | WAN-EDGE-B | 45 | 2019-09 |
| FOR-B | FOR | Standby | Northgate Wireless | Northgate Wireless | NGW-5554197 | 5 | 100 | WAN-EDGE-B | 21 | 2018-12 |
| WYN-A | WYN | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-18/VLXP/818073 | 20 | 1000 | WAN-EDGE-B | 90 | 2016-05 |
| BRK-A | BRK | Primary | MidSouth Fiber Partners | MidSouth Fiber Partners | MSF-51/LXFS/659146 | 20 | 100 | WAN-EDGE-A | 90 | 2022-07 |
| BRK-B | BRK | Standby | Northgate Wireless | Northgate Wireless | NGW-5552085 | 5 | 100 | WAN-EDGE-A | 21 | 2019-03 |
| MON-A | MON | Primary | Cablestream Business | Cablestream Business | CSB-42/LXFS/405012 | 20 | 1000 | WAN-EDGE-B | 60 | 2022-01 |

… (4 more rows in the original file)

**Sheet: Bandwidth changes**

| Contract bandwidth changes since 1 January 2024 |   |   |   |   |
|---|---|---|---|---|
| NMS object | Effective date | From (Mbps) | To (Mbps) | Order ref |
| IND-A | 2024-07-15 | 30 | 50 | CO-24-0611 |
| LKP-A | 2025-03-10 | 30 | 50 | CO-25-0142 |
| LKP-B | 2025-03-12 | 30 | 50 | CO-25-0143 |
| DYE-A | 2025-06-16 | 10 | 25 | CO-25-0388 |

**Sheet: Notes**

- Maintained by Amber Perry, Carrier Services. Last walk-through 19 January 2026.
- Contract bandwidth is symmetrical on every circuit except Northgate Wireless, where it is the plan's managed rate.
- Lead times are what each carrier has quoted or delivered in the past 12 months. They run from our signature, not from the request.
- Cablestream Business orders need a signed site survey waiver; legal has the template.
- BTV backup SIM was swapped 11 December 2025. Same plan.
