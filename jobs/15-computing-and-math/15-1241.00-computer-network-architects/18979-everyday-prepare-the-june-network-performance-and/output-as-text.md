# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## June\_2026\_Network\_Review.docx

[Open the file](output/June_2026_Network_Review.docx) · Word document, 235 KB

**To:** Ngozi Ray, General Manager  
**From:** Soo-ah Freeman, Network Architect  
**Copy:** Pamela Watson, Director of Operations  
**Date:** July 8, 2026, for the capacity meeting on Thursday, July 9

#### What needs your decision on Thursday

Two main links need relief now and we can fund one. Buy the Garfield upgrade: it is the more urgent, and it lets us relieve Parma with a spare link we already own. June’s service problems at Bedford, Solon, Lakewood and Euclid were faults, not shortage of capacity, and the field crew can fix them on July 14 and 15.

1.  **Order the Garfield circuit upgrade this week (L09, leased circuit, 1 to 10 Gbps).** It was 69% full in June. The orders Liam has signed take it to 95% in September. Delivery takes three months, so an order now arrives in October.

2.  **Hold Detroit to Parma (L06) without buying.** It is already over our 75% limit, at 77%, and will reach about 92% in October. Once Garfield is upgraded we can send Brook Park’s traffic over the idle Parma to Garfield link. That brings Parma down to 64% in November and keeps it under 75% through June 2027.

3.  **Give the crew’s two open days to three repairs:** the Bedford radio on July 14, then Lakewood and Euclid on July 15. Euclid needs new batteries, which are not yet priced.

4.  **Keep next quarter’s upgrade for Euclid (L08).** It reaches 75% in February 2027 and a wider radio takes five months. Our standard says order in September. Ordering in the first week of October means the new radio arrives in March, one month late, with the link at 76% to 78%. That is acceptable.

**Why not Parma first?** A wider Parma radio would not arrive until December, with that link at 96% by then. Garfield would be at 91% with no other route to use. Buying Garfield first relieves both by November.

**The risk in this plan:** Parma and Garfield both run near 90% in September. In October the busiest minutes on Parma may touch its limit. If customers start losing traffic before the new circuit is live, we would ask Liam to phase move-ins at State Road Commons (28 units, due August 17).

(picture: Two line charts of utilization from July 2025 to June 2027 for L09 and L06, comparing doing nothing with the plan. Doing nothing, both pass 100 percent in early 2027. With the plan both fall well below 75 percent by November 2026.)

Figure 1. How full the two links get, with signed orders included. The plan also moves a nightly backup off the Garfield circuit in July.

#### Where every link stands

Our standard (NET-04) puts a link in Watch at 60% of capacity and requires relief at 75%. “Order by” is the month the link reaches 75% less the delivery time. All dates assume nothing is changed.

| **Link**                   | **June load / capacity, Mbps** | **June use**        | **Reaches 75%** | **Order by**     | **What we do**                                      |
|----------------------------|--------------------------------|---------------------|-----------------|------------------|-----------------------------------------------------|
| L09 Rockwell to Garfield   | 689 / 1,000                    | 69%                 | Aug 2026        | May 2026, passed | **Order 10G now**                                   |
| L06 Detroit to Parma       | 849 / 1,100                    | 77%                 | June 2026       | Jan 2026, passed | **Hold**, then move Brook Park in October           |
| L10 Garfield to Bedford    | 486 / 700                      | 69% (99% of actual) | Aug 2026        | Mar 2026, passed | **Repair radio, move backup**; 75% is then Feb 2027 |
| L08 Rockwell to Euclid     | 546 / 950                      | 57%                 | Feb 2027        | Sept 2026        | **Order in October**                                |
| L11 Bedford to Solon       | 205 / 300                      | 68%                 | Apr 2027        | Mar 2027         | Moving the backup cuts it to 46%                    |
| L03 Peering exchange       | 555 / 1,000                    | 55%                 | After Jun 2027  | –                | Review monthly; could reach 75% by June 2027        |
| L07 Parma to Brook Park    | 297 / 700                      | 42%                 | After Jun 2027  | –                | None                                                |
| L01 Great Lakes transit    | 3,429 / 10,000                 | 34%                 | After Jun 2027  | –                | Port fine; over its paid commitment (page 4)        |
| L05 Detroit to Lakewood    | 621 / 2,000                    | 31%                 | After Jun 2027  | –                | Capacity fine; repair the connection                |
| L04 Rockwell to Detroit    | 1,840 / 10,000                 | 18%                 | After Jun 2027  | –                | None                                                |
| L02 Tri-Rivers transit     | 287 / 10,000                   | 3%                  | After Jun 2027  | –                | Use more of it (page 4)                             |
| L12 Parma to Garfield ring | 2 / 550                        | 0.3%                | After Jun 2027  | –                | Idle; carries Brook Park from October               |

**Bedford (L10)** has two figures because storm damage has cut the radio from 700 to 490 Mbps since June 11. With the radio repaired and the backup moved, it reaches 75% in February 2027, and only just. That would need an order by September, so we will test it again with the August figures. If the date holds, Euclid still goes first and Bedford is ordered early in 2027. It would be at about 78% when the new radio arrives.

**L09, L06 and L10 passed their order dates before this review.** Signed orders pulled Garfield’s 75% date forward from December to August. Parma grew steadily into its limit. From now on the monthly review will check every link against signed orders.

#### How each site did

| **Site**   | **Availability (99.9% or better)** | **Evening packet loss (0.10% or less)** | **Evening response time (15 ms or less)** | **Result**                             |
|------------|------------------------------------|-----------------------------------------|-------------------------------------------|----------------------------------------|
| Detroit    | 100%                               | 0.01%                                   | 0.7 ms                                    | Met all                                |
| Parma      | 100%                               | 0.01%                                   | 2.4 ms                                    | Met all                                |
| Brook Park | 100%                               | 0.01%                                   | 3.2 ms                                    | Met all                                |
| Garfield   | 100%                               | 0.01%                                   | 1.3 ms                                    | Met all                                |
| Lakewood   | 100%                               | 0.19%                                   | 1.1 ms                                    | **Missed:** packet loss, input errors  |
| Bedford    | 99.92%                             | 0.24%                                   | 11.5 ms                                   | **Missed:** packet loss                |
| Solon      | 99.92%                             | 0.25%                                   | 15.7 ms                                   | **Missed:** packet loss, response time |
| Euclid     | 99.89%                             | 0.01%                                   | 1.5 ms                                    | **Missed:** availability               |

#### What went wrong in June, and why

(picture: Bar charts of daily evening packet loss in June. Bedford rises above the 0.10 percent target from June 11 and Lakewood from June 19.)

Figure 2. Evening packet loss by day. Red bars miss the target. Each problem starts on the day of a known event.

##### Bedford and Solon: no, Bedford does not need a bigger link (answer for Abebe)

The June 11 storm dropped the Garfield to Bedford radio for 35 minutes. It came back with about 17 dB less signal and has run at 70% of its speed every day since. An antenna knocked off target is the likely cause; the crew will confirm. The ticket was closed without a check of the signal. On top of that, our own backup to the Solon storage unit runs from 19:00 to 23:00, taking 68 Mbps in the busiest hours. Before the storm the same link carried the same load, backup included, with no problem. With both fixed it would have been 60% full in June, and about 70% once Columbus Road’s 22 homes join in August. Moving the backup this week should remove most of the evening loss before the crew arrives.

##### Lakewood: one bad connection explains both tickets (answer for Katherine)

Tickets NOC-4433 and NOC-4438 have the same cause. On June 19 we replaced the rooftop power unit and re-dressed the cabling. From that hour, about 1 in 210 packets has been lost, day and night, for all 236 customers. The errors appear only where the radio plugs into the Lakewood switch. The radio signal is normal and the link is 31% full, so this is a damaged or badly seated cable or connector. No upgrade is needed. Errors ran at over 350 times the NET-04 limit for 12 days without being investigated.

##### Euclid: the backup batteries failed early

On June 24 utility power failed at the tank. The batteries are rated for 4 hours and lasted 22 minutes. The site was then down for 48 minutes, from 05:12 to 06:00. Our target allows 43 minutes in a month. The power was off for about 70 minutes in all, so healthy batteries would have carried it through. The next power cut will do the same until they are replaced.

#### Who does what, by when

