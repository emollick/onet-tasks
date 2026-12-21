# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-04\_capacity\_and\_service\_standard.docx

[Open the file](inputs/NET-04_capacity_and_service_standard.docx) · Word document, 37 KB

#### NET-04 Link Capacity and Service Standard

Erieside Broadband LLC, Cleveland, OH. Revision 3, January 12, 2026. Owner: Pamela Watson, Operations.

##### 1. Measuring load

Load is the 95th percentile of the 5-minute samples for the calendar month, in the busier direction. Missed polls are left out. Maintenance and outage periods stay in.

Utilization is load divided by the usable capacity in the link register. If a radio ran below its rated modulation, report utilization against both the rated and the actual capacity.

##### 2. Bands

| Band    | Utilization      | Meaning                             |
|---------|------------------|-------------------------------------|
| Normal  | Below 60%        | No action                           |
| Watch   | 60% to below 75% | Review each month                   |
| Upgrade | 75% and above    | Relief must be ordered or under way |

Transit is judged against the port for capacity and against the commit for cost.

##### 3. Projecting load

Fit a straight line by least squares to the last 12 monthly figures and extend it 12 months. Add signed orders from the month they go into service, on every link between the site and ROC and on the upstream total. Allow 2.6 Mbps per residential unit and 30% of the contracted rate for business.

The need date is the first month the projection reaches 75%. The order date is the need date less the lead time.

| Relief                                  | Lead time |
|-----------------------------------------|-----------|
| Licensed microwave, new or wider        | 5 months  |
| Leased wave or fiber upgrade            | 3 months  |
| Unlicensed radio, port or cross-connect | 1 month   |

##### 4. Service targets, per site per month

| Measure                                                   | Target                                       |
|-----------------------------------------------------------|----------------------------------------------|
| Availability, planned maintenance excluded                | 99.9% or better                              |
| Packet loss from ROC, average of hours 19:00 to 23:00     | 0.10% or less                                |
| Round-trip time from ROC, average of hours 19:00 to 23:00 | 15 ms or less                                |
| Input errors on any interface                             | Investigate above 0.001% of packets in a day |

## event\_log\_2026-06.csv

[Open the file](inputs/event_log_2026-06.csv) · CSV table, 2 KB

| ref | start | end | site\_or\_link | type | service\_outage | notes | logged\_by |
|---|---|---|---|---|---|---|---|
| NOC-4410 | 2026-06-02 14:05 | 2026-06-02 14:40 | PAR | Ticket | No | Single customer no service, PoE injector failed, swapped | Abebe Cook |
| NOC-4413 | 2026-06-04 20:50 | 2026-06-05 09:15 | BRK | Ticket | No | Two customers slow on one sector, channel change made | Abebe Cook |
| CHG-0611 | 2026-06-09 00:30 | 2026-06-09 04:30 | L06 DET-PAR | Planned maintenance | No | Radio firmware upgrade both ends. PAR and BRK carried on ring (L12, L09). No customer outage | Walter Yazzie |
| NOC-4421 | 2026-06-11 17:40 | 2026-06-11 18:15 | L10 GAR-BED | Outage | Yes: BED, SOL | Severe thunderstorm, gusts near 70 mph. Link dropped and came back by itself. No site visit. Closed | Abebe Cook |
| NOC-4424 | 2026-06-12 20:35 | 2026-06-13 10:00 | BED | Ticket | No | 4 customers report buffering in the evening. Speed tests fine at 10:00 next day. Closed | Katherine Lindqvist |
| CHG-0613 | 2026-06-16 02:00 | 2026-06-16 04:00 | L02 Transit B | Planned maintenance | No | Carrier maintenance, notice TR-M-5521. Traffic on Transit A | Soo-ah Freeman |
| NOC-4430 | 2026-06-17 21:10 | 2026-06-18 11:30 | BED, SOL | Ticket | No | 7 customers slow evenings, games lagging. CPE signal good. Monitoring | Katherine Lindqvist |
| CHG-0615 | 2026-06-19 09:30 | 2026-06-19 11:15 | LKW | Planned maintenance | Planned: LKW | Replaced UPS in rooftop cabinet, re-dressed power and data cabling. Switch and radio off 6 min at 10:23 | Walter Yazzie |
| NOC-4433 | 2026-06-20 13:20 |   | LKW | Ticket | No | Video calls breaking up, 3 customers, all sectors. Open | Katherine Lindqvist |
| NOC-4436 | 2026-06-22 02:10 | 2026-06-22 02:40 | Poller | Monitoring | No | Monitoring server rebooted for patches, polls missed | Soo-ah Freeman |
| NOC-4438 | 2026-06-23 16:45 |   | LKW | Ticket | No | 6 more reports of slow downloads at all hours. Sector radios look clean. Open | Katherine Lindqvist |
| NOC-4439 | 2026-06-24 05:12 | 2026-06-24 06:00 | EUC | Outage | Yes: EUC | Utility power failure at tank. Batteries ran 22 min against 4 h rating, then site down until utility power returned | Walter Yazzie |
| NOC-4442 | 2026-06-26 21:30 |   | BED | Ticket | No | Evening slowdowns continue, 11 reports this month. Asked if BED needs more capacity. Open | Abebe Cook |
| NOC-4445 | 2026-06-29 10:15 | 2026-06-29 10:50 | DET | Ticket | No | Business customer asked for a usage report, sent | Katherine Lindqvist |

## interface\_errors\_daily\_2026-06.csv

[Open the file](inputs/interface_errors_daily_2026-06.csv) · CSV table, 36 KB

