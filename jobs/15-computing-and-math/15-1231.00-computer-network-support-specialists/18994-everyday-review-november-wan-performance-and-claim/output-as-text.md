# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Arroyo\_Credit\_Request\_November\_2026.docx

[Open the file](output/Arroyo_Credit_Request_November_2026.docx) · Word document, 38 KB

**Point Fermin Customs Brokers, Inc.**

2140 E. Maple Avenue, Suite 200, El Segundo, CA 90245

December 7, 2026

Martha Hart, Account Manager  
Arroyo Business Networks, LLC  
1055 Wilshire Boulevard, Suite 1410  
Los Angeles, CA 90017

By email: martha.hart@arroyobusinessnetworks.com

**Re: Service credit request for November 2026  
Account 4471-0926, Service Order SO-26-03318**

Dear Ms. Hart:

Under Section 5 of our Service Level Agreement, we request service credits of **\$429.40** for November 2026 on three circuits.

[TABLE]

**Outages, November 2026 (Pacific time)**

| **Circuit**                   | **Start**        | **End**         | **Minutes** | **Arroyo reference**  |
|-------------------------------|------------------|-----------------|-------------|-----------------------|
| El Segundo, ABN-DIA-310-20417 | Nov 5, 9:15 AM   | Nov 5, 9:50 AM  | 35          | INC-772518            |
| El Segundo, ABN-DIA-310-20417 | Nov 24, 11:00 AM | Nov 24, 2:20 PM | 200         | INC-774238            |
| San Pedro, ABN-DIA-310-20418  | Nov 10, 4:00 AM  | Nov 10, 4:50 AM | 50          | INC-772903 (MN-58140) |
| Ontario, ABN-BBI-909-31162    | Nov 12, 1:35 PM  | Nov 12, 6:00 PM | 265         | INC-773120            |
| Ontario, ABN-BBI-909-31162    | Nov 19, 8:05 AM  | Nov 19, 8:25 AM | 20          | INC-773702            |

These times come from our five-minute monitoring records, as Section 2.3 provides. Availability is based on 43,260 minutes in the month, which includes the extra hour on November 1 when clocks changed. We left out your maintenance windows. On November 10, we count only the time after the MN-58140 window ended at 4:00 AM.

**Packet loss, San Pedro (ABN-DIA-310-20418).** Average packet loss for November was 0.49%, against the 0.10% target. The dates affected are November 10 through 30. Loss averaged 0.02% from November 1 to 9. It has averaged 0.70% since the circuit returned to service at about 4:50 AM on November 10, after its migration to router spd-agg2.

The problem was still present on November 30, and our San Pedro staff report choppy phone calls. Speed tests at our router have also averaged 81 Mbps down and 79 Mbps up since the migration, below 90% of the 100 Mbps ordered. Please have your engineers investigate and repair it under Section 3.2. We are not asking for a credit for speed.

Please confirm the credits in writing and tell us which invoice will show them. We can send the monitoring records behind these figures if you would like them.

Sincerely,

Opal Silva  
IT and Facilities Manager  
osilva@pointferminbrokers.com

## November\_2026\_WAN\_Numbers.xlsx

[Open the file](output/November_2026_WAN_Numbers.xlsx) · Excel workbook, 2.0 MB

**Sheet: Summary**

| November 2026 circuit results against the Arroyo SLA |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Point Fermin Customs Brokers, Inc.  Account 4471-0926.  Service Order SO-26-03318. |   |   |   |   |   |   |   |   |   |   |
| Site | Circuit ID | Uptime % | Uptime target % | Latency (ms) | Packet loss (%) | Jitter (ms) | Average down (Mbps) | Average up (Mbps) | Credit due | Met the SLA? |
| El Segundo | ABN-DIA-310-20417 | 99.457 | 99.95 | 2.455 | 0.0298 | 0.3746 | 481.194 | 478.262 | 287.5 | No |
| San Pedro | ABN-DIA-310-20418 | 99.884 | 99.95 | 6.82 | 0.4912 | 1.7978 | 85.5911 | 83.7444 | 117 | No |
| Carson | ABN-DIA-310-20883 | 99.977 | 99.95 | 3.833 | 0.0181 | 0.5405 | 146.807 | 146.387 | 0 | Yes |
| Ontario | ABN-BBI-909-31162 | 99.341 | 99.5 | 14.392 | 0.0745 | 1.9524 | 308.534 | 31.2589 | 24.9 | No |
| SLA target, fiber |   |   |   | 15 | 0.1 | 3 |   |   |   |   |
| Total |   |   |   |   |   |   |   |   | 429.4 |   |
| Latency, loss and jitter are guaranteed on the three fiber circuits only. Ontario is Business Broadband and has an uptime target only. |   |   |   |   |   |   |   |   |   |   |
| Average speeds for San Pedro and Carson hide a step change partway through the month. See Site problems. |   |   |   |   |   |   |   |   |   |   |
| Speed shortfalls never earn a credit (SLA 3.2). |   |   |   |   |   |   |   |   |   |   |
| El Segundo averages 89 speed tests, not 90. The Nov 24 12:30 test ran over the LTE backup during the outage. |   |   |   |   |   |   |   |   |   |   |
| What is on each tab |   |   |   |   |   |   |   |   |   |   |
| Credits |   | Step-by-step credit calculation, with a cross-check against Arroyo's ticket times |   |   |   |   |   |   |   |   |
| Outages |   | All eight interruptions, what counted and why |   |   |   |   |   |   |   |   |
| LTE backup |   | When each router switched to LTE and back |   |   |   |   |   |   |   |   |
| Site problems |   | Before and after figures for San Pedro and Carson |   |   |   |   |   |   |   |   |
| Daily averages |   | Loss, latency, jitter and outage minutes, day by day |   |   |   |   |   |   |   |   |
| Speed tests |   | All 360 tests |   |   |   |   |   |   |   |   |
| SLA terms |   | Prices, targets, credit bands and excluded time used by the formulas |   |   |   |   |   |   |   |   |
| Ping ELS, SPD, CAR, ONT |   | All 8,652 five-minute intervals per site, each marked Measured, Outage, Excluded or No data |   |   |   |   |   |   |   |   |

**Sheet: Credits**

| Service credit calculation, November 2026 |   |   |   |   |
|---|---|---|---|---|
| Every figure is a live formula fed by the Ping tabs and the SLA terms tab. |   |   |   |   |
|   | El Segundo | San Pedro | Carson | Ontario |
| Circuit ID | ABN-DIA-310-20417 | ABN-DIA-310-20418 | ABN-DIA-310-20883 | ABN-BBI-909-31162 |
| Service | Dedicated Fiber | Dedicated Fiber | Dedicated Fiber | Business Broadband |
| Monthly charge | 1150 | 585 | 690 | 249 |
| Minutes in the month | 43260 | 43260 | 43260 | 43260 |
| Outage minutes | 235 | 50 | 10 | 285 |
| Measured availability % | 99.457 | 99.884 | 99.977 | 99.341 |
| Availability target % | 99.95 | 99.95 | 99.95 | 99.5 |
| Availability credit % | 0.25 | 0.1 | 0 | 0.1 |
| Average latency (ms) | 2.455 | 6.82 | 3.833 | 14.392 |
| Average packet loss (%) | 0.0298 | 0.4912 | 0.0181 | 0.0745 |
| Average jitter (ms) | 0.3746 | 1.7978 | 0.5405 | 1.9524 |
| Latency credit % | 0 | 0 | 0 | No guarantee |
| Packet loss credit % | 0 | 0.1 | 0 | No guarantee |
| Jitter credit % | 0 | 0 | 0 | No guarantee |
| Total credit % (capped at 50%) | 0.25 | 0.2 | 0 | 0.1 |
| Credit due | 287.5 | 117 | 0 | 24.9 |
| Total credit due | 429.4 |   |   |   |
| Cross-check: would Arroyo's own ticket times change the answer? |   |   |   |   |
|   | El Segundo | San Pedro | Carson | Ontario |
| Outage minutes by ticket times | 242 | 52 | 0 | 292 |
| Availability % by ticket times | 99.441 | 99.88 | 100 | 99.325 |
| Availability credit % | 0.25 | 0.1 | 0 | 0.1 |
| Same credit band? | Yes | Yes | Yes | Yes |
| The contract uses our five-minute records, not ticket times (SLA 2.3). Carson shows 0 by ticket times because nobody opened a ticket for Nov 28. |   |   |   |   |
| Credits are on the monthly charge before taxes and fees. The request must reach Arroyo by December 30, 2026 (SLA 5.1). |   |   |   |   |

**Sheet: Outages**