| **Action**                                                                                                                                                                                    | **Owner**             | **By**                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|---------------------------|
| Move the Solon backup to 01:00–05:00; check the first run                                                                                                                                     | Soo-ah                | Thu July 9                |
| Approve and place the Garfield 10G order (circuit 81/KFGS/204417); get the delivery date in writing                                                                                           | Pamela, Soo-ah        | Fri July 10               |
| Tell Liam that State Road Commons move-ins may need phasing. Check Parma and Garfield weekly for full minutes until both are relieved                                                         | Soo-ah                | Fri July 10, then weekly  |
| Confirm replacement batteries for Euclid are in hand for July 15                                                                                                                              | Walter                | Fri July 10               |
| Re-aim the Bedford radio, both ends. Done when signal is within 2 dB of design (−40 dBm) and speed is back to 700 Mbps. If July 14 is windy, swap the two days                                | Walter                | Tue July 14               |
| Lakewood, morning: replace the radio-to-switch cable, and the connector module if needed. Done when errors stay under 0.001%                                                                  | Walter                | Wed July 15               |
| Euclid, afternoon: load-test and replace the batteries                                                                                                                                        | Walter                | Wed July 15               |
| Call back the Bedford, Solon and Lakewood customers; close the open tickets after two clean evenings                                                                                          | Katherine, Abebe      | Fri July 17               |
| Set alerts for weak radio signal, input errors and dropped packets. From now on, no storm or maintenance ticket closes without those checks, and evening complaints are tested in the evening | Soo-ah, Walter, Abebe | Fri July 24               |
| Move inbound traffic from Great Lakes to Tri-Rivers (see below)                                                                                                                               | Soo-ah                | Fri July 31               |
| Check notice periods in both transit contracts; open Great Lakes renewal talks                                                                                                                | Pamela                | Fri July 31; Tue Sept 1   |
| Test battery run time at the other tower and rooftop sites                                                                                                                                    | Walter                | Fri Aug 28                |
| Retest Bedford’s February date with August figures                                                                                                                                            | Soo-ah                | Tue Sept 8                |
| Test the Brook Park move in a night window; switch over once Garfield is at 10G                                                                                                               | Soo-ah, Walter        | Test Sept 30, live Oct 30 |
| Order the Euclid upgrade                                                                                                                                                                      | Pamela, Soo-ah        | Fri Oct 2                 |

#### What we pay for and do not use well

(picture: Bar chart of June use against commitment. Great Lakes used 3,429 of 3,000 Mbps. Tri-Rivers used 287 of 1,500 Mbps.)

Figure 3. Internet transit: we pay overage to one carrier while most of the other’s commitment sits unused.

**Internet transit.** We have paid Great Lakes overage every month since December, \$1,177 in all by our calculation from the contract rates. Left alone it grows from \$300 in June to about \$840 in November. Moving traffic to Tri-Rivers costs nothing extra and avoids about \$2,700 from August to November. The two commitments together cover us until about November. The Great Lakes contract ends November 30, so Pamela should open renewal talks by September 1, with the commitment sized on the new split. Tri-Rivers runs to March 31, 2027. The register shows no notice periods, so both contracts need checking this month.

**The Parma to Garfield ring link (L12)** carries nothing except during faults and maintenance. The plan above puts it to work at about 61% full, rising to 70% by June 2027, so it joins the Watch list. It stays available as a backup, but it cannot carry Parma and Brook Park together in the evening, today or under this plan.

**Evening capacity** on three links is taken by our own backup. Moving it is free.

## June\_2026\_Network\_Review\_Workbook.xlsx

[Open the file](output/June_2026_Network_Review_Workbook.xlsx) · Excel workbook, 1.6 MB

**Sheet: Read me**

| June 2026 network review: supporting workbook |   |
|---|---|
| Erieside Broadband. Supports the Word review of July 8, 2026. All times local. |   |
| SHEETS |   |
| Link status | One row per link: June load, utilization, NET-04 band, month it reaches 75%, order-by month |
| Projections | July 2026 to June 2027 for all 12 links and the upstream total, as things stand (NET-04 section 3) |
| After fixes | The same projections with the Solon backup moved to 01:00-05:00, and with the recommended plan (Garfield circuit at 10G, Brook Park on the ring) |
| Signed orders | The six orders, their load, start month and the links each one uses |
| P95 history | Register history with June 2026 added |
| Site results | Eight sites against the four NET-04 service targets |
| Transit cost | Commit and overage by month, and the projection |
| Daily evidence | Day by day: Bedford radio, discards and loss; Lakewood errors and loss |
| Interface errors | Worst June day for every interface against the 0.001% limit |
| June 5-min | Raw traffic samples behind every June P95 |
| Evening probes | Raw hourly probe results, hours starting 19:00 to 22:00 |
| HOW THE NUMBERS ARE BUILT |   |
| June load | 95th percentile of the 5-minute samples, busier direction, using Excel PERCENTILE. The 6 missed polls on June 22 are left out. Outage and maintenance samples stay in. |
| Need month | First month at 75% or more. The test starts with the June 2026 actual, so a link already over 75% shows June 2026. |
| Order-by month | Need month less the NET-04 lead time. Where NET-04 does not name the link type, the lead is an assumption: 1 month for a port or cross-connect (L01 to L04). |
| Orders | 2.6 Mbps per residential unit, 30% of contracted rate for business, counted for the whole of the in-service month. Added to every link between the site and ROC and to the upstream total. |
| Upstream links | NET-04 puts orders on the upstream total, not on L01, L02 or L03 singly. Those three rows are trend only. Projections shows a check with orders shared in proportion to June load. |
| Upstream total | Sum of the three links' monthly P95 figures, because the history holds only those. The true combined June P95 is shown beside it and differs by less than 0.1%. |
| Evening hours | 19:00 to 23:00 is the four hourly records starting 19, 20, 21 and 22. |
| Availability | Minutes down from the event log, checked against the probes, out of 43,200 minutes. Planned maintenance is excluded. |
| Euclid outage | The log has the site down 05:12 to 06:00. Probes lost 80% of that hour (48 minutes) and traffic is zero for the same period, so 48 minutes is used. |
| Bedford June load | Evening traffic after June 11 was held down by the damaged radio (490 Mbps). June demand on L10 is therefore slightly understated. June 1-10 alone gives 487.7 Mbps. |
| Solon backup | 67.6 Mbps, from the top talkers file. The step in traffic on L11 at 19:00 and 23:00 every day confirms the hours. |
| Brook Park on the ring | The plan counts this rerouting as the relief NET-04 asks for on L06. NET-04 does not list rerouting as a relief type, so the standard's owner should agree it. |
| COLORS |   |
| Pale yellow cell | An input typed in. Other figures on Link status, Projections, After fixes, Signed orders, Site results and Transit cost are formulas. Daily evidence and Interface errors are worked out from the source files and entered as values. |
| Yellow / red utilization | Watch (60% to below 75%) / Upgrade (75% and above) |

**Sheet: Link status**

| Link status against NET-04, June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| As things stand: no repairs, no backup move, no upgrades. See "After fixes" for the plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | Type | Usable Mbps (rated) | June load Mbps | Utilization, rated | Actual busy-hour capacity | Utilization, actual | NET-04 band (rated) | Growth, Mbps a month | Orders to add Mbps | Reaches 75% | Lead time, months | Order by | Order date | Utilization Jun 2027 |
| L01 | Transit A (Great Lakes Carrier) | IP transit, 10G port | 10000 | 3428.5 | 0.3428 | 10000 | 0.3428 | Normal | 73.5993 | On total | After Jun 2027 | 1 | - | - | 0.434 |
| L02 | Transit B (Tri-Rivers IP) | IP transit, 10G port | 10000 | 286.5 | 0.0286 | 10000 | 0.0286 | Normal | 5.4038 | On total | After Jun 2027 | 1 | - | - | 0.035 |
| L03 | Peering exchange port | Exchange port, 1G | 1000 | 554.7 | 0.5547 | 1000 | 0.5547 | Normal | 11.5444 | On total | After Jun 2027 | 1 | - | - | 0.6966 |
| L04 | ROC-DET | Dark fiber, 10G | 10000 | 1840.2 | 0.184 | 10000 | 0.184 | Normal | 42.1479 | 191.2 | After Jun 2027 | 1 | - | - | 0.2541 |
| L05 | DET-LKW | 80 GHz licensed, 500 MHz | 2000 | 621.1 | 0.3105 | 2000 | 0.3105 | Normal | 12.4979 | 88.4 | After Jun 2027 | 5 | - | - | 0.4316 |
| L06 | DET-PAR | 11 GHz licensed, 80 MHz, 2+0 XPIC | 1100 | 849 | 0.7718 | 1100 | 0.7718 | Upgrade | 22.449 | 72.8 | 2026-06-01 | 5 | 2026-01-01 | Passed | 1.0866 |
| L07 | PAR-BRK | 18 GHz licensed, 80 MHz, 1+0 | 700 | 296.9 | 0.4241 | 700 | 0.4241 | Normal | 7.0748 | 0 | After Jun 2027 | 5 | - | - | 0.5467 |
| L08 | ROC-EUC | 11 GHz licensed, 80 MHz, 2+0 XPIC | 950 | 545.6 | 0.5743 | 950 | 0.5743 | Normal | 14.6122 | 60 | 2027-02-01 | 5 | 2026-09-01 | Ahead | 0.8228 |
| L09 | ROC-GAR | Leased wave, 1G | 1000 | 689.3 | 0.6893 | 1000 | 0.6893 | Watch | 11.0958 | 218.4 | 2026-08-01 | 3 | 2026-05-01 | Passed | 1.0459 |
| L10 | GAR-BED | 18 GHz licensed, 80 MHz, 1+0 | 700 | 486.1 | 0.6944 | 490 | 0.992 | Watch | 5.8584 | 57.2 | 2026-08-01 | 5 | 2026-03-01 | Passed | 0.881 |
| L11 | BED-SOL | 5 GHz unlicensed PtP, 80 MHz, TDD 75/25 | 300 | 204.7 | 0.6823 | 300 | 0.6823 | Watch | 2.0199 | 0 | 2027-04-01 | 1 | 2027-03-01 | Ahead | 0.7694 |
| L12 | PAR-GAR (ring) | 11 GHz licensed, 80 MHz, 1+0 | 550 | 1.6 | 0.0029 | 550 | 0.0029 | Normal | 0.0063 | 0 | After Jun 2027 | 5 | - | - | 0.0027 |
| L10: the Bedford radio has run at 128QAM (490 Mbps) instead of 1024QAM (700 Mbps) since the June 11 storm, so NET-04 asks for both figures. All other radios ran at rated modulation in the busy hour every day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L12: both directions measured 1.6 Mbps. The ring carried up to 392 Mbps overnight on June 9 while L06 was down for planned work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Projections**