| date | link\_id | device | interface | in\_packets | in\_errors\_crc | out\_packets | out\_discards |
|---|---|---|---|---|---|---|---|
| 2026-06-01 | L01 | ROC-CR1 | xe-0/0/0 | 21846239673 | 38 | 9713090429 | 977 |
| 2026-06-01 | L02 | ROC-CR2 | xe-0/0/0 | 1814846701 | 2 | 1057999181 | 100 |
| 2026-06-01 | L03 | ROC-CR2 | ge-0/1/0 | 3487664048 | 6 | 1250717646 | 125 |
| 2026-06-01 | L04 | ROC-CR1 | xe-0/0/2 | 4032311658 | 6 | 10962023675 | 1089 |
| 2026-06-01 | L04 | DET-AG1 | xe-0/0/0 | 10962023675 | 25 | 4032311658 | 390 |
| 2026-06-01 | L05 | DET-AG1 | xe-0/0/3 | 959430134 | 4 | 3416028020 | 329 |
| 2026-06-01 | L05 | LKW-SW1 | sfp1 | 3416028020 | 8 | 959430134 | 88 |
| 2026-06-01 | L06 | DET-AG1 | xe-0/0/4 | 1423242066 | 3 | 5041097044 | 516 |
| 2026-06-01 | L06 | PAR-AG1 | xe-0/0/0 | 5041097044 | 17 | 1423242066 | 138 |
| 2026-06-01 | L07 | PAR-AG1 | ge-0/0/5 | 535883555 | 0 | 1840788065 | 192 |
| 2026-06-01 | L07 | BRK-SW1 | sfp1 | 1840788065 | 2 | 535883555 | 62 |
| 2026-06-01 | L08 | ROC-CR2 | ge-0/1/3 | 859526427 | 4 | 3016024762 | 318 |
| 2026-06-01 | L08 | EUC-SW1 | sfp1 | 3016024762 | 11 | 859526427 | 75 |
| 2026-06-01 | L09 | ROC-CR2 | ge-0/1/4 | 1023853523 | 0 | 3766016871 | 376 |
| 2026-06-01 | L09 | GAR-AG1 | ge-0/0/0 | 3766016871 | 6 | 1023853523 | 103 |
| 2026-06-01 | L10 | GAR-AG1 | ge-0/0/3 | 697147671 | 1 | 2574728203 | 282 |
| 2026-06-01 | L10 | BED-SW1 | sfp1 | 2574728203 | 5 | 697147671 | 69 |
| 2026-06-01 | L11 | BED-SW1 | ge-0/0/4 | 248598652 | 367 | 934773201 | 116 |
| 2026-06-01 | L11 | SOL-SW1 | ge-0/0/1 | 934773201 | 1292 | 248598652 | 18 |
| 2026-06-01 | L12 | PAR-AG1 | ge-0/0/6 | 43398360 | 0 | 13423821 | 1 |
| 2026-06-01 | L12 | GAR-AG1 | ge-0/0/4 | 13423821 | 0 | 43398360 | 8 |
| 2026-06-02 | L01 | ROC-CR1 | xe-0/0/0 | 22797156062 | 36 | 10205714560 | 1012 |
| 2026-06-02 | L02 | ROC-CR2 | xe-0/0/0 | 1890891567 | 2 | 1109443398 | 108 |
| 2026-06-02 | L03 | ROC-CR2 | ge-0/1/0 | 3700233408 | 7 | 1331925355 | 152 |
| 2026-06-02 | L04 | ROC-CR1 | xe-0/0/2 | 4264751510 | 9 | 11358839877 | 1142 |
| 2026-06-02 | L04 | DET-AG1 | xe-0/0/0 | 11358839877 | 18 | 4264751510 | 389 |
| 2026-06-02 | L05 | DET-AG1 | xe-0/0/3 | 1001229954 | 2 | 3540476774 | 376 |
| 2026-06-02 | L05 | LKW-SW1 | sfp1 | 3540476774 | 9 | 1001229954 | 113 |
| 2026-06-02 | L06 | DET-AG1 | xe-0/0/4 | 1467529163 | 4 | 5129734958 | 502 |
| 2026-06-02 | L06 | PAR-AG1 | xe-0/0/0 | 5129734958 | 9 | 1467529163 | 132 |
| 2026-06-02 | L07 | PAR-AG1 | ge-0/0/5 | 550662048 | 2 | 1906680851 | 156 |
| 2026-06-02 | L07 | BRK-SW1 | sfp1 | 1906680851 | 9 | 550662048 | 51 |
| 2026-06-02 | L08 | ROC-CR2 | ge-0/1/3 | 896942983 | 2 | 3224637592 | 327 |
| 2026-06-02 | L08 | EUC-SW1 | sfp1 | 3224637592 | 6 | 896942983 | 107 |
| 2026-06-02 | L09 | ROC-CR2 | ge-0/1/4 | 1072965246 | 5 | 3891055973 | 384 |
| 2026-06-02 | L09 | GAR-AG1 | ge-0/0/0 | 3891055973 | 7 | 1072965246 | 84 |
| 2026-06-02 | L10 | GAR-AG1 | ge-0/0/3 | 724216556 | 0 | 2661509672 | 281 |
| 2026-06-02 | L10 | BED-SW1 | sfp1 | 2661509672 | 6 | 724216556 | 79 |
| 2026-06-02 | L11 | BED-SW1 | ge-0/0/4 | 249989822 | 373 | 954390586 | 66 |
| 2026-06-02 | L11 | SOL-SW1 | ge-0/0/1 | 954390586 | 1395 | 249989822 | 25 |
| 2026-06-02 | L12 | PAR-AG1 | ge-0/0/6 | 43996925 | 0 | 13396992 | 1 |
| 2026-06-02 | L12 | GAR-AG1 | ge-0/0/4 | 13396992 | 0 | 43996925 | 5 |
| 2026-06-03 | L01 | ROC-CR1 | xe-0/0/0 | 22306495061 | 54 | 9895960988 | 935 |
| 2026-06-03 | L02 | ROC-CR2 | xe-0/0/0 | 1868455893 | 3 | 1086544909 | 118 |
| 2026-06-03 | L03 | ROC-CR2 | ge-0/1/0 | 3573095720 | 3 | 1276665413 | 127 |
| 2026-06-03 | L04 | ROC-CR1 | xe-0/0/2 | 4034493541 | 7 | 10967297717 | 1092 |
| 2026-06-03 | L04 | DET-AG1 | xe-0/0/0 | 10967297717 | 14 | 4034493541 | 414 |
| 2026-06-03 | L05 | DET-AG1 | xe-0/0/3 | 966554311 | 1 | 3381364833 | 313 |
| 2026-06-03 | L05 | LKW-SW1 | sfp1 | 3381364833 | 9 | 966554311 | 86 |
| 2026-06-03 | L06 | DET-AG1 | xe-0/0/4 | 1384937148 | 4 | 4941894644 | 501 |
| 2026-06-03 | L06 | PAR-AG1 | xe-0/0/0 | 4941894644 | 11 | 1384937148 | 132 |
| 2026-06-03 | L07 | PAR-AG1 | ge-0/0/5 | 532823415 | 1 | 1824318658 | 182 |
| 2026-06-03 | L07 | BRK-SW1 | sfp1 | 1824318658 | 7 | 532823415 | 44 |
| 2026-06-03 | L08 | ROC-CR2 | ge-0/1/3 | 849385631 | 0 | 3100509987 | 314 |
| 2026-06-03 | L08 | EUC-SW1 | sfp1 | 3100509987 | 3 | 849385631 | 80 |
| 2026-06-03 | L09 | ROC-CR2 | ge-0/1/4 | 1038112337 | 3 | 3819012633 | 408 |
| 2026-06-03 | L09 | GAR-AG1 | ge-0/0/0 | 3819012633 | 6 | 1038112337 | 107 |
| 2026-06-03 | L10 | GAR-AG1 | ge-0/0/3 | 705301284 | 1 | 2623008053 | 247 |
| 2026-06-03 | L10 | BED-SW1 | sfp1 | 2623008053 | 8 | 705301284 | 68 |

… (571 more rows in the original file)

## link\_register.xlsx

[Open the file](inputs/link_register.xlsx) · Excel workbook, 13 KB

**Sheet: Links**

| Erieside Broadband - link register, as of July 1, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Link ID | Link | Type | Near device | Near interface | Far device | Far interface | Downstream is (near interface) | Usable down Mbps | Usable up Mbps | Rated modulation | Design RSL dBm | Path miles | In service | Notes |
| L01 | Transit A (Great Lakes Carrier) | IP transit, 10G port | ROC-CR1 | xe-0/0/0 | carrier |   | in | 10000 | 10000 |   |   |   | 2021-12 | Primary default route, local-pref 200 |
| L02 | Transit B (Tri-Rivers IP) | IP transit, 10G port | ROC-CR2 | xe-0/0/0 | carrier |   | in | 10000 | 10000 |   |   |   | 2024-04 | local-pref 100, takes customer routes of Tri-Rivers only |
| L03 | Peering exchange port | Exchange port, 1G | ROC-CR2 | ge-0/1/0 | exchange |   | in | 1000 | 1000 |   |   |   | 2022-08 | Video and CDN peers |
| L04 | ROC-DET | Dark fiber, 10G | ROC-CR1 | xe-0/0/2 | DET-AG1 | xe-0/0/0 | out | 10000 | 10000 |   |   | 4.1 | 2020-06 | Lease to 2030 |
| L05 | DET-LKW | 80 GHz licensed, 500 MHz | DET-AG1 | xe-0/0/3 | LKW-SW1 | sfp1 | out | 2000 | 2000 | 64QAM | -42 | 2.4 | 2023-05 | Rain region: fades to QPSK in heavy rain, normal |
| L06 | DET-PAR | 11 GHz licensed, 80 MHz, 2+0 XPIC | DET-AG1 | xe-0/0/4 | PAR-AG1 | xe-0/0/0 | out | 1100 | 1100 | 256QAM | -41 | 6 | 2021-09 | Only normal path for PAR and BRK |
| L07 | PAR-BRK | 18 GHz licensed, 80 MHz, 1+0 | PAR-AG1 | ge-0/0/5 | BRK-SW1 | sfp1 | out | 700 | 700 | 1024QAM | -39 | 4.8 | 2023-10 |   |
| L08 | ROC-EUC | 11 GHz licensed, 80 MHz, 2+0 XPIC | ROC-CR2 | ge-0/1/3 | EUC-SW1 | sfp1 | out | 950 | 950 | 128QAM | -46 | 10.3 | 2022-03 | Long path, 128QAM is the licensed rate |
| L09 | ROC-GAR | Leased wave, 1G | ROC-CR2 | ge-0/1/4 | GAR-AG1 | ge-0/0/0 | out | 1000 | 1000 |   |   | 7.2 | 2021-04 | Carrier circuit 81/KFGS/204417; 10G available on same route |
| L10 | GAR-BED | 18 GHz licensed, 80 MHz, 1+0 | GAR-AG1 | ge-0/0/3 | BED-SW1 | sfp1 | out | 700 | 700 | 1024QAM | -40 | 5.1 | 2022-11 | Switch port shapes to radio rate (bandwidth notification on) |
| L11 | BED-SOL | 5 GHz unlicensed PtP, 80 MHz, TDD 75/25 | BED-SW1 | ge-0/0/4 | SOL-SW1 | ge-0/0/1 | out | 300 | 100 | 256QAM | -52 | 6.4 | 2020-10 |   |
| L12 | PAR-GAR (ring) | 11 GHz licensed, 80 MHz, 1+0 | PAR-AG1 | ge-0/0/6 | GAR-AG1 | ge-0/0/4 | n/a | 550 | 550 | 256QAM | -42 | 6.3 | 2024-06 | Backup path, OSPF cost 500. Carries hellos only unless L06 or L09 is down |