| Every interruption in November and how it was counted |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Minutes are five-minute intervals with 100% loss, as SLA 2.3 requires. Ticket times are shown for comparison only. |   |   |   |   |   |   |   |   |   |   |
| Site | First 100% loss interval starts | Last one ends | Minutes down | Counted as Outage | Arroyo reference | Ticket: down | Ticket: restored | Ticket minutes | Ticket minutes counted | What happened |
| El Segundo | 2026-11-05 09:15 | 2026-11-05 09:50 | 35 | 35 | INC-772518 | 2026-11-05 09:13 | 2026-11-05 09:51 | 38 | 38 | Arroyo line card failed and was reset. Arroyo equipment. |
| San Pedro | 2026-11-10 01:10 | 2026-11-10 04:50 | 220 | 50 | INC-772903, MN-58140 | 2026-11-10 01:06 | 2026-11-10 04:52 | 226 | 52 | Planned move to router spd-agg2. Window ended 04:00, work ran to 04:52. Only 04:00 to 04:50 counts (10 intervals). |
| Ontario | 2026-11-12 13:35 | 2026-11-12 18:00 | 265 | 265 | INC-773120 | 2026-11-12 13:33 | 2026-11-12 18:01 | 268 | 268 | Arroyo node power supply failed. Arroyo equipment. |
| Carson | 2026-11-17 07:05 | 2026-11-17 10:40 | 215 | 0 | INC-773566 | 2026-11-17 07:04 | 2026-11-17 10:38 | 214 | 0 | Building power off for electrical panel work. Router was off, so there are no readings. Not Arroyo. Not Outage under 4(b). |
| El Segundo | 2026-11-18 01:20 | 2026-11-18 01:45 | 25 | 0 | MN-58211 | 2026-11-18 01:19 | 2026-11-18 01:46 | 27 | 0 | Planned line card replacement, inside its window. Excluded under 4(a). |
| Ontario | 2026-11-19 08:05 | 2026-11-19 08:25 | 20 | 20 | INC-773702 | 2026-11-19 08:02 | 2026-11-19 08:26 | 24 | 24 | Arroyo reset a port at the node. Arroyo equipment. |
| El Segundo | 2026-11-24 11:00 | 2026-11-24 14:20 | 200 | 200 | INC-774238 | 2026-11-24 10:57 | 2026-11-24 14:21 | 204 | 204 | Failed optic in the El Segundo hub. Arroyo equipment. |
| Carson | 2026-11-28 03:40 | 2026-11-28 03:50 | 10 | 10 | None. No ticket opened |   |   |   |   | Cause unknown. Router log shows the path down 03:38:48 to 03:52:22 with the cable link still up. Counted, but too short to earn a credit. |
| Total |   |   | 990 | 580 |   |   |   | 1001 | 586 |   |
| Check: the counted minutes above equal every Outage interval in the four Ping tabs. |   |   |   |   |   | OK |   |   |   |   |
| The probe software updated on Nov 15, so every site has no readings for 02:30 to 02:40. SLA 2.3 says missing readings are not Outage. |   |   |   |   |   |   |   |   |   |   |

**Sheet: LTE backup**

| Did the LTE backup pick up? |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From edge\_syslog\_2026-11.log. Times are router log times, Pacific. |   |   |   |   |   |   |   |
| Site | Main circuit lost | Traffic on LTE from | Back on main circuit | Minutes on LTE | Cause | LTE worked? | Notes |
| El Segundo | 2026-11-05 09:12 | 2026-11-05 09:12 | 2026-11-05 09:53 | 41 | Arroyo failure | Yes | Switched 3 seconds after the router marked the circuit down. |
| San Pedro | 2026-11-10 01:07 | 2026-11-10 01:07 | 2026-11-10 04:54 | 227 | Planned work, ran late | Yes | Switched 3 seconds after the router marked the circuit down. |
| Ontario | 2026-11-12 13:33 | Did not switch | 2026-11-12 18:02 |   | Arroyo failure | No | Log: "failover to cellular0 failed, interface not registered; no usable WAN path". Last time shown is when the main circuit came back. |
| Carson | 2026-11-17 07:04 | Did not switch | 2026-11-17 10:39 |   | Building power off | Not applicable | UPS went to battery at 06:47:52 and shut the router down at 07:04:31, about 17 minutes later. With the router off, LTE cannot run. |
| El Segundo | 2026-11-18 01:19 | 2026-11-18 01:19 | 2026-11-18 01:48 | 29 | Planned work | Yes | Switched 3 seconds after the router marked the circuit down. |
| Ontario | 2026-11-19 08:02 | Did not switch | 2026-11-19 08:27 |   | Arroyo failure | No | Same error as Nov 12. |
| El Segundo | 2026-11-24 10:57 | 2026-11-24 10:57 | 2026-11-24 14:23 | 206 | Arroyo failure | Yes | The 12:30 speed test ran over LTE: 37.6 down / 10.9 up Mbps, 48.3 ms. The main circuit averages about 480/480. |
| Carson | 2026-11-28 03:38 | 2026-11-28 03:38 | 2026-11-28 03:53 | 15 | Unknown | Yes | Switched 3 seconds after the router marked the circuit down. |
| Ontario's router logged "no service, SIM status: not provisioned" on all 30 nights of November. The other three sites logged "registered, standby" on all 30. |   |   |   |   |   |   |   |

**Sheet: Site problems**

| San Pedro phones and Carson slowness: before and after |   |   |   |
|---|---|---|---|
| San Pedro changed when its circuit came back on Nov 10. Carson changed when building power came back on Nov 17. |   |   |   |
| San Pedro |   |   |   |
|   | Nov 1 to 9 | Since Nov 10, 04:50 | SLA limit |
| From | 2026-11-01 | 2026-11-10 04:50 |   |
| Up to | 2026-11-10 | 2026-12-01 |   |
| Packet loss (%) | 0.0192 | 0.6964 | 0.1 |
| Latency (ms) | 4.1815 | 7.9674 | 15 |
| Jitter (ms) | 0.5301 | 2.349 | 3 |
| Intervals with any loss (%) | 0.384 | 12.9927 |   |
| Download speed (Mbps) | 95.337 | 81.4143 | 90 |
| Upload speed (Mbps) | 95.0704 | 78.8905 | 90 |
| Loss since Nov 10, weekdays 08:00 to 18:00 (%) |   | 0.6278 |   |
| Loss since Nov 10, nights and weekends (%) |   | 0.7259 |   |
| Reading: the change starts the moment service returned after Arroyo moved the circuit to router spd-agg2. Loss is about the same day and night, so our own traffic is not the cause. Our router logged no port errors all month and its link stayed at 1000/full. |   |   |   |
| Carson |   |   |   |
|   | Nov 1 to Nov 17, 07:00 | Since Nov 17, 10:38 | Ordered |
| From | 2026-11-01 | 2026-11-17 10:38 |   |
| Up to | 2026-11-17 07:00 | 2026-12-01 |   |
| Download speed (Mbps) | 191.288 | 93.6463 | 200 |
| Upload speed (Mbps) | 190.704 | 93.422 | 200 |
| Packet loss to Arroyo (%) | 0.0107 | 0.0269 |   |
| Router link to the Arroyo box (Mbps) | 1000 | 100 | 1000 |
| Reading: the link between our router and the Arroyo box came back at 100 Mbps instead of 1,000 after the power outage, and a 100 Mbps link tops out near 94. The log records link speed at 23:55 each night and shows no errors, which is normal for a link that has settled at the lower speed. |   |   |   |
| Carson router, nightly log at 23:55 | Link speed | Packets dropped, wan1 | Port errors |
| 2026-11-01 | 1000 | 7 | 0 |
| 2026-11-02 | 1000 | 5 | 0 |
| 2026-11-03 | 1000 | 8 | 0 |
| 2026-11-04 | 1000 | 9 | 0 |
| 2026-11-05 | 1000 | 10 | 0 |
| 2026-11-06 | 1000 | 8 | 0 |
| 2026-11-07 | 1000 | 2 | 0 |
| 2026-11-08 | 1000 | 3 | 0 |
| 2026-11-09 | 1000 | 14 | 0 |
| 2026-11-10 | 1000 | 9 | 0 |
| 2026-11-11 | 1000 | 6 | 0 |
| 2026-11-12 | 1000 | 13 | 0 |
| 2026-11-13 | 1000 | 0 | 0 |
| 2026-11-14 | 1000 | 5 | 0 |
| 2026-11-15 | 1000 | 9 | 0 |
| 2026-11-16 | 1000 | 14 | 0 |
| 2026-11-17 | 100 | 3083 | 0 |
| 2026-11-18 | 100 | 3190 | 0 |
| 2026-11-19 | 100 | 2983 | 0 |
| 2026-11-20 | 100 | 2654 | 0 |
| 2026-11-21 | 100 | 65 | 0 |
| 2026-11-22 | 100 | 240 | 0 |
| 2026-11-23 | 100 | 3820 | 0 |
| 2026-11-24 | 100 | 2695 | 0 |
| 2026-11-25 | 100 | 3721 | 0 |
| 2026-11-26 | 100 | 240 | 0 |
| 2026-11-27 | 100 | 3628 | 0 |
| 2026-11-28 | 100 | 61 | 0 |
| 2026-11-29 | 100 | 215 | 0 |
| 2026-11-30 | 100 | 3059 | 0 |

**Sheet: Daily averages**