| Projected monthly P95, July 2026 to June 2027 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Least-squares line through Jul 2025 to Jun 2026, extended 12 months, plus signed orders. As things stand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mbps |   |   |   | month no. | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
| Link ID | Link | Usable Mbps | Growth, Mbps a month | Intercept | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| L01 | Transit A (Great Lakes Carrier) | 10000 | 73.5993 | 2573.42 | 3428.5 | 3530.21 | 3603.81 | 3677.41 | 3751.01 | 3824.61 | 3898.21 | 3971.81 | 4045.41 | 4119.01 | 4192.61 |
| L02 | Transit B (Tri-Rivers IP) | 10000 | 5.4038 | 220.217 | 286.5 | 290.467 | 295.87 | 301.274 | 306.678 | 312.082 | 317.486 | 322.89 | 328.294 | 333.697 | 339.101 |
| L03 | Peering exchange port | 1000 | 11.5444 | 419.503 | 554.7 | 569.58 | 581.125 | 592.669 | 604.213 | 615.758 | 627.302 | 638.847 | 650.391 | 661.936 | 673.48 |
| L04 | ROC-DET | 10000 | 42.1479 | 1338.73 | 1840.2 | 1916.65 | 2031.6 | 2073.75 | 2115.9 | 2246.44 | 2288.59 | 2330.74 | 2372.89 | 2415.04 | 2457.18 |
| L05 | DET-LKW | 2000 | 12.4979 | 474.847 | 621.1 | 637.32 | 649.818 | 662.316 | 674.813 | 775.711 | 788.209 | 800.707 | 813.205 | 825.703 | 838.201 |
| L06 | DET-PAR | 1100 | 22.449 | 583.632 | 849 | 875.468 | 970.717 | 993.166 | 1015.62 | 1038.06 | 1060.51 | 1082.96 | 1105.41 | 1127.86 | 1150.31 |
| L07 | PAR-BRK | 700 | 7.0748 | 212.897 | 296.9 | 304.87 | 311.945 | 319.019 | 326.094 | 333.169 | 340.244 | 347.319 | 354.394 | 361.468 | 368.543 |
| L08 | ROC-EUC | 950 | 14.6122 | 370.979 | 545.6 | 560.938 | 575.55 | 590.162 | 664.775 | 679.387 | 693.999 | 708.611 | 723.223 | 737.836 | 752.448 |
| L09 | ROC-GAR | 1000 | 11.0958 | 561.227 | 689.3 | 705.473 | 773.769 | 946.064 | 957.16 | 968.256 | 979.352 | 990.448 | 1001.54 | 1012.64 | 1023.74 |
| L10 | GAR-BED | 700 | 5.8584 | 418.879 | 486.1 | 495.038 | 558.096 | 563.955 | 569.813 | 575.671 | 581.53 | 587.388 | 593.247 | 599.105 | 604.963 |
| L11 | BED-SOL | 300 | 2.0199 | 182.329 | 204.7 | 208.588 | 210.608 | 212.628 | 214.648 | 216.668 | 218.688 | 220.708 | 222.727 | 224.747 | 226.767 |
| L12 | PAR-GAR (ring) | 550 | 0.0063 | 1.3258 | 1.6 | 1.4076 | 1.4139 | 1.4202 | 1.4265 | 1.4328 | 1.439 | 1.4453 | 1.4516 | 1.4579 | 1.4642 |
| Total | Upstream total (L01+L02+L03) | 21000 | 90.5476 | 3213.14 | 4269.7 | 4420.26 | 4640.81 | 4892.55 | 5043.1 | 5222.05 | 5312.6 | 5403.14 | 5493.69 | 5584.24 | 5674.79 |
| Utilization of usable (rated) capacity |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | Usable Mbps |   |   | 2026-06-01 | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 |
| L01 | Transit A (Great Lakes Carrier) | 10000 |   |   | 0.3428 | 0.353 | 0.3604 | 0.3677 | 0.3751 | 0.3825 | 0.3898 | 0.3972 | 0.4045 | 0.4119 | 0.4193 |
| L02 | Transit B (Tri-Rivers IP) | 10000 |   |   | 0.0286 | 0.029 | 0.0296 | 0.0301 | 0.0307 | 0.0312 | 0.0317 | 0.0323 | 0.0328 | 0.0334 | 0.0339 |
| L03 | Peering exchange port | 1000 |   |   | 0.5547 | 0.5696 | 0.5811 | 0.5927 | 0.6042 | 0.6158 | 0.6273 | 0.6388 | 0.6504 | 0.6619 | 0.6735 |
| L04 | ROC-DET | 10000 |   |   | 0.184 | 0.1917 | 0.2032 | 0.2074 | 0.2116 | 0.2246 | 0.2289 | 0.2331 | 0.2373 | 0.2415 | 0.2457 |
| L05 | DET-LKW | 2000 |   |   | 0.3105 | 0.3187 | 0.3249 | 0.3312 | 0.3374 | 0.3879 | 0.3941 | 0.4004 | 0.4066 | 0.4129 | 0.4191 |
| L06 | DET-PAR | 1100 |   |   | 0.7718 | 0.7959 | 0.8825 | 0.9029 | 0.9233 | 0.9437 | 0.9641 | 0.9845 | 1.0049 | 1.0253 | 1.0457 |
| L07 | PAR-BRK | 700 |   |   | 0.4241 | 0.4355 | 0.4456 | 0.4557 | 0.4658 | 0.476 | 0.4861 | 0.4962 | 0.5063 | 0.5164 | 0.5265 |
| L08 | ROC-EUC | 950 |   |   | 0.5743 | 0.5905 | 0.6058 | 0.6212 | 0.6998 | 0.7151 | 0.7305 | 0.7459 | 0.7613 | 0.7767 | 0.7921 |
| L09 | ROC-GAR | 1000 |   |   | 0.6893 | 0.7055 | 0.7738 | 0.9461 | 0.9572 | 0.9683 | 0.9794 | 0.9904 | 1.0015 | 1.0126 | 1.0237 |
| L10 | GAR-BED | 700 |   |   | 0.6944 | 0.7072 | 0.7973 | 0.8056 | 0.814 | 0.8224 | 0.8308 | 0.8391 | 0.8475 | 0.8559 | 0.8642 |
| L11 | BED-SOL | 300 |   |   | 0.6823 | 0.6953 | 0.702 | 0.7088 | 0.7155 | 0.7222 | 0.729 | 0.7357 | 0.7424 | 0.7492 | 0.7559 |
| L12 | PAR-GAR (ring) | 550 |   |   | 0.0029 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.0027 | 0.0027 |
| Total | Upstream total (L01+L02+L03) | 21000 |   |   | 0.2033 | 0.2105 | 0.221 | 0.233 | 0.2401 | 0.2487 | 0.253 | 0.2573 | 0.2616 | 0.2659 | 0.2702 |
| Check: L03 if new orders are shared across the upstream links in proportion to June load |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| L03 | Share of upstream, June | 0.1299 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Projected Mbps |   |   |   |   | 573.478 | 601.911 | 634.398 | 653.737 | 676.766 | 688.311 | 699.855 | 711.399 | 722.944 | 734.488 |
|   | Utilization |   |   |   |   | 0.5735 | 0.6019 | 0.6344 | 0.6537 | 0.6768 | 0.6883 | 0.6999 | 0.7114 | 0.7229 | 0.7345 |
| Combined 5-minute P95 of L01+L02+L03 in June (for comparison with F18) |   |   |   |   | 4267.2 |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: After fixes**