**Sheet: Sites**

| Sites and normal path to the core |   |   |   |   |
|---|---|---|---|---|
| Site | Location | Role | Links on path to ROC | Active subscribers Jun 30 |
| ROC | Rockwell Ave POP, Cleveland | Core, servers, upstreams | - | 455 |
| DET | Detroit Ave rooftop, Cleveland | Aggregation | L04 | 148 |
| LKW | Lakewood rooftop | Access | L05, L04 | 236 |
| PAR | Parma water tank | Aggregation | L06, L04 | 208 |
| BRK | Brook Park rooftop | Access | L07, L06, L04 | 112 |
| EUC | Euclid water tank | Access | L08 | 205 |
| GAR | Garfield Heights tower | Aggregation | L09 | 77 |
| BED | Bedford tower | Access | L10, L09 | 108 |
| SOL | Solon warehouse | Access; spares store and off-site backup NAS | L11, L10, L09 | 51 |

**Sheet: Transit**

| Transit contract terms |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Link ID | Carrier | Account | Commit Mbps | Commit price \$/Mbps/month | Overage price \$/Mbps/month | Billing basis | Term ends |
| L01 | Great Lakes Carrier | GLC-30718 | 3000 | 0.48 | 0.7 | 95th percentile of 5-minute samples, calendar month, higher of in or out | 2026-11-30 |
| L02 | Tri-Rivers IP | TR-11962 | 1500 | 0.55 | 0.8 | 95th percentile of 5-minute samples, calendar month, higher of in or out | 2027-03-31 |

**Sheet: P95 history**

| Monthly 95th percentile by link, Mbps (June 2026 to be added) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Link ID | Link | Direction | Jul 2025 | Aug 2025 | Sep 2025 | Oct 2025 | Nov 2025 | Dec 2025 | Jan 2026 | Feb 2026 | Mar 2026 | Apr 2026 | May 2026 |
| L01 | Transit A (Great Lakes Carrier) | down | 2619.3 | 2728.8 | 2781.7 | 2862.3 | 2948.8 | 3026.7 | 3130.9 | 3187.8 | 3226.8 | 3293.1 | 3387.1 |
| L01 | Transit A (Great Lakes Carrier) | up | 344.9 | 347.6 | 355.1 | 370 | 386.6 | 392.5 | 408.4 | 412.5 | 425.1 | 441.6 | 443 |
| L02 | Transit B (Tri-Rivers IP) | down | 222.6 | 231.2 | 237.8 | 240.1 | 247.5 | 257.9 | 268.1 | 258 | 261.3 | 268.8 | 284.3 |
| L02 | Transit B (Tri-Rivers IP) | up | 37.8 | 39.8 | 41.1 | 41.6 | 42.9 | 44.3 | 45.7 | 44 | 44.5 | 45.6 | 47.9 |
| L03 | Peering exchange port | down | 428.7 | 443.7 | 454.1 | 460.2 | 475.1 | 496.6 | 507.7 | 509.1 | 526.8 | 529.3 | 548.5 |
| L03 | Peering exchange port | up | 45.2 | 46.1 | 48.2 | 47.8 | 50.6 | 51.9 | 52 | 53.7 | 54 | 54.8 | 57 |
| L04 | ROC-DET | down | 1358.2 | 1432.9 | 1455.1 | 1516.3 | 1544.2 | 1615.6 | 1645.8 | 1689.5 | 1709.4 | 1751.7 | 1793.4 |
| L04 | ROC-DET | up | 146.9 | 158.8 | 157.4 | 168.6 | 168.3 | 181 | 180.1 | 187.8 | 187.7 | 195.3 | 202 |
| L05 | DET-LKW | down | 479.9 | 493.1 | 516.5 | 528.5 | 539.3 | 558.6 | 567.9 | 575.1 | 581.7 | 604.9 | 606.4 |
| L05 | DET-LKW | up | 40.5 | 44.1 | 44.8 | 45.7 | 48.3 | 48.9 | 50.1 | 49.1 | 51.1 | 53.5 | 53.6 |
| L06 | DET-PAR | down | 601.2 | 625.5 | 652.1 | 674 | 690.8 | 724.7 | 750.3 | 769 | 787.5 | 806.7 | 823.8 |
| L06 | DET-PAR | up | 52.6 | 55.2 | 56.5 | 59.7 | 61.7 | 64.1 | 64.9 | 67.2 | 68.8 | 70.9 | 72.9 |
| L07 | PAR-BRK | down | 217.4 | 226.6 | 234.9 | 241.4 | 247.2 | 258.4 | 266.1 | 268.1 | 276.6 | 285.4 | 287.6 |
| L07 | PAR-BRK | up | 19.5 | 20.3 | 21.1 | 21.5 | 21.7 | 22.9 | 23.3 | 23.6 | 25.2 | 25.6 | 25.6 |
| L08 | ROC-EUC | down | 384.3 | 395.8 | 412.7 | 428.9 | 446.2 | 465.4 | 480.1 | 489.4 | 498.5 | 518.9 | 525.7 |
| L08 | ROC-EUC | up | 34.1 | 35.2 | 36.6 | 37.5 | 39 | 41.7 | 42.8 | 44.1 | 44 | 46.9 | 47.6 |
| L09 | ROC-GAR | down | 569.3 | 580.4 | 596.8 | 605.1 | 613.8 | 635.7 | 641.9 | 652.4 | 658.3 | 674.1 | 683.1 |
| L09 | ROC-GAR | up | 45.2 | 46.1 | 47.6 | 48.2 | 48.1 | 50 | 51.1 | 51.7 | 51.8 | 54.1 | 53.7 |
| L10 | GAR-BED | down | 422.4 | 430 | 439 | 441.3 | 444.5 | 459.3 | 461.4 | 466.9 | 470.8 | 477.6 | 484.2 |
| L10 | GAR-BED | up | 32.2 | 32.5 | 34 | 33.7 | 33.9 | 36.1 | 35.7 | 37.1 | 36.7 | 36.9 | 37.6 |
| L11 | BED-SOL | down | 182.6 | 188.5 | 188.8 | 189.4 | 191.2 | 196 | 196 | 198.7 | 201.2 | 202.2 | 206.2 |
| L11 | BED-SOL | up | 11.8 | 12.5 | 12.6 | 12.1 | 12.3 | 12.8 | 13 | 13.1 | 13.1 | 13.2 | 13.6 |
| L12 | PAR-GAR (ring) | PAR to GAR | 1.5 | 1.3 | 1.3 | 1.1 | 1.6 | 1.3 | 1.3 | 1.4 | 1.4 | 1.4 | 1.2 |
| L12 | PAR-GAR (ring) | GAR to PAR | 1.5 | 1.3 | 1.4 | 1.1 | 1.6 | 1.3 | 1.3 | 1.3 | 1.4 | 1.4 | 1.2 |

**Sheet: Signed orders**

