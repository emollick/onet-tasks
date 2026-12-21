# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Memo\_Q3\_Systems\_Records\_WT-2023-11.docx

[Open the file](output/Memo_Q3_Systems_Records_WT-2023-11.docx) · Word document, 39 KB

**MEMO**

**To:** Lori Friedman, Director of IT  
**Date:** May 14, 2026  
**Subject:** Third quarter systems records, WT-2023-11: Quincy misses as well as Hull

**What you told Shirley does not hold.** Hull misses, and so does Quincy, by 0.01 of a point. Long Wharf and Hingham pass. We owe the Authority **\$7,500**. Shirley needs the corrected position before she briefs the board on Monday.

| **Terminal** | **Counted downtime** | **Excluded** | **Availability** | **Standard 99.90%** | **Credit owed** |
|--------------|----------------------|--------------|------------------|---------------------|-----------------|
| Long Wharf   | 33 min               | 6 min        | 99.97%           | Met                 | \$0             |
| Hingham      | 8 min                | 7 min        | 99.99%           | Met                 | \$0             |
| **Hull**     | 1,175 min            | 7 min        | **99.08%**       | **Missed by 0.82**  | \$6,750         |
| **Quincy**   | 140 min              | 46 min       | **99.89%**       | **Missed by 0.01**  | \$750           |
| **Total**    |                      |              |                  |                     | **\$7,500**     |

##### Why Quincy misses

Quincy would have passed at 134 minutes. It had 140: a Shawmut router failure on April 3 (47), a failed Shawmut optic on April 11 (41) and our own router upgrade on April 21 (52).

- **April 3 cannot be excluded.** William told Denise it was a power failure in the Authority's building. He relied on the Quincy UPS log, whose clock runs an hour behind in summer. The building did lose power, but at 15:02, after the network was back. The outage at 14:01 was a failed line card at Shawmut. Shawmut sent him that notice on April 9, and I found no correction to Denise. The workbook has a page with the support she asked for, and it shows the time counts.

- **April 21 would have been excluded with one more day's notice.** Denise received the notice on April 13. Patriots' Day left four Business Days and Exhibit F requires five. With valid notice, Quincy would be at 99.93%.

##### Why Hull misses

The dead switch on March 6 cost 525 minutes, the fiber cut on April 27 cost 284 and the February storm cost 184. Five other outages add 182. One of them, the dish realignment on February 26, counts because Denise had only one day's notice.

##### Know this before the workbook goes out

- **The Long Wharf upgrade did not hold.** William never committed it, and two hours later the switch went back to the old software, outside the notice window. Those 7 minutes count. His handover note says every 9200L except Quincy is on 17.12.04; only Hingham is.

- **Hull was down for 48 minutes on April 12 and nobody logged it.** The NMS was off for patching. The equipment records point to a power cut at the pier shed. Power at Hull is our responsibility, so it counts. I have no utility report to confirm the cause.

- **The core switch did not restart on March 19.** The NMS misread its uptime counter, which rolls over at 497 days. The switch has been up since November 2024. William's \$9,800 replacement request rests on that restart.

- **The switch now at Hull is our old spare, not the warranty replacement.** The replacement is still sealed at Charlestown. The dead switch is there too, and Back Bay will invoice \$3,140 if it does not reach them by May 22.

- **I corrected William's log.** His outage times were a few minutes off, and the March 11 entry was in UTC. The times now come from syslog. I added 18 events that were not in his log. Each changed or added entry says so.

- **The workbook admits some gaps.** Syslog shows 19 configuration sessions by William with no record of what he changed. A shop switch at Charlestown and two servers are not in his register, and no software versions are on file for the access points.

##### Two questions for you

1.  **Does anything used for ticketing at Hingham depend on the pier-end Wi-Fi?** That access point was dead from April 20 to 23. I did not count it, because the only complaint was about Wi-Fi. If ticketing uses it, Hingham falls to about 96.9% and the credit there is \$23,250. Settle this before you send the workbook.

2.  **What do our Shawmut terms give us for outages?** The contract is not in the folder. On April 6 Shawmut refused a credit for April 3 because it blamed our power. Its own April 9 notice contradicts that.

##### Still open

Owners and dates are my proposals.

| **Item**                                                                                                                                      | **Owner**                     | **Date**                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|-------------------------------------|
| Tell Shirley that Quincy also misses and the credit is \$7,500                                                                                | Lori                          | Fri May 15                          |
| Confirm whether ticketing at Hingham uses the pier-end Wi-Fi                                                                                  | Alejandra                     | Fri May 15, before sending          |
| Send the workbook to Denise and withdraw William's April 3 exclusion request                                                                  | Lori                          | Fri May 15 (due)                    |
| Ship the dead Hull switch, S/N JAE2533110F, under RMA 80441726                                                                                | Alejandra                     | Mon May 18; must arrive by May 22   |
| Confirm William's access is closed and change shared passwords. Look into 137 failed logins on the routers from 48 of our own addresses       | Alejandra                     | Mon May 18                          |
| Get South Shore's report on the May 6 Hull visit and the cause of the April 30 outage. Hull already has 52 minutes down in the fourth quarter | Alejandra, from Gregory Olson | Wed May 20                          |
| Reopen Shawmut ticket 772018 and claim credits for March 30 and April 3, 11 and 27                                                            | Lori                          | Fri May 22                          |
| Plan the Long Wharf upgrade again, then Quincy and Hull, with five clear Business Days' notice                                                | Alejandra                     | Plan by Fri May 29                  |
| Tag the new spare, complete the register gaps, correct the Quincy UPS clock                                                                   | Alejandra                     | Fri May 29                          |
| Decide on a UPS at Hull and on adding Hull to the Hingham LTE backup. The backup would have saved about 330 of Hull's minutes                 | Lori                          | Fri June 12                         |
| Close ticket HD-20533 and drop the restart as grounds for the \$9,800                                                                         | Lori                          | Tue June 30, before the July budget |

## WT-2023-11\_Q3\_Systems\_Records\_Feb-Apr2026.xlsx

[Open the file](output/WT-2023-11_Q3_Systems_Records_Feb-Apr2026.xlsx) · Excel workbook, 53 KB

**Sheet: Event Log**