| Projections with the fixes in place |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Backup moved in July: first full month shown is August. Garfield circuit at 10G in October; Brook Park on the ring by October 31, so November is its first full month. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Solon backup, Mbps (moved from 19:00-23:00 to 01:00-05:00) |   | 67.6 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Garfield circuit after upgrade, Mbps |   | 10000 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First full month at 10G for planning |   | 2026-10-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| First full month with Brook Park on the ring |   | 2026-11-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. June P95 with the backup moved |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | June measured | June, backup moved | Change | Utilization, backup moved |   |   |   |   |   |   |   |   |   |   |
| L09 | ROC-GAR | 689.3 | 622 | -67.3 | 0.622 |   |   |   |   |   |   |   |   |   |   |
| L10 | GAR-BED | 486.1 | 418.6 | -67.5 | 0.598 |   |   |   |   |   |   |   |   |   |   |
| L11 | BED-SOL | 204.7 | 137.4 | -67.3 | 0.458 |   |   |   |   |   |   |   |   |   |   |
| B. Backup moved and Bedford radio repaired, nothing upgraded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | Usable Mbps | Lead time | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| L09 | ROC-GAR, Mbps | 1000 |   | 705.473 | 706.468 | 878.764 | 889.86 | 900.956 | 912.052 | 923.148 | 934.243 | 945.339 | 956.435 | 967.531 | 978.627 |
| L10 | GAR-BED, Mbps | 700 |   | 495.038 | 490.596 | 496.455 | 502.313 | 508.171 | 514.03 | 519.888 | 525.747 | 531.605 | 537.463 | 543.322 | 549.18 |
| L11 | BED-SOL, Mbps | 300 |   | 208.588 | 143.308 | 145.328 | 147.348 | 149.368 | 151.387 | 153.407 | 155.427 | 157.447 | 159.467 | 161.487 | 163.507 |
| L09 | ROC-GAR, utilization | 1000 | 3 | 0.7055 | 0.7065 | 0.8788 | 0.8899 | 0.901 | 0.9121 | 0.9231 | 0.9342 | 0.9453 | 0.9564 | 0.9675 | 0.9786 |
| L10 | GAR-BED, utilization (L10 at full rated capacity) | 700 | 5 | 0.7072 | 0.7009 | 0.7092 | 0.7176 | 0.726 | 0.7343 | 0.7427 | 0.7511 | 0.7594 | 0.7678 | 0.7762 | 0.7845 |
| L11 | BED-SOL, utilization | 300 | 1 | 0.6953 | 0.4777 | 0.4844 | 0.4912 | 0.4979 | 0.5046 | 0.5114 | 0.5181 | 0.5248 | 0.5316 | 0.5383 | 0.545 |
| C. Recommended plan: B plus Garfield circuit at 10G and Brook Park on the ring |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | Usable Mbps | Lead time | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |
| L09 | ROC-GAR, Mbps |   |   | 705.473 | 706.468 | 878.764 | 889.86 | 1234.12 | 1252.3 | 1270.47 | 1288.64 | 1306.81 | 1324.98 | 1343.15 | 1361.32 |
| L06 | DET-PAR, Mbps | 1100 |   | 875.468 | 970.717 | 993.166 | 1015.62 | 704.895 | 720.269 | 735.643 | 751.017 | 766.391 | 781.766 | 797.14 | 812.514 |
| L12 | PAR-GAR (ring), Mbps | 550 |   | 1.4076 | 1.4139 | 1.4202 | 1.4265 | 334.602 | 341.683 | 348.764 | 355.845 | 362.926 | 370.007 | 377.089 | 384.17 |
| L09 | ROC-GAR, utilization |   | 3 | 0.7055 | 0.7065 | 0.8788 | 0.089 | 0.1234 | 0.1252 | 0.127 | 0.1289 | 0.1307 | 0.1325 | 0.1343 | 0.1361 |
| L06 | DET-PAR, utilization | 1100 |   | 0.7959 | 0.8825 | 0.9029 | 0.9233 | 0.6408 | 0.6548 | 0.6688 | 0.6827 | 0.6967 | 0.7107 | 0.7247 | 0.7386 |
| L12 | PAR-GAR (ring), utilization | 550 | 5 | 0.0026 | 0.0026 | 0.0026 | 0.0026 | 0.6084 | 0.6212 | 0.6341 | 0.647 | 0.6599 | 0.6727 | 0.6856 | 0.6985 |
| L06 stays below 75% through June 2027 in this plan. On the same trend it reaches 75% in July 2027, so a wider radio would need ordering by February 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Brook Park's P95 is subtracted from L06 and added to L12 and L09 directly. June 5-minute data supports this: Parma alone measures 551.6 Mbps against 552.1 by subtraction. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| If L06 fails in the evening, Parma and Brook Park together (849 Mbps in June) do not fit the 550 Mbps ring. That is true today and the plan does not change it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Signed orders**

| Signed orders and the load they add |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: link register, Liam Santos, July 2, 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Customer | Site | Class | Units | Contracted Mbps | In service | Load factor | Added load Mbps | Counted from | L01 | L02 | L03 | L04 | L05 | L06 |
| SO-2279 | Gordon Square Print Works | DET | Business |   | 100 | 2026-07-20 | 0.3 | 30 | 2026-07-01 | 0 | 0 | 0 | 1 | 0 | 0 |
| SO-2288 | Columbus Road Townhomes | BED | Residential | 22 |   | 2026-08-03 | 2.6 | 57.2 | 2026-08-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| SO-2284 | State Road Commons | PAR | Residential | 28 |   | 2026-08-17 | 2.6 | 72.8 | 2026-08-01 | 0 | 0 | 0 | 1 | 0 | 1 |
| SO-2291 | Turney Road Apartments (bulk contract) | GAR | Residential | 62 |   | 2026-09-01 | 2.6 | 161.2 | 2026-09-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| SO-2297 | Lakeland Tool &amp; Die | EUC | Business |   | 200 | 2026-10-05 | 0.3 | 60 | 2026-10-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| SO-2301 | Clifton Court | LKW | Residential | 34 |   | 2026-11-02 | 2.6 | 88.4 | 2026-11-01 | 0 | 0 | 0 | 1 | 1 | 0 |
|   | Total |   |   |   |   |   |   | 469.6 |   | 0 | 0 | 0 | 191.2 | 88.4 | 72.8 |
| Columns K to W: 1 = the order uses that link. The total row is the Mbps added once all orders are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: P95 history**

| Monthly 95th percentile by link, Mbps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| June 2026 calculated from the "June 5-min" sheet. Earlier months are from the link register, unchanged. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link ID | Link | Direction | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 |
| L01 | Transit A (Great Lakes Carrier) | down | 2619.3 | 2728.8 | 2781.7 | 2862.3 | 2948.8 | 3026.7 | 3130.9 | 3187.8 | 3226.8 | 3293.1 | 3387.1 | 3428.5 |
| L01 | Transit A (Great Lakes Carrier) | up | 344.9 | 347.6 | 355.1 | 370 | 386.6 | 392.5 | 408.4 | 412.5 | 425.1 | 441.6 | 443 | 446.3 |
| L02 | Transit B (Tri-Rivers IP) | down | 222.6 | 231.2 | 237.8 | 240.1 | 247.5 | 257.9 | 268.1 | 258 | 261.3 | 268.8 | 284.3 | 286.5 |
| L02 | Transit B (Tri-Rivers IP) | up | 37.8 | 39.8 | 41.1 | 41.6 | 42.9 | 44.3 | 45.7 | 44 | 44.5 | 45.6 | 47.9 | 48.9 |
| L03 | Peering exchange port | down | 428.7 | 443.7 | 454.1 | 460.2 | 475.1 | 496.6 | 507.7 | 509.1 | 526.8 | 529.3 | 548.5 | 554.7 |
| L03 | Peering exchange port | up | 45.2 | 46.1 | 48.2 | 47.8 | 50.6 | 51.9 | 52 | 53.7 | 54 | 54.8 | 57 | 57.9 |
| L04 | ROC-DET | down | 1358.2 | 1432.9 | 1455.1 | 1516.3 | 1544.2 | 1615.6 | 1645.8 | 1689.5 | 1709.4 | 1751.7 | 1793.4 | 1840.2 |
| L04 | ROC-DET | up | 146.9 | 158.8 | 157.4 | 168.6 | 168.3 | 181 | 180.1 | 187.8 | 187.7 | 195.3 | 202 | 203.6 |
| L05 | DET-LKW | down | 479.9 | 493.1 | 516.5 | 528.5 | 539.3 | 558.6 | 567.9 | 575.1 | 581.7 | 604.9 | 606.4 | 621.1 |
| L05 | DET-LKW | up | 40.5 | 44.1 | 44.8 | 45.7 | 48.3 | 48.9 | 50.1 | 49.1 | 51.1 | 53.5 | 53.6 | 54.3 |
| L06 | DET-PAR | down | 601.2 | 625.5 | 652.1 | 674 | 690.8 | 724.7 | 750.3 | 769 | 787.5 | 806.7 | 823.8 | 849 |
| L06 | DET-PAR | up | 52.6 | 55.2 | 56.5 | 59.7 | 61.7 | 64.1 | 64.9 | 67.2 | 68.8 | 70.9 | 72.9 | 74.2 |
| L07 | PAR-BRK | down | 217.4 | 226.6 | 234.9 | 241.4 | 247.2 | 258.4 | 266.1 | 268.1 | 276.6 | 285.4 | 287.6 | 296.9 |
| L07 | PAR-BRK | up | 19.5 | 20.3 | 21.1 | 21.5 | 21.7 | 22.9 | 23.3 | 23.6 | 25.2 | 25.6 | 25.6 | 26.5 |
| L08 | ROC-EUC | down | 384.3 | 395.8 | 412.7 | 428.9 | 446.2 | 465.4 | 480.1 | 489.4 | 498.5 | 518.9 | 525.7 | 545.6 |
| L08 | ROC-EUC | up | 34.1 | 35.2 | 36.6 | 37.5 | 39 | 41.7 | 42.8 | 44.1 | 44 | 46.9 | 47.6 | 48.6 |
| L09 | ROC-GAR | down | 569.3 | 580.4 | 596.8 | 605.1 | 613.8 | 635.7 | 641.9 | 652.4 | 658.3 | 674.1 | 683.1 | 689.3 |
| L09 | ROC-GAR | up | 45.2 | 46.1 | 47.6 | 48.2 | 48.1 | 50 | 51.1 | 51.7 | 51.8 | 54.1 | 53.7 | 55.1 |
| L10 | GAR-BED | down | 422.4 | 430 | 439 | 441.3 | 444.5 | 459.3 | 461.4 | 466.9 | 470.8 | 477.6 | 484.2 | 486.1 |
| L10 | GAR-BED | up | 32.2 | 32.5 | 34 | 33.7 | 33.9 | 36.1 | 35.7 | 37.1 | 36.7 | 36.9 | 37.6 | 37.6 |
| L11 | BED-SOL | down | 182.6 | 188.5 | 188.8 | 189.4 | 191.2 | 196 | 196 | 198.7 | 201.2 | 202.2 | 206.2 | 204.7 |
| L11 | BED-SOL | up | 11.8 | 12.5 | 12.6 | 12.1 | 12.3 | 12.8 | 13 | 13.1 | 13.1 | 13.2 | 13.6 | 13.4 |
| L12 | PAR-GAR (ring) | PAR to GAR | 1.5 | 1.3 | 1.3 | 1.1 | 1.6 | 1.3 | 1.3 | 1.4 | 1.4 | 1.4 | 1.2 | 1.6 |
| L12 | PAR-GAR (ring) | GAR to PAR | 1.5 | 1.3 | 1.4 | 1.1 | 1.6 | 1.3 | 1.3 | 1.3 | 1.4 | 1.4 | 1.2 | 1.6 |