| Signed, not yet in service - Liam Santos, Sales, July 2, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Order | Customer | Site | Class | Units | Contracted rate Mbps | In-service date |
| SO-2279 | Gordon Square Print Works | DET | Business |   | 100 | 2026-07-20 |
| SO-2288 | Columbus Road Townhomes | BED | Residential | 22 |   | 2026-08-03 |
| SO-2284 | State Road Commons | PAR | Residential | 28 |   | 2026-08-17 |
| SO-2291 | Turney Road Apartments (bulk contract) | GAR | Residential | 62 |   | 2026-09-01 |
| SO-2297 | Lakeland Tool &amp; Die | EUC | Business |   | 200 | 2026-10-05 |
| SO-2301 | Clifton Court | LKW | Residential | 34 |   | 2026-11-02 |

## probe\_hourly\_2026-06.csv

[Open the file](inputs/probe_hourly_2026-06.csv) · CSV table, 217 KB

| hour\_start | site | probes\_sent | rtt\_avg\_ms | rtt\_max\_ms | loss\_pct |
|---|---|---|---|---|---|
| 2026-06-01 00:00 | DET | 3600 | 0.7 | 2.6 | 0.01 |
| 2026-06-01 00:00 | LKW | 3600 | 1.1 | 3.8 | 0.0 |
| 2026-06-01 00:00 | PAR | 3600 | 1.6 | 5.0 | 0.0 |
| 2026-06-01 00:00 | BRK | 3600 | 2.5 | 8.1 | 0.0 |
| 2026-06-01 00:00 | EUC | 3600 | 1.3 | 3.9 | 0.0 |
| 2026-06-01 00:00 | GAR | 3600 | 0.9 | 2.0 | 0.0 |
| 2026-06-01 00:00 | BED | 3600 | 1.8 | 4.9 | 0.0 |
| 2026-06-01 00:00 | SOL | 3600 | 5.6 | 11.7 | 0.0 |
| 2026-06-01 01:00 | DET | 3600 | 0.7 | 1.3 | 0.0 |
| 2026-06-01 01:00 | LKW | 3600 | 1.1 | 5.3 | 0.0 |
| 2026-06-01 01:00 | PAR | 3600 | 1.6 | 4.6 | 0.0 |
| 2026-06-01 01:00 | BRK | 3600 | 2.5 | 7.0 | 0.03 |
| 2026-06-01 01:00 | EUC | 3600 | 1.3 | 4.1 | 0.0 |
| 2026-06-01 01:00 | GAR | 3600 | 0.9 | 2.2 | 0.0 |
| 2026-06-01 01:00 | BED | 3600 | 1.7 | 6.8 | 0.0 |
| 2026-06-01 01:00 | SOL | 3600 | 5.5 | 16.1 | 0.0 |
| 2026-06-01 02:00 | DET | 3600 | 0.7 | 2.8 | 0.0 |
| 2026-06-01 02:00 | LKW | 3600 | 1.1 | 2.6 | 0.0 |
| 2026-06-01 02:00 | PAR | 3600 | 1.6 | 5.1 | 0.0 |
| 2026-06-01 02:00 | BRK | 3600 | 2.4 | 9.3 | 0.0 |
| 2026-06-01 02:00 | EUC | 3600 | 1.3 | 6.1 | 0.03 |
| 2026-06-01 02:00 | GAR | 3600 | 0.9 | 5.4 | 0.01 |
| 2026-06-01 02:00 | BED | 3600 | 1.8 | 6.8 | 0.01 |
| 2026-06-01 02:00 | SOL | 3600 | 5.6 | 13.3 | 0.0 |
| 2026-06-01 03:00 | DET | 3600 | 0.7 | 3.5 | 0.0 |
| 2026-06-01 03:00 | LKW | 3600 | 1.1 | 4.2 | 0.0 |
| 2026-06-01 03:00 | PAR | 3600 | 1.7 | 4.4 | 0.0 |
| 2026-06-01 03:00 | BRK | 3600 | 2.5 | 10.3 | 0.0 |
| 2026-06-01 03:00 | EUC | 3600 | 1.3 | 5.3 | 0.0 |
| 2026-06-01 03:00 | GAR | 3600 | 0.9 | 5.4 | 0.03 |
| 2026-06-01 03:00 | BED | 3600 | 1.8 | 5.3 | 0.01 |
| 2026-06-01 03:00 | SOL | 3600 | 5.3 | 15.9 | 0.01 |
| 2026-06-01 04:00 | DET | 3600 | 0.7 | 2.1 | 0.0 |
| 2026-06-01 04:00 | LKW | 3600 | 1.1 | 5.3 | 0.03 |
| 2026-06-01 04:00 | PAR | 3600 | 1.6 | 7.1 | 0.03 |
| 2026-06-01 04:00 | BRK | 3600 | 2.3 | 5.6 | 0.0 |
| 2026-06-01 04:00 | EUC | 3600 | 1.4 | 3.0 | 0.01 |
| 2026-06-01 04:00 | GAR | 3600 | 0.9 | 2.7 | 0.03 |
| 2026-06-01 04:00 | BED | 3600 | 1.9 | 5.7 | 0.0 |
| 2026-06-01 04:00 | SOL | 3600 | 6.0 | 19.1 | 0.0 |
| 2026-06-01 05:00 | DET | 3600 | 0.7 | 2.0 | 0.0 |
| 2026-06-01 05:00 | LKW | 3600 | 1.1 | 4.0 | 0.01 |
| 2026-06-01 05:00 | PAR | 3600 | 1.6 | 4.7 | 0.0 |
| 2026-06-01 05:00 | BRK | 3600 | 2.5 | 7.4 | 0.0 |
| 2026-06-01 05:00 | EUC | 3600 | 1.3 | 4.6 | 0.0 |
| 2026-06-01 05:00 | GAR | 3600 | 0.8 | 4.6 | 0.0 |
| 2026-06-01 05:00 | BED | 3600 | 1.8 | 6.2 | 0.0 |
| 2026-06-01 05:00 | SOL | 3600 | 5.7 | 12.5 | 0.0 |
| 2026-06-01 06:00 | DET | 3600 | 0.7 | 4.6 | 0.0 |
| 2026-06-01 06:00 | LKW | 3600 | 1.1 | 3.6 | 0.03 |
| 2026-06-01 06:00 | PAR | 3600 | 1.6 | 5.6 | 0.0 |
| 2026-06-01 06:00 | BRK | 3600 | 2.4 | 6.9 | 0.0 |
| 2026-06-01 06:00 | EUC | 3600 | 1.3 | 6.8 | 0.0 |
| 2026-06-01 06:00 | GAR | 3600 | 0.9 | 3.8 | 0.03 |
| 2026-06-01 06:00 | BED | 3600 | 1.9 | 5.7 | 0.03 |
| 2026-06-01 06:00 | SOL | 3600 | 5.7 | 12.1 | 0.0 |
| 2026-06-01 07:00 | DET | 3600 | 0.7 | 3.0 | 0.03 |
| 2026-06-01 07:00 | LKW | 3600 | 1.1 | 3.9 | 0.01 |
| 2026-06-01 07:00 | PAR | 3600 | 1.6 | 5.6 | 0.0 |

… (5,701 more rows in the original file)

## radio\_daily\_2026-06.csv

[Open the file](inputs/radio_daily_2026-06.csv) · CSV table, 12 KB