| FORT POINT HARBOR LINES - NETWORK EVENT LOG - Contract Q3 (Feb-Apr 2026) |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Exhibit F, F-6(a). Entries 311 to 320 were begun by W. Carpenter and corrected against the system records. Entries 321 to 338 were added in May 2026. All are in date order. |   |   |   |   |   |   |   |   |   |   |
| Times are local prevailing time, to the minute, seconds disregarded (F-2(e)). Syslog and Shawmut records are in UTC and have been converted. Every record cited is copied or quoted on the sheet Source Records. |   |   |   |   |   |   |   |   |   |   |
| Not listed: 30 NMS warnings for CPU, memory or interface errors. Each cleared by itself within 20 minutes and no service was lost. |   |   |   |   |   |   |   |   |   |   |
| No. | Start | End | Duration (min) | Terminals / sites | Equipment affected | Event and cause | How service was restored | Time counted or excluded | Source | Entered |
| 311 | 2026-02-04 02:12 | 2026-02-04 02:58 | 46 | Quincy | QCY-RTR1 (circuit SFN-EL-104417) | Planned carrier work. Shawmut Fiber moved the Quincy circuit to a new card. | Circuit came back when the carrier finished the move. | EXCLUDED, F-4(a). Notice received Jan 27; inside the 01:00-05:00 window. | Start: syslog line 543 (OPS-RTR1). End: syslog line 544 (OPS-RTR1). Also: NMS alert 88122; email 1/26, C. Armstrong to W. Carpenter; email 1/27, W. Carpenter to D. Burke. | W. Carpenter 2/4; times corrected May 2026 |
| 312 | 2026-02-10 09:36 | 2026-02-10 10:21 | 45 | Hingham | HNG-SW1 port Gi1/0/11 | Kiosk 3 only. A desktop switch had been plugged in behind the kiosk and the port shut itself off (BPDU guard). | Desktop switch removed and port re-enabled. | NO OUTAGE. One kiosk port; Hingham stayed Available. | Start: syslog line 1676 (HNG-SW1). End: syslog line 1684 (HNG-SW1). Also: ticket HD-20418. | W. Carpenter 2/10 |
| 313 | 2026-02-17 01:15 | 2026-02-17 01:43 | 28 | Ops Center | OPS-FW1, OPS-FW2 | Planned firewall software upgrade, one unit at a time, the other carrying traffic. | Each unit restarted on the new software; OPS-FW1 resumed as primary 01:43. | NO OUTAGE. No terminal lost service. Notice received Feb 5. | Start: NMS alert 88140. End: syslog line 2927 (OPS-FW1). Also: syslog lines 2925 (OPS-FW1), 2926 (OPS-FW2); ticket CHG-0231; email 2/5, W. Carpenter to D. Burke. | W. Carpenter 2/17; times corrected May 2026 |
| 321 | 2026-02-18 16:20 | 2026-02-18 16:27 | 7 | Quincy | Kiosk ports on QCY-SW1 (Gi1/0/9, 10, 14, 17, 22) | Loss of electrical supply at the terminal. Kiosks lost power; router, switch and access point stayed up (QCY-UPS1 on battery 16:20-16:26). | Electrical supply returned. | NO OUTAGE. Network equipment stayed Available. If it were treated as an Outage it would be excluded under F-4(b). | Start: syslog line 3281 (QCY-SW1). End: syslog line 3291 (QCY-SW1). Also: UPS log 02/18/2026; NMS uptime export. | Added May 2026 |
| 314-1 | 2026-02-22 21:47 | 2026-02-22 21:48 | 1 | Hull | HNG-RAD-A / HUL-RAD-B radio link | Radio link to Hull lost in wind and wet snow. The Hull dish was later found about 3 degrees off axis with a slack U-bolt (event 315). | Link recovered by itself. Dish realigned Feb 26. | RECORDED, NOT COUNTED. Under two minutes, F-2(d). | Start: syslog line 4031 (HNG-SW1). End: syslog line 4033 (HNG-SW1). Also: ticket HD-20451; email 2/24, W. Carpenter to G. Olson. | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-2 | 2026-02-22 22:31 | 2026-02-22 22:58 | 27 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. 2 interruptions less than ten minutes apart, one Outage under F-2(c). | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4041 (HNG-SW1). End: syslog line 4047 (HNG-SW1). Also: syslog lines 4043 (HNG-SW1), 4045 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-3 | 2026-02-23 00:12 | 2026-02-23 00:50 | 38 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. 3 interruptions less than ten minutes apart, one Outage under F-2(c). | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4052 (HNG-SW1). End: syslog line 4065 (HNG-SW1). Also: syslog lines 4054 (HNG-SW1), 4057 (HNG-SW1), 4060 (HNG-SW1), 4063 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-4 | 2026-02-23 02:05 | 2026-02-23 02:11 | 6 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4068 (HNG-SW1). End: syslog line 4070 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-5 | 2026-02-23 02:25 | 2026-02-23 03:33 | 68 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. 2 interruptions less than ten minutes apart, one Outage under F-2(c). | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4072 (HNG-SW1). End: syslog line 4078 (HNG-SW1). Also: syslog lines 4074 (HNG-SW1), 4076 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-6 | 2026-02-23 05:02 | 2026-02-23 05:03 | 1 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. | Link recovered by itself. Dish realigned Feb 26. | RECORDED, NOT COUNTED. Under two minutes, F-2(d). | Start: syslog line 4092 (HNG-SW1). End: syslog line 4094 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-7 | 2026-02-23 06:40 | 2026-02-23 07:21 | 41 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. 2 interruptions less than ten minutes apart, one Outage under F-2(c). | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4118 (HNG-SW1). End: syslog line 4130 (HNG-SW1). Also: syslog lines 4122 (HNG-SW1), 4124 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-8 | 2026-02-23 09:15 | 2026-02-23 09:16 | 1 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. | Link recovered by itself. Dish realigned Feb 26. | RECORDED, NOT COUNTED. Under two minutes, F-2(d). | Start: syslog line 4142 (HNG-SW1). End: syslog line 4144 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 314-9 | 2026-02-23 11:08 | 2026-02-23 11:12 | 4 | Hull | HNG-RAD-A / HUL-RAD-B radio link | As 314-1. | Link recovered by itself. Dish realigned Feb 26. | COUNTED at Hull. Weather is not Excluded Time (F-4). | Start: syslog line 4170 (HNG-SW1). End: syslog line 4173 (HNG-SW1). | W. Carpenter 2/24 as one entry ("all night"); split and timed May 2026 |
| 315 | 2026-02-26 10:22 | 2026-02-26 11:07 | 45 | Hull | HUL-RAD-B | South Shore Marine took the radio down to realign the dish after the storm. | Dish re-aimed, mount torqued, unit restarted. | COUNTED at Hull. Notice was received Feb 25, the day before. F-3 requires five Business Days. | Start: syslog line 4737 (HNG-SW1). End: syslog line 4746 (HNG-SW1). Also: NMS alert 88215; service report SR 26-0219; email 2/25, W. Carpenter to D. Burke. | W. Carpenter 2/26; times corrected May 2026 |
| 322 | 2026-03-02 19:44 | 2026-03-03 10:16 | 872 | Ops Center | OPS-CORE1, switch 2, power supply B | Power supply failed. Supply A carried the switch. | Supply replaced with the switch running. | NO OUTAGE. No terminal lost service. | Start: syslog line 5475 (OPS-CORE1). End: syslog line 5542 (OPS-CORE1). Also: ticket HD-20466. | Added May 2026 (job was in the maintenance record) |
| 316 | 2026-03-06 05:52 | 2026-03-06 14:37 | 525 | Hull | HUL-SW1 (FPL-0115) | Access switch failed, dead on both power supplies. | Cold spare FPL-0147 fitted and its configuration loaded. The link showed up at 14:21-14:27 and from 14:31 while the spare was still blank; service returned at 14:37. | COUNTED at Hull. Equipment failure is not Excluded Time (F-4). | Start: syslog line 6113 (HNG-SW1). End: syslog line 6180 (HUL-SW1). Also: syslog lines 6171 (HNG-SW1), 6175 (HNG-SW1), 6177 (HNG-SW1), 6179 (HUL-SW1); NMS alert 88226; ticket HD-20477; service report SR 26-0231. | W. Carpenter 3/6; times corrected May 2026 |
| 317 | 2026-03-11 07:18 | 2026-03-11 07:26 | 8 | Hingham, Hull | HNG-RTR1 | Router software crashed and the router restarted. Hull is fed through Hingham. The LTE backup is in the same router, so it was down too. | Router restarted by itself. | COUNTED at Hingham and at Hull. | Start: syslog line 6967 (OPS-RTR1). End: syslog line 6970 (OPS-RTR1). Also: syslog line 6972 (HNG-RTR1); NMS alerts 88235, 88247; ticket HD-20503; as-found capture 5/5. | W. Carpenter 3/11 (logged in UTC as 11:18-11:26); corrected to local time May 2026 |
| 318 | 2026-03-13 10:41 | 2026-03-16 08:00 | 4159 | Ops Center | OPS-FW1 | Firewall ran short of memory (conserve mode). OPS-FW2 took over at 10:42. | OPS-FW1 restarted the same morning; returned to primary Mar 16, 08:00. | NO OUTAGE. No terminal lost service. | Start: syslog line 7436 (OPS-FW1). End: syslog line 7882 (OPS-FW1). Also: syslog line 7437 (OPS-FW2); NMS alert 88258; ticket HD-20517. | W. Carpenter 3/16; end time added May 2026 |
| 319 | 2026-03-19 11:25 | 2026-03-19 11:25 | 0 | Ops Center | OPS-CORE1 | False alarm. The NMS reported a restart because the switch's uptime counter reached its 497-day limit and started again from zero at about 11:21. The switch did not restart. | Nothing to restore. | NO OUTAGE. No site lost service. | Start: NMS alert 88265. Also: syslog lines 8503 (OPS-CORE1), 8512 (OPS-CORE1); NMS uptime export; as-found capture 5/5; ticket HD-20533. | W. Carpenter 3/19 as a restart with all sites down 5 min; corrected May 2026 |
| 320 | 2026-03-24 01:13 | 2026-03-24 01:19 | 6 | Long Wharf | LW-SW1 | Planned switch software upgrade to 17.12.04; switch restarted. | Switch came back on 17.12.04. | EXCLUDED, F-4(a). Notice received Mar 13; inside the 01:00-03:00 window. | Start: syslog line 9292 (OPS-CORE1). End: syslog line 9294 (OPS-CORE1). Also: syslog lines 9291 (LW-SW1), 9296 (LW-SW1); NMS alert 88268; ticket CHG-0238; email 3/13, W. Carpenter to D. Burke. | W. Carpenter 3/24; times corrected May 2026 |
| 323 | 2026-03-24 03:10 | 2026-03-24 03:17 | 7 | Long Wharf | LW-SW1 | Second restart. The new software had been activated but not committed, and about two hours later the switch returned itself to 17.09.04a. | Switch came back on 17.09.04a. | COUNTED at Long Wharf. Outside the 01:00-03:00 window in the notice. | Start: syslog line 9313 (OPS-CORE1). End: syslog line 9315 (OPS-CORE1). Also: syslog line 9317 (LW-SW1); NMS alerts 88276, 88281; as-found capture 5/5. | Added May 2026 |
| 324 | 2026-03-26 05:41 | 2026-03-26 05:42 | 1 | Quincy | Kiosk ports on QCY-SW1 (Gi1/0/9, 10, 14, 17, 22) | Brief loss of electrical supply at the terminal. Kiosks lost power; router, switch and access point stayed up on QCY-UPS1. | Electrical supply returned. | NO OUTAGE. As event 321. | Start: syslog line 9775 (QCY-SW1). End: syslog line 9785 (QCY-SW1). Also: UPS log 03/26/2026. | Added May 2026 |
| 325 | 2026-03-30 09:12 | 2026-03-30 10:05 | 53 | Charlestown | CNY-RTR1 (circuit SFN-EL-104431) | Carrier failure. A Shawmut patch panel was disturbed during work in its Charlestown hut. | Carrier reseated the panel. | NOT APPLICABLE. Charlestown is not a Covered Terminal. | Start: syslog line 10451 (OPS-RTR1). End: syslog line 10459 (OPS-RTR1). Also: NMS alert 88290; ticket HD-20555; email 3/30, Shawmut NOC, ticket 771302. | Added May 2026 |
| 326 | 2026-03-31 08:00 | 2026-04-08 10:52 | 11692 | Quincy | QCY-UPS1 | UPS battery failed its self-test. | New battery fitted Apr 8; self-test passed 10:57. | NO OUTAGE. The UPS kept running and carried the load on Apr 3 (event 328). | Start: UPS log 03/31/2026. End: UPS log 04/08/2026. Also: UPS log 04/08/2026; ticket HD-20561; service report WO 58117. | Added May 2026 |
| 327 | 2026-04-03 14:01 | 2026-04-03 14:48 | 47 | Quincy | QCY-RTR1 (circuit SFN-EL-104417) | Carrier failure. A line card failed in Shawmut router BRT-AGG-02, Braintree. This was not the electrical supply; see sheet Quincy Apr 3. | Carrier router recovered. | COUNTED at Quincy. Carrier failure is not Excluded Time (F-4). | Start: syslog line 11372 (OPS-RTR1). End: syslog line 11381 (OPS-RTR1). Also: NMS alert 88301; ticket HD-20587; email 4/9, Shawmut NOC, network event NE-26-0417; email 4/6, C. Armstrong, ticket 772018. | Added May 2026 |
| 328 | 2026-04-03 15:02 | 2026-04-03 15:09 | 7 | Quincy | Kiosk ports on QCY-SW1 (Gi1/0/9, 10, 14, 17, 22) | Loss of electrical supply at the terminal, 14 minutes after event 327 had ended. Kiosks lost power; router, switch and access point stayed up on QCY-UPS1. | Electrical supply returned. | NO OUTAGE. As event 321. | Start: syslog line 11391 (QCY-SW1). End: syslog line 11401 (QCY-SW1). Also: UPS log 04/03/2026; ticket HD-20589. | Added May 2026 |
| 329 | 2026-04-11 21:58 | 2026-04-11 22:39 | 41 | Quincy | QCY-RTR1 (circuit SFN-EL-104417) | Carrier failure. Failed optic in the Shawmut Quincy hut. | Carrier replaced the optic. | COUNTED at Quincy. Carrier failure is not Excluded Time (F-4). | Start: syslog line 12801 (OPS-RTR1). End: syslog line 12810 (OPS-RTR1). Also: NMS alert 88310; email 4/12, Shawmut NOC, ticket 772644. | Added May 2026 |
| 330 | 2026-04-11 22:05 | 2026-04-12 06:44 | 519 | Ops Center | OPS-VH1 (monitoring server) | NMS off for server patching; its service did not start again after the restart. Start time is approximate, from the change ticket. Syslog kept running. | NMS service started by hand. | NO OUTAGE. Monitoring only; events 329 and 331 are timed from syslog. | Start and end: ticket CHG-0244. | Added May 2026 |
| 331 | 2026-04-12 02:17 | 2026-04-12 03:05 | 48 | Hull | HUL-RAD-B, HUL-SW1, HUL-AP1 | Loss of electrical supply at the pier shed, judged from the records: the radio and switch started from cold together at about 03:02, and the switch gives "Power Failure or Unknown". No utility report is on file. There is no UPS at Hull. | Electrical supply returned; equipment started by itself. | COUNTED at Hull. Schedule F-1 makes the Operator responsible for electrical supply at Hull, so F-4(b) does not apply. | Start: syslog line 12823 (HNG-SW1). End: syslog line 12825 (HNG-SW1). Also: syslog line 12827 (HUL-SW1); NMS alerts 88318, 88320, 88322; ticket HD-20604; NMS uptime export; as-found capture 5/5. | Added May 2026 |
| 332 | 2026-04-14 01:11 | 2026-04-14 01:18 | 7 | Hingham, Hull | HNG-SW1 | Planned switch software upgrade to 17.12.04; switch restarted. Hull is fed through Hingham. | Switch came back on 17.12.04; upgrade committed 01:30. | EXCLUDED at both, F-4(a). Notice received Apr 2 named both; inside the 01:00-03:00 window. | Start: syslog line 13163 (HNG-RTR1). End: syslog line 13165 (HNG-SW1). Also: syslog lines 13166 (HNG-RTR1), 13169 (HNG-SW1), 13184 (HNG-SW1); NMS alerts 88327, 88337; ticket CHG-0245; email 4/2, W. Carpenter to D. Burke. | Added May 2026 |
| 333 | 2026-04-15 16:10 | 2026-04-17 09:25 | 2475 | Hingham | HNG-SW1 | False alarm. The switch was moved to SNMPv3 and the NMS still had the old credentials, so the NMS showed it down. | SNMPv3 credentials added to the NMS. | NO OUTAGE. The switch was working throughout. | Start and end: NMS alert 88346. Also: syslog line 13518 (HNG-SW1); ticket HD-20617; syslog lines 13548 to 13874. | Added May 2026 |
| 334 | 2026-04-16 10:05 | 2026-04-16 10:31 | 26 | Long Wharf | LW-SW1 uplink Te1/1/1 | Fiber jumper kinked behind the rack by an electrician moving conduit. | Tremont Structured Cabling replaced the jumper. | COUNTED at Long Wharf. | Start: syslog line 13630 (OPS-CORE1). End: syslog line 13633 (OPS-CORE1). Also: NMS alerts 88349, 88350; ticket HD-20621; service report Job 4406-C. | Added May 2026 |
| 335 | 2026-04-20 16:52 | 2026-04-23 11:06 | 3974 | Hingham | HNG-AP2 | Pier-end wireless access point failed. Ticketing and passenger information at Hingham were not affected. | Access point replaced from stock. | NO OUTAGE. Hingham stayed Available. | Start: syslog line 14414 (HNG-SW1). End: syslog line 14969 (HNG-SW1). Also: NMS alert 88354; ticket HD-20633. | Added May 2026 |
| 336 | 2026-04-21 00:41 | 2026-04-21 01:33 | 52 | Hingham, Hull, Quincy, Charlestown | OPS-RTR1 | WAN router software upgrade and second fiber module at the Operations Center. Hingham moved to its LTE backup at 00:42. Hull is not carried on the LTE backup. | Router came back on 17.12.04a and all circuits returned. | COUNTED at Hull and Quincy: notice was received Apr 13, four Business Days before (Apr 20 was Patriots' Day). Hingham: under two minutes, recorded, not counted, F-2(d). Charlestown: not applicable. | Start: syslog line 14477 (OPS-RTR1). End (Hingham circuit, Hull): syslog line 14485 (OPS-RTR1). End (Quincy): syslog line 14488 (OPS-RTR1). End (Charlestown): syslog line 14490 (OPS-RTR1). End (Hingham, on LTE): syslog line 14480 (OPS-FW1). Also: syslog lines 14478 (OPS-CORE1), 14494 (OPS-FW1); NMS … | Added May 2026 |
| 337 | 2026-04-27 13:02 | 2026-04-27 17:46 | 284 | Hingham, Hull | HNG-RTR1 (circuit SFN-EL-104409) | Carrier failure. Fiber cut by a paving contractor, Route 3A, Weymouth. Hingham moved to its LTE backup at 13:03. Hull is not carried on the LTE backup. | Carrier spliced the fiber. | COUNTED at Hull. Hingham: under two minutes, recorded, not counted, F-2(d). | Start: syslog line 15659 (OPS-RTR1). End (Hull): syslog line 15717 (OPS-RTR1). End (Hingham, on LTE): syslog line 15660 (OPS-FW1). Also: syslog line 15721 (OPS-FW1); NMS alert 88390; ticket HD-20651; email 4/28, Shawmut NOC, ticket 773390. | Added May 2026 |
| 338 | 2026-04-30 23:31 | 2026-05-01 00:52 | 81 | Hull | HUL-RAD-B | Radio link to Hull lost. Cause not yet known; South Shore Marine was booked for May 6. | Radio power-cycled at the pier shed. | COUNTED at Hull: 29 minutes to midnight Apr 30. The other 52 minutes fall in the next Reporting Period. | Start: syslog line 16437 (HNG-SW1). End: syslog line 16441 (HNG-SW1). Also: NMS alert 88403; ticket HD-20660. | Added May 2026 |

**Sheet: Maint &amp; Repair**

| MAINTENANCE AND REPAIR RECORD - Contract Q3 (Feb-Apr 2026) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exhibit F, F-6(b). Work on the Operator's network equipment. Repairs by the carrier to its own network are in the event log (events 311, 325, 327, 329, 337). |   |   |   |   |   |   |   |   |   |   |   |   |
| Syslog also shows 19 short configuration sessions by W. Carpenter with no ticket or change record. What was changed was not recorded, so they are not listed as jobs. |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Asset tag | Device | Serial no. | Work done | Result | By | Parts fitted | Parts removed | Software before | Software after | Source | Log event |
| 2026-02-10 | FPL-0112 | HNG-SW1 | JAE25331112 | Removed a desktop switch from behind kiosk 3 and re-enabled port Gi1/0/11. | OK. Port up 10:21. | W. Carpenter | None | None | No change | No change | Ticket HD-20418; syslog line 1684 (HNG-SW1) | 312 |
| 2026-02-17 | FPL-0102 | OPS-FW1 | FG100FTK22014473 | FortiOS upgrade. | OK. No service lost. Version confirmed on the unit 5/5. | W. Carpenter | None | None | 7.4.7 | 7.4.9 | Change CHG-0231; NMS alert 88143; as-found capture 5/5 | 313 |
| 2026-02-17 | FPL-0103 | OPS-FW2 | FG100FTK22014529 | FortiOS upgrade. | OK. No service lost. Version confirmed on the unit 5/5. | W. Carpenter | None | None | 7.4.7 | 7.4.9 | Change CHG-0231; NMS alert 88140; as-found capture 5/5 | 313 |
| 2026-02-26 | FPL-0121 | HUL-RAD-B | 5VB09C81A31F | Dish found about 3 degrees off axis with the lower U-bolt slack. Re-aimed on the Hingham mast, mount torqued, connectors taped, unit restarted. | OK. Receive level -61 dBm before, -52 dBm after. | G. Olson, South Shore Marine Communications | 1 set stainless U-bolts; self-amalgamating tape | Not recorded | No change | No change | Service report SR 26-0219 | 315 |
| 2026-03-03 | FPL-0101 | OPS-CORE1 (switch 2) | FOC2622Y1LA | Replaced failed power supply B with the switch running. | OK. Supply signal restored 10:16. No interruption. | W. Carpenter | Power supply DCC2951B0KW | Power supply DCC2622A1QF (to e-waste) | No change | No change | Ticket HD-20466; syslog line 5542 (OPS-CORE1); as-found capture 5/5 (new supply in place) | 322 |
| 2026-03-06 | FPL-0115 out<br>FPL-0147 in | HUL-SW1 | JAE2533110F out<br>JAE25481R6K in | Failed switch replaced with the cold spare from Charlestown. Configuration loaded from the nightly backup. | OK. Kiosks and ticket PC tested 14:37. The failed switch is held at Charlestown for return under RMA 80441726. The RMA replacement arrived Mar 12 and was not fitted. | G. Olson, South Shore Marine Communications; W. Carpenter | Switch FPL-0147, S/N JAE25481R6K | Switch FPL-0115, S/N JAE2533110F | 17.09.04a (failed unit, from register) | 17.06.05 | Service report SR 26-0231; tickets HD-20477, HD-20509; email 3/12, Back Bay Systems; as-found capture 5/5 | 316 |
| 2026-03-11 | FPL-0111 | HNG-RTR1 | FGL2541L3VW | Crash file saved after the router restarted by itself. | Router in service. Known software defect per supplier; no repair made. | W. Carpenter | None | None | No change (17.09.05a) | No change | Ticket HD-20503; as-found capture 5/5 | 317 |
| 2026-03-13 | FPL-0102 | OPS-FW1 | FG100FTK22014473 | Restarted after the unit ran short of memory. Returned to primary Mar 16, 08:00. | OK. No service lost. | W. Carpenter | None | None | No change | No change | Ticket HD-20517; NMS alert 88260; syslog line 7882 (OPS-FW1) | 318 |
| 2026-03-24 | FPL-0108 | LW-SW1 | JAE2533109T | Switch software upgrade. 17.12.04 was installed and activated at 01:13 but not committed. | NOT COMPLETED. The switch returned itself to 17.09.04a at 03:10-03:17. Version 17.09.04a confirmed on the unit 5/5. | W. Carpenter | None | None | 17.09.04a | 17.09.04a (17.12.04 from 01:19 to 03:10) | Change CHG-0238; syslog line 9291 (LW-SW1); syslog line 9317 (LW-SW1); as-found capture 5/5 | 320, 323 |
| 2026-04-08 | FPL-0128 | QCY-UPS1 | AS2138162907 | Replaced swollen battery with the unit running. | OK. Load stayed up. Self-test passed 10:57 and again Apr 14 and 28. | Tech 14, Beacon Power Services | 1 x APCRBC133, date code 2609 | 1 x RBC133 battery (recycled) | No change | No change | Work order WO 58117; ticket HD-20561; UPS log 04/08/2026 | 326 |
| 2026-04-11 | None | OPS-VH1 | Not recorded | Monitoring server patched overnight. Its NMS service did not start again and was started by hand Apr 12, 06:44. | OK after the manual start. | W. Carpenter; A. Sanders | None | None | Not recorded | Not recorded | Change CHG-0244 | 330 |
| 2026-04-14 | FPL-0112 | HNG-SW1 | JAE25331112 | Switch software upgrade. | OK. Committed 01:30. Version confirmed on the unit 5/5. | W. Carpenter | None | None | 17.09.04a | 17.12.04 | Change CHG-0245; syslog line 13184 (HNG-SW1); as-found capture 5/5 | 332 |
| 2026-04-15 | FPL-0112 | HNG-SW1 | JAE25331112 | Monitoring access moved to SNMPv3. NMS credentials updated Apr 17. | OK. The NMS showed the switch down in between; it was not. | W. Carpenter | None | None | No change | No change | Ticket HD-20617; syslog line 13518 (HNG-SW1) | 333 |
| 2026-04-16 | FPL-0108 | LW-SW1 (uplink Te1/1/1) | JAE2533109T | Replaced kinked fiber jumper; cleaned and scoped both ends. | OK. Light restored 10:31. Loss 1.9 dB, within budget. | Crew 3, Tremont Structured Cabling | 1 x LC-LC duplex OS2 jumper, 3 m | 1 damaged jumper (discarded) | No change | No change | Service report Job 4406-C; ticket HD-20621 | 334 |
| 2026-04-21 | FPL-0104 | OPS-RTR1 | FDO2431M0PX | Router software and ROMMON upgrade. Second fiber module fitted in slot 0/2. | OK. All circuits back 01:33. Version and module confirmed on the unit 5/5. | W. Carpenter | NIM-2GE-CU-SFP, S/N FOC29417TQ3 | None | 17.09.05a | 17.12.04a | Change CHG-0249; syslog line 14477 (OPS-RTR1); as-found capture 5/5 | 336 |
| 2026-04-23 | FPL-0114 (kept) | HNG-AP2 | FJC2519M4QZ out<br>FJC2903M1TA in | Failed pier-end access point replaced from stock. | OK. Up 11:06. | A. Sanders | Access point, S/N FJC2903M1TA | Access point, S/N FJC2519M4QZ (scrapped) | Not recorded | Not recorded | Ticket HD-20633; syslog line 14969 (HNG-SW1) | 335 |

**Sheet: Equipment Register**

| NETWORK EQUIPMENT REGISTER - as of April 30, 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Exhibit F, F-6(c). "Confirmed" means serial number and software were read from the device on May 5, 2026. Uptimes and syslog show no restart of those devices between Apr 30 and that reading, so it is also the Apr 30 position. |   |   |   |   |   |   |   |   |
| "From register" means the entry is carried forward from the register of March 24 and was not read on May 5. "Not recorded" means no record on file gives the version. |   |   |   |   |   |   |   |   |
| Asset tag | Hostname | Location | Model | Serial no. | Software | In service | Status and notes | Basis |
| FPL-0101 | OPS-CORE1 | Ops Center | C9300-48P x2 (stack) | FOC2622Y1KD / FOC2622Y1LA | 17.06.05 | 2022-08-11 | Core / distribution. Power supplies: switch 1 DCC2622A1PW and DCC2622A1Q3; switch 2 DCC2622A1Q9 and DCC2951B0KW (fitted 3/3/2026). | Confirmed on the device 5/5/2026. |
| FPL-0102 | OPS-FW1 | Ops Center | FortiGate 100F | FG100FTK22014473 | 7.4.9 | 2022-09-01 | HA pair | Confirmed on the device 5/5/2026. |
| FPL-0103 | OPS-FW2 | Ops Center | FortiGate 100F | FG100FTK22014529 | 7.4.9 | 2022-09-01 | HA pair | Confirmed on the device 5/5/2026. |
| FPL-0104 | OPS-RTR1 | Ops Center | ISR4331/K9 | FDO2431M0PX | 17.12.04a | 2021-03-15 | WAN router, Shawmut handoff. Modules NIM-2GE-CU-SFP: FOC2351A0T4 (slot 0/1) and FOC29417TQ3 (slot 0/2, fitted 4/21/2026). | Confirmed on the device 5/5/2026. |
| FPL-0108 | LW-SW1 | Long Wharf | C9200L-24P-4G | JAE2533109T | 17.09.04a | 2021-11-02 | 17.12.04 is on the switch but inactive. The Mar 24 upgrade did not hold (events 320, 323). | Confirmed on the device 5/5/2026. |
| FPL-0109 | LW-AP1 | Long Wharf | C9120AXI-B | FJC2519M4PB | Not recorded | 2021-11-02 |   | From register. |
| FPL-0111 | HNG-RTR1 | Hingham | C1111-8PLTEEA | FGL2541L3VW | 17.09.05a | 2021-12-07 | LTE backup for Hingham | Confirmed on the device 5/5/2026. |
| FPL-0112 | HNG-SW1 | Hingham | C9200L-24P-4G | JAE25331112 | 17.12.04 | 2021-12-07 | Upgraded 4/14/2026. | Confirmed on the device 5/5/2026. |
| FPL-0113 | HNG-AP1 | Hingham | C9120AXI-B | FJC2519M4QK | Not recorded | 2021-12-07 |   | From register. |
| FPL-0114 | HNG-AP2 | Hingham | C9120AXI-B | FJC2903M1TA | Not recorded | 2026-04-23 | Pier end. Replaced 4/23/2026, same tag; was FJC2519M4QZ (scrapped). | Ticket HD-20633. Not read on the device. |
| FPL-0147 | HUL-SW1 | Hull | C9200L-24P-4G | JAE25481R6K | 17.06.05 | 2026-03-06 | Former cold spare (held since 2/1/2022), in service at Hull since 3/6/2026. No UPS. | Confirmed on the device 5/5/2026. Tag number from service report SR 26-0231. |
| FPL-0116 | HUL-AP1 | Hull | C9120AXI-B | FJC2519M4RC | Not recorded | 2021-12-09 |   | From register. |
| FPL-0120 | HNG-RAD-A | Hingham | PTP 670 | 5VB09C81A2E4 | 04-01 | 2020-06-18 | Roof mast | From register, including software. |
| FPL-0121 | HUL-RAD-B | Hull | PTP 670 | 5VB09C81A31F | 04-01 | 2020-06-18 | Pier shed roof. Realigned 2/26/2026 (event 315). | From register, including software. |
| FPL-0125 | QCY-RTR1 | Quincy | C1111-8P | FGL2541L3X8 | 17.09.05a | 2021-12-14 |   | Confirmed on the device 5/5/2026. |
| FPL-0126 | QCY-SW1 | Quincy | C9200L-48P-4G | JAE25330Z7N | 17.09.04a | 2021-12-14 |   | Confirmed on the device 5/5/2026. |
| FPL-0127 | QCY-AP1 | Quincy | C9120AXI-B | FJC2519M4RX | Not recorded | 2021-12-14 |   | From register. |
| FPL-0128 | QCY-UPS1 | Quincy | SMT1500RM2UC | AS2138162907 | NMC 2.5.2.5 | 2021-12-14 | Feeds comms rack only. Battery APCRBC133 (date code 2609) fitted 4/8/2026. Its clock does not follow daylight saving time. | Model, serial and software confirmed from the UPS event log downloaded 5/5/2026. |
| FPL-0131 | CNY-RTR1 | Charlestown | C1111-8P | FGL2541L3YC | 17.09.05a | 2021-12-16 | Maintenance base | Confirmed on the device 5/5/2026. |
| FPL-0132 | CNY-SW1 | Charlestown | C9300-24P | FOC2740Q02H | 17.09.04a | 2023-11-20 | Maintenance base | Confirmed on the device 5/5/2026. |
| Spares and equipment out of service |   |   |   |   |   |   |   |   |
| None | (spare) | Charlestown cage | C9200L-24P-4G | JAE30061QDX | Not recorded |   | COLD SPARE, carton sealed. RMA 80441726 replacement, delivered 3/12/2026. Not yet tagged. | Serial read from the carton label 5/5/2026; ticket HD-20509. |
| FPL-0115 | (was HUL-SW1) | Charlestown cage | C9200L-24P-4G | JAE2533110F | Not readable |   | OUT OF SERVICE. Failed at Hull 3/6/2026. Held for return under RMA 80441726. | Seen on the shelf 5/5/2026 with this tag. |
| On the network but not in the March 24 register. Details to be completed. |   |   |   |   |   |   |   |   |
| None | CNY-SHOP-SW | Charlestown | Not recorded | Not recorded | Not recorded |   | Connected to CNY-SW1 port Gi1/0/19. Seen in syslog from Jan 31, 2026 onward. | Syslog line 5 (CNY-SW1) and 362 later messages. |
| None | OPS-VH1 | Ops Center | Not recorded | Not recorded | Not recorded |   | Server that hosts the NMS. | Network overview rev 7; change CHG-0244. |
| None | OPS-LOG1 | Ops Center | Not recorded | Not recorded | Not recorded |   | Syslog server. Its clock and stamps are UTC. | Network overview rev 7. |
| Untagged parts on the Charlestown shelf, 5/5/2026: 2 x PTP 670 PoE injector, 4 x SFP-10G-LR. |   |   |   |   |   |   |   |   |

**Sheet: Availability**

| AVAILABILITY STATEMENT - Contract Q3, February 1 to April 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Exhibit F, F-5 and F-6(d). Availability (%) = 100 x (M - E - D) / (M - E), to two decimal places. Standard 99.90%. |   |   |   |   |   |   |   |   |   |   |   |
| Minutes in the Reporting Period (M) |   |   |   |   |   |   |   |   |   |   |   |
| Start | 2026-02-01 |   |   |   |   |   |   |   |   |   |   |
| End (24:00 on Apr 30) | 2026-05-01 |   |   |   |   |   |   |   |   |   |   |
| Days | 89 |   |   |   |   |   |   |   |   |   |   |
| Minutes at 1,440 a day | 128160 |   |   |   |   |   |   |   |   |   |   |
| Less one hour, Mar 8 | 60 | Clocks went forward at 02:00 on March 8, so the period in local time is one hour short of 89 full days. |   |   |   |   |   |   |   |   |   |
| M | 128100 |   |   |   |   |   |   |   |   |   |   |
| Terminal | M | E<br>Excluded Time | D<br>Other downtime | M - E | M - E - D | Availability (%) | Standard (%) | Result | Short of standard (points) | Credit (\$) | Events |
| Long Wharf | 128100 | 6 | 33 | 128094 | 128061 | 99.97 | 99.9 | Met | 0 | 0 | Excluded: 320. Counted: 323, 334. |
| Hingham | 128100 | 7 | 8 | 128093 | 128085 | 99.99 | 99.9 | Met | 0 | 0 | Excluded: 332. Counted: 317. |
| Hull | 128100 | 7 | 1175 | 128093 | 126918 | 99.08 | 99.9 | NOT MET | 0.82 | 6750 | Excluded: 332. Counted: 314, 315, 316, 317, 331, 336, 337, 338. |
| Quincy | 128100 | 46 | 140 | 128054 | 127914 | 99.89 | 99.9 | NOT MET | 0.01 | 750 | Excluded: 311. Counted: 327, 329, 336. |
| Total credit |   |   |   |   |   |   |   |   |   | 7500 |   |
| The calculation for each terminal |   |   |   |   |   |   |   |   |   |   |   |
| Long Wharf | 100 x (128,100 - 6 - 33) / (128,100 - 6) = 99.9742, stated as 99.97% |   |   |   |   |   |   |   |   |   |   |
| Hingham | 100 x (128,100 - 7 - 8) / (128,100 - 7) = 99.9938, stated as 99.99% |   |   |   |   |   |   |   |   |   |   |
| Hull | 100 x (128,100 - 7 - 1,175) / (128,100 - 7) = 99.0827, stated as 99.08% |   |   |   |   |   |   |   |   |   |   |
| Quincy | 100 x (128,100 - 46 - 140) / (128,100 - 46) = 99.8907, stated as 99.89% |   |   |   |   |   |   |   |   |   |   |
| Credit: \$750 for each 0.10 point, or part of 0.10, below the standard (F-5) |   |   |   |   |   |   |   |   |   |   |   |
| Hull | 99.90 - 99.08 = 0.82 points; 9 steps of 0.10 or part x \$750 = \$6,750 |   |   |   |   |   |   |   |   |   |   |
| Quincy | 99.90 - 99.89 = 0.01 points; 1 step of 0.10 or part x \$750 = \$750 |   |   |   |   |   |   |   |   |   |   |
| How the rules were applied |   |   |   |   |   |   |   |   |   |   |   |
| Each Outage runs from the earliest record of the loss to the earliest record of restored service in the Operator's own systems, F-2(b). Carrier times are shown as support only. |   |   |   |   |   |   |   |   |   |   |   |
| Hingham has an LTE backup. Time on the backup is Available, because F-1 allows any path. Hull is not carried on that backup. |   |   |   |   |   |   |   |   |   |   |   |
| A terminal whose router and switch stayed up on the UPS is Available, even where kiosks lost wall power (events 321, 324, 328 at Quincy). |   |   |   |   |   |   |   |   |   |   |   |
| Failure of one kiosk port or of the pier-end wireless access point at Hingham is not an Outage (events 312, 335). |   |   |   |   |   |   |   |   |   |   |   |
| Event 338 at Hull is cut off at 24:00 on April 30. Its last 52 minutes belong to the fourth quarter. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Downtime Working**

| DOWNTIME WORKING - every interruption at each Covered Terminal |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| One row for each Outage or interruption at each terminal. Event numbers refer to the event log. The availability statement adds up this table. |   |   |   |   |   |   |
| "Under 2 min" is recorded but is not downtime, F-2(d). Where one fault affects two terminals it appears once for each, F-2(f). |   |   |   |   |   |   |
| Terminal | Event | Down | Restored | Minutes | Treatment | Reason |
| Long Wharf | 320 | 2026-03-24 01:13 | 2026-03-24 01:19 | 6 | Excluded | F-4(a), notice of Mar 13 |
| Long Wharf | 323 | 2026-03-24 03:10 | 2026-03-24 03:17 | 7 | Counted | Outside notice window |
| Long Wharf | 334 | 2026-04-16 10:05 | 2026-04-16 10:31 | 26 | Counted | Damaged fiber jumper, not excludable |
| Hingham | 317 | 2026-03-11 07:18 | 2026-03-11 07:26 | 8 | Counted | Equipment failure |
| Hingham | 332 | 2026-04-14 01:11 | 2026-04-14 01:18 | 7 | Excluded | F-4(a), notice of Apr 2 |
| Hingham | 336 | 2026-04-21 00:41 | 2026-04-21 00:42 | 1 | Under 2 min | On LTE backup from 00:42, F-2(d) |
| Hingham | 337 | 2026-04-27 13:02 | 2026-04-27 13:03 | 1 | Under 2 min | On LTE backup from 13:03, F-2(d) |
| Hull | 314-1 | 2026-02-22 21:47 | 2026-02-22 21:48 | 1 | Under 2 min | F-2(d) |
| Hull | 314-2 | 2026-02-22 22:31 | 2026-02-22 22:58 | 27 | Counted | Weather, not excludable |
| Hull | 314-3 | 2026-02-23 00:12 | 2026-02-23 00:50 | 38 | Counted | Weather, not excludable |
| Hull | 314-4 | 2026-02-23 02:05 | 2026-02-23 02:11 | 6 | Counted | Weather, not excludable |
| Hull | 314-5 | 2026-02-23 02:25 | 2026-02-23 03:33 | 68 | Counted | Weather, not excludable |
| Hull | 314-6 | 2026-02-23 05:02 | 2026-02-23 05:03 | 1 | Under 2 min | F-2(d) |
| Hull | 314-7 | 2026-02-23 06:40 | 2026-02-23 07:21 | 41 | Counted | Weather, not excludable |
| Hull | 314-8 | 2026-02-23 09:15 | 2026-02-23 09:16 | 1 | Under 2 min | F-2(d) |
| Hull | 314-9 | 2026-02-23 11:08 | 2026-02-23 11:12 | 4 | Counted | Weather, not excludable |
| Hull | 315 | 2026-02-26 10:22 | 2026-02-26 11:07 | 45 | Counted | Notice one day before, F-3 not met |
| Hull | 316 | 2026-03-06 05:52 | 2026-03-06 14:37 | 525 | Counted | Equipment failure |
| Hull | 317 | 2026-03-11 07:18 | 2026-03-11 07:26 | 8 | Counted | Equipment failure at Hingham |
| Hull | 331 | 2026-04-12 02:17 | 2026-04-12 03:05 | 48 | Counted | Electrical supply, Operator responsible |
| Hull | 332 | 2026-04-14 01:11 | 2026-04-14 01:18 | 7 | Excluded | F-4(a), notice of Apr 2 |
| Hull | 336 | 2026-04-21 00:41 | 2026-04-21 01:33 | 52 | Counted | Notice four Business Days before, F-3 not met |
| Hull | 337 | 2026-04-27 13:02 | 2026-04-27 17:46 | 284 | Counted | Carrier failure |
| Hull | 338 | 2026-04-30 23:31 | 2026-05-01 | 29 | Counted | Cut off at 24:00 on Apr 30 |
| Quincy | 311 | 2026-02-04 02:12 | 2026-02-04 02:58 | 46 | Excluded | F-4(a), notice of Jan 27 |
| Quincy | 327 | 2026-04-03 14:01 | 2026-04-03 14:48 | 47 | Counted | Carrier failure |
| Quincy | 329 | 2026-04-11 21:58 | 2026-04-11 22:39 | 41 | Counted | Carrier failure |
| Quincy | 336 | 2026-04-21 00:41 | 2026-04-21 01:33 | 52 | Counted | Notice four Business Days before, F-3 not met |
| Hull, February 22-23: how the interruptions were combined under F-2(c) |   |   |   |   |   |   |
| Port Gi1/0/24 on HNG-SW1 drops when the radio path is lost. Interruptions separated by less than ten minutes of service are one Outage. |   |   |   |   |   |   |
| Interruption | Outage | Link down | Link up | Minutes | Service since last (min) | Treatment |
| 1 | 314-1 | 2026-02-22 21:47 | 2026-02-22 21:48 | 1 |   | First interruption |
| 2 | 314-2 | 2026-02-22 22:31 | 2026-02-22 22:39 | 8 | 43 | New Outage |
| 3 | 314-2 | 2026-02-22 22:44 | 2026-02-22 22:58 | 14 | 5 | Joined to the one before |
| 4 | 314-3 | 2026-02-23 00:12 | 2026-02-23 00:13 | 1 | 74 | New Outage |
| 5 | 314-3 | 2026-02-23 00:20 | 2026-02-23 00:41 | 21 | 7 | Joined to the one before |
| 6 | 314-3 | 2026-02-23 00:49 | 2026-02-23 00:50 | 1 | 8 | Joined to the one before |
| 7 | 314-4 | 2026-02-23 02:05 | 2026-02-23 02:11 | 6 | 75 | New Outage |
| 8 | 314-5 | 2026-02-23 02:25 | 2026-02-23 03:19 | 54 | 14 | New Outage |
| 9 | 314-5 | 2026-02-23 03:27 | 2026-02-23 03:33 | 6 | 8 | Joined to the one before |
| 10 | 314-6 | 2026-02-23 05:02 | 2026-02-23 05:03 | 1 | 89 | New Outage |
| 11 | 314-7 | 2026-02-23 06:40 | 2026-02-23 06:52 | 12 | 97 | New Outage |
| 12 | 314-7 | 2026-02-23 06:59 | 2026-02-23 07:21 | 22 | 7 | Joined to the one before |
| 13 | 314-8 | 2026-02-23 09:15 | 2026-02-23 09:16 | 1 | 114 | New Outage |
| 14 | 314-9 | 2026-02-23 11:08 | 2026-02-23 11:12 | 4 | 112 | New Outage |

**Sheet: Notices**

| NOTICES OF PLANNED MAINTENANCE - test under F-3 and F-4(a) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Business Days are counted between the day of receipt and the day of the work; neither of those days is counted. Receipt is the Authority's own reply of the same day. |   |   |   |   |   |   |   |   |   |
| Event | Work | Terminals named | Received by the Authority | Day of work | Business Days between | Five or more? | Window in the notice | Actual interruption | Result |
| 311 | Carrier moves Quincy circuit | Quincy | 2026-01-27 | 2026-02-04 | 5 | Yes | 01:00-05:00 | 02:12-02:58 | Planned Maintenance. 46 minutes excluded at Quincy. |
| 313 | Firewall software | All four | 2026-02-05 | 2026-02-17 | 6 | Yes | 01:00-03:00 | None | Planned Maintenance. No time lost. |
| 315 | Hull dish realignment | Hull | 2026-02-25 | 2026-02-26 | 0 | NO | 10:00-12:00 | 10:22-11:07 | Notice too late. 45 minutes counted at Hull. |
| 320, 323 | Long Wharf switch software | Long Wharf | 2026-03-13 | 2026-03-24 | 6 | Yes | 01:00-03:00 | 01:13-01:19 and 03:10-03:17 | Planned Maintenance. First interruption: 6 minutes excluded. Second: outside the window, 7 minutes counted. |
| 332 | Hingham switch software | Hingham, Hull | 2026-04-02 | 2026-04-14 | 7 | Yes | 01:00-03:00 | 01:11-01:18 | Planned Maintenance. 7 minutes excluded at each. |
| 336 | WAN router software and module | Hingham, Hull, Quincy | 2026-04-13 | 2026-04-21 | 4 | NO | 00:30-02:30 | 00:41-01:33 | Notice one Business Day short. 52 minutes counted at Hull and at Quincy. Hingham was on its backup after one minute. |
| Massachusetts legal holidays falling on weekdays between these dates |   |   |   |   |   |   |   |   |   |
| 2026-02-16 | Presidents' Day |   |   |   |   |   |   |   |   |
| 2026-04-20 | Patriots' Day |   |   |   |   |   |   |   |   |
| March 17 (Evacuation Day) is a holiday in Suffolk County only and has not been deducted. If it were, the March 13 notice would still have five Business Days. |   |   |   |   |   |   |   |   |   |

**Sheet: Quincy Apr 3**

| QUINCY, APRIL 3, 2026 - support requested by the Authority |   |   |   |
|---|---|---|---|
| Finding: the outage from 14:01 to 14:48 was a carrier failure, not a loss of electrical supply. It is not Excluded Time under F-4(b) and its 47 minutes are counted at Quincy. |   |   |   |
| Electrical supply at the terminal did fail that afternoon, but from 15:02 to 15:09, after the network had been back for 14 minutes. The UPS carried the router and switch, so no network time was lost. |   |   |   |
| The request of April 6 to exclude the outage relied on the UPS log, which shows "on battery" at 14:02. The UPS clock stays on standard time. During daylight saving time it reads one hour behind, so 14:02 in that log is 15:02 local time. |   |   |   |
| What happened, in local time |   |   |   |
| Local time | What happened | Clock | Record |
| 13:59 | Shawmut router BRT-AGG-02 in Braintree restarts; a line card has failed | Shawmut, UTC | Shawmut NOC email of Apr 9, NE-26-0417: start 17:59 UTC, circuit list includes SFN-EL-104417, card replaced Apr 7 |
| 14:01 | Operations Center loses Quincy | Syslog, UTC | Syslog (OPS-LOG1), line 11372: 2026-04-03T18:01:29.098Z OPS-RTR1 040217: Apr  3 18:01:29.094: %OSPF-5-ADJCHG: Process 10, Nbr 10.50.0.1 on GigabitEthernet0/0/1.350 from FULL to DOWN, Neighbor Down: Dead timer expired |
| 14:06 | NMS shows the Quincy router, switch and access point down | NMS, local | NMS alert history, alert 88301: QCY-RTR1 ICMP: Device down - no response to ping. Raised 2026-04-03 14:05:59, cleared 2026-04-03 14:50:59 |
| 14:12 | Quincy reports ticketing down. The kiosks are on, so the terminal has power | Helpdesk, local | Helpdesk tickets, HD-20587: Quincy: Quincy ticketing is down. All three kiosks are on but say no connection, card readers the same. Selling cash at the window. WC: circuit down, called Shawmut. Back 14:50. (opened by Danielle Stevens; closed 2026-04-03 14:55:00) |
| 14:48 | Quincy is back | Syslog, UTC | Syslog (OPS-LOG1), line 11381: 2026-04-03T18:48:12.660Z OPS-RTR1 040218: Apr  3 18:48:12.646: %OSPF-5-ADJCHG: Process 10, Nbr 10.50.0.1 on GigabitEthernet0/0/1.350 from LOADING to FULL, Loading Done |
| 15:02 | Kiosk ports go down together. Router and switch stay up on the UPS | Syslog, UTC | Syslog (OPS-LOG1), line 11391: 2026-04-03T19:02:37.230Z QCY-SW1 022928: Apr  3 15:02:37.221: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/9, changed state to down |
| 15:02 | UPS goes on battery | UPS, standard time | QCY-UPS1 event log, UPS clock 14:02: 04/03/2026  14:02:37  UPS: On battery power in response to an input power problem.  0x0109 |
| 15:06 | Quincy reports half the landside dark and the closet box beeping | Helpdesk, local | Helpdesk tickets, HD-20589: Quincy: Lights just went out on the landside. Half the building is dark and the box in the comms closet is beeping. Update: back on about ten past. Passed to the Authority electrician. (opened by Danielle Stevens; closed 2026-04-03 15:40:00) |
| 15:09 | UPS back on mains | UPS, standard time | QCY-UPS1 event log, UPS clock 14:09: 04/03/2026  14:09:12  UPS: No longer on battery power.  0x010A |
| 15:09 | Kiosk ports begin to come back | Syslog, UTC | Syslog (OPS-LOG1), line 11401: 2026-04-03T19:09:32.190Z QCY-SW1 022938: Apr  3 15:09:32.179: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up |
| Proof of the UPS clock: the same moment in two records |   |   |   |
| Date | What happened | UPS clock | Other record, local time |
| Feb 18 | Supply lost, kiosk ports drop (before the clocks changed) | 16:20:11 | 16:20:11, syslog line 3281 (QCY-SW1). Same time. |
| Mar 26 | Supply lost, kiosk ports drop | 04:41:10 | 05:41:10, syslog line 9775 (QCY-SW1). UPS one hour behind. |
| Apr 3 | Supply lost, kiosk ports drop | 14:02:37 | 15:02:37, syslog line 11391 (QCY-SW1). UPS one hour behind. |
| Apr 8 | Old battery taken out | 09:31:20 | 10:31, Beacon Power Services work order WO 58117. UPS one hour behind. |
| Apr 8 | New battery fitted | 09:52:06 | 10:52, Beacon Power Services work order WO 58117. UPS one hour behind. |
| May 5 | A. Sanders signs in to the UPS | 08:31:40 | 09:31, as-found capture of May 5. UPS one hour behind. |
| Earlier carrier statement |   |   |   |
| On April 6 Shawmut (ticket 772018) found no fault on the circuit and gave loss of power at the terminal as "the most likely cause". Its notice of April 9 to all affected customers names the failed line card and lists this circuit. The later notice is the one relied on. |   |   |   |

**Sheet: Source Records**

| SOURCE RECORDS - the records cited in the event log |   |   |   |   |   |
|---|---|---|---|---|---|
| Syslog lines are copied exactly; the line number is the line in OPS-LOG1\_syslog\_20260131-20260502.log and the stamp at the front is UTC. Tickets, emails and reports are quoted or summarized. |   |   |   |   |   |
| Local time is the time of the record in local prevailing time. QCY-UPS1 records from March 8 onward are shown with one hour added (see Quincy Apr 3). |   |   |   |   |   |
| Event | Shows | System | Record | Local time | Text of the record |
| 311 | Start | Syslog (OPS-LOG1) | line 543 | 2026-02-04 02:12 | 2026-02-04T07:12:41.431Z OPS-RTR1 040128: Feb  4 07:12:41.417: %OSPF-5-ADJCHG: Process 10, Nbr 10.50.0.1 on GigabitEthernet0/0/1.350 from FULL to DOWN, Neighbor Down: Dead timer expired |
| 311 | End | Syslog (OPS-LOG1) | line 544 | 2026-02-04 02:58 | 2026-02-04T07:58:07.677Z OPS-RTR1 040129: Feb  4 07:58:07.673: %OSPF-5-ADJCHG: Process 10, Nbr 10.50.0.1 on GigabitEthernet0/0/1.350 from LOADING to FULL, Loading Done |
| 311 | Supports | NMS alert history | alert 88122 | 2026-02-04 02:15 | QCY-RTR1 ICMP: Device down - no response to ping. Raised 2026-02-04 02:15:59, cleared 2026-02-04 03:00:59 |
| 311 | Supports | Email | C. Armstrong to W. Carpenter | 2026-01-26 10:12 | Planned work, circuit SFN-EL-104417 (Quincy): window Wednesday February 4, 06:00 to 10:00 UTC (01:00 to 05:00 EST). |
| 311 | Supports | Email | W. Carpenter to D. Burke; reply same day | 2026-01-27 09:30 | Planned maintenance notice - Quincy, Feb 4, window 01:00 to 05:00. D. Burke 11:02: "Received today, thank you." |
| 312 | Start | Syslog (OPS-LOG1) | line 1676 | 2026-02-10 09:36 | 2026-02-10T14:36:12.053Z HNG-SW1 019966: Feb 10 09:36:12.029: %PM-4-ERR\_DISABLE: bpduguard error detected on Gi1/0/11, putting Gi1/0/11 in err-disable state |
| 312 | End | Syslog (OPS-LOG1) | line 1684 | 2026-02-10 10:21 | 2026-02-10T15:21:53.149Z HNG-SW1 019972: Feb 10 10:21:53.145: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up |
| 312 | Supports | Helpdesk tickets | HD-20418 | 2026-02-10 09:41 | Hingham: Kiosk 3 says no network. Small desktop switch had been plugged in behind the kiosk for a phone charger station. Port shut itself off. Removed it and re-enabled the port. (opened by Ticket window, Hingham; closed 2026-02-10 10:25:00) |
| 313 | Start | NMS alert history | alert 88140 | 2026-02-17 01:15 | OPS-FW2 ICMP: Device down - no response to ping. Raised 2026-02-17 01:15:15, cleared 2026-02-17 01:20:15 |
| 313 | End | Syslog (OPS-LOG1) | line 2927 | 2026-02-17 01:43 | 2026-02-17T06:43:10.035Z OPS-FW1 date=2026-02-17 time=01:43:10 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0108037892" type="event" subtype="ha" level="notice" vd="root" logdesc="Virtual cluster member state moved" ha\_role="primary" msg="Virtual cluster's member state moved" |
| 313 | Supports | Syslog (OPS-LOG1) | line 2925 | 2026-02-17 01:18 | 2026-02-17T06:18:02.288Z OPS-FW1 date=2026-02-17 time=01:18:02 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0108037892" type="event" subtype="ha" level="notice" vd="root" logdesc="Virtual cluster member state moved" ha\_role="primary" msg="Virtual cluster's member state moved" |
| 313 | Supports | Syslog (OPS-LOG1) | line 2926 | 2026-02-17 01:34 | 2026-02-17T06:34:31.962Z OPS-FW2 date=2026-02-17 time=01:34:31 devname="OPS-FW2" devid="FG100FTK22014529" tz="-0500" logid="0108037892" type="event" subtype="ha" level="notice" vd="root" logdesc="Virtual cluster member state moved" ha\_role="primary" msg="Virtual cluster's member state moved" |
| 313 | Supports | Helpdesk tickets | CHG-0231 | 2026-02-17 00:55 | Ops Center: FortiOS 7.4.9 on both firewalls. Window 01:00-03:00. FW2 first then FW1. No drops seen at terminals. (opened by wcarpenter; closed 2026-02-17 01:50:00) |
| 313 | Supports | Email | W. Carpenter to D. Burke; reply same day | 2026-02-05 14:20 | Planned maintenance notice - Feb 17, all four terminals, 01:00 to 03:00. D. Burke 15:41: "Received today." |
| 321 | Start | Syslog (OPS-LOG1) | line 3281 | 2026-02-18 16:20 | 2026-02-18T21:20:11.411Z QCY-SW1 021848: Feb 18 16:20:11.389: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down |
| 321 | End | Syslog (OPS-LOG1) | line 3291 | 2026-02-18 16:27 | 2026-02-18T21:27:08.439Z QCY-SW1 021858: Feb 18 16:27:08.419: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up |
| 321 | Supports | QCY-UPS1 event log | UPS clock 16:20 | 2026-02-18 16:20 | 02/18/2026  16:20:11  UPS: On battery power in response to an input power problem.  0x0109 |
| 321 | Supports | QCY-UPS1 event log | UPS clock 16:26 | 2026-02-18 16:26 | 02/18/2026  16:26:48  UPS: No longer on battery power.  0x010A |
| 321 | Supports | NMS uptime export | QCY-SW1 and QCY-AP1 series | 2026-04-30 20:01 | Uptime counters run without a reset from Aug 21, 2025 to Apr 30, 2026, so neither the switch nor the access point lost power on Feb 18, Mar 26 or Apr 3. |
| 314-1 | Start | Syslog (OPS-LOG1) | line 4031 | 2026-02-22 21:47 | 2026-02-23T02:47:18.178Z HNG-SW1 020258: Feb 22 21:47:18.155: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-1 | End | Syslog (OPS-LOG1) | line 4033 | 2026-02-22 21:48 | 2026-02-23T02:48:02.114Z HNG-SW1 020260: Feb 22 21:48:02.091: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-1 | Supports | Helpdesk tickets | HD-20451 | 2026-02-22 22:52 | Hull: Hull keeps dropping off. Radio link, wind and wet snow. See log. Asked South Shore Marine to come out. (opened by Night dock lead; closed 2026-02-24 09:15:00) |
| 314-1 | Supports | Email | W. Carpenter to G. Olson | 2026-02-24 08:50 | Hull was in and out from Sunday night to Monday lunchtime with the snow. RSL on the B end is 9 dB under where you left it. |
| 314-2 | Start | Syslog (OPS-LOG1) | line 4041 | 2026-02-22 22:31 | 2026-02-23T03:31:40.310Z HNG-SW1 020266: Feb 22 22:31:40.293: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-2 | Up | Syslog (OPS-LOG1) | line 4043 | 2026-02-22 22:39 | 2026-02-23T03:39:15.213Z HNG-SW1 020268: Feb 22 22:39:15.207: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up |
| 314-2 | Down again | Syslog (OPS-LOG1) | line 4045 | 2026-02-22 22:44 | 2026-02-23T03:44:03.015Z HNG-SW1 020270: Feb 22 22:44:03.011: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-2 | End | Syslog (OPS-LOG1) | line 4047 | 2026-02-22 22:58 | 2026-02-23T03:58:50.066Z HNG-SW1 020272: Feb 22 22:58:50.040: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-3 | Start | Syslog (OPS-LOG1) | line 4052 | 2026-02-23 00:12 | 2026-02-23T05:12:09.609Z HNG-SW1 020274: Feb 23 00:12:09.580: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-3 | Up | Syslog (OPS-LOG1) | line 4054 | 2026-02-23 00:13 | 2026-02-23T05:13:11.369Z HNG-SW1 020276: Feb 23 00:13:11.365: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-3 | Down again | Syslog (OPS-LOG1) | line 4057 | 2026-02-23 00:20 | 2026-02-23T05:20:27.754Z HNG-SW1 020278: Feb 23 00:20:27.746: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-3 | Up | Syslog (OPS-LOG1) | line 4060 | 2026-02-23 00:41 | 2026-02-23T05:41:33.259Z HNG-SW1 020280: Feb 23 00:41:33.254: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-3 | Down again | Syslog (OPS-LOG1) | line 4063 | 2026-02-23 00:49 | 2026-02-23T05:49:55.020Z HNG-SW1 020282: Feb 23 00:49:55.008: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-3 | End | Syslog (OPS-LOG1) | line 4065 | 2026-02-23 00:50 | 2026-02-23T05:50:38.541Z HNG-SW1 020284: Feb 23 00:50:38.511: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-4 | Start | Syslog (OPS-LOG1) | line 4068 | 2026-02-23 02:05 | 2026-02-23T07:05:14.414Z HNG-SW1 020286: Feb 23 02:05:14.401: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-4 | End | Syslog (OPS-LOG1) | line 4070 | 2026-02-23 02:11 | 2026-02-23T07:11:46.230Z HNG-SW1 020288: Feb 23 02:11:46.204: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up |
| 314-5 | Start | Syslog (OPS-LOG1) | line 4072 | 2026-02-23 02:25 | 2026-02-23T07:25:58.826Z HNG-SW1 020290: Feb 23 02:25:58.814: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-5 | Up | Syslog (OPS-LOG1) | line 4074 | 2026-02-23 03:19 | 2026-02-23T08:19:20.384Z HNG-SW1 020292: Feb 23 03:19:20.358: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-5 | Down again | Syslog (OPS-LOG1) | line 4076 | 2026-02-23 03:27 | 2026-02-23T08:27:02.267Z HNG-SW1 020294: Feb 23 03:27:02.241: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-5 | End | Syslog (OPS-LOG1) | line 4078 | 2026-02-23 03:33 | 2026-02-23T08:33:48.582Z HNG-SW1 020296: Feb 23 03:33:48.553: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up |
| 314-6 | Start | Syslog (OPS-LOG1) | line 4092 | 2026-02-23 05:02 | 2026-02-23T10:02:10.210Z HNG-SW1 020299: Feb 23 05:02:10.192: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-6 | End | Syslog (OPS-LOG1) | line 4094 | 2026-02-23 05:03 | 2026-02-23T10:03:05.054Z HNG-SW1 020301: Feb 23 05:03:05.028: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-7 | Start | Syslog (OPS-LOG1) | line 4118 | 2026-02-23 06:40 | 2026-02-23T11:40:21.315Z HNG-SW1 020305: Feb 23 06:40:21.299: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-7 | Up | Syslog (OPS-LOG1) | line 4122 | 2026-02-23 06:52 | 2026-02-23T11:52:37.218Z HNG-SW1 020307: Feb 23 06:52:37.212: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-7 | Down again | Syslog (OPS-LOG1) | line 4124 | 2026-02-23 06:59 | 2026-02-23T11:59:30.549Z HNG-SW1 020309: Feb 23 06:59:30.544: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-7 | End | Syslog (OPS-LOG1) | line 4130 | 2026-02-23 07:21 | 2026-02-23T12:21:08.431Z HNG-SW1 020313: Feb 23 07:21:08.408: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-8 | Start | Syslog (OPS-LOG1) | line 4142 | 2026-02-23 09:15 | 2026-02-23T14:15:44.488Z HNG-SW1 020315: Feb 23 09:15:44.478: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-8 | End | Syslog (OPS-LOG1) | line 4144 | 2026-02-23 09:16 | 2026-02-23T14:16:20.419Z HNG-SW1 020317: Feb 23 09:16:20.404: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to up |
| 314-9 | Start | Syslog (OPS-LOG1) | line 4170 | 2026-02-23 11:08 | 2026-02-23T16:08:05.050Z HNG-SW1 020323: Feb 23 11:08:05.022: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 314-9 | End | Syslog (OPS-LOG1) | line 4173 | 2026-02-23 11:12 | 2026-02-23T16:12:49.570Z HNG-SW1 020325: Feb 23 11:12:49.557: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up |
| 315 | Start | Syslog (OPS-LOG1) | line 4737 | 2026-02-26 10:22 | 2026-02-26T15:22:16.917Z HNG-SW1 020384: Feb 26 10:22:16.887: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/24, changed state to down |
| 315 | End | Syslog (OPS-LOG1) | line 4746 | 2026-02-26 11:07 | 2026-02-26T16:07:41.446Z HNG-SW1 020386: Feb 26 11:07:41.416: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up |
| 315 | Supports | NMS alert history | alert 88215 | 2026-02-26 10:25 | HUL-RAD-B ICMP: Device down - no response to ping. Raised 2026-02-26 10:25:47, cleared 2026-02-26 11:10:47 |
| 315 | Supports | Service report | SR 26-0219 | 2026-02-26 10:20 | South Shore Marine: arrived 10:05, link down 10:20, link up 11:05, left 11:35. RSL before -61 dBm, after -52 dBm. |
| 315 | Supports | Email | W. Carpenter to D. Burke; reply same day | 2026-02-25 16:05 | Hull tomorrow: radio contractor will have Hull down for up to an hour Thursday 2/26 between 10:00 and 12:00. D. Burke 16:40: "Received today." |
| 322 | Start | Syslog (OPS-LOG1) | line 5475 | 2026-03-02 19:44 | 2026-03-03T00:44:10.466Z OPS-CORE1 189455: Mar  2 19:44:10.459: %PLATFORM\_FEP-1-FRU\_PS\_SIGNAL\_FAULTY: Switch 2: signal on power supply B is faulty |
| 322 | End | Syslog (OPS-LOG1) | line 5542 | 2026-03-03 10:16 | 2026-03-03T15:16:02.549Z OPS-CORE1 189469: Mar  3 10:16:02.521: %PLATFORM\_FEP-6-FRU\_PS\_SIGNAL\_OK: Switch 2: signal on power supply B is restored |

… (128 more rows in the original file)