**Sheet: Site results**

| Site results against service targets, June 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Red = target missed. |   |   |   |   |   |   |   |   |
| Site | Location | Unplanned minutes down | Availability | Evening loss % | Evening round trip ms | Highest daily input errors on any port at the site | Targets missed | Cause |
|   | Target |   | 99.9% or better | 0.10 or less | 15 or less | 0.001% or less |   |   |
| DET | Detroit Ave rooftop, Cleveland | 0 | 1 | 0.0069 | 0.7008 | 0 | 0 |   |
| LKW | Lakewood rooftop | 0 | 1 | 0.1898 | 1.1142 | 0.0052 | 2 | Bad cable or connector at the switch since the June 19 cabinet work |
| PAR | Parma water tank | 0 | 1 | 0.0075 | 2.3575 | 0 | 0 |   |
| BRK | Brook Park rooftop | 0 | 1 | 0.0073 | 3.2142 | 0 | 0 |   |
| EUC | Euclid water tank | 48 | 0.9989 | 0.0062 | 1.4692 | 0 | 1 | Batteries lasted 22 minutes of a rated 4 hours in a power failure |
| GAR | Garfield Heights tower | 0 | 1 | 0.0074 | 1.2983 | 0 | 0 |   |
| BED | Bedford tower | 35 | 0.9992 | 0.2445 | 11.485 | 0 | 1 | Antenna off target since the June 11 storm, plus the Solon backup in the evening. Evening round trip since June 11 is 15.9 ms, but the month averages under 15. |
| SOL | Solon warehouse | 35 | 0.9992 | 0.2466 | 15.6983 | 0 | 2 | Same as Bedford: all Solon traffic crosses the Bedford radio |
| Lakewood was also off for 6 minutes during planned work on June 19 (10:23). That is excluded. With it, availability would be 99.986%. |   |   |   |   |   |   |   |   |
| Bedford and Solon were down 17:40 to 18:15 on June 11 (35 minutes). The limit at 99.9% is 43.2 minutes. |   |   |   |   |   |   |   |   |

**Sheet: Transit cost**

| Transit commit and overage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Billed on the higher of in or out, calendar-month P95. Terms from the link register. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | Carrier | Commit Mbps | Commit \$/Mbps | Overage \$/Mbps | Term ends | June load Mbps | Commit cost, June | Overage, June | Total, June | Unused commit Mbps | Unused commit, \$/month | Commit used |   |   |
| L01 | Great Lakes Carrier | 3000 | 0.48 | 0.7 | 2026-11-30 | 3428.5 | 1440 | 299.95 | 1739.95 | 0 | 0 | 1.1428 |   |   |
| L02 | Tri-Rivers IP | 1500 | 0.55 | 0.8 | 2027-03-31 | 286.5 | 825 | 0 | 825 | 1213.5 | 667.425 | 0.191 |   |   |
| A. Transit A (L01) overage so far |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2025-07-01 | 2025-08-01 | 2025-09-01 | 2025-10-01 | 2025-11-01 | 2025-12-01 | 2026-01-01 | 2026-02-01 | 2026-03-01 | 2026-04-01 | 2026-05-01 | 2026-06-01 | Total |
|   | L01 P95 Mbps | 2619.3 | 2728.8 | 2781.7 | 2862.3 | 2948.8 | 3026.7 | 3130.9 | 3187.8 | 3226.8 | 3293.1 | 3387.1 | 3428.5 |   |
|   | Over 3,000 commit | 0 | 0 | 0 | 0 | 0 | 26.7 | 130.9 | 187.8 | 226.8 | 293.1 | 387.1 | 428.5 |   |
|   | Overage \$ | 0 | 0 | 0 | 0 | 0 | 18.69 | 91.63 | 131.46 | 158.76 | 205.17 | 270.97 | 299.95 | 1176.63 |
| B. If nothing changes, and what moving traffic does |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   | 2026-07-01 | 2026-08-01 | 2026-09-01 | 2026-10-01 | 2026-11-01 | 2026-12-01 | 2027-01-01 | 2027-02-01 | 2027-03-01 | 2027-04-01 | 2027-05-01 | 2027-06-01 |   |
|   | Signed orders on the upstream total | 30 | 160 | 321.2 | 381.2 | 469.6 | 469.6 | 469.6 | 469.6 | 469.6 | 469.6 | 469.6 | 469.6 |   |
|   | L01 projected, with its share of orders | 3554.3 | 3732.29 | 3935.33 | 4057.11 | 4201.69 | 4275.29 | 4348.89 | 4422.49 | 4496.09 | 4569.69 | 4643.29 | 4716.89 |   |
|   | L01 overage \$ | 388.011 | 512.602 | 654.73 | 739.975 | 841.183 | 892.703 | 944.222 | 995.742 | 1047.26 | 1098.78 | 1150.3 | 1201.82 |   |
|   | L02 projected, with its share of orders | 292.48 | 306.607 | 322.827 | 332.257 | 343.593 | 348.996 | 354.4 | 359.804 | 365.208 | 370.612 | 376.016 | 381.42 |   |
|   | L01 + L02 together | 3846.78 | 4038.9 | 4258.16 | 4389.36 | 4545.28 | 4624.29 | 4703.29 | 4782.29 | 4861.3 | 4940.3 | 5019.3 | 5098.31 |   |
|   | Room left inside the two commits (4,500) | 653.219 | 461.104 | 241.844 | 110.635 | -45.2831 | -124.286 | -203.289 | -282.293 | -361.296 | -440.299 | -519.302 | -598.305 |   |
|   | Must move from L01 to L02 to stay in commit | 554.302 | 732.289 | 935.329 | 1057.11 | 1201.69 | 1275.29 | 1348.89 | 1422.49 | 1496.09 | 1569.69 | 1643.29 | 1716.89 |   |
|   | L01 overage, August to November 2026 |   | 2748.49 |   |   |   |   |   |   |   |   |   |   |   |
| Nearly all of this is inbound traffic. Moving it means changing how our addresses are announced to the two carriers. The local-pref setting only steers outbound. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The register does not show notice periods or renewal terms for either contract. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Daily evidence**