| date | link\_id | link | design\_rsl\_dbm | rsl\_avg\_dbm | rsl\_min\_dbm | busy\_hour\_modulation | busy\_hour\_capacity\_down\_mbps | lowest\_modulation |
|---|---|---|---|---|---|---|---|---|
| 2026-06-01 | L05 | DET-LKW | -42 | -41.9 | -43.2 | 64QAM | 2000 | 64QAM |
| 2026-06-01 | L06 | DET-PAR | -41 | -41.5 | -43.5 | 256QAM | 1100 | 256QAM |
| 2026-06-01 | L07 | PAR-BRK | -39 | -39.6 | -40.7 | 1024QAM | 700 | 1024QAM |
| 2026-06-01 | L08 | ROC-EUC | -46 | -46.4 | -48.2 | 128QAM | 950 | 128QAM |
| 2026-06-01 | L10 | GAR-BED | -40 | -40.9 | -42.0 | 1024QAM | 700 | 1024QAM |
| 2026-06-01 | L11 | BED-SOL | -52 | -53.0 | -53.9 | 256QAM | 300 | 256QAM |
| 2026-06-01 | L12 | PAR-GAR (ring) | -42 | -42.4 | -43.6 | 256QAM | 550 | 256QAM |
| 2026-06-02 | L05 | DET-LKW | -42 | -42.7 | -44.3 | 64QAM | 2000 | 64QAM |
| 2026-06-02 | L06 | DET-PAR | -41 | -41.6 | -42.4 | 256QAM | 1100 | 256QAM |
| 2026-06-02 | L07 | PAR-BRK | -39 | -40.7 | -41.8 | 1024QAM | 700 | 1024QAM |
| 2026-06-02 | L08 | ROC-EUC | -46 | -46.3 | -48.1 | 128QAM | 950 | 128QAM |
| 2026-06-02 | L10 | GAR-BED | -40 | -41.2 | -42.4 | 1024QAM | 700 | 1024QAM |
| 2026-06-02 | L11 | BED-SOL | -52 | -53.2 | -54.5 | 256QAM | 300 | 64QAM |
| 2026-06-02 | L12 | PAR-GAR (ring) | -42 | -42.8 | -43.7 | 256QAM | 550 | 256QAM |
| 2026-06-03 | L05 | DET-LKW | -42 | -43.0 | -52.7 | 64QAM | 2000 | 16QAM |
| 2026-06-03 | L06 | DET-PAR | -41 | -41.6 | -45.2 | 256QAM | 1100 | 256QAM |
| 2026-06-03 | L07 | PAR-BRK | -39 | -39.5 | -42.7 | 1024QAM | 700 | 1024QAM |
| 2026-06-03 | L08 | ROC-EUC | -46 | -47.0 | -50.1 | 128QAM | 950 | 128QAM |
| 2026-06-03 | L10 | GAR-BED | -40 | -41.2 | -44.9 | 1024QAM | 700 | 1024QAM |
| 2026-06-03 | L11 | BED-SOL | -52 | -52.7 | -54.5 | 256QAM | 300 | 64QAM |
| 2026-06-03 | L12 | PAR-GAR (ring) | -42 | -43.1 | -45.9 | 256QAM | 550 | 256QAM |
| 2026-06-04 | L05 | DET-LKW | -42 | -42.4 | -43.9 | 64QAM | 2000 | 64QAM |
| 2026-06-04 | L06 | DET-PAR | -41 | -42.1 | -44.0 | 256QAM | 1100 | 256QAM |
| 2026-06-04 | L07 | PAR-BRK | -39 | -38.7 | -40.3 | 1024QAM | 700 | 1024QAM |
| 2026-06-04 | L08 | ROC-EUC | -46 | -46.5 | -48.3 | 128QAM | 950 | 128QAM |
| 2026-06-04 | L10 | GAR-BED | -40 | -40.7 | -41.8 | 1024QAM | 700 | 1024QAM |
| 2026-06-04 | L11 | BED-SOL | -52 | -52.8 | -54.7 | 256QAM | 300 | 256QAM |
| 2026-06-04 | L12 | PAR-GAR (ring) | -42 | -42.4 | -44.2 | 256QAM | 550 | 256QAM |
| 2026-06-05 | L05 | DET-LKW | -42 | -42.7 | -44.1 | 64QAM | 2000 | 64QAM |
| 2026-06-05 | L06 | DET-PAR | -41 | -41.3 | -43.3 | 256QAM | 1100 | 256QAM |
| 2026-06-05 | L07 | PAR-BRK | -39 | -40.4 | -42.1 | 1024QAM | 700 | 1024QAM |
| 2026-06-05 | L08 | ROC-EUC | -46 | -47.0 | -48.4 | 128QAM | 950 | 128QAM |
| 2026-06-05 | L10 | GAR-BED | -40 | -40.7 | -41.7 | 1024QAM | 700 | 1024QAM |
| 2026-06-05 | L11 | BED-SOL | -52 | -51.8 | -53.3 | 256QAM | 300 | 256QAM |
| 2026-06-05 | L12 | PAR-GAR (ring) | -42 | -42.9 | -44.9 | 256QAM | 550 | 256QAM |
| 2026-06-06 | L05 | DET-LKW | -42 | -42.3 | -43.5 | 64QAM | 2000 | 64QAM |
| 2026-06-06 | L06 | DET-PAR | -41 | -42.1 | -43.3 | 256QAM | 1100 | 256QAM |
| 2026-06-06 | L07 | PAR-BRK | -39 | -39.3 | -40.4 | 1024QAM | 700 | 1024QAM |
| 2026-06-06 | L08 | ROC-EUC | -46 | -45.9 | -46.8 | 128QAM | 950 | 128QAM |
| 2026-06-06 | L10 | GAR-BED | -40 | -40.4 | -42.3 | 1024QAM | 700 | 1024QAM |
| 2026-06-06 | L11 | BED-SOL | -52 | -52.7 | -54.0 | 256QAM | 300 | 256QAM |
| 2026-06-06 | L12 | PAR-GAR (ring) | -42 | -42.3 | -43.4 | 256QAM | 550 | 256QAM |
| 2026-06-07 | L05 | DET-LKW | -42 | -42.4 | -43.3 | 64QAM | 2000 | 64QAM |
| 2026-06-07 | L06 | DET-PAR | -41 | -41.8 | -43.7 | 256QAM | 1100 | 256QAM |
| 2026-06-07 | L07 | PAR-BRK | -39 | -39.8 | -41.3 | 1024QAM | 700 | 1024QAM |
| 2026-06-07 | L08 | ROC-EUC | -46 | -45.9 | -47.2 | 128QAM | 950 | 128QAM |
| 2026-06-07 | L10 | GAR-BED | -40 | -41.5 | -43.4 | 1024QAM | 700 | 1024QAM |
| 2026-06-07 | L11 | BED-SOL | -52 | -52.0 | -53.2 | 256QAM | 300 | 256QAM |
| 2026-06-07 | L12 | PAR-GAR (ring) | -42 | -42.2 | -43.5 | 256QAM | 550 | 256QAM |
| 2026-06-08 | L05 | DET-LKW | -42 | -42.5 | -43.5 | 64QAM | 2000 | 64QAM |
| 2026-06-08 | L06 | DET-PAR | -41 | -42.2 | -43.2 | 256QAM | 1100 | 256QAM |
| 2026-06-08 | L07 | PAR-BRK | -39 | -39.6 | -40.8 | 1024QAM | 700 | 1024QAM |
| 2026-06-08 | L08 | ROC-EUC | -46 | -46.5 | -47.9 | 128QAM | 950 | 128QAM |
| 2026-06-08 | L10 | GAR-BED | -40 | -40.5 | -42.2 | 1024QAM | 700 | 1024QAM |
| 2026-06-08 | L11 | BED-SOL | -52 | -52.1 | -53.1 | 256QAM | 300 | 256QAM |
| 2026-06-08 | L12 | PAR-GAR (ring) | -42 | -42.4 | -43.9 | 256QAM | 550 | 256QAM |
| 2026-06-09 | L05 | DET-LKW | -42 | -42.7 | -44.1 | 64QAM | 2000 | 64QAM |
| 2026-06-09 | L06 | DET-PAR | -41 | -42.7 | -44.4 | 256QAM | 1100 | 256QAM |
| 2026-06-09 | L07 | PAR-BRK | -39 | -39.7 | -41.5 | 1024QAM | 700 | 1024QAM |

… (151 more rows in the original file)

## top\_talkers\_busy\_hours\_2026-06.csv

[Open the file](inputs/top_talkers_busy_hours_2026-06.csv) · CSV table, 4 KB