| Daily averages by site (measured intervals only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Outage, excluded and no-data intervals are left out, as SLA 3.1 requires. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | El Segundo |   |   |   | San Pedro |   |   |   | Carson |   |   |   | Ontario |   |   |
| Day | Loss % | Latency ms | Jitter ms | Outage min | Loss % | Latency ms | Jitter ms | Outage min | Loss % | Latency ms | Jitter ms | Outage min | Loss % | Latency ms | Jitter ms |
| 2026-11-01 | 0 | 2.4023 | 0.3729 | 0 | 0.0167 | 4.0973 | 0.5229 | 0 | 0 | 3.5153 | 0.4159 | 0 | 0.0333 | 14.091 | 1.8763 |
| 2026-11-02 | 0 | 2.4924 | 0.3871 | 0 | 0.0347 | 4.2066 | 0.5333 | 0 | 0 | 3.6087 | 0.4321 | 0 | 0.0868 | 14.5031 | 1.9518 |
| 2026-11-03 | 0.0174 | 2.4764 | 0.3899 | 0 | 0.0347 | 4.2399 | 0.5477 | 0 | 0.0198 | 3.6226 | 0.4237 | 0 | 0.0694 | 14.4448 | 2.0258 |
| 2026-11-04 | 0.0174 | 2.4826 | 0.3792 | 0 | 0.0174 | 4.2292 | 0.5164 | 0 | 0.0347 | 3.6181 | 0.4473 | 0 | 0 | 14.5642 | 1.9543 |
| 2026-11-05 | 0.3025 | 2.4811 | 0.372 | 35 | 0 | 4.2194 | 0.531 | 0 | 0 | 3.5924 | 0.4314 | 0 | 0.0347 | 14.5552 | 1.9857 |
| 2026-11-06 | 0 | 2.4802 | 0.3794 | 0 | 0.0174 | 4.2229 | 0.5353 | 0 | 0.0347 | 3.6017 | 0.4339 | 0 | 0.0694 | 14.5969 | 1.9485 |
| 2026-11-07 | 0 | 2.3972 | 0.3689 | 0 | 0 | 4.1083 | 0.5253 | 0 | 0 | 3.5094 | 0.4132 | 0 | 0.1389 | 14.1514 | 1.8989 |
| 2026-11-08 | 0.0174 | 2.4153 | 0.3669 | 0 | 0.0521 | 4.0979 | 0.5131 | 0 | 0.0174 | 3.5104 | 0.4176 | 0 | 0.0694 | 14.0865 | 1.8817 |
| 2026-11-09 | 0.0174 | 2.4833 | 0.3876 | 0 | 0 | 4.2153 | 0.5464 | 0 | 0.0174 | 3.6035 | 0.4239 | 0 | 0.0694 | 14.6295 | 2.0302 |
| 2026-11-10 | 0 | 2.4767 | 0.3792 | 0 | 1.0217 | 8.0891 | 2.3897 | 50 | 0 | 3.6368 | 0.4256 | 0 | 0.0347 | 14.5236 | 1.983 |
| 2026-11-11 | 0 | 2.476 | 0.3689 | 0 | 0.6771 | 8.05 | 2.4229 | 0 | 0 | 3.6201 | 0.435 | 0 | 0.0347 | 14.4677 | 1.9718 |
| 2026-11-12 | 0 | 2.4858 | 0.3881 | 0 | 0.6771 | 8.0271 | 2.4216 | 0 | 0.0174 | 3.5979 | 0.4416 | 0 | 0.2766 | 14.5936 | 2.006 |
| 2026-11-13 | 0 | 2.4701 | 0.3777 | 0 | 0.6076 | 8.0382 | 2.4009 | 0 | 0 | 3.6021 | 0.4512 | 0 | 0.0521 | 14.5236 | 1.9491 |
| 2026-11-14 | 0 | 2.4059 | 0.3542 | 0 | 0.5556 | 7.8538 | 2.315 | 0 | 0.0347 | 3.508 | 0.4172 | 0 | 0.1042 | 14.1573 | 1.8854 |
| 2026-11-15 | 0.035 | 2.3986 | 0.3733 | 0 | 0.8217 | 7.7878 | 2.2824 | 0 | 0 | 3.5136 | 0.4087 | 0 | 0.035 | 14.1622 | 1.9274 |
| 2026-11-16 | 0 | 2.4785 | 0.382 | 0 | 0.5903 | 8.0385 | 2.4014 | 0 | 0 | 3.6212 | 0.4318 | 0 | 0.0347 | 14.5382 | 1.9521 |
| 2026-11-17 | 0.0347 | 2.4837 | 0.3862 | 0 | 0.6771 | 8.0177 | 2.392 | 0 | 0 | 4.3522 | 0.7522 | 0 | 0.1042 | 14.5424 | 2.0159 |
| 2026-11-18 | 0 | 2.4905 | 0.3742 | 0 | 0.7465 | 8.0611 | 2.3408 | 0 | 0.0174 | 4.4764 | 0.8219 | 0 | 0.1042 | 14.4559 | 2.0042 |
| 2026-11-19 | 0 | 2.4712 | 0.381 | 0 | 0.7812 | 8.0264 | 2.3855 | 0 | 0 | 4.4642 | 0.8216 | 0 | 0.3873 | 14.5254 | 1.9407 |
| 2026-11-20 | 0.0174 | 2.4802 | 0.3802 | 0 | 0.5729 | 8.0236 | 2.3458 | 0 | 0 | 4.5083 | 0.8249 | 0 | 0.0521 | 14.4948 | 1.9394 |
| 2026-11-21 | 0 | 2.4139 | 0.359 | 0 | 0.6771 | 7.8278 | 2.245 | 0 | 0.0174 | 3.5104 | 0.4105 | 0 | 0.0694 | 14.1295 | 1.8629 |
| 2026-11-22 | 0 | 2.3851 | 0.363 | 0 | 0.5556 | 7.8177 | 2.2957 | 0 | 0 | 3.5045 | 0.4013 | 0 | 0.0521 | 14.0944 | 1.9658 |
| 2026-11-23 | 0.0174 | 2.4788 | 0.3864 | 0 | 0.8681 | 8.0583 | 2.4079 | 0 | 0.0174 | 4.5038 | 0.8452 | 0 | 0.0694 | 14.5486 | 2.0049 |
| 2026-11-24 | 0.3629 | 2.4609 | 0.3781 | 200 | 0.5556 | 8.0802 | 2.3039 | 0 | 0 | 4.4878 | 0.8173 | 0 | 0.0521 | 14.4639 | 1.9711 |
| 2026-11-25 | 0.0694 | 2.4944 | 0.3784 | 0 | 0.6771 | 8.0545 | 2.4051 | 0 | 0.0174 | 4.4604 | 0.8207 | 0 | 0.0174 | 14.5455 | 1.9452 |
| 2026-11-26 | 0 | 2.4115 | 0.3671 | 0 | 0.7812 | 7.8149 | 2.223 | 0 | 0 | 3.5059 | 0.3985 | 0 | 0.0521 | 14.1944 | 1.9317 |
| 2026-11-27 | 0 | 2.4764 | 0.3868 | 0 | 0.625 | 8.0253 | 2.3956 | 0 | 0.0174 | 4.4965 | 0.8271 | 0 | 0.0694 | 14.5309 | 1.9314 |
| 2026-11-28 | 0 | 2.4142 | 0.3489 | 0 | 0.6076 | 7.8059 | 2.3068 | 0 | 0.2622 | 3.5066 | 0.4146 | 10 | 0 | 14.1271 | 1.9653 |
| 2026-11-29 | 0.0347 | 2.4181 | 0.3572 | 0 | 0.9201 | 7.8226 | 2.3011 | 0 | 0 | 3.4993 | 0.4149 | 0 | 0.0521 | 14.0587 | 1.914 |
| 2026-11-30 | 0 | 2.4757 | 0.3651 | 0 | 0.6944 | 8.0188 | 2.355 | 0 | 0.0174 | 4.4906 | 0.815 | 0 | 0.0521 | 14.5097 | 1.9652 |

… (more columns in the original file)

(1 chart on this sheet)

**Sheet: Speed tests**

| Speed tests, November 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| speedtests\_2026-11.csv, unchanged. % columns compare with the ordered speed. The one LTE test is left out of all circuit averages. |   |   |   |   |   |   |   |   |
| Test time | Router | Path | Test server | Down Mbps | Up Mbps | Latency ms | Down % of ordered | Up % of ordered |
| 2026-11-01 06:00 | els-edge1 | wan1 | Los Angeles, CA | 485.4 | 482 | 3.8 | 0.9708 | 0.964 |
| 2026-11-01 06:03 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95 | 5.4 | 0.958 | 0.95 |
| 2026-11-01 06:06 | car-edge1 | wan1 | Los Angeles, CA | 190.5 | 191.9 | 4.7 | 0.9525 | 0.9595 |
| 2026-11-01 06:09 | ont-edge1 | wan1 | Los Angeles, CA | 316.5 | 31.4 | 14.7 | 1.055 | 1.0467 |
| 2026-11-01 12:30 | els-edge1 | wan1 | Los Angeles, CA | 477.3 | 473.8 | 3.3 | 0.9546 | 0.9476 |
| 2026-11-01 12:33 | spd-edge1 | wan1 | Los Angeles, CA | 95.6 | 95.3 | 5.8 | 0.956 | 0.953 |
| 2026-11-01 12:36 | car-edge1 | wan1 | Los Angeles, CA | 192.3 | 190.3 | 4.7 | 0.9615 | 0.9515 |
| 2026-11-01 12:39 | ont-edge1 | wan1 | Los Angeles, CA | 314.8 | 31.2 | 15.5 | 1.0493 | 1.04 |
| 2026-11-01 20:00 | els-edge1 | wan1 | Los Angeles, CA | 473.1 | 472.7 | 4 | 0.9462 | 0.9454 |
| 2026-11-01 20:03 | spd-edge1 | wan1 | Los Angeles, CA | 95.7 | 95.1 | 5.8 | 0.957 | 0.951 |
| 2026-11-01 20:06 | car-edge1 | wan1 | Los Angeles, CA | 191.5 | 191.7 | 4.4 | 0.9575 | 0.9585 |
| 2026-11-01 20:09 | ont-edge1 | wan1 | Los Angeles, CA | 301.9 | 31.5 | 14.9 | 1.0063 | 1.05 |
| 2026-11-02 06:00 | els-edge1 | wan1 | Los Angeles, CA | 476.3 | 477.3 | 3.9 | 0.9526 | 0.9546 |
| 2026-11-02 06:03 | spd-edge1 | wan1 | Los Angeles, CA | 94.8 | 95.1 | 5.3 | 0.948 | 0.951 |
| 2026-11-02 06:06 | car-edge1 | wan1 | Los Angeles, CA | 191.4 | 191.1 | 5.2 | 0.957 | 0.9555 |
| 2026-11-02 06:09 | ont-edge1 | wan1 | Los Angeles, CA | 327.9 | 32 | 15.4 | 1.093 | 1.0667 |
| 2026-11-02 12:30 | els-edge1 | wan1 | Los Angeles, CA | 485.1 | 475.7 | 3.4 | 0.9702 | 0.9514 |
| 2026-11-02 12:33 | spd-edge1 | wan1 | Los Angeles, CA | 95.1 | 95.3 | 5.4 | 0.951 | 0.953 |
| 2026-11-02 12:36 | car-edge1 | wan1 | Los Angeles, CA | 191.8 | 192.2 | 5.4 | 0.959 | 0.961 |
| 2026-11-02 12:39 | ont-edge1 | wan1 | Los Angeles, CA | 315.7 | 31.7 | 15.2 | 1.0523 | 1.0567 |
| 2026-11-02 20:00 | els-edge1 | wan1 | Los Angeles, CA | 478.6 | 480.5 | 3.3 | 0.9572 | 0.961 |
| 2026-11-02 20:03 | spd-edge1 | wan1 | Los Angeles, CA | 94.8 | 95.3 | 5.2 | 0.948 | 0.953 |
| 2026-11-02 20:06 | car-edge1 | wan1 | Los Angeles, CA | 190.9 | 189.6 | 4.4 | 0.9545 | 0.948 |
| 2026-11-02 20:09 | ont-edge1 | wan1 | Los Angeles, CA | 293.7 | 31.9 | 15.3 | 0.979 | 1.0633 |
| 2026-11-03 06:00 | els-edge1 | wan1 | Los Angeles, CA | 480.3 | 485.4 | 4 | 0.9606 | 0.9708 |
| 2026-11-03 06:03 | spd-edge1 | wan1 | Los Angeles, CA | 95.2 | 94.5 | 5.8 | 0.952 | 0.945 |
| 2026-11-03 06:06 | car-edge1 | wan1 | Los Angeles, CA | 190.5 | 188.6 | 5.3 | 0.9525 | 0.943 |
| 2026-11-03 06:09 | ont-edge1 | wan1 | Los Angeles, CA | 319.3 | 31.5 | 14.6 | 1.0643 | 1.05 |
| 2026-11-03 12:30 | els-edge1 | wan1 | Los Angeles, CA | 477.4 | 468.6 | 3.5 | 0.9548 | 0.9372 |
| 2026-11-03 12:33 | spd-edge1 | wan1 | Los Angeles, CA | 95.6 | 94.4 | 5.4 | 0.956 | 0.944 |
| 2026-11-03 12:36 | car-edge1 | wan1 | Los Angeles, CA | 191.6 | 190.1 | 5.1 | 0.958 | 0.9505 |
| 2026-11-03 12:39 | ont-edge1 | wan1 | Los Angeles, CA | 315.6 | 29.8 | 15.1 | 1.052 | 0.9933 |
| 2026-11-03 20:00 | els-edge1 | wan1 | Los Angeles, CA | 478.3 | 476 | 3.5 | 0.9566 | 0.952 |
| 2026-11-03 20:03 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95.7 | 6 | 0.958 | 0.957 |
| 2026-11-03 20:06 | car-edge1 | wan1 | Los Angeles, CA | 191.9 | 190 | 4.4 | 0.9595 | 0.95 |
| 2026-11-03 20:09 | ont-edge1 | wan1 | Los Angeles, CA | 315 | 30.9 | 14.5 | 1.05 | 1.03 |
| 2026-11-04 06:00 | els-edge1 | wan1 | Los Angeles, CA | 473.1 | 474.2 | 3.3 | 0.9462 | 0.9484 |
| 2026-11-04 06:03 | spd-edge1 | wan1 | Los Angeles, CA | 96.1 | 94.8 | 4.9 | 0.961 | 0.948 |
| 2026-11-04 06:06 | car-edge1 | wan1 | Los Angeles, CA | 189.8 | 187 | 5 | 0.949 | 0.935 |
| 2026-11-04 06:09 | ont-edge1 | wan1 | Los Angeles, CA | 298 | 31.1 | 15.4 | 0.9933 | 1.0367 |
| 2026-11-04 12:30 | els-edge1 | wan1 | Los Angeles, CA | 475.1 | 475.5 | 3.5 | 0.9502 | 0.951 |
| 2026-11-04 12:33 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95.3 | 5.9 | 0.958 | 0.953 |
| 2026-11-04 12:36 | car-edge1 | wan1 | Los Angeles, CA | 193.3 | 188.8 | 5 | 0.9665 | 0.944 |
| 2026-11-04 12:39 | ont-edge1 | wan1 | Los Angeles, CA | 325.5 | 32.2 | 15.1 | 1.085 | 1.0733 |
| 2026-11-04 20:00 | els-edge1 | wan1 | Los Angeles, CA | 485.7 | 480.9 | 4.1 | 0.9714 | 0.9618 |
| 2026-11-04 20:03 | spd-edge1 | wan1 | Los Angeles, CA | 94.9 | 95.5 | 5.4 | 0.949 | 0.955 |
| 2026-11-04 20:06 | car-edge1 | wan1 | Los Angeles, CA | 190.1 | 190.9 | 4.4 | 0.9505 | 0.9545 |
| 2026-11-04 20:09 | ont-edge1 | wan1 | Los Angeles, CA | 304.9 | 30.9 | 14.5 | 1.0163 | 1.03 |
| 2026-11-05 06:00 | els-edge1 | wan1 | Los Angeles, CA | 488.9 | 482.8 | 3.6 | 0.9778 | 0.9656 |
| 2026-11-05 06:03 | spd-edge1 | wan1 | Los Angeles, CA | 94.7 | 95.7 | 5.9 | 0.947 | 0.957 |
| 2026-11-05 06:06 | car-edge1 | wan1 | Los Angeles, CA | 189.9 | 190.3 | 5 | 0.9495 | 0.9515 |
| 2026-11-05 06:09 | ont-edge1 | wan1 | Los Angeles, CA | 319.9 | 31.3 | 14.8 | 1.0663 | 1.0433 |
| 2026-11-05 12:30 | els-edge1 | wan1 | Los Angeles, CA | 476.4 | 482.5 | 3.2 | 0.9528 | 0.965 |
| 2026-11-05 12:33 | spd-edge1 | wan1 | Los Angeles, CA | 94.2 | 94.4 | 5.1 | 0.942 | 0.944 |
| 2026-11-05 12:36 | car-edge1 | wan1 | Los Angeles, CA | 191.7 | 191.1 | 4.6 | 0.9585 | 0.9555 |
| 2026-11-05 12:39 | ont-edge1 | wan1 | Los Angeles, CA | 306.9 | 32 | 15.2 | 1.023 | 1.0667 |
| 2026-11-05 20:00 | els-edge1 | wan1 | Los Angeles, CA | 480.4 | 485.7 | 3.4 | 0.9608 | 0.9714 |

… (303 more rows in the original file)

**Sheet: SLA terms**

| Inputs taken from the SLA and the maintenance notices |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Blue = typed in from arroyo\_service\_schedule\_SLA.pdf or arroyo\_tickets\_2026-11.xlsx. |   |   |   |   |   |   |
| Circuits |   |   |   |   |   |   |
| Site | Circuit ID | Service | Ordered down (Mbps) | Ordered up (Mbps) | Monthly charge |   |
| El Segundo | ABN-DIA-310-20417 | Dedicated Fiber | 500 | 500 | 1150 |   |
| San Pedro | ABN-DIA-310-20418 | Dedicated Fiber | 100 | 100 | 585 |   |
| Carson | ABN-DIA-310-20883 | Dedicated Fiber | 200 | 200 | 690 |   |
| Ontario | ABN-BBI-909-31162 | Business Broadband | 300 | 30 | 249 |   |
| Minutes in the month |   |   |   |   |   |   |
| Nov 1 to Nov 30, 2026 | 43260 | 30 days x 1,440, plus 60 because clocks went back on Nov 1 (a 25-hour day). |   |   |   |   |
| Availability credit bands (SLA 2.4) |   |   |   |   |   |   |
| Availability at or above | Dedicated Fiber credit | Business Broadband credit |   |   |   |   |
| 0 | 0.5 | 0.25 |   |   |   |   |
| 99 | 0.25 | 0.1 |   |   |   |   |
| 99.5 | 0.1 | 0 |   |   |   |   |
| 99.9 | 0.05 | 0 |   |   |   |   |
| 99.95 | 0 | 0 |   |   |   |   |
| Performance targets, Dedicated Fiber only (SLA 3) |   |   |   |   |   |   |
| Measure | Monthly average, at most | Credit if missed |   |   |   |   |
| Latency (ms) | 15 | 0.1 |   |   |   |   |
| Packet loss (%) | 0.1 | 0.1 |   |   |   |   |
| Jitter (ms) | 3 | 0.1 |   |   |   |   |
| Cap per circuit per month (SLA 5.3) | 0.5 |   |   |   |   |   |
| Availability target, Dedicated Fiber | 99.95 |   |   |   |   |   |
| Availability target, Business Broadband | 99.5 |   |   |   |   |   |
| Excluded time (SLA 4) |   |   |   |   |   |   |
| Site | Start | End | Reference | Notice or ticket opened | Business days of notice | Why it is excluded |
| El Segundo | 2026-11-18 | 2026-11-18 03:00 | MN-58211 | 2026-11-06 11:40 | 7 | 4(a) Scheduled maintenance. At least 5 business days needed. Count is 6 if Veterans Day (Nov 11) is not a business day; qualifies either way. |
| San Pedro | 2026-11-10 | 2026-11-10 04:00 | MN-58140 | 2026-10-30 09:15 | 6 | 4(a) Scheduled maintenance. Only the window itself is excluded; the overrun after 04:00 is Outage. |
| Carson | 2026-11-03 | 2026-11-03 03:00 | MN-58102 | 2026-10-26 10:02 | 5 | 4(a) Scheduled maintenance. No interruption recorded. |
| Carson | 2026-11-17 07:04 | 2026-11-17 10:38 | INC-773566 | 2026-11-17 07:06 |   | 4(b) Loss of power at our premises. Our router was off, so there are no readings either. |
| Business days of notice = full weekdays between the notice date and the date of the window. |   |   |   |   |   |   |

**Sheet: Ping ELS**

| El Segundo five-minute pings to the Arroyo Los Angeles POP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ping\_ELS\_2026-11.csv, unchanged, plus the Status column. 20 pings per interval. Circuit ABN-DIA-310-20417. |   |   |   |   |   |   |   |   |   |
| Interval start (local) | UTC offset | Sent | Received | Loss % | Min ms | Avg ms | Max ms | Jitter ms | Status |
| 2026-11-01 | -07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.9 | 0.4 | Measured |
| 2026-11-01 00:05 | -07:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.5 | 0.36 | Measured |
| 2026-11-01 00:10 | -07:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.5 | 0.37 | Measured |
| 2026-11-01 00:15 | -07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.3 | 0.26 | Measured |
| 2026-11-01 00:20 | -07:00 | 20 | 20 | 0 | 2 | 2.3 | 3.8 | 0.45 | Measured |
| 2026-11-01 00:25 | -07:00 | 20 | 20 | 0 | 1.8 | 2.1 | 3.2 | 0.46 | Measured |
| 2026-11-01 00:30 | -07:00 | 20 | 20 | 0 | 2.2 | 2.3 | 2.8 | 0.28 | Measured |
| 2026-11-01 00:35 | -07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.6 | 0.38 | Measured |
| 2026-11-01 00:40 | -07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.8 | 0.41 | Measured |
| 2026-11-01 00:45 | -07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.1 | 0.3 | Measured |
| 2026-11-01 00:50 | -07:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.4 | 0.24 | Measured |
| 2026-11-01 00:55 | -07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.5 | 0.29 | Measured |
| 2026-11-01 01:00 | -07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.8 | 0.37 | Measured |
| 2026-11-01 01:05 | -07:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4.8 | 0.62 | Measured |
| 2026-11-01 01:10 | -07:00 | 20 | 20 | 0 | 2.1 | 2.3 | 3 | 0.26 | Measured |
| 2026-11-01 01:15 | -07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.1 | 0.31 | Measured |
| 2026-11-01 01:20 | -07:00 | 20 | 20 | 0 | 1.8 | 2.2 | 3.1 | 0.33 | Measured |
| 2026-11-01 01:25 | -07:00 | 20 | 20 | 0 | 2.1 | 2.6 | 4.3 | 0.53 | Measured |
| 2026-11-01 01:30 | -07:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.2 | 0.38 | Measured |
| 2026-11-01 01:35 | -07:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3 | 0.38 | Measured |
| 2026-11-01 01:40 | -07:00 | 20 | 20 | 0 | 1.9 | 2.4 | 4.1 | 0.44 | Measured |
| 2026-11-01 01:45 | -07:00 | 20 | 20 | 0 | 2 | 2.3 | 3.5 | 0.41 | Measured |
| 2026-11-01 01:50 | -07:00 | 20 | 20 | 0 | 2 | 2.4 | 3.5 | 0.36 | Measured |
| 2026-11-01 01:55 | -07:00 | 20 | 20 | 0 | 2 | 2.3 | 3.4 | 0.31 | Measured |
| 2026-11-01 01:00 | -08:00 | 20 | 20 | 0 | 2.1 | 2.5 | 3.4 | 0.38 | Measured |
| 2026-11-01 01:05 | -08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3.1 | 0.44 | Measured |
| 2026-11-01 01:10 | -08:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4 | 0.63 | Measured |
| 2026-11-01 01:15 | -08:00 | 20 | 20 | 0 | 2.3 | 2.7 | 3.9 | 0.34 | Measured |
| 2026-11-01 01:20 | -08:00 | 20 | 20 | 0 | 2 | 2.4 | 3.5 | 0.36 | Measured |
| 2026-11-01 01:25 | -08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3.7 | 0.52 | Measured |
| 2026-11-01 01:30 | -08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 2.9 | 0.32 | Measured |
| 2026-11-01 01:35 | -08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 4.1 | 0.49 | Measured |
| 2026-11-01 01:40 | -08:00 | 20 | 20 | 0 | 2.2 | 2.6 | 3.4 | 0.36 | Measured |
| 2026-11-01 01:45 | -08:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4.3 | 0.6 | Measured |
| 2026-11-01 01:50 | -08:00 | 20 | 20 | 0 | 2.2 | 2.3 | 3.2 | 0.32 | Measured |
| 2026-11-01 01:55 | -08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.3 | 0.34 | Measured |
| 2026-11-01 02:00 | -08:00 | 20 | 20 | 0 | 2.1 | 2.3 | 2.8 | 0.26 | Measured |
| 2026-11-01 02:05 | -08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.4 | 0.36 | Measured |
| 2026-11-01 02:10 | -08:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.1 | 0.33 | Measured |
| 2026-11-01 02:15 | -08:00 | 20 | 20 | 0 | 1.8 | 2.2 | 3.3 | 0.34 | Measured |
| 2026-11-01 02:20 | -08:00 | 20 | 20 | 0 | 2 | 2.3 | 3.2 | 0.32 | Measured |
| 2026-11-01 02:25 | -08:00 | 20 | 20 | 0 | 2 | 2.5 | 3.3 | 0.42 | Measured |
| 2026-11-01 02:30 | -08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 3.2 | 0.31 | Measured |
| 2026-11-01 02:35 | -08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.1 | 0.22 | Measured |
| 2026-11-01 02:40 | -08:00 | 20 | 20 | 0 | 2.6 | 2.8 | 3.4 | 0.31 | Measured |
| 2026-11-01 02:45 | -08:00 | 20 | 20 | 0 | 2.5 | 2.7 | 3.6 | 0.26 | Measured |
| 2026-11-01 02:50 | -08:00 | 20 | 20 | 0 | 2.3 | 2.4 | 2.8 | 0.23 | Measured |
| 2026-11-01 02:55 | -08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.3 | 0.32 | Measured |
| 2026-11-01 03:00 | -08:00 | 20 | 20 | 0 | 2 | 2.3 | 3 | 0.45 | Measured |
| 2026-11-01 03:05 | -08:00 | 20 | 20 | 0 | 2.1 | 2.3 | 3.1 | 0.31 | Measured |
| 2026-11-01 03:10 | -08:00 | 20 | 20 | 0 | 1.9 | 2.4 | 3.5 | 0.53 | Measured |
| 2026-11-01 03:15 | -08:00 | 20 | 20 | 0 | 2 | 2.2 | 2.8 | 0.26 | Measured |
| 2026-11-01 03:20 | -08:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.5 | 0.35 | Measured |
| 2026-11-01 03:25 | -08:00 | 20 | 20 | 0 | 2.2 | 2.5 | 2.9 | 0.24 | Measured |
| 2026-11-01 03:30 | -08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3 | 0.27 | Measured |
| 2026-11-01 03:35 | -08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.1 | 0.33 | Measured |
| 2026-11-01 03:40 | -08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 3.3 | 0.48 | Measured |

… (8,595 more rows in the original file)

**Sheet: Ping SPD**

| San Pedro five-minute pings to the Arroyo Los Angeles POP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ping\_SPD\_2026-11.csv, unchanged, plus the Status column. 20 pings per interval. Circuit ABN-DIA-310-20418. |   |   |   |   |   |   |   |   |   |
| Interval start (local) | UTC offset | Sent | Received | Loss % | Min ms | Avg ms | Max ms | Jitter ms | Status |
| 2026-11-01 | -07:00 | 20 | 20 | 0 | 3.4 | 4.1 | 5.3 | 0.78 | Measured |
| 2026-11-01 00:05 | -07:00 | 20 | 20 | 0 | 3.7 | 4 | 4.8 | 0.46 | Measured |
| 2026-11-01 00:10 | -07:00 | 20 | 20 | 0 | 4 | 4.3 | 6 | 0.69 | Measured |
| 2026-11-01 00:15 | -07:00 | 20 | 20 | 0 | 3.7 | 4.2 | 5.3 | 0.54 | Measured |
| 2026-11-01 00:20 | -07:00 | 20 | 20 | 0 | 3.8 | 4.2 | 6.4 | 0.58 | Measured |
| 2026-11-01 00:25 | -07:00 | 20 | 20 | 0 | 3.5 | 4 | 6.5 | 0.67 | Measured |
| 2026-11-01 00:30 | -07:00 | 20 | 20 | 0 | 3.5 | 3.8 | 5.3 | 0.51 | Measured |
| 2026-11-01 00:35 | -07:00 | 20 | 20 | 0 | 3.8 | 4.1 | 4.8 | 0.43 | Measured |
| 2026-11-01 00:40 | -07:00 | 20 | 20 | 0 | 3.5 | 3.9 | 5.4 | 0.63 | Measured |
| 2026-11-01 00:45 | -07:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.42 | Measured |
| 2026-11-01 00:50 | -07:00 | 20 | 20 | 0 | 3.7 | 4.2 | 5.8 | 0.49 | Measured |
| 2026-11-01 00:55 | -07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.6 | 0.49 | Measured |
| 2026-11-01 01:00 | -07:00 | 20 | 20 | 0 | 3.7 | 4 | 5.4 | 0.39 | Measured |
| 2026-11-01 01:05 | -07:00 | 20 | 20 | 0 | 3.5 | 4.3 | 7.3 | 0.78 | Measured |
| 2026-11-01 01:10 | -07:00 | 20 | 20 | 0 | 3.6 | 4 | 6.4 | 0.68 | Measured |
| 2026-11-01 01:15 | -07:00 | 20 | 20 | 0 | 3.8 | 4 | 4.7 | 0.31 | Measured |
| 2026-11-01 01:20 | -07:00 | 20 | 20 | 0 | 3.6 | 4.1 | 6.2 | 0.66 | Measured |
| 2026-11-01 01:25 | -07:00 | 20 | 20 | 0 | 3.6 | 4.3 | 6.3 | 0.75 | Measured |
| 2026-11-01 01:30 | -07:00 | 20 | 20 | 0 | 3.9 | 4.4 | 5.9 | 0.53 | Measured |
| 2026-11-01 01:35 | -07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.1 | 0.29 | Measured |
| 2026-11-01 01:40 | -07:00 | 20 | 20 | 0 | 3.8 | 4 | 4.7 | 0.23 | Measured |
| 2026-11-01 01:45 | -07:00 | 20 | 20 | 0 | 3.4 | 4.1 | 5.5 | 0.68 | Measured |
| 2026-11-01 01:50 | -07:00 | 20 | 20 | 0 | 4 | 4.3 | 5.4 | 0.39 | Measured |
| 2026-11-01 01:55 | -07:00 | 20 | 20 | 0 | 3.4 | 3.9 | 5.7 | 0.53 | Measured |
| 2026-11-01 01:00 | -08:00 | 20 | 20 | 0 | 3.6 | 4.1 | 5.7 | 0.5 | Measured |
| 2026-11-01 01:05 | -08:00 | 20 | 20 | 0 | 3.4 | 3.8 | 4.7 | 0.45 | Measured |
| 2026-11-01 01:10 | -08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5.6 | 0.51 | Measured |
| 2026-11-01 01:15 | -08:00 | 20 | 20 | 0 | 3.9 | 4.1 | 4.9 | 0.29 | Measured |
| 2026-11-01 01:20 | -08:00 | 20 | 20 | 0 | 3.1 | 3.7 | 5 | 0.77 | Measured |
| 2026-11-01 01:25 | -08:00 | 20 | 20 | 0 | 3.8 | 4.1 | 5.6 | 0.49 | Measured |
| 2026-11-01 01:30 | -08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5.3 | 0.33 | Measured |
| 2026-11-01 01:35 | -08:00 | 20 | 20 | 0 | 3.9 | 4.3 | 5.9 | 0.47 | Measured |
| 2026-11-01 01:40 | -08:00 | 20 | 20 | 0 | 3.7 | 3.9 | 5.1 | 0.33 | Measured |
| 2026-11-01 01:45 | -08:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.36 | Measured |
| 2026-11-01 01:50 | -08:00 | 20 | 20 | 0 | 3.6 | 4 | 5.4 | 0.54 | Measured |
| 2026-11-01 01:55 | -08:00 | 20 | 20 | 0 | 3.5 | 3.8 | 4.4 | 0.35 | Measured |
| 2026-11-01 02:00 | -08:00 | 20 | 20 | 0 | 3.7 | 4.2 | 6.7 | 0.68 | Measured |
| 2026-11-01 02:05 | -08:00 | 20 | 20 | 0 | 3.2 | 3.9 | 5.7 | 0.77 | Measured |
| 2026-11-01 02:10 | -08:00 | 20 | 20 | 0 | 3.8 | 4.2 | 6.1 | 0.57 | Measured |
| 2026-11-01 02:15 | -08:00 | 20 | 20 | 0 | 3.6 | 4.5 | 6.3 | 0.81 | Measured |
| 2026-11-01 02:20 | -08:00 | 20 | 20 | 0 | 4 | 4.2 | 5.2 | 0.43 | Measured |
| 2026-11-01 02:25 | -08:00 | 20 | 20 | 0 | 3.2 | 4.1 | 5.6 | 0.77 | Measured |
| 2026-11-01 02:30 | -08:00 | 20 | 20 | 0 | 3.9 | 4.2 | 6.3 | 0.53 | Measured |
| 2026-11-01 02:35 | -08:00 | 20 | 20 | 0 | 3.5 | 3.9 | 5.1 | 0.37 | Measured |
| 2026-11-01 02:40 | -08:00 | 20 | 20 | 0 | 4.3 | 4.5 | 5.4 | 0.41 | Measured |
| 2026-11-01 02:45 | -08:00 | 20 | 20 | 0 | 3.4 | 4 | 6.5 | 0.66 | Measured |
| 2026-11-01 02:50 | -08:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.32 | Measured |
| 2026-11-01 02:55 | -08:00 | 20 | 20 | 0 | 4.4 | 4.8 | 5.9 | 0.44 | Measured |
| 2026-11-01 03:00 | -08:00 | 20 | 20 | 0 | 3.8 | 4.2 | 5.8 | 0.69 | Measured |
| 2026-11-01 03:05 | -08:00 | 20 | 20 | 0 | 3.6 | 4 | 5.7 | 0.65 | Measured |
| 2026-11-01 03:10 | -08:00 | 20 | 20 | 0 | 3.6 | 4.1 | 6.3 | 0.58 | Measured |
| 2026-11-01 03:15 | -08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5 | 0.45 | Measured |
| 2026-11-01 03:20 | -08:00 | 20 | 20 | 0 | 3.5 | 4 | 6.3 | 0.69 | Measured |
| 2026-11-01 03:25 | -08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 4.9 | 0.45 | Measured |
| 2026-11-01 03:30 | -08:00 | 20 | 20 | 0 | 3.8 | 4.1 | 5.2 | 0.4 | Measured |
| 2026-11-01 03:35 | -08:00 | 20 | 20 | 0 | 3.9 | 4.3 | 5.5 | 0.5 | Measured |
| 2026-11-01 03:40 | -08:00 | 20 | 20 | 0 | 3.6 | 4.2 | 6.3 | 0.56 | Measured |

… (8,595 more rows in the original file)

**Sheet: Ping CAR**

| Carson five-minute pings to the Arroyo Los Angeles POP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ping\_CAR\_2026-11.csv, unchanged, plus the Status column. 20 pings per interval. Circuit ABN-DIA-310-20883. |   |   |   |   |   |   |   |   |   |
| Interval start (local) | UTC offset | Sent | Received | Loss % | Min ms | Avg ms | Max ms | Jitter ms | Status |
| 2026-11-01 | -07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.4 | 0.35 | Measured |
| 2026-11-01 00:05 | -07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5 | 0.42 | Measured |
| 2026-11-01 00:10 | -07:00 | 20 | 20 | 0 | 3 | 3.5 | 5.3 | 0.52 | Measured |
| 2026-11-01 00:15 | -07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.5 | 0.38 | Measured |
| 2026-11-01 00:20 | -07:00 | 20 | 20 | 0 | 3.3 | 3.7 | 5.5 | 0.54 | Measured |
| 2026-11-01 00:25 | -07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.3 | 0.21 | Measured |
| 2026-11-01 00:30 | -07:00 | 20 | 20 | 0 | 3.6 | 3.8 | 4.4 | 0.37 | Measured |
| 2026-11-01 00:35 | -07:00 | 20 | 20 | 0 | 3.1 | 3.3 | 3.7 | 0.2 | Measured |
| 2026-11-01 00:40 | -07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.4 | 0.37 | Measured |
| 2026-11-01 00:45 | -07:00 | 20 | 20 | 0 | 2.9 | 3.3 | 4.1 | 0.39 | Measured |
| 2026-11-01 00:50 | -07:00 | 20 | 20 | 0 | 3.4 | 3.8 | 5.3 | 0.49 | Measured |
| 2026-11-01 00:55 | -07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.5 | 0.25 | Measured |
| 2026-11-01 01:00 | -07:00 | 20 | 20 | 0 | 3 | 3.5 | 4.4 | 0.48 | Measured |
| 2026-11-01 01:05 | -07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 4 | 0.34 | Measured |
| 2026-11-01 01:10 | -07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 4.5 | 0.4 | Measured |
| 2026-11-01 01:15 | -07:00 | 20 | 20 | 0 | 2.9 | 3.2 | 4.1 | 0.35 | Measured |
| 2026-11-01 01:20 | -07:00 | 20 | 20 | 0 | 3.3 | 3.6 | 5.6 | 0.54 | Measured |
| 2026-11-01 01:25 | -07:00 | 20 | 20 | 0 | 3.3 | 3.7 | 4.6 | 0.56 | Measured |
| 2026-11-01 01:30 | -07:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.3 | 0.39 | Measured |
| 2026-11-01 01:35 | -07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.1 | 0.24 | Measured |
| 2026-11-01 01:40 | -07:00 | 20 | 20 | 0 | 2.7 | 3.2 | 4.9 | 0.59 | Measured |
| 2026-11-01 01:45 | -07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.5 | 0.49 | Measured |
| 2026-11-01 01:50 | -07:00 | 20 | 20 | 0 | 2.6 | 3.3 | 6.7 | 0.97 | Measured |
| 2026-11-01 01:55 | -07:00 | 20 | 20 | 0 | 2.9 | 3.3 | 4.3 | 0.48 | Measured |
| 2026-11-01 01:00 | -08:00 | 20 | 20 | 0 | 3.6 | 3.9 | 5.4 | 0.38 | Measured |
| 2026-11-01 01:05 | -08:00 | 20 | 20 | 0 | 3 | 3.3 | 3.9 | 0.31 | Measured |
| 2026-11-01 01:10 | -08:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.7 | 0.33 | Measured |
| 2026-11-01 01:15 | -08:00 | 20 | 20 | 0 | 3.2 | 3.6 | 4.5 | 0.41 | Measured |
| 2026-11-01 01:20 | -08:00 | 20 | 20 | 0 | 3.3 | 3.5 | 4.4 | 0.4 | Measured |
| 2026-11-01 01:25 | -08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.1 | 0.46 | Measured |
| 2026-11-01 01:30 | -08:00 | 20 | 20 | 0 | 3 | 3.4 | 4.4 | 0.38 | Measured |
| 2026-11-01 01:35 | -08:00 | 20 | 20 | 0 | 3.1 | 3.6 | 4.5 | 0.48 | Measured |
| 2026-11-01 01:40 | -08:00 | 20 | 20 | 0 | 3 | 3.5 | 5.3 | 0.5 | Measured |
| 2026-11-01 01:45 | -08:00 | 20 | 20 | 0 | 3.5 | 3.7 | 4.4 | 0.3 | Measured |
| 2026-11-01 01:50 | -08:00 | 20 | 20 | 0 | 2.9 | 3.4 | 5.7 | 0.62 | Measured |
| 2026-11-01 01:55 | -08:00 | 20 | 20 | 0 | 3.4 | 3.6 | 5.2 | 0.46 | Measured |
| 2026-11-01 02:00 | -08:00 | 20 | 20 | 0 | 2.9 | 3.2 | 4.6 | 0.52 | Measured |
| 2026-11-01 02:05 | -08:00 | 20 | 20 | 0 | 3.2 | 3.4 | 4.1 | 0.36 | Measured |
| 2026-11-01 02:10 | -08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.5 | 0.42 | Measured |
| 2026-11-01 02:15 | -08:00 | 20 | 20 | 0 | 3.3 | 3.6 | 4.1 | 0.28 | Measured |
| 2026-11-01 02:20 | -08:00 | 20 | 20 | 0 | 3.3 | 3.6 | 4.3 | 0.38 | Measured |
| 2026-11-01 02:25 | -08:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5.2 | 0.52 | Measured |
| 2026-11-01 02:30 | -08:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5.1 | 0.54 | Measured |
| 2026-11-01 02:35 | -08:00 | 20 | 20 | 0 | 2.9 | 3.3 | 5.4 | 0.64 | Measured |
| 2026-11-01 02:40 | -08:00 | 20 | 20 | 0 | 3.5 | 3.7 | 4.2 | 0.27 | Measured |
| 2026-11-01 02:45 | -08:00 | 20 | 20 | 0 | 2.8 | 3.2 | 4.2 | 0.41 | Measured |
| 2026-11-01 02:50 | -08:00 | 20 | 20 | 0 | 3.3 | 3.7 | 4.4 | 0.45 | Measured |
| 2026-11-01 02:55 | -08:00 | 20 | 20 | 0 | 3.2 | 3.4 | 4.2 | 0.36 | Measured |
| 2026-11-01 03:00 | -08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.7 | 0.36 | Measured |
| 2026-11-01 03:05 | -08:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.4 | 0.29 | Measured |
| 2026-11-01 03:10 | -08:00 | 20 | 20 | 0 | 3.4 | 3.7 | 5.1 | 0.47 | Measured |
| 2026-11-01 03:15 | -08:00 | 20 | 20 | 0 | 3 | 3.6 | 4.6 | 0.56 | Measured |
| 2026-11-01 03:20 | -08:00 | 20 | 20 | 0 | 2.7 | 3.2 | 5.2 | 0.59 | Measured |
| 2026-11-01 03:25 | -08:00 | 20 | 20 | 0 | 3.2 | 3.5 | 5.1 | 0.43 | Measured |
| 2026-11-01 03:30 | -08:00 | 20 | 20 | 0 | 3.3 | 3.5 | 4.7 | 0.35 | Measured |
| 2026-11-01 03:35 | -08:00 | 20 | 20 | 0 | 3.4 | 3.5 | 4 | 0.22 | Measured |
| 2026-11-01 03:40 | -08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.8 | 0.36 | Measured |

… (8,595 more rows in the original file)

**Sheet: Ping ONT**

| Ontario five-minute pings to the Arroyo Los Angeles POP |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| ping\_ONT\_2026-11.csv, unchanged, plus the Status column. 20 pings per interval. Circuit ABN-BBI-909-31162. |   |   |   |   |   |   |   |   |   |
| Interval start (local) | UTC offset | Sent | Received | Loss % | Min ms | Avg ms | Max ms | Jitter ms | Status |
| 2026-11-01 | -07:00 | 20 | 20 | 0 | 11.6 | 13.4 | 19.1 | 1.95 | Measured |
| 2026-11-01 00:05 | -07:00 | 20 | 20 | 0 | 12.6 | 13.6 | 17 | 1.39 | Measured |
| 2026-11-01 00:10 | -07:00 | 20 | 20 | 0 | 11 | 13.2 | 20 | 2.08 | Measured |
| 2026-11-01 00:15 | -07:00 | 20 | 20 | 0 | 12.2 | 13.8 | 19.9 | 1.56 | Measured |
| 2026-11-01 00:20 | -07:00 | 20 | 20 | 0 | 13.4 | 14.3 | 17 | 1.2 | Measured |
| 2026-11-01 00:25 | -07:00 | 20 | 20 | 0 | 12.6 | 15.1 | 23.3 | 2.41 | Measured |
| 2026-11-01 00:30 | -07:00 | 20 | 20 | 0 | 11.5 | 12.8 | 16.3 | 1.74 | Measured |
| 2026-11-01 00:35 | -07:00 | 20 | 20 | 0 | 12.2 | 14 | 20.8 | 2.1 | Measured |
| 2026-11-01 00:40 | -07:00 | 20 | 20 | 0 | 10.2 | 12.5 | 20.4 | 2.74 | Measured |
| 2026-11-01 00:45 | -07:00 | 20 | 20 | 0 | 13.3 | 14.4 | 17.4 | 1.52 | Measured |
| 2026-11-01 00:50 | -07:00 | 20 | 20 | 0 | 11.3 | 12.7 | 17.5 | 1.92 | Measured |
| 2026-11-01 00:55 | -07:00 | 20 | 20 | 0 | 12.3 | 13.5 | 16.3 | 1.22 | Measured |
| 2026-11-01 01:00 | -07:00 | 20 | 20 | 0 | 13.8 | 14.8 | 19.8 | 1.3 | Measured |
| 2026-11-01 01:05 | -07:00 | 20 | 20 | 0 | 12 | 13 | 15.5 | 1.16 | Measured |
| 2026-11-01 01:10 | -07:00 | 20 | 20 | 0 | 11.2 | 12.3 | 18.5 | 2.19 | Measured |
| 2026-11-01 01:15 | -07:00 | 20 | 20 | 0 | 11.1 | 12.5 | 18.6 | 2.26 | Measured |
| 2026-11-01 01:20 | -07:00 | 20 | 20 | 0 | 11.3 | 12.9 | 16.8 | 1.79 | Measured |
| 2026-11-01 01:25 | -07:00 | 20 | 20 | 0 | 14 | 14.6 | 17.2 | 1.19 | Measured |
| 2026-11-01 01:30 | -07:00 | 20 | 20 | 0 | 10.2 | 12.9 | 20.9 | 3 | Measured |
| 2026-11-01 01:35 | -07:00 | 20 | 20 | 0 | 12.3 | 13.3 | 17.5 | 1.5 | Measured |
| 2026-11-01 01:40 | -07:00 | 20 | 20 | 0 | 13.3 | 14.2 | 19.3 | 1.38 | Measured |
| 2026-11-01 01:45 | -07:00 | 20 | 20 | 0 | 13.8 | 14.2 | 17.2 | 0.86 | Measured |
| 2026-11-01 01:50 | -07:00 | 20 | 20 | 0 | 13.1 | 14 | 16.2 | 1.17 | Measured |
| 2026-11-01 01:55 | -07:00 | 20 | 20 | 0 | 12.7 | 14.1 | 22.7 | 2.55 | Measured |
| 2026-11-01 01:00 | -08:00 | 20 | 20 | 0 | 12.8 | 13.7 | 18.3 | 1.78 | Measured |
| 2026-11-01 01:05 | -08:00 | 20 | 20 | 0 | 12.1 | 13.1 | 18.5 | 1.65 | Measured |
| 2026-11-01 01:10 | -08:00 | 20 | 20 | 0 | 13.1 | 13.8 | 16.2 | 1.07 | Measured |
| 2026-11-01 01:15 | -08:00 | 20 | 20 | 0 | 13.9 | 15 | 17.5 | 1.64 | Measured |
| 2026-11-01 01:20 | -08:00 | 20 | 20 | 0 | 11.1 | 14.1 | 19.6 | 2.95 | Measured |
| 2026-11-01 01:25 | -08:00 | 20 | 20 | 0 | 13 | 14.4 | 18.8 | 1.55 | Measured |
| 2026-11-01 01:30 | -08:00 | 20 | 20 | 0 | 11.9 | 13.6 | 21.1 | 1.9 | Measured |
| 2026-11-01 01:35 | -08:00 | 20 | 20 | 0 | 13.8 | 14.9 | 19.6 | 1.71 | Measured |
| 2026-11-01 01:40 | -08:00 | 20 | 20 | 0 | 13.2 | 14.9 | 21.9 | 1.82 | Measured |
| 2026-11-01 01:45 | -08:00 | 20 | 20 | 0 | 13.1 | 14.3 | 19.6 | 1.95 | Measured |
| 2026-11-01 01:50 | -08:00 | 20 | 20 | 0 | 10.4 | 11.6 | 14.3 | 1.16 | Measured |
| 2026-11-01 01:55 | -08:00 | 20 | 20 | 0 | 11.9 | 13.5 | 19.1 | 1.5 | Measured |
| 2026-11-01 02:00 | -08:00 | 20 | 20 | 0 | 13.1 | 14.7 | 21.6 | 2.09 | Measured |
| 2026-11-01 02:05 | -08:00 | 20 | 20 | 0 | 11.9 | 14 | 20.8 | 1.93 | Measured |
| 2026-11-01 02:10 | -08:00 | 20 | 20 | 0 | 12.6 | 13.7 | 15.8 | 1.33 | Measured |
| 2026-11-01 02:15 | -08:00 | 20 | 20 | 0 | 12.2 | 13.6 | 19.9 | 2.35 | Measured |
| 2026-11-01 02:20 | -08:00 | 20 | 20 | 0 | 12.1 | 14.1 | 23.3 | 2.46 | Measured |
| 2026-11-01 02:25 | -08:00 | 20 | 20 | 0 | 12.3 | 13.4 | 18.4 | 1.75 | Measured |
| 2026-11-01 02:30 | -08:00 | 20 | 20 | 0 | 12.3 | 14.2 | 21 | 1.87 | Measured |
| 2026-11-01 02:35 | -08:00 | 20 | 20 | 0 | 10.3 | 13.4 | 24.1 | 2.82 | Measured |
| 2026-11-01 02:40 | -08:00 | 20 | 20 | 0 | 11.6 | 13.6 | 25.4 | 3.06 | Measured |
| 2026-11-01 02:45 | -08:00 | 20 | 20 | 0 | 13.1 | 13.8 | 17.9 | 1.27 | Measured |
| 2026-11-01 02:50 | -08:00 | 20 | 20 | 0 | 12.7 | 14.2 | 17.2 | 1.42 | Measured |
| 2026-11-01 02:55 | -08:00 | 20 | 20 | 0 | 11.6 | 13.3 | 18.6 | 2.34 | Measured |
| 2026-11-01 03:00 | -08:00 | 20 | 20 | 0 | 12.6 | 14.7 | 19.9 | 2.15 | Measured |
| 2026-11-01 03:05 | -08:00 | 20 | 20 | 0 | 11.7 | 13.2 | 19.4 | 1.84 | Measured |
| 2026-11-01 03:10 | -08:00 | 20 | 20 | 0 | 13.7 | 14.4 | 16.2 | 1.02 | Measured |
| 2026-11-01 03:15 | -08:00 | 20 | 20 | 0 | 12.6 | 14.2 | 22.2 | 2.02 | Measured |
| 2026-11-01 03:20 | -08:00 | 20 | 20 | 0 | 12.7 | 14.4 | 21.2 | 1.92 | Measured |
| 2026-11-01 03:25 | -08:00 | 20 | 20 | 0 | 11.8 | 13 | 19.8 | 2.2 | Measured |
| 2026-11-01 03:30 | -08:00 | 20 | 20 | 0 | 11.6 | 12.9 | 16.1 | 1.56 | Measured |
| 2026-11-01 03:35 | -08:00 | 20 | 20 | 0 | 12.1 | 13.8 | 19.1 | 1.56 | Measured |
| 2026-11-01 03:40 | -08:00 | 20 | 20 | 0 | 12 | 13.2 | 18.7 | 1.78 | Measured |

… (8,595 more rows in the original file)

## November\_2026\_WAN\_Review.docx

[Open the file](output/November_2026_WAN_Review.docx) · Word document, 124 KB

El Segundo, San Pedro, Carson and Ontario. For the ops meeting on Monday, December 7, 2026.

#### The short version

- **Arroyo missed its promises at three of our four sites.** El Segundo, San Pedro and Ontario were each down longer than the contract allows. San Pedro has also been losing data since November 10. Carson met its targets. **Arroyo owes us \$429.40.**

- **San Pedro’s choppy phones are an Arroyo problem.** They started when Arroyo moved our circuit to a different router on November 10, and they were still there on November 30.

- **Carson’s slowness is most likely on our side.** The connection between our router and Arroyo’s box came back at a lower speed after the November 17 power shutdown. The first thing to try is a new cable.

- **The LTE backup worked everywhere except Ontario.** The SIM card there wasn’t active all month, so Ontario had no internet for about four and a half hours on November 12 and 25 minutes on November 19.

#### How each circuit did

| **Site**    | **Uptime (promised)** | **Latency** | **Data lost** | **Jitter** | **Speed down/up, Mbps (ordered)**          | **Promises kept?**           |
|-------------|-----------------------|-------------|---------------|------------|--------------------------------------------|------------------------------|
| El Segundo  | 99.457% (99.95%)      | 2.5 ms      | 0.03%         | 0.4 ms     | 481/478 (500/500)                          | **No:** uptime               |
| San Pedro   | 99.884% (99.95%)      | 6.8 ms      | 0.49%         | 1.8 ms     | 95/95 until Nov 9, then 81/79 (100/100)    | **No:** uptime and data lost |
| Carson      | 99.977% (99.95%)      | 3.8 ms      | 0.02%         | 0.5 ms     | 191/191 until Nov 17, then 94/93 (200/200) | **Yes** (see Carson below)   |
| Ontario     | 99.341% (99.5%)       | 14.4 ms     | 0.07%         | 2.0 ms     | 309/31 (300/30)                            | **No:** uptime               |
| Fiber limit |                       | 15 ms       | 0.10%         | 3.0 ms     | 90% of ordered                             |                              |

**Latency** is the time for a round trip to Arroyo. **Jitter** is how uneven that time is. Jitter and lost data are what make calls choppy. Ontario’s cheaper shared service has an uptime promise only. Slow speed never earns a credit, but Arroyo has to fix it when the cause is on its side.

#### What went down, and did the backup pick up?

| **When**                        | **Site**   | **What happened**                            | **Counts vs. Arroyo** | **LTE backup**   |
|---------------------------------|------------|----------------------------------------------|-----------------------|------------------|
| Thu Nov 5, 9:13 to 9:51 AM      | El Segundo | Arroyo equipment failed                      | 35 min                | Worked           |
| Tue Nov 10, 1:06 to 4:52 AM     | San Pedro  | Planned Arroyo move ran past 4:00 AM         | 50 min                | Worked           |
| Thu Nov 12, 1:33 to 6:01 PM     | Ontario    | Arroyo power supply failed                   | 265 min               | **Failed**       |
| Tue Nov 17, 7:04 to 10:38 AM    | Carson     | Building power off for panel work            | None                  | Router was off   |
| Wed Nov 18, 1:19 to 1:46 AM     | El Segundo | Planned Arroyo repair, inside its window     | None                  | Worked           |
| Thu Nov 19, 8:02 to 8:26 AM     | Ontario    | Arroyo reset its equipment                   | 20 min                | **Failed**       |
| Tue Nov 24, 10:57 AM to 2:21 PM | El Segundo | Arroyo equipment failed at same hub as Nov 5 | 200 min               | Worked, but slow |
| Sat Nov 28, 3:39 to 3:52 AM     | Carson     | Unknown; no ticket was opened                | 10 min                | Worked           |

The minutes that count are a little shorter than the clock times because the contract counts only full five-minute checks with no connection at all.

Where the backup worked, traffic moved over about three seconds after the router saw the circuit fail. LTE keeps an office running but not at full speed: during the November 24 outage El Segundo tested at 38 Mbps down and 11 up, against its usual 480. In Ontario, the router reported “SIM not provisioned” every night of the month.

#### San Pedro: choppy phones

**What we see.** Until November 9 the circuit was clean. Arroyo moved it to a different router overnight on November 10. From the minute it came back, it has lost about 0.7% of its data, seven times Arroyo’s limit. Jitter went from 0.5 to 2.3 ms, and speed dropped about 15%.

**Why we think it’s Arroyo.** The loss is about the same at 3 AM as at 3 PM, so it isn’t our office being busy. Our router and its connection show no errors. Arroyo closed its ticket for that night once service was back, and the November ticket list shows nothing for the data loss, so Arroyo may not know about it.

(picture: Two charts. San Pedro daily data loss jumps from near zero to about 0.7 percent on November 10. Carson upload speed falls from about 191 to 93 Mbps on November 17.)

#### Carson: everything dragging

**What we see.** Speed was normal at 6 AM on November 17. Building power went off that morning, and when it came back at 10:38 the connection between our router and Arroyo’s box had dropped from 1,000 to 100 Mbps. That cuts the 200 Mbps we pay for in half, for uploads and downloads alike. On working days our router now discards roughly 3,000 packets a day, up from 14 or fewer. That fits slow photo uploads starting about nine days before Thanksgiving.

**What we think it is.** Most likely a damaged or loose cable between the two boxes, which is ours to supply. It could also be the port on either box. The logs can’t tell us which, so we start with the cable. If that doesn’t fix it, the port on Arroyo’s box is Arroyo’s to repair.

#### What Arroyo owes us

| **Site**   | **Why**                                                                            | **Credit**   |
|------------|------------------------------------------------------------------------------------|--------------|
| El Segundo | Uptime between 99.0% and 99.5%: 25% of \$1,150.00                                  | \$287.50     |
| San Pedro  | Uptime between 99.5% and 99.9%: 10% of \$585.00. Data loss over 0.10%: another 10% | \$117.00     |
| Ontario    | Uptime between 99.0% and 99.5%: 10% of \$249.00                                    | \$24.90      |
| **Total**  |                                                                                    | **\$429.40** |

#### What needs fixing, and who does it

|     | **What**                                                                                                                                                                                                                              | **Who**                  | **By**             |
|-----|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|--------------------|
| 1   | **San Pedro phones.** Open an Arroyo ticket with the before and after numbers. Ask them to fix the new path or move us back to the old router. Done when loss is under 0.10%, speed is over 90 Mbps and Natalie says calls are clear. | Wei opens, Arroyo fixes  | Mon Dec 7 (ticket) |
| 2   | **Carson speed.** Replace the cable between our router and Arroyo’s box, then check for 1,000 Mbps and a speed test near 190. If not, try another router port, then open an Arroyo ticket.                                            | Wei                      | Tue Dec 8          |
| 3   | **Ontario backup.** Activate the SIM, then unplug the main circuit to prove the backup takes over. Until then, any Arroyo failure takes Ontario offline.                                                                              | Wei                      | Fri Dec 11         |
| 4   | **Service credits.** Sign and send the letter, then check that \$429.40 comes off a later invoice. The contract deadline is December 30.                                                                                              | Opal                     | Mon Dec 7          |
| 5   | **El Segundo reliability.** Ask Arroyo why the same hub failed twice in three weeks and what else there needs replacing.                                                                                                              | Wei asks, Arroyo answers | Fri Dec 11         |
| 6   | **Carson, November 28.** Open a ticket asking Arroyo what caused the 3:39 AM drop.                                                                                                                                                    | Wei                      | Fri Dec 11         |
| 7   | **Catch it sooner.** Set alerts for an inactive SIM, a slow router connection and rising data loss. Test the LTE backup at all four sites every quarter.                                                                              | Wei                      | Fri Dec 18         |
| 8   | **Planned power work.** Tell IT ahead of time. Carson’s battery lasted about 17 minutes.                                                                                                                                              | Office leads             | From now on        |

Dates are proposed. If San Pedro isn’t fixed soon, we’ll have a claim for December too.