| Bedford and Lakewood, day by day |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Bedford worsens from June 11 (storm). Lakewood worsens from June 19 (cabinet work). Loss is the average of hours 19:00 to 23:00. |   |   |   |   |   |   |   |   |   |   |
| Date | L10 signal, avg dBm (design -40) | L10 busy-hour modulation | L10 busy-hour capacity Mbps | L10 packets dropped at Garfield, % | Bedford evening loss % | Bedford evening round trip ms | L05 signal, avg dBm (design -42) | Lakewood switch input errors, % | Lakewood evening loss % | Lakewood loss, all other hours % |
| 2026-06-01 | -40.9 | 1024QAM | 700 | 0 | 0.0075 | 2.575 | -41.9 | 0 | 0.01 | 0.008 |
| 2026-06-02 | -41.2 | 1024QAM | 700 | 0 | 0.0075 | 2.575 | -42.7 | 0 | 0.005 | 0.006 |
| 2026-06-03 | -41.2 | 1024QAM | 700 | 0 | 0.01 | 2.65 | -43 | 0 | 0.0025 | 0.0045 |
| 2026-06-04 | -40.7 | 1024QAM | 700 | 0 | 0.0025 | 2.8 | -42.4 | 0 | 0.0025 | 0.007 |
| 2026-06-05 | -40.7 | 1024QAM | 700 | 0 | 0.0025 | 2.475 | -42.7 | 0 | 0 | 0.0105 |
| 2026-06-06 | -40.4 | 1024QAM | 700 | 0 | 0.0175 | 2.525 | -42.3 | 0 | 0.0125 | 0.01 |
| 2026-06-07 | -41.5 | 1024QAM | 700 | 0 | 0.01 | 2.7 | -42.4 | 0 | 0.0175 | 0.005 |
| 2026-06-08 | -40.5 | 1024QAM | 700 | 0 | 0.0075 | 2.575 | -42.5 | 0 | 0.0075 | 0.0075 |
| 2026-06-09 | -39.9 | 1024QAM | 700 | 0 | 0 | 2.65 | -42.7 | 0 | 0.0075 | 0.0085 |
| 2026-06-10 | -40.4 | 1024QAM | 700 | 0 | 0.0025 | 2.675 | -43.6 | 0 | 0.005 | 0.0075 |
| 2026-06-11 | -44.9 | 128QAM | 490 | 0.0016 | 0.375 | 15.9 | -42.6 | 0 | 0.0075 | 0.007 |
| 2026-06-12 | -56.6 | 128QAM | 490 | 0.0005 | 0.1225 | 11.575 | -42.2 | 0 | 0.0075 | 0.004 |
| 2026-06-13 | -57.2 | 128QAM | 490 | 0.0002 | 0.0425 | 9.425 | -42.4 | 0 | 0.0075 | 0.006 |
| 2026-06-14 | -58.2 | 128QAM | 490 | 0 | 0.0075 | 9.925 | -41.9 | 0 | 0.0025 | 0.0045 |
| 2026-06-15 | -56.5 | 128QAM | 490 | 0.0024 | 0.6475 | 20.125 | -42.8 | 0 | 0.0075 | 0.008 |
| 2026-06-16 | -57.6 | 128QAM | 490 | 0.0024 | 0.655 | 20.85 | -43 | 0 | 0 | 0.005 |
| 2026-06-17 | -58 | 128QAM | 490 | 0.0014 | 0.3175 | 17.175 | -42.1 | 0 | 0.0025 | 0.007 |
| 2026-06-18 | -57 | 128QAM | 490 | 0.0013 | 0.2925 | 15.375 | -43 | 0 | 0.0025 | 0.004 |
| 2026-06-19 | -57.7 | 128QAM | 490 | 0.0027 | 0.7225 | 20.675 | -42 | 0.0036 | 0.4725 | 0.706 |
| 2026-06-20 | -57.3 | 128QAM | 490 | 0.0007 | 0.1425 | 14.45 | -43 | 0.0049 | 0.475 | 0.4845 |
| 2026-06-21 | -57.7 | 128QAM | 490 | 0.0028 | 0.755 | 21.475 | -42.6 | 0.0042 | 0.5275 | 0.4865 |
| 2026-06-22 | -58 | 128QAM | 490 | 0.0024 | 0.6275 | 17.475 | -42.3 | 0.0048 | 0.4975 | 0.478 |
| 2026-06-23 | -56.5 | 128QAM | 490 | 0.0008 | 0.175 | 12.775 | -42.8 | 0.0043 | 0.5 | 0.4445 |
| 2026-06-24 | -57.4 | 128QAM | 490 | 0.0006 | 0.1325 | 12.525 | -42.4 | 0.0052 | 0.4125 | 0.467 |
| 2026-06-25 | -57.6 | 128QAM | 490 | 0.0019 | 0.51 | 18.65 | -42.6 | 0.0045 | 0.435 | 0.47 |
| 2026-06-26 | -58 | 128QAM | 490 | 0.0022 | 0.5625 | 18.275 | -43.1 | 0.0045 | 0.455 | 0.4585 |
| 2026-06-27 | -57.6 | 128QAM | 490 | 0.0009 | 0.23 | 14.025 | -42 | 0.0045 | 0.4575 | 0.4645 |
| 2026-06-28 | -56.9 | 128QAM | 490 | 0.0006 | 0.1425 | 12.875 | -41.9 | 0.0041 | 0.46 | 0.4315 |
| 2026-06-29 | -56.9 | 128QAM | 490 | 0.0012 | 0.3125 | 14.6 | -42.9 | 0.0047 | 0.485 | 0.459 |
| 2026-06-30 | -57.4 | 128QAM | 490 | 0.0019 | 0.495 | 20.2 | -42.4 | 0.0046 | 0.4075 | 0.505 |
| June 19 Lakewood "all other hours" includes the 6 minutes of planned work. |   |   |   |   |   |   |   |   |   |   |
| L05 faded in rain on June 3, 11, 18 and 25 (lowest modulation QPSK or 16QAM). The register lists this as normal, and busy-hour capacity stayed at 2,000 Mbps. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Interface errors**

| Input errors by interface, June 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| NET-04: investigate above 0.001% of packets in a day. |   |   |   |   |   |
| Link | Interface | Days above limit | Worst day | Worst day, % of packets | Site |
| L01 | ROC-CR1 xe-0/0/0 | 0 | 2026-06-25 | 0 | ROC |
| L02 | ROC-CR2 xe-0/0/0 | 0 | 2026-06-09 | 0 | ROC |
| L03 | ROC-CR2 ge-0/1/0 | 0 | 2026-06-27 | 0 | ROC |
| L04 | DET-AG1 xe-0/0/0 | 0 | 2026-06-24 | 0 | DET |
| L04 | ROC-CR1 xe-0/0/2 | 0 | 2026-06-08 | 0 | ROC |
| L05 | DET-AG1 xe-0/0/3 | 0 | 2026-06-18 | 0 | DET |
| L05 | LKW-SW1 sfp1 | 12 | 2026-06-24 | 0.0052 | LKW |
| L06 | DET-AG1 xe-0/0/4 | 0 | 2026-06-30 | 0 | DET |
| L06 | PAR-AG1 xe-0/0/0 | 0 | 2026-06-29 | 0 | PAR |
| L07 | BRK-SW1 sfp1 | 0 | 2026-06-02 | 0 | BRK |
| L07 | PAR-AG1 ge-0/0/5 | 0 | 2026-06-19 | 0 | PAR |
| L08 | EUC-SW1 sfp1 | 0 | 2026-06-12 | 0 | EUC |
| L08 | ROC-CR2 ge-0/1/3 | 0 | 2026-06-08 | 0 | ROC |
| L09 | GAR-AG1 ge-0/0/0 | 0 | 2026-06-20 | 0 | GAR |
| L09 | ROC-CR2 ge-0/1/4 | 0 | 2026-06-06 | 0 | ROC |
| L10 | BED-SW1 sfp1 | 0 | 2026-06-26 | 0 | BED |
| L10 | GAR-AG1 ge-0/0/3 | 0 | 2026-06-11 | 0 | GAR |
| L11 | BED-SW1 ge-0/0/4 | 0 | 2026-06-28 | 0 | BED |
| L11 | SOL-SW1 ge-0/0/1 | 0 | 2026-06-16 | 0 | SOL |
| L12 | GAR-AG1 ge-0/0/4 | 0 | 2026-06-24 | 0 | GAR |
| L12 | PAR-AG1 ge-0/0/6 | 0 | 2026-06-25 | 0 | PAR |
| L11 runs a steady 0.00015% a day, normal for an unlicensed radio and well under the limit. |   |   |   |   |   |

**Sheet: June 5-min**