| link\_id | window | rank | source | destination | port | avg\_down\_mbps | pct\_of\_link\_traffic |
|---|---|---|---|---|---|---|---|
| L05 | 19:00-23:00 daily | 1 | AS2906 Netflix | LKW subscribers | 443 | 128.9 | 21.8 |
| L05 | 19:00-23:00 daily | 2 | AS15169 Google / YouTube | LKW subscribers | 443 | 124.2 | 21.0 |
| L05 | 19:00-23:00 daily | 3 | AS16509 Amazon | LKW subscribers | 443 | 66.2 | 11.2 |
| L05 | 19:00-23:00 daily | 4 | AS20940 Akamai | LKW subscribers | 443 | 46.9 | 7.9 |
| L05 | 19:00-23:00 daily | 5 | AS32934 Meta | LKW subscribers | 443 | 37.6 | 6.4 |
| L05 | 19:00-23:00 daily | 6 | AS54113 Fastly | LKW subscribers | 443 | 34.1 | 5.8 |
| L05 | 19:00-23:00 daily | 7 | AS13335 Cloudflare | LKW subscribers | 443 | 27.1 | 4.6 |
| L05 | 19:00-23:00 daily | 8 | AS8075 Microsoft | LKW subscribers | 443 | 22.1 | 3.7 |
| L05 | 19:00-23:00 daily |   | All other |   |   | 104.5 | 17.7 |
| L06 | 19:00-23:00 daily | 1 | AS2906 Netflix | PAR, BRK subscribers | 443 | 192.9 | 23.9 |
| L06 | 19:00-23:00 daily | 2 | AS15169 Google / YouTube | PAR, BRK subscribers | 443 | 173.9 | 21.5 |
| L06 | 19:00-23:00 daily | 3 | AS16509 Amazon | PAR, BRK subscribers | 443 | 93.7 | 11.6 |
| L06 | 19:00-23:00 daily | 4 | AS20940 Akamai | PAR, BRK subscribers | 443 | 70.4 | 8.7 |
| L06 | 19:00-23:00 daily | 5 | AS32934 Meta | PAR, BRK subscribers | 443 | 61.8 | 7.7 |
| L06 | 19:00-23:00 daily | 6 | AS54113 Fastly | PAR, BRK subscribers | 443 | 42.9 | 5.3 |
| L06 | 19:00-23:00 daily | 7 | AS13335 Cloudflare | PAR, BRK subscribers | 443 | 36.9 | 4.6 |
| L06 | 19:00-23:00 daily | 8 | AS8075 Microsoft | PAR, BRK subscribers | 443 | 26.9 | 3.3 |
| L06 | 19:00-23:00 daily |   | All other |   |   | 108.4 | 13.4 |
| L08 | 19:00-23:00 daily | 1 | AS2906 Netflix | EUC subscribers | 443 | 113.4 | 21.8 |
| L08 | 19:00-23:00 daily | 2 | AS15169 Google / YouTube | EUC subscribers | 443 | 111.2 | 21.4 |
| L08 | 19:00-23:00 daily | 3 | AS16509 Amazon | EUC subscribers | 443 | 57.2 | 11.0 |
| L08 | 19:00-23:00 daily | 4 | AS20940 Akamai | EUC subscribers | 443 | 41.6 | 8.0 |
| L08 | 19:00-23:00 daily | 5 | AS32934 Meta | EUC subscribers | 443 | 39.0 | 7.5 |
| L08 | 19:00-23:00 daily | 6 | AS54113 Fastly | EUC subscribers | 443 | 30.6 | 5.9 |
| L08 | 19:00-23:00 daily | 7 | AS13335 Cloudflare | EUC subscribers | 443 | 24.1 | 4.6 |
| L08 | 19:00-23:00 daily | 8 | AS8075 Microsoft | EUC subscribers | 443 | 17.7 | 3.4 |
| L08 | 19:00-23:00 daily |   | All other |   |   | 85.0 | 16.4 |
| L09 | 19:00-23:00 daily | 1 | AS2906 Netflix | GAR, BED, SOL subscribers | 443 | 142.2 | 21.5 |
| L09 | 19:00-23:00 daily | 2 | AS15169 Google / YouTube | GAR, BED, SOL subscribers | 443 | 121.8 | 18.4 |
| L09 | 19:00-23:00 daily | 3 | 10.20.0.15 ROC-BKP1 | 10.80.0.10 SOL-NAS1 | tcp/873 rsync | 67.6 | 10.2 |
| L09 | 19:00-23:00 daily | 4 | AS16509 Amazon | GAR, BED, SOL subscribers | 443 | 64.0 | 9.7 |
| L09 | 19:00-23:00 daily | 5 | AS20940 Akamai | GAR, BED, SOL subscribers | 443 | 50.3 | 7.6 |
| L09 | 19:00-23:00 daily | 6 | AS32934 Meta | GAR, BED, SOL subscribers | 443 | 43.4 | 6.6 |
| L09 | 19:00-23:00 daily | 7 | AS54113 Fastly | GAR, BED, SOL subscribers | 443 | 31.5 | 4.8 |
| L09 | 19:00-23:00 daily | 8 | AS13335 Cloudflare | GAR, BED, SOL subscribers | 443 | 29.1 | 4.4 |
| L09 | 19:00-23:00 daily | 9 | AS8075 Microsoft | GAR, BED, SOL subscribers | 443 | 23.8 | 3.6 |
| L09 | 19:00-23:00 daily |   | All other |   |   | 87.3 | 13.2 |
| L10 | 19:00-23:00 daily | 1 | AS2906 Netflix | BED, SOL subscribers | 443 | 93.2 | 20.0 |
| L10 | 19:00-23:00 daily | 2 | AS15169 Google / YouTube | BED, SOL subscribers | 443 | 88.8 | 19.0 |
| L10 | 19:00-23:00 daily | 3 | 10.20.0.15 ROC-BKP1 | 10.80.0.10 SOL-NAS1 | tcp/873 rsync | 67.6 | 14.5 |
| L10 | 19:00-23:00 daily | 4 | AS16509 Amazon | BED, SOL subscribers | 443 | 49.3 | 10.6 |
| L10 | 19:00-23:00 daily | 5 | AS20940 Akamai | BED, SOL subscribers | 443 | 34.9 | 7.5 |
| L10 | 19:00-23:00 daily | 6 | AS32934 Meta | BED, SOL subscribers | 443 | 29.5 | 6.3 |
| L10 | 19:00-23:00 daily | 7 | AS54113 Fastly | BED, SOL subscribers | 443 | 22.3 | 4.8 |
| L10 | 19:00-23:00 daily | 8 | AS13335 Cloudflare | BED, SOL subscribers | 443 | 17.2 | 3.7 |
| L10 | 19:00-23:00 daily | 9 | AS8075 Microsoft | BED, SOL subscribers | 443 | 14.7 | 3.1 |
| L10 | 19:00-23:00 daily |   | All other |   |   | 49.3 | 10.6 |
| L11 | 19:00-23:00 daily | 1 | 10.20.0.15 ROC-BKP1 | 10.80.0.10 SOL-NAS1 | tcp/873 rsync | 67.6 | 34.0 |
| L11 | 19:00-23:00 daily | 2 | AS2906 Netflix | SOL subscribers | 443 | 32.8 | 16.5 |
| L11 | 19:00-23:00 daily | 3 | AS15169 Google / YouTube | SOL subscribers | 443 | 27.8 | 14.0 |
| L11 | 19:00-23:00 daily | 4 | AS16509 Amazon | SOL subscribers | 443 | 14.7 | 7.4 |
| L11 | 19:00-23:00 daily | 5 | AS20940 Akamai | SOL subscribers | 443 | 12.1 | 6.1 |
| L11 | 19:00-23:00 daily | 6 | AS32934 Meta | SOL subscribers | 443 | 10.5 | 5.3 |
| L11 | 19:00-23:00 daily | 7 | AS54113 Fastly | SOL subscribers | 443 | 7.1 | 3.6 |
| L11 | 19:00-23:00 daily | 8 | AS13335 Cloudflare | SOL subscribers | 443 | 6.2 | 3.1 |
| L11 | 19:00-23:00 daily | 9 | AS8075 Microsoft | SOL subscribers | 443 | 4.6 | 2.3 |
| L11 | 19:00-23:00 daily |   | All other |   |   | 15.4 | 7.7 |

## traffic\_5min\_2026-06.csv

[Open the file](inputs/traffic_5min_2026-06.csv) · CSV table, 1.2 MB