| Time | L01 ROC-CR1 xe-0/0/0 in | L01 ROC-CR1 xe-0/0/0 out | L02 ROC-CR2 xe-0/0/0 in | L02 ROC-CR2 xe-0/0/0 out | L03 ROC-CR2 ge-0/1/0 in | L03 ROC-CR2 ge-0/1/0 out | L04 ROC-CR1 xe-0/0/2 in | L04 ROC-CR1 xe-0/0/2 out | L05 DET-AG1 xe-0/0/3 in | L05 DET-AG1 xe-0/0/3 out | L06 DET-AG1 xe-0/0/4 in | L06 DET-AG1 xe-0/0/4 out | L07 PAR-AG1 ge-0/0/5 in | L07 PAR-AG1 ge-0/0/5 out | L08 ROC-CR2 ge-0/1/3 in |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-06-01 | 1682.2 | 216.8 | 141.1 | 24 | 269.9 | 27.8 | 100.5 | 922.5 | 26.3 | 306.6 | 37.4 | 433.3 | 13.3 | 149.9 | 23.4 |
| 2026-06-01 00:05 | 1644.1 | 219.5 | 132.4 | 23 | 262.3 | 28.4 | 99.7 | 888.9 | 26.8 | 301.7 | 35.6 | 410.6 | 12.1 | 146 | 20.2 |
| 2026-06-01 00:10 | 1612.9 | 213 | 133.9 | 23.4 | 256.5 | 27.5 | 96.9 | 874.1 | 28 | 305.4 | 34.5 | 401.2 | 11.9 | 144.1 | 21.3 |
| 2026-06-01 00:15 | 1556 | 200.7 | 129 | 22.2 | 249.7 | 26.5 | 88.3 | 835.8 | 24 | 294 | 33.2 | 384.9 | 12.7 | 141.4 | 20.1 |
| 2026-06-01 00:20 | 1511.6 | 208.7 | 124 | 22.3 | 247.7 | 27.5 | 86.3 | 813.2 | 21.7 | 281.3 | 33.3 | 384.4 | 13.2 | 137.4 | 20 |
| 2026-06-01 00:25 | 1483.5 | 198.1 | 123 | 21.5 | 240.3 | 25.7 | 91 | 803.4 | 19.8 | 266 | 36.3 | 389.3 | 14.3 | 134.6 | 19.9 |
| 2026-06-01 00:30 | 1432.1 | 191.6 | 115.7 | 20.5 | 231.9 | 25.4 | 84.9 | 770.7 | 20.4 | 265.6 | 33.2 | 366.9 | 13.7 | 127.7 | 18.9 |
| 2026-06-01 00:35 | 1409.5 | 202 | 116.8 | 22.1 | 225.7 | 25.9 | 82.1 | 741.7 | 18.8 | 252 | 33.6 | 350.7 | 12.3 | 123.2 | 20.7 |
| 2026-06-01 00:40 | 1365.8 | 203.7 | 117.3 | 23.1 | 214 | 25.9 | 82.7 | 729.9 | 18.2 | 240 | 32.6 | 343.9 | 13 | 122.1 | 18.2 |
| 2026-06-01 00:45 | 1317.3 | 174.8 | 115.4 | 20.6 | 214 | 23.4 | 77.9 | 703.8 | 18.3 | 232 | 30.9 | 335.4 | 12.6 | 118.3 | 18.9 |
| 2026-06-01 00:50 | 1264.5 | 168.6 | 112.9 | 19.9 | 203 | 22 | 75.5 | 694.5 | 18 | 231.8 | 29.8 | 327.9 | 11.7 | 114 | 16.5 |
| 2026-06-01 00:55 | 1210.8 | 168.8 | 105.9 | 19.6 | 193.8 | 21.7 | 71.9 | 652.9 | 17.2 | 219 | 26.9 | 303.3 | 9.6 | 104.7 | 18.2 |
| 2026-06-01 01:00 | 1169 | 150.3 | 100.6 | 16.8 | 190.6 | 19.9 | 68.1 | 626.8 | 16.4 | 215.7 | 25.5 | 280 | 9.6 | 101.8 | 16.7 |
| 2026-06-01 01:05 | 1131.7 | 149.1 | 99.8 | 17.6 | 183.9 | 19.9 | 67.4 | 616.7 | 17.8 | 211.1 | 24.2 | 272.8 | 9.6 | 103.2 | 16.7 |
| 2026-06-01 01:10 | 1116 | 142.7 | 91.4 | 15.9 | 175.1 | 18.5 | 66.2 | 605.2 | 17 | 206.8 | 24.2 | 269.1 | 8.2 | 98.2 | 15.4 |
| 2026-06-01 01:15 | 1068.6 | 146.5 | 89.1 | 15.8 | 171.7 | 19.4 | 68.7 | 589 | 17.6 | 205.2 | 24 | 259.3 | 9 | 93.8 | 15.6 |
| 2026-06-01 01:20 | 1032.3 | 137.6 | 81.7 | 14.6 | 164.4 | 17.9 | 62.1 | 566 | 16.8 | 200.1 | 22.1 | 247.2 | 8.1 | 88.3 | 15.4 |
| 2026-06-01 01:25 | 996.2 | 130.7 | 79.4 | 14 | 156.2 | 16.5 | 63.6 | 551.3 | 15.6 | 185.9 | 23.7 | 252.4 | 8 | 87.2 | 14.7 |
| 2026-06-01 01:30 | 956.9 | 126.1 | 80.4 | 13.7 | 159.3 | 17.3 | 56.8 | 518.6 | 14.4 | 168.5 | 20.7 | 236.2 | 7.7 | 83 | 14.3 |
| 2026-06-01 01:35 | 938.8 | 130.3 | 79.3 | 14.9 | 145.7 | 16.7 | 57.3 | 504.7 | 14.9 | 167.1 | 19 | 228.5 | 7 | 80 | 14.6 |
| 2026-06-01 01:40 | 907.1 | 122.6 | 78.6 | 14.2 | 141.6 | 16.1 | 53.2 | 491 | 12.9 | 165.1 | 18 | 219.9 | 6 | 79.2 | 13.6 |
| 2026-06-01 01:45 | 876.3 | 122.5 | 74.6 | 13.9 | 141.5 | 16.2 | 55.1 | 474.9 | 12.3 | 158.3 | 19.2 | 217.7 | 6.3 | 78.4 | 14.5 |
| 2026-06-01 01:50 | 863 | 112.4 | 70.3 | 12.3 | 133.1 | 14.5 | 54 | 462.2 | 12.7 | 152.8 | 18.8 | 212.3 | 6.1 | 76.1 | 13.5 |
| 2026-06-01 01:55 | 831.4 | 111.3 | 66.1 | 12 | 128.9 | 14.2 | 51.9 | 441.4 | 13 | 143.7 | 18.3 | 205.6 | 6.8 | 72.3 | 12.3 |
| 2026-06-01 02:00 | 790.4 | 101.2 | 63.3 | 11 | 126.5 | 13.5 | 49.7 | 423.3 | 12.4 | 136.2 | 17.3 | 197.1 | 6.3 | 67.9 | 11 |
| 2026-06-01 02:05 | 789 | 103.7 | 64.9 | 11.9 | 124.2 | 13.4 | 48.7 | 423.7 | 12.8 | 139.3 | 16.1 | 197.4 | 5.6 | 67.3 | 10.2 |
| 2026-06-01 02:10 | 782.2 | 102 | 62.5 | 10.9 | 119.6 | 13.2 | 48 | 415.8 | 13 | 137.7 | 16.2 | 189.6 | 5.5 | 67.2 | 10.3 |
| 2026-06-01 02:15 | 762.8 | 101.4 | 63.7 | 11.6 | 120.8 | 13.5 | 44.4 | 408.6 | 11.7 | 137.4 | 14.7 | 185.3 | 4.6 | 66 | 10.6 |
| 2026-06-01 02:20 | 756.6 | 97.3 | 59.6 | 10.1 | 117 | 12.6 | 43.1 | 402.8 | 12.1 | 135.1 | 13.8 | 181.2 | 4.4 | 64.6 | 9.9 |
| 2026-06-01 02:25 | 737.4 | 99.1 | 53.9 | 10.2 | 112.8 | 12.5 | 44.3 | 390.4 | 11.6 | 127.8 | 17.3 | 177 | 5.2 | 64.2 | 9.6 |
| 2026-06-01 02:30 | 736.4 | 99.6 | 53.8 | 9.6 | 115.8 | 12.8 | 44.6 | 391.9 | 11.8 | 129.8 | 15.5 | 175.8 | 5 | 63.8 | 10.7 |
| 2026-06-01 02:35 | 713 | 93.5 | 50 | 9.2 | 113.7 | 12.2 | 40.4 | 381.8 | 11 | 128.1 | 15.4 | 174.6 | 5.2 | 62.5 | 10.6 |
| 2026-06-01 02:40 | 716.3 | 98.2 | 52 | 9.3 | 111.2 | 13 | 40.3 | 376.4 | 10.9 | 124.5 | 15 | 172.2 | 5.9 | 61.5 | 10.6 |
| 2026-06-01 02:45 | 710.1 | 94 | 52.8 | 9.2 | 111.4 | 12.4 | 39.7 | 372.6 | 11.5 | 121.8 | 14.6 | 173.8 | 5.1 | 61.7 | 10.8 |
| 2026-06-01 02:50 | 702.6 | 95.7 | 52 | 9.3 | 107.9 | 12.2 | 41.2 | 363 | 13.1 | 118.4 | 13.5 | 170.3 | 5.6 | 60 | 10.4 |
| 2026-06-01 02:55 | 686.6 | 93.5 | 50.5 | 9.7 | 106.7 | 11.8 | 41.7 | 353.2 | 12.1 | 115.4 | 14.3 | 165.2 | 4.7 | 58.5 | 10 |
| 2026-06-01 03:00 | 674.5 | 84 | 50.4 | 8.3 | 107.2 | 10.8 | 40.1 | 356.9 | 10.5 | 113.6 | 14.4 | 168.5 | 4.9 | 59.8 | 9.6 |
| 2026-06-01 03:05 | 671.3 | 86.1 | 48.8 | 8.4 | 104.6 | 11.2 | 40.7 | 349.5 | 11.2 | 109.5 | 14 | 163.2 | 5.5 | 59.3 | 9.6 |
| 2026-06-01 03:10 | 654 | 84.2 | 49.5 | 9 | 101.8 | 11.2 | 40.8 | 349.3 | 11.3 | 108.8 | 15.5 | 165.6 | 5.3 | 57 | 9.8 |
| 2026-06-01 03:15 | 649 | 84.3 | 50.7 | 9 | 101.9 | 11 | 40 | 339.2 | 10.3 | 103.2 | 15.7 | 161.3 | 5.5 | 57.8 | 10.3 |
| 2026-06-01 03:20 | 636.5 | 85.2 | 49.2 | 8.9 | 103.8 | 11.5 | 38.7 | 330.9 | 9.8 | 103.4 | 15.7 | 157.4 | 5.1 | 54.1 | 10.1 |
| 2026-06-01 03:25 | 620.2 | 86.5 | 45.8 | 8.8 | 100.5 | 11.8 | 40.3 | 329.6 | 9.6 | 103 | 16.3 | 156.1 | 5.3 | 52.6 | 9.3 |
| 2026-06-01 03:30 | 621.9 | 87 | 48 | 9 | 98.3 | 11.5 | 39.9 | 325.4 | 10.1 | 101.9 | 14.6 | 153.7 | 5.1 | 53 | 8.8 |
| 2026-06-01 03:35 | 612.3 | 84.4 | 48.5 | 9.1 | 95.8 | 11.4 | 37.9 | 320.2 | 10 | 100.2 | 14.8 | 149.2 | 5.2 | 53.4 | 8.7 |
| 2026-06-01 03:40 | 598 | 86.7 | 48.6 | 9.7 | 96.9 | 12 | 35.5 | 317.5 | 9.5 | 99.1 | 13.7 | 148.5 | 5.4 | 53.6 | 9.1 |
| 2026-06-01 03:45 | 585.3 | 81.1 | 47.3 | 8.6 | 94.5 | 10.8 | 35.5 | 303.5 | 9.6 | 94.9 | 13.8 | 143.7 | 5 | 52.1 | 9.3 |
| 2026-06-01 03:50 | 571.4 | 75.1 | 44.2 | 7.8 | 91.1 | 9.9 | 33.9 | 295.3 | 8.8 | 92.6 | 14.3 | 139.5 | 4.6 | 48.1 | 8.3 |
| 2026-06-01 03:55 | 560.7 | 75.6 | 45.7 | 8.6 | 94.1 | 10.4 | 32 | 287.7 | 8 | 93.2 | 13.6 | 133.3 | 4.4 | 46.1 | 8 |
| 2026-06-01 04:00 | 541.8 | 70.8 | 44.3 | 7.6 | 92.5 | 10.2 | 29.6 | 280.4 | 7.8 | 88.8 | 12.2 | 131.9 | 4.4 | 46.6 | 9 |
| 2026-06-01 04:05 | 552.8 | 70.2 | 46.5 | 8.2 | 90.9 | 9.9 | 29.5 | 288.4 | 8.8 | 92.9 | 12 | 138.1 | 4.4 | 49 | 8.3 |
| 2026-06-01 04:10 | 576.2 | 71.7 | 49 | 8.8 | 92 | 9.3 | 30.3 | 296.2 | 8.5 | 93.7 | 11.8 | 142.2 | 4.4 | 48.5 | 8.7 |
| 2026-06-01 04:15 | 571.2 | 74.2 | 48.9 | 8.6 | 93.7 | 10 | 32.1 | 300.2 | 9.6 | 95.9 | 11.8 | 143.2 | 4 | 48.6 | 8.1 |
| 2026-06-01 04:20 | 580.7 | 77.9 | 50.5 | 9 | 95.6 | 10.6 | 31.4 | 299.4 | 9.6 | 97.2 | 11.9 | 137.9 | 4.1 | 49 | 8.4 |
| 2026-06-01 04:25 | 582.6 | 81.2 | 51.9 | 10.1 | 94.4 | 11.3 | 30.7 | 298.2 | 8.7 | 92.9 | 11.9 | 141.3 | 4 | 49.2 | 8.2 |
| 2026-06-01 04:30 | 584.9 | 84.5 | 49.5 | 9.6 | 94.8 | 11.6 | 32.2 | 301.7 | 9.1 | 92.1 | 11.9 | 142.1 | 4.2 | 49.1 | 8.1 |
| 2026-06-01 04:35 | 587.4 | 81.9 | 50.9 | 9.9 | 94.7 | 11.2 | 32.6 | 309 | 9.6 | 95.9 | 12.4 | 144.9 | 4.4 | 49 | 8 |
| 2026-06-01 04:40 | 603.4 | 82 | 51.6 | 9.5 | 95.1 | 10.5 | 34.4 | 315.9 | 9.4 | 98.3 | 13.3 | 147 | 4.7 | 49.2 | 9.3 |
| 2026-06-01 04:45 | 617.5 | 87.2 | 52.8 | 10.3 | 96.5 | 11.5 | 34.4 | 312.1 | 10 | 97.8 | 12.2 | 144.5 | 3.8 | 48.5 | 10.4 |
| 2026-06-01 04:50 | 619.5 | 84.7 | 54.5 | 10.4 | 96.3 | 11.1 | 33.5 | 315.6 | 9.5 | 102.3 | 11.8 | 144.9 | 4.7 | 49.2 | 9.5 |

… (8,581 more rows and more columns in the original file)

**Sheet: Evening probes**

| Hour start | Site | Probes sent | RTT avg ms | RTT max ms | Loss % |
|---|---|---|---|---|---|
| 2026-06-01 19:00 | DET | 3600 | 0.7 | 3.3 | 0 |
| 2026-06-01 19:00 | LKW | 3600 | 1.1 | 2.9 | 0 |
| 2026-06-01 19:00 | PAR | 3600 | 2.3 | 4.9 | 0 |
| 2026-06-01 19:00 | BRK | 3600 | 2.9 | 9.8 | 0 |
| 2026-06-01 19:00 | EUC | 3600 | 1.5 | 3.7 | 0 |
| 2026-06-01 19:00 | GAR | 3600 | 1.2 | 3.4 | 0 |
| 2026-06-01 19:00 | BED | 3600 | 2.5 | 9 | 0 |
| 2026-06-01 19:00 | SOL | 3600 | 6.7 | 13 | 0.01 |
| 2026-06-01 20:00 | DET | 3600 | 0.7 | 1.9 | 0.01 |
| 2026-06-01 20:00 | LKW | 3600 | 1.1 | 2.9 | 0.01 |
| 2026-06-01 20:00 | PAR | 3600 | 2.3 | 6.3 | 0.03 |
| 2026-06-01 20:00 | BRK | 3600 | 3.1 | 7.7 | 0.01 |
| 2026-06-01 20:00 | EUC | 3600 | 1.4 | 6.4 | 0.01 |
| 2026-06-01 20:00 | GAR | 3600 | 1.4 | 5.1 | 0 |
| 2026-06-01 20:00 | BED | 3600 | 2.7 | 9.2 | 0.03 |
| 2026-06-01 20:00 | SOL | 3600 | 7 | 24.5 | 0 |
| 2026-06-01 21:00 | DET | 3600 | 0.7 | 4.2 | 0.01 |
| 2026-06-01 21:00 | LKW | 3600 | 1.1 | 2.4 | 0 |
| 2026-06-01 21:00 | PAR | 3600 | 2.5 | 6.2 | 0 |
| 2026-06-01 21:00 | BRK | 3600 | 3.3 | 12.2 | 0 |
| 2026-06-01 21:00 | EUC | 3600 | 1.4 | 4.1 | 0 |
| 2026-06-01 21:00 | GAR | 3600 | 1.4 | 3.4 | 0.01 |
| 2026-06-01 21:00 | BED | 3600 | 2.8 | 7.4 | 0 |
| 2026-06-01 21:00 | SOL | 3600 | 7.2 | 20.1 | 0.03 |
| 2026-06-01 22:00 | DET | 3600 | 0.7 | 2.3 | 0 |
| 2026-06-01 22:00 | LKW | 3600 | 1 | 3.4 | 0.03 |
| 2026-06-01 22:00 | PAR | 3600 | 2 | 7.5 | 0 |
| 2026-06-01 22:00 | BRK | 3600 | 2.8 | 5.3 | 0.03 |
| 2026-06-01 22:00 | EUC | 3600 | 1.4 | 4.8 | 0.01 |
| 2026-06-01 22:00 | GAR | 3600 | 1.1 | 3.9 | 0.01 |
| 2026-06-01 22:00 | BED | 3600 | 2.3 | 6.6 | 0 |
| 2026-06-01 22:00 | SOL | 3600 | 6.5 | 24.9 | 0 |
| 2026-06-02 19:00 | DET | 3600 | 0.7 | 2.5 | 0.01 |
| 2026-06-02 19:00 | LKW | 3600 | 1.2 | 2.3 | 0.01 |
| 2026-06-02 19:00 | PAR | 3600 | 2.3 | 6 | 0.03 |
| 2026-06-02 19:00 | BRK | 3600 | 3 | 8.6 | 0 |
| 2026-06-02 19:00 | EUC | 3600 | 1.5 | 4.1 | 0 |
| 2026-06-02 19:00 | GAR | 3600 | 1.3 | 4.5 | 0.01 |
| 2026-06-02 19:00 | BED | 3600 | 2.5 | 8.9 | 0.03 |
| 2026-06-02 19:00 | SOL | 3600 | 6.9 | 17.4 | 0.03 |
| 2026-06-02 20:00 | DET | 3600 | 0.7 | 5.9 | 0 |
| 2026-06-02 20:00 | LKW | 3600 | 1.1 | 2.6 | 0.01 |
| 2026-06-02 20:00 | PAR | 3600 | 2.5 | 5.6 | 0.01 |
| 2026-06-02 20:00 | BRK | 3600 | 3.3 | 8 | 0.01 |
| 2026-06-02 20:00 | EUC | 3600 | 1.5 | 6.8 | 0 |
| 2026-06-02 20:00 | GAR | 3600 | 1.3 | 2.8 | 0.01 |
| 2026-06-02 20:00 | BED | 3600 | 2.8 | 6.3 | 0 |
| 2026-06-02 20:00 | SOL | 3600 | 6.8 | 15.3 | 0 |
| 2026-06-02 21:00 | DET | 3600 | 0.7 | 2.8 | 0.01 |
| 2026-06-02 21:00 | LKW | 3600 | 1.1 | 4.2 | 0 |
| 2026-06-02 21:00 | PAR | 3600 | 2.6 | 8.1 | 0.03 |
| 2026-06-02 21:00 | BRK | 3600 | 3.4 | 7.9 | 0 |
| 2026-06-02 21:00 | EUC | 3600 | 1.5 | 8.2 | 0.03 |
| 2026-06-02 21:00 | GAR | 3600 | 1.4 | 7.9 | 0 |
| 2026-06-02 21:00 | BED | 3600 | 2.7 | 6.3 | 0 |
| 2026-06-02 21:00 | SOL | 3600 | 6.5 | 21.6 | 0.01 |
| 2026-06-02 22:00 | DET | 3600 | 0.7 | 2.2 | 0.01 |
| 2026-06-02 22:00 | LKW | 3600 | 1.1 | 2.4 | 0 |
| 2026-06-02 22:00 | PAR | 3600 | 2 | 6.2 | 0 |

… (901 more rows in the original file)