| timestamp | L01 ROC-CR1 xe-0/0/0 in\_mbps | L01 ROC-CR1 xe-0/0/0 out\_mbps | L02 ROC-CR2 xe-0/0/0 in\_mbps | L02 ROC-CR2 xe-0/0/0 out\_mbps | L03 ROC-CR2 ge-0/1/0 in\_mbps | L03 ROC-CR2 ge-0/1/0 out\_mbps | L04 ROC-CR1 xe-0/0/2 in\_mbps | L04 ROC-CR1 xe-0/0/2 out\_mbps | L05 DET-AG1 xe-0/0/3 in\_mbps | L05 DET-AG1 xe-0/0/3 out\_mbps | L06 DET-AG1 xe-0/0/4 in\_mbps | L06 DET-AG1 xe-0/0/4 out\_mbps | L07 PAR-AG1 ge-0/0/5 in\_mbps | L07 PAR-AG1 ge-0/0/5 out\_mbps | L08 ROC-CR2 ge-0/1/3 in\_mbps |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-01 00:00 | 1682.2 | 216.8 | 141.1 | 24.0 | 269.9 | 27.8 | 100.5 | 922.5 | 26.3 | 306.6 | 37.4 | 433.3 | 13.3 | 149.9 | 23.4 |
| 2026-06-01 00:05 | 1644.1 | 219.5 | 132.4 | 23.0 | 262.3 | 28.4 | 99.7 | 888.9 | 26.8 | 301.7 | 35.6 | 410.6 | 12.1 | 146.0 | 20.2 |
| 2026-06-01 00:10 | 1612.9 | 213.0 | 133.9 | 23.4 | 256.5 | 27.5 | 96.9 | 874.1 | 28.0 | 305.4 | 34.5 | 401.2 | 11.9 | 144.1 | 21.3 |
| 2026-06-01 00:15 | 1556.0 | 200.7 | 129.0 | 22.2 | 249.7 | 26.5 | 88.3 | 835.8 | 24.0 | 294.0 | 33.2 | 384.9 | 12.7 | 141.4 | 20.1 |
| 2026-06-01 00:20 | 1511.6 | 208.7 | 124.0 | 22.3 | 247.7 | 27.5 | 86.3 | 813.2 | 21.7 | 281.3 | 33.3 | 384.4 | 13.2 | 137.4 | 20.0 |
| 2026-06-01 00:25 | 1483.5 | 198.1 | 123.0 | 21.5 | 240.3 | 25.7 | 91.0 | 803.4 | 19.8 | 266.0 | 36.3 | 389.3 | 14.3 | 134.6 | 19.9 |
| 2026-06-01 00:30 | 1432.1 | 191.6 | 115.7 | 20.5 | 231.9 | 25.4 | 84.9 | 770.7 | 20.4 | 265.6 | 33.2 | 366.9 | 13.7 | 127.7 | 18.9 |
| 2026-06-01 00:35 | 1409.5 | 202.0 | 116.8 | 22.1 | 225.7 | 25.9 | 82.1 | 741.7 | 18.8 | 252.0 | 33.6 | 350.7 | 12.3 | 123.2 | 20.7 |
| 2026-06-01 00:40 | 1365.8 | 203.7 | 117.3 | 23.1 | 214.0 | 25.9 | 82.7 | 729.9 | 18.2 | 240.0 | 32.6 | 343.9 | 13.0 | 122.1 | 18.2 |
| 2026-06-01 00:45 | 1317.3 | 174.8 | 115.4 | 20.6 | 214.0 | 23.4 | 77.9 | 703.8 | 18.3 | 232.0 | 30.9 | 335.4 | 12.6 | 118.3 | 18.9 |
| 2026-06-01 00:50 | 1264.5 | 168.6 | 112.9 | 19.9 | 203.0 | 22.0 | 75.5 | 694.5 | 18.0 | 231.8 | 29.8 | 327.9 | 11.7 | 114.0 | 16.5 |
| 2026-06-01 00:55 | 1210.8 | 168.8 | 105.9 | 19.6 | 193.8 | 21.7 | 71.9 | 652.9 | 17.2 | 219.0 | 26.9 | 303.3 | 9.6 | 104.7 | 18.2 |
| 2026-06-01 01:00 | 1169.0 | 150.3 | 100.6 | 16.8 | 190.6 | 19.9 | 68.1 | 626.8 | 16.4 | 215.7 | 25.5 | 280.0 | 9.6 | 101.8 | 16.7 |
| 2026-06-01 01:05 | 1131.7 | 149.1 | 99.8 | 17.6 | 183.9 | 19.9 | 67.4 | 616.7 | 17.8 | 211.1 | 24.2 | 272.8 | 9.6 | 103.2 | 16.7 |
| 2026-06-01 01:10 | 1116.0 | 142.7 | 91.4 | 15.9 | 175.1 | 18.5 | 66.2 | 605.2 | 17.0 | 206.8 | 24.2 | 269.1 | 8.2 | 98.2 | 15.4 |
| 2026-06-01 01:15 | 1068.6 | 146.5 | 89.1 | 15.8 | 171.7 | 19.4 | 68.7 | 589.0 | 17.6 | 205.2 | 24.0 | 259.3 | 9.0 | 93.8 | 15.6 |
| 2026-06-01 01:20 | 1032.3 | 137.6 | 81.7 | 14.6 | 164.4 | 17.9 | 62.1 | 566.0 | 16.8 | 200.1 | 22.1 | 247.2 | 8.1 | 88.3 | 15.4 |
| 2026-06-01 01:25 | 996.2 | 130.7 | 79.4 | 14.0 | 156.2 | 16.5 | 63.6 | 551.3 | 15.6 | 185.9 | 23.7 | 252.4 | 8.0 | 87.2 | 14.7 |
| 2026-06-01 01:30 | 956.9 | 126.1 | 80.4 | 13.7 | 159.3 | 17.3 | 56.8 | 518.6 | 14.4 | 168.5 | 20.7 | 236.2 | 7.7 | 83.0 | 14.3 |
| 2026-06-01 01:35 | 938.8 | 130.3 | 79.3 | 14.9 | 145.7 | 16.7 | 57.3 | 504.7 | 14.9 | 167.1 | 19.0 | 228.5 | 7.0 | 80.0 | 14.6 |
| 2026-06-01 01:40 | 907.1 | 122.6 | 78.6 | 14.2 | 141.6 | 16.1 | 53.2 | 491.0 | 12.9 | 165.1 | 18.0 | 219.9 | 6.0 | 79.2 | 13.6 |
| 2026-06-01 01:45 | 876.3 | 122.5 | 74.6 | 13.9 | 141.5 | 16.2 | 55.1 | 474.9 | 12.3 | 158.3 | 19.2 | 217.7 | 6.3 | 78.4 | 14.5 |
| 2026-06-01 01:50 | 863.0 | 112.4 | 70.3 | 12.3 | 133.1 | 14.5 | 54.0 | 462.2 | 12.7 | 152.8 | 18.8 | 212.3 | 6.1 | 76.1 | 13.5 |
| 2026-06-01 01:55 | 831.4 | 111.3 | 66.1 | 12.0 | 128.9 | 14.2 | 51.9 | 441.4 | 13.0 | 143.7 | 18.3 | 205.6 | 6.8 | 72.3 | 12.3 |
| 2026-06-01 02:00 | 790.4 | 101.2 | 63.3 | 11.0 | 126.5 | 13.5 | 49.7 | 423.3 | 12.4 | 136.2 | 17.3 | 197.1 | 6.3 | 67.9 | 11.0 |
| 2026-06-01 02:05 | 789.0 | 103.7 | 64.9 | 11.9 | 124.2 | 13.4 | 48.7 | 423.7 | 12.8 | 139.3 | 16.1 | 197.4 | 5.6 | 67.3 | 10.2 |
| 2026-06-01 02:10 | 782.2 | 102.0 | 62.5 | 10.9 | 119.6 | 13.2 | 48.0 | 415.8 | 13.0 | 137.7 | 16.2 | 189.6 | 5.5 | 67.2 | 10.3 |
| 2026-06-01 02:15 | 762.8 | 101.4 | 63.7 | 11.6 | 120.8 | 13.5 | 44.4 | 408.6 | 11.7 | 137.4 | 14.7 | 185.3 | 4.6 | 66.0 | 10.6 |
| 2026-06-01 02:20 | 756.6 | 97.3 | 59.6 | 10.1 | 117.0 | 12.6 | 43.1 | 402.8 | 12.1 | 135.1 | 13.8 | 181.2 | 4.4 | 64.6 | 9.9 |
| 2026-06-01 02:25 | 737.4 | 99.1 | 53.9 | 10.2 | 112.8 | 12.5 | 44.3 | 390.4 | 11.6 | 127.8 | 17.3 | 177.0 | 5.2 | 64.2 | 9.6 |
| 2026-06-01 02:30 | 736.4 | 99.6 | 53.8 | 9.6 | 115.8 | 12.8 | 44.6 | 391.9 | 11.8 | 129.8 | 15.5 | 175.8 | 5.0 | 63.8 | 10.7 |
| 2026-06-01 02:35 | 713.0 | 93.5 | 50.0 | 9.2 | 113.7 | 12.2 | 40.4 | 381.8 | 11.0 | 128.1 | 15.4 | 174.6 | 5.2 | 62.5 | 10.6 |
| 2026-06-01 02:40 | 716.3 | 98.2 | 52.0 | 9.3 | 111.2 | 13.0 | 40.3 | 376.4 | 10.9 | 124.5 | 15.0 | 172.2 | 5.9 | 61.5 | 10.6 |
| 2026-06-01 02:45 | 710.1 | 94.0 | 52.8 | 9.2 | 111.4 | 12.4 | 39.7 | 372.6 | 11.5 | 121.8 | 14.6 | 173.8 | 5.1 | 61.7 | 10.8 |
| 2026-06-01 02:50 | 702.6 | 95.7 | 52.0 | 9.3 | 107.9 | 12.2 | 41.2 | 363.0 | 13.1 | 118.4 | 13.5 | 170.3 | 5.6 | 60.0 | 10.4 |
| 2026-06-01 02:55 | 686.6 | 93.5 | 50.5 | 9.7 | 106.7 | 11.8 | 41.7 | 353.2 | 12.1 | 115.4 | 14.3 | 165.2 | 4.7 | 58.5 | 10.0 |
| 2026-06-01 03:00 | 674.5 | 84.0 | 50.4 | 8.3 | 107.2 | 10.8 | 40.1 | 356.9 | 10.5 | 113.6 | 14.4 | 168.5 | 4.9 | 59.8 | 9.6 |
| 2026-06-01 03:05 | 671.3 | 86.1 | 48.8 | 8.4 | 104.6 | 11.2 | 40.7 | 349.5 | 11.2 | 109.5 | 14.0 | 163.2 | 5.5 | 59.3 | 9.6 |
| 2026-06-01 03:10 | 654.0 | 84.2 | 49.5 | 9.0 | 101.8 | 11.2 | 40.8 | 349.3 | 11.3 | 108.8 | 15.5 | 165.6 | 5.3 | 57.0 | 9.8 |
| 2026-06-01 03:15 | 649.0 | 84.3 | 50.7 | 9.0 | 101.9 | 11.0 | 40.0 | 339.2 | 10.3 | 103.2 | 15.7 | 161.3 | 5.5 | 57.8 | 10.3 |
| 2026-06-01 03:20 | 636.5 | 85.2 | 49.2 | 8.9 | 103.8 | 11.5 | 38.7 | 330.9 | 9.8 | 103.4 | 15.7 | 157.4 | 5.1 | 54.1 | 10.1 |
| 2026-06-01 03:25 | 620.2 | 86.5 | 45.8 | 8.8 | 100.5 | 11.8 | 40.3 | 329.6 | 9.6 | 103.0 | 16.3 | 156.1 | 5.3 | 52.6 | 9.3 |
| 2026-06-01 03:30 | 621.9 | 87.0 | 48.0 | 9.0 | 98.3 | 11.5 | 39.9 | 325.4 | 10.1 | 101.9 | 14.6 | 153.7 | 5.1 | 53.0 | 8.8 |
| 2026-06-01 03:35 | 612.3 | 84.4 | 48.5 | 9.1 | 95.8 | 11.4 | 37.9 | 320.2 | 10.0 | 100.2 | 14.8 | 149.2 | 5.2 | 53.4 | 8.7 |
| 2026-06-01 03:40 | 598.0 | 86.7 | 48.6 | 9.7 | 96.9 | 12.0 | 35.5 | 317.5 | 9.5 | 99.1 | 13.7 | 148.5 | 5.4 | 53.6 | 9.1 |
| 2026-06-01 03:45 | 585.3 | 81.1 | 47.3 | 8.6 | 94.5 | 10.8 | 35.5 | 303.5 | 9.6 | 94.9 | 13.8 | 143.7 | 5.0 | 52.1 | 9.3 |
| 2026-06-01 03:50 | 571.4 | 75.1 | 44.2 | 7.8 | 91.1 | 9.9 | 33.9 | 295.3 | 8.8 | 92.6 | 14.3 | 139.5 | 4.6 | 48.1 | 8.3 |
| 2026-06-01 03:55 | 560.7 | 75.6 | 45.7 | 8.6 | 94.1 | 10.4 | 32.0 | 287.7 | 8.0 | 93.2 | 13.6 | 133.3 | 4.4 | 46.1 | 8.0 |
| 2026-06-01 04:00 | 541.8 | 70.8 | 44.3 | 7.6 | 92.5 | 10.2 | 29.6 | 280.4 | 7.8 | 88.8 | 12.2 | 131.9 | 4.4 | 46.6 | 9.0 |
| 2026-06-01 04:05 | 552.8 | 70.2 | 46.5 | 8.2 | 90.9 | 9.9 | 29.5 | 288.4 | 8.8 | 92.9 | 12.0 | 138.1 | 4.4 | 49.0 | 8.3 |
| 2026-06-01 04:10 | 576.2 | 71.7 | 49.0 | 8.8 | 92.0 | 9.3 | 30.3 | 296.2 | 8.5 | 93.7 | 11.8 | 142.2 | 4.4 | 48.5 | 8.7 |
| 2026-06-01 04:15 | 571.2 | 74.2 | 48.9 | 8.6 | 93.7 | 10.0 | 32.1 | 300.2 | 9.6 | 95.9 | 11.8 | 143.2 | 4.0 | 48.6 | 8.1 |
| 2026-06-01 04:20 | 580.7 | 77.9 | 50.5 | 9.0 | 95.6 | 10.6 | 31.4 | 299.4 | 9.6 | 97.2 | 11.9 | 137.9 | 4.1 | 49.0 | 8.4 |
| 2026-06-01 04:25 | 582.6 | 81.2 | 51.9 | 10.1 | 94.4 | 11.3 | 30.7 | 298.2 | 8.7 | 92.9 | 11.9 | 141.3 | 4.0 | 49.2 | 8.2 |
| 2026-06-01 04:30 | 584.9 | 84.5 | 49.5 | 9.6 | 94.8 | 11.6 | 32.2 | 301.7 | 9.1 | 92.1 | 11.9 | 142.1 | 4.2 | 49.1 | 8.1 |
| 2026-06-01 04:35 | 587.4 | 81.9 | 50.9 | 9.9 | 94.7 | 11.2 | 32.6 | 309.0 | 9.6 | 95.9 | 12.4 | 144.9 | 4.4 | 49.0 | 8.0 |
| 2026-06-01 04:40 | 603.4 | 82.0 | 51.6 | 9.5 | 95.1 | 10.5 | 34.4 | 315.9 | 9.4 | 98.3 | 13.3 | 147.0 | 4.7 | 49.2 | 9.3 |
| 2026-06-01 04:45 | 617.5 | 87.2 | 52.8 | 10.3 | 96.5 | 11.5 | 34.4 | 312.1 | 10.0 | 97.8 | 12.2 | 144.5 | 3.8 | 48.5 | 10.4 |
| 2026-06-01 04:50 | 619.5 | 84.7 | 54.5 | 10.4 | 96.3 | 11.1 | 33.5 | 315.6 | 9.5 | 102.3 | 11.8 | 144.9 | 4.7 | 49.2 | 9.5 |

… (8,581 more rows and more columns in the original file)
