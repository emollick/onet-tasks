# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## arroyo\_service\_schedule\_SLA.pdf

[Open the file](inputs/arroyo_service_schedule_SLA.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Arroyo Business Networks, LLC   SO-26-03318   SLA rev. 2026-01
Page 1
Service Schedule and Service Level Agreement
Service Order SO-26-03318, effective March 1, 2026. Term 36 months.
Customer: Point Fermin Customs Brokers, Inc., 2140 E. Maple Avenue, Suite 200, El Segundo, CA 90245. Account
4471-0926.
Provider: Arroyo Business Networks, LLC ("Arroyo"), 1055 Wilshire Boulevard, Suite 1410, Los Angeles, CA 90017.
Arroyo account manager: Martha Hart, martha.hart@arroyobusinessnetworks.com
1. Circuits
Site
Circuit ID
Service
Ordered speed
(down/up)
Monthly
charge
El Segundo office
2140 E. Maple Avenue, Suite 200
ABN-DIA-310-20417
Dedicated Fiber
500/500 Mbps
$1,150.00
San Pedro office
388 W. 7th Street, 2nd floor
ABN-DIA-310-20418
Dedicated Fiber
100/100 Mbps
$585.00
Carson warehouse (CFS)
21730 S. Wilmington Avenue, Bldg. C
ABN-DIA-310-20883
Dedicated Fiber
200/200 Mbps
$690.00
Ontario airport office
2910 E. Inland Empire Boulevard, Suite
115
ABN-BBI-909-31162
Business
Broadband (coax)
300/30 Mbps
$249.00
Monthly charges are before taxes and fees. Service credits are calculated on the monthly charge shown here for the
affected circuit.
The handoff at each site is a 1000BASE-T Ethernet port on the Arroyo network interface device (NID) or modem.
Customer supplies the patch cable and everything beyond that port.
2. Availability
2.1 Availability is measured for each circuit for each calendar month, in local time:
    Availability % = (total minutes in the month - Outage minutes) / total minutes in the month x 100, rounded to three
decimal places.
2.2 An "Outage" is a period in which the circuit passes no traffic (100% packet loss) to the Arroyo Los Angeles point of
presence (POP), other than time excluded under Section 4.
2.3 Where Customer keeps monitoring records at intervals of five minutes or less, Outage minutes are taken from those
records. Each interval with 100% loss counts for its full length. Intervals with partial loss are not Outage. Intervals with no
measurement are not Outage. Where there are no such records, Arroyo's ticket times are used.
2.4 Availability credits, as a percentage of the monthly charge:
Monthly availability
Dedicated Fiber (target 99.95%)
Business Broadband (target 99.5%)
99.950% or higher
None
None
99.900% to 99.949%
5%
None
99.500% to 99.899%
10%
None
99.000% to 99.499%
25%
10%
Below 99.000%
50%
25%

--- page 2 of 2 ---
Arroyo Business Networks, LLC   SO-26-03318   SLA rev. 2026-01
Page 2
3. Performance (Dedicated Fiber only)
Measure
Monthly average target
Credit if missed
Round-trip latency to Los Angeles POP
15 ms or less
10% of monthly charge
Packet loss to Los Angeles POP
0.10% or less
10% of monthly charge
Jitter
3.0 ms or less
10% of monthly charge
3.1 Monthly averages are the simple average of all measured intervals in the month, leaving out Outage intervals and
time excluded under Section 4.
3.2 A circuit should deliver at least 90% of its ordered speed in a wired test at the NID. Arroyo will investigate and repair a
shortfall on its side of the NID. Speed shortfalls do not earn a credit.
3.3 Business Broadband is a shared service. Its latency, loss and jitter are not guaranteed.
4. Excluded time
The following time is not Outage and is left out of the performance averages:
(a) Scheduled maintenance, where Arroyo gave at least five business days' notice, from the start to the end of the
window stated in the notice. Interruption that continues after the window ends is Outage.
(b) Loss of power at Customer's premises, or failure of Customer's equipment or wiring.
(c) Work Customer asked for.
(d) Earthquake, flood, fire, civil disturbance or other events beyond Arroyo's control. Failure of Arroyo's own equipment is
not such an event.
5. Claiming credits
5.1 Credits are not automatic. Customer must ask for them in writing, addressed to the Arroyo account manager, within
30 days after the end of the month in question.
5.2 The request must give the account number and, for each circuit: the circuit ID, the month, the measured availability,
and the start, end, length in minutes and Arroyo reference number of each Outage. A request for a performance credit
must give the monthly average and the dates affected. No ticket number is needed for a performance credit.
5.3 Availability and performance credits on the same circuit are added together. Total credits for a circuit in one month
may not exceed 50% of its monthly charge.
5.4 Approved credits appear on the next invoice issued after approval. Credits are Customer's only remedy for missed
service levels, except as stated in the Master Services Agreement.
```

## arroyo\_tickets\_2026-11.xlsx

[Open the file](inputs/arroyo_tickets_2026-11.xlsx) · Excel workbook, 7 KB

**Sheet: Tickets and notices**

| Arroyo Business Networks - Customer Portal |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Account 4471-0926  Point Fermin Customs Brokers, Inc.   Tickets and maintenance notices, 10/26/2026 - 11/30/2026   Exported 12/02/2026 09:14 PT by wgarrett |   |   |   |   |   |   |   |   |   |   |   |
| Reference | Type | Circuit ID | Site | Opened (PT) | Opened by | Service down (PT) | Service restored (PT) | Window start (PT) | Window end (PT) | Status | Details |
| MN-58102 | Maintenance | ABN-DIA-310-20883 | Carson | 2026-10-26 10:02 | Arroyo |   |   | 2026-11-03 | 2026-11-03 03:00 | Completed | Software upgrade, Carson aggregation router. Standby switchover, no customer impact expected. Completed 01:35, no impact. |
| INC-771846 | Request | ABN-DIA-310-20417 | El Segundo | 2026-10-29 14:20 | W. Garrett |   |   |   |   | Closed | Reverse DNS change for mail relay. Completed 10/30. |
| MN-58140 | Maintenance | ABN-DIA-310-20418 | San Pedro | 2026-10-30 09:15 | Arroyo | 2026-11-10 01:06 | 2026-11-10 04:52 | 2026-11-10 | 2026-11-10 04:00 | Completed | San Pedro hub: customer circuits migrated from router spd-agg1 to spd-agg2. Service interruption up to 3 hours. Completed 04:52. |
| INC-772518 | Trouble | ABN-DIA-310-20417 | El Segundo | 2026-11-05 09:18 | W. Garrett | 2026-11-05 09:13 | 2026-11-05 09:51 |   |   | Closed | Circuit down. Line card reset at El Segundo hub. Cause: Arroyo equipment. |
| MN-58211 | Maintenance | ABN-DIA-310-20417 | El Segundo | 2026-11-06 11:40 | Arroyo | 2026-11-18 01:19 | 2026-11-18 01:46 | 2026-11-18 | 2026-11-18 03:00 | Completed | El Segundo hub: replace line card involved in INC-772518. Service interruption up to 60 minutes. Completed 01:46. |
| INC-772903 | Trouble | ABN-DIA-310-20418 | San Pedro | 2026-11-10 07:52 | W. Garrett | 2026-11-10 01:06 | 2026-11-10 04:52 |   |   | Closed | Customer reports circuit still down after the 04:00 end of window on MN-58140. Arroyo confirms migration ran late, service restored 04:52. |
| INC-773120 | Trouble | ABN-BBI-909-31162 | Ontario | 2026-11-12 13:41 | K. Abebe | 2026-11-12 13:33 | 2026-11-12 18:01 |   |   | Closed | Modem offline. Node power supply failed, replaced by field tech. Cause: Arroyo equipment. |
| INC-773566 | Trouble | ABN-DIA-310-20883 | Carson | 2026-11-17 07:06 | Arroyo NOC | 2026-11-17 07:04 | 2026-11-17 10:38 |   |   | Closed | Loss-of-power alarm from Arroyo NID. M. Lucas confirms building power is off for electrical panel work. NID back on line when power returned. Cause: customer power. |
| INC-773702 | Trouble | ABN-BBI-909-31162 | Ontario | 2026-11-19 08:11 | K. Abebe | 2026-11-19 08:02 | 2026-11-19 08:26 |   |   | Closed | Modem offline. Upstream port reset at node. Cause: Arroyo equipment. |
| INC-774015 | Billing |   | All | 2026-11-20 15:33 | V. Gardner |   |   |   |   | Closed | Copy of November invoice requested. Sent 11/23. |
| INC-774238 | Trouble | ABN-DIA-310-20417 | El Segundo | 2026-11-24 11:02 | W. Garrett | 2026-11-24 10:57 | 2026-11-24 14:21 |   |   | Closed | Circuit down. Failed optic on Arroyo backbone side of El Segundo hub, spare brought from Los Angeles. Cause: Arroyo equipment. |

## edge\_syslog\_2026-11.log

[Open the file](inputs/edge_syslog_2026-11.log) · log, 46 KB

```
2026-11-01T23:55:01-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=3
2026-11-01T23:55:03-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=7
2026-11-01T23:55:03-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=4
2026-11-01T23:55:04-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-01T23:55:05-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=8
2026-11-01T23:55:05-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=1
2026-11-01T23:55:06-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -93 dBm
2026-11-01T23:55:07-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=6
2026-11-01T23:55:08-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -85 dBm
2026-11-01T23:55:14-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=2
2026-11-01T23:55:16-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-01T23:55:17-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -94 dBm
2026-11-02T03:05:13-08:00 spd-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-02T03:05:31-08:00 els-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-02T03:05:31-08:00 ont-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-02T03:05:32-08:00 car-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-02T23:55:02-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=5
2026-11-02T23:55:04-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-02T23:55:05-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -89 dBm
2026-11-02T23:55:14-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=3
2026-11-02T23:55:15-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=5
2026-11-02T23:55:16-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-02T23:55:17-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=4
2026-11-02T23:55:17-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-02T23:55:18-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -97 dBm
2026-11-02T23:55:19-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=5
2026-11-02T23:55:21-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-02T23:55:22-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -89 dBm
2026-11-03T10:45:26-08:00 car-edge1 %SYS-6-LOGIN: user wgarrett logged in via ssh from 10.10.5.21
2026-11-03T14:24:36-08:00 spd-edge1 %SYS-6-LOGIN: user wgarrett logged in via ssh from 10.10.5.21
2026-11-03T14:39:12-08:00 els-edge1 %SYS-6-LOGIN: user wgarrett logged in via ssh from 10.10.5.21
2026-11-03T15:14:47-08:00 ont-edge1 %SYS-6-LOGIN: user wgarrett logged in via ssh from 10.10.5.21
2026-11-03T23:55:03-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=0
2026-11-03T23:55:05-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=2
2026-11-03T23:55:05-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=14
2026-11-03T23:55:05-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=8
2026-11-03T23:55:06-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -87 dBm
2026-11-03T23:55:07-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=4
2026-11-03T23:55:07-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-03T23:55:08-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -96 dBm
2026-11-03T23:55:08-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -92 dBm
2026-11-03T23:55:17-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=6
2026-11-03T23:55:19-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-03T23:55:20-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-04T11:19:38-08:00 ont-edge1 %NTP-6-SYNC: clock synchronized to 10.10.5.2, offset 3.0 ms
2026-11-04T23:55:04-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=4
2026-11-04T23:55:06-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=4
2026-11-04T23:55:07-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -96 dBm
2026-11-04T23:55:08-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=13
2026-11-04T23:55:08-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=9
2026-11-04T23:55:08-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=6
2026-11-04T23:55:10-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=2
2026-11-04T23:55:10-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-04T23:55:10-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-04T23:55:11-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -86 dBm
2026-11-04T23:55:11-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -94 dBm
2026-11-04T23:55:11-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-05T09:12:54-08:00 els-edge1 %SDWAN-4-PATH_DOWN: wan1 probe to 198.51.100.1 failed, path removed
2026-11-05T09:12:57-08:00 els-edge1 %SDWAN-5-FAILOVER: traffic moved wan1 -> cellular0
2026-11-05T09:52:37-08:00 els-edge1 %SDWAN-5-PATH_UP: wan1 probe restored
2026-11-05T09:53:39-08:00 els-edge1 %SDWAN-5-FAILBACK: traffic moved cellular0 -> wan1
2026-11-05T23:55:01-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=0
2026-11-05T23:55:02-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=10
2026-11-05T23:55:03-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-05T23:55:04-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -90 dBm
2026-11-05T23:55:04-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-05T23:55:05-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -89 dBm
2026-11-05T23:55:14-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=14
2026-11-05T23:55:14-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=0
2026-11-05T23:55:16-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-05T23:55:16-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-05T23:55:17-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -97 dBm
2026-11-05T23:55:17-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-06T03:32:12-08:00 ont-edge1 %NTP-6-SYNC: clock synchronized to 10.10.5.2, offset -2.2 ms
2026-11-06T23:55:04-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=11
2026-11-06T23:55:06-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-06T23:55:06-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=8
2026-11-06T23:55:07-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -95 dBm
2026-11-06T23:55:08-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-06T23:55:09-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -94 dBm
2026-11-06T23:55:17-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=12
2026-11-06T23:55:19-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=1
2026-11-06T23:55:20-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -89 dBm
2026-11-06T23:55:20-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=5
2026-11-06T23:55:22-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=0
2026-11-06T23:55:23-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-07T23:55:01-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=13
2026-11-07T23:55:01-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=3
2026-11-07T23:55:03-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-07T23:55:03-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-07T23:55:04-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -100 dBm
2026-11-07T23:55:04-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-07T23:55:08-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=2
2026-11-07T23:55:10-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=3
2026-11-07T23:55:11-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -90 dBm
2026-11-07T23:55:12-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=3
2026-11-07T23:55:14-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=5
2026-11-07T23:55:15-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -91 dBm
2026-11-08T11:39:56-08:00 spd-edge1 %NTP-6-SYNC: clock synchronized to 10.10.5.2, offset 3.0 ms
2026-11-08T23:55:03-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=11
2026-11-08T23:55:05-08:00 spd-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=6
2026-11-08T23:55:05-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=13
2026-11-08T23:55:06-08:00 spd-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -98 dBm
2026-11-08T23:55:07-08:00 ont-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=6
2026-11-08T23:55:08-08:00 ont-edge1 %CELL-4-STATUS: cellular0 no service, SIM status: not provisioned
2026-11-08T23:55:19-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=9
2026-11-08T23:55:19-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=3
2026-11-08T23:55:21-08:00 els-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=1
2026-11-08T23:55:21-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/1 (lan-trunk) 1000/full in_err=0 crc=0 out_drop=4
2026-11-08T23:55:22-08:00 els-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -88 dBm
2026-11-08T23:55:22-08:00 car-edge1 %CELL-6-STATUS: cellular0 registered, standby, RSRP -94 dBm
2026-11-09T03:05:19-08:00 spd-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-09T03:05:46-08:00 ont-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-09T03:05:48-08:00 els-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-09T03:05:49-08:00 car-edge1 %CFG-6-BACKUP: running configuration saved to cfgstore, no changes
2026-11-09T23:55:05-08:00 car-edge1 %IFSTAT-6-DAILY: Gi0/0/0 (wan1) 1000/full in_err=0 crc=0 out_drop=14

… (the rest is in the original file)
```

## ping\_CAR\_2026-11.csv

[Open the file](inputs/ping_CAR_2026-11.csv) · CSV table, 439 KB

| # probe: car-edge1 wan1 (Carson | ABN-DIA-310-20883)  target: Arroyo LA POP 198.51.100.1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # 20 pings per 5-minute interval; timestamp = start of interval | local time with UTC offset; blank = no data from probe |   |   |   |   |   |   |
| timestamp | sent | recv | loss\_pct | rtt\_min\_ms | rtt\_avg\_ms | rtt\_max\_ms | jitter\_ms |
| 2026-11-01T00:00:00-07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.4 | 0.35 |
| 2026-11-01T00:05:00-07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5.0 | 0.42 |
| 2026-11-01T00:10:00-07:00 | 20 | 20 | 0 | 3.0 | 3.5 | 5.3 | 0.52 |
| 2026-11-01T00:15:00-07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.5 | 0.38 |
| 2026-11-01T00:20:00-07:00 | 20 | 20 | 0 | 3.3 | 3.7 | 5.5 | 0.54 |
| 2026-11-01T00:25:00-07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.3 | 0.21 |
| 2026-11-01T00:30:00-07:00 | 20 | 20 | 0 | 3.6 | 3.8 | 4.4 | 0.37 |
| 2026-11-01T00:35:00-07:00 | 20 | 20 | 0 | 3.1 | 3.3 | 3.7 | 0.20 |
| 2026-11-01T00:40:00-07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.4 | 0.37 |
| 2026-11-01T00:45:00-07:00 | 20 | 20 | 0 | 2.9 | 3.3 | 4.1 | 0.39 |
| 2026-11-01T00:50:00-07:00 | 20 | 20 | 0 | 3.4 | 3.8 | 5.3 | 0.49 |
| 2026-11-01T00:55:00-07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.5 | 0.25 |
| 2026-11-01T01:00:00-07:00 | 20 | 20 | 0 | 3.0 | 3.5 | 4.4 | 0.48 |
| 2026-11-01T01:05:00-07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 4.0 | 0.34 |
| 2026-11-01T01:10:00-07:00 | 20 | 20 | 0 | 3.1 | 3.5 | 4.5 | 0.40 |
| 2026-11-01T01:15:00-07:00 | 20 | 20 | 0 | 2.9 | 3.2 | 4.1 | 0.35 |
| 2026-11-01T01:20:00-07:00 | 20 | 20 | 0 | 3.3 | 3.6 | 5.6 | 0.54 |
| 2026-11-01T01:25:00-07:00 | 20 | 20 | 0 | 3.3 | 3.7 | 4.6 | 0.56 |
| 2026-11-01T01:30:00-07:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.3 | 0.39 |
| 2026-11-01T01:35:00-07:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.1 | 0.24 |
| 2026-11-01T01:40:00-07:00 | 20 | 20 | 0 | 2.7 | 3.2 | 4.9 | 0.59 |
| 2026-11-01T01:45:00-07:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.5 | 0.49 |
| 2026-11-01T01:50:00-07:00 | 20 | 20 | 0 | 2.6 | 3.3 | 6.7 | 0.97 |
| 2026-11-01T01:55:00-07:00 | 20 | 20 | 0 | 2.9 | 3.3 | 4.3 | 0.48 |
| 2026-11-01T01:00:00-08:00 | 20 | 20 | 0 | 3.6 | 3.9 | 5.4 | 0.38 |
| 2026-11-01T01:05:00-08:00 | 20 | 20 | 0 | 3.0 | 3.3 | 3.9 | 0.31 |
| 2026-11-01T01:10:00-08:00 | 20 | 20 | 0 | 3.4 | 3.6 | 4.7 | 0.33 |
| 2026-11-01T01:15:00-08:00 | 20 | 20 | 0 | 3.2 | 3.6 | 4.5 | 0.41 |
| 2026-11-01T01:20:00-08:00 | 20 | 20 | 0 | 3.3 | 3.5 | 4.4 | 0.40 |
| 2026-11-01T01:25:00-08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.1 | 0.46 |
| 2026-11-01T01:30:00-08:00 | 20 | 20 | 0 | 3.0 | 3.4 | 4.4 | 0.38 |
| 2026-11-01T01:35:00-08:00 | 20 | 20 | 0 | 3.1 | 3.6 | 4.5 | 0.48 |
| 2026-11-01T01:40:00-08:00 | 20 | 20 | 0 | 3.0 | 3.5 | 5.3 | 0.50 |
| 2026-11-01T01:45:00-08:00 | 20 | 20 | 0 | 3.5 | 3.7 | 4.4 | 0.30 |
| 2026-11-01T01:50:00-08:00 | 20 | 20 | 0 | 2.9 | 3.4 | 5.7 | 0.62 |
| 2026-11-01T01:55:00-08:00 | 20 | 20 | 0 | 3.4 | 3.6 | 5.2 | 0.46 |
| 2026-11-01T02:00:00-08:00 | 20 | 20 | 0 | 2.9 | 3.2 | 4.6 | 0.52 |
| 2026-11-01T02:05:00-08:00 | 20 | 20 | 0 | 3.2 | 3.4 | 4.1 | 0.36 |
| 2026-11-01T02:10:00-08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.5 | 0.42 |
| 2026-11-01T02:15:00-08:00 | 20 | 20 | 0 | 3.3 | 3.6 | 4.1 | 0.28 |
| 2026-11-01T02:20:00-08:00 | 20 | 20 | 0 | 3.3 | 3.6 | 4.3 | 0.38 |
| 2026-11-01T02:25:00-08:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5.2 | 0.52 |
| 2026-11-01T02:30:00-08:00 | 20 | 20 | 0 | 3.1 | 3.5 | 5.1 | 0.54 |
| 2026-11-01T02:35:00-08:00 | 20 | 20 | 0 | 2.9 | 3.3 | 5.4 | 0.64 |
| 2026-11-01T02:40:00-08:00 | 20 | 20 | 0 | 3.5 | 3.7 | 4.2 | 0.27 |
| 2026-11-01T02:45:00-08:00 | 20 | 20 | 0 | 2.8 | 3.2 | 4.2 | 0.41 |
| 2026-11-01T02:50:00-08:00 | 20 | 20 | 0 | 3.3 | 3.7 | 4.4 | 0.45 |
| 2026-11-01T02:55:00-08:00 | 20 | 20 | 0 | 3.2 | 3.4 | 4.2 | 0.36 |
| 2026-11-01T03:00:00-08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.7 | 0.36 |
| 2026-11-01T03:05:00-08:00 | 20 | 20 | 0 | 3.2 | 3.5 | 4.4 | 0.29 |
| 2026-11-01T03:10:00-08:00 | 20 | 20 | 0 | 3.4 | 3.7 | 5.1 | 0.47 |
| 2026-11-01T03:15:00-08:00 | 20 | 20 | 0 | 3.0 | 3.6 | 4.6 | 0.56 |
| 2026-11-01T03:20:00-08:00 | 20 | 20 | 0 | 2.7 | 3.2 | 5.2 | 0.59 |
| 2026-11-01T03:25:00-08:00 | 20 | 20 | 0 | 3.2 | 3.5 | 5.1 | 0.43 |
| 2026-11-01T03:30:00-08:00 | 20 | 20 | 0 | 3.3 | 3.5 | 4.7 | 0.35 |
| 2026-11-01T03:35:00-08:00 | 20 | 20 | 0 | 3.4 | 3.5 | 4.0 | 0.22 |
| 2026-11-01T03:40:00-08:00 | 20 | 20 | 0 | 3.1 | 3.4 | 4.8 | 0.36 |

… (8,595 more rows in the original file)

## ping\_ELS\_2026-11.csv

[Open the file](inputs/ping_ELS_2026-11.csv) · CSV table, 439 KB

| # probe: els-edge1 wan1 (El Segundo | ABN-DIA-310-20417)  target: Arroyo LA POP 198.51.100.1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # 20 pings per 5-minute interval; timestamp = start of interval | local time with UTC offset; blank = no data from probe |   |   |   |   |   |   |
| timestamp | sent | recv | loss\_pct | rtt\_min\_ms | rtt\_avg\_ms | rtt\_max\_ms | jitter\_ms |
| 2026-11-01T00:00:00-07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.9 | 0.40 |
| 2026-11-01T00:05:00-07:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.5 | 0.36 |
| 2026-11-01T00:10:00-07:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.5 | 0.37 |
| 2026-11-01T00:15:00-07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.3 | 0.26 |
| 2026-11-01T00:20:00-07:00 | 20 | 20 | 0 | 2.0 | 2.3 | 3.8 | 0.45 |
| 2026-11-01T00:25:00-07:00 | 20 | 20 | 0 | 1.8 | 2.1 | 3.2 | 0.46 |
| 2026-11-01T00:30:00-07:00 | 20 | 20 | 0 | 2.2 | 2.3 | 2.8 | 0.28 |
| 2026-11-01T00:35:00-07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.6 | 0.38 |
| 2026-11-01T00:40:00-07:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.8 | 0.41 |
| 2026-11-01T00:45:00-07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.1 | 0.30 |
| 2026-11-01T00:50:00-07:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.4 | 0.24 |
| 2026-11-01T00:55:00-07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.5 | 0.29 |
| 2026-11-01T01:00:00-07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.8 | 0.37 |
| 2026-11-01T01:05:00-07:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4.8 | 0.62 |
| 2026-11-01T01:10:00-07:00 | 20 | 20 | 0 | 2.1 | 2.3 | 3.0 | 0.26 |
| 2026-11-01T01:15:00-07:00 | 20 | 20 | 0 | 2.2 | 2.5 | 3.1 | 0.31 |
| 2026-11-01T01:20:00-07:00 | 20 | 20 | 0 | 1.8 | 2.2 | 3.1 | 0.33 |
| 2026-11-01T01:25:00-07:00 | 20 | 20 | 0 | 2.1 | 2.6 | 4.3 | 0.53 |
| 2026-11-01T01:30:00-07:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.2 | 0.38 |
| 2026-11-01T01:35:00-07:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3.0 | 0.38 |
| 2026-11-01T01:40:00-07:00 | 20 | 20 | 0 | 1.9 | 2.4 | 4.1 | 0.44 |
| 2026-11-01T01:45:00-07:00 | 20 | 20 | 0 | 2.0 | 2.3 | 3.5 | 0.41 |
| 2026-11-01T01:50:00-07:00 | 20 | 20 | 0 | 2.0 | 2.4 | 3.5 | 0.36 |
| 2026-11-01T01:55:00-07:00 | 20 | 20 | 0 | 2.0 | 2.3 | 3.4 | 0.31 |
| 2026-11-01T01:00:00-08:00 | 20 | 20 | 0 | 2.1 | 2.5 | 3.4 | 0.38 |
| 2026-11-01T01:05:00-08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3.1 | 0.44 |
| 2026-11-01T01:10:00-08:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4.0 | 0.63 |
| 2026-11-01T01:15:00-08:00 | 20 | 20 | 0 | 2.3 | 2.7 | 3.9 | 0.34 |
| 2026-11-01T01:20:00-08:00 | 20 | 20 | 0 | 2.0 | 2.4 | 3.5 | 0.36 |
| 2026-11-01T01:25:00-08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 3.7 | 0.52 |
| 2026-11-01T01:30:00-08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 2.9 | 0.32 |
| 2026-11-01T01:35:00-08:00 | 20 | 20 | 0 | 1.9 | 2.3 | 4.1 | 0.49 |
| 2026-11-01T01:40:00-08:00 | 20 | 20 | 0 | 2.2 | 2.6 | 3.4 | 0.36 |
| 2026-11-01T01:45:00-08:00 | 20 | 20 | 0 | 1.8 | 2.3 | 4.3 | 0.60 |
| 2026-11-01T01:50:00-08:00 | 20 | 20 | 0 | 2.2 | 2.3 | 3.2 | 0.32 |
| 2026-11-01T01:55:00-08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.3 | 0.34 |
| 2026-11-01T02:00:00-08:00 | 20 | 20 | 0 | 2.1 | 2.3 | 2.8 | 0.26 |
| 2026-11-01T02:05:00-08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.4 | 0.36 |
| 2026-11-01T02:10:00-08:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.1 | 0.33 |
| 2026-11-01T02:15:00-08:00 | 20 | 20 | 0 | 1.8 | 2.2 | 3.3 | 0.34 |
| 2026-11-01T02:20:00-08:00 | 20 | 20 | 0 | 2.0 | 2.3 | 3.2 | 0.32 |
| 2026-11-01T02:25:00-08:00 | 20 | 20 | 0 | 2.0 | 2.5 | 3.3 | 0.42 |
| 2026-11-01T02:30:00-08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 3.2 | 0.31 |
| 2026-11-01T02:35:00-08:00 | 20 | 20 | 0 | 2.2 | 2.4 | 3.1 | 0.22 |
| 2026-11-01T02:40:00-08:00 | 20 | 20 | 0 | 2.6 | 2.8 | 3.4 | 0.31 |
| 2026-11-01T02:45:00-08:00 | 20 | 20 | 0 | 2.5 | 2.7 | 3.6 | 0.26 |
| 2026-11-01T02:50:00-08:00 | 20 | 20 | 0 | 2.3 | 2.4 | 2.8 | 0.23 |
| 2026-11-01T02:55:00-08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.3 | 0.32 |
| 2026-11-01T03:00:00-08:00 | 20 | 20 | 0 | 2.0 | 2.3 | 3.0 | 0.45 |
| 2026-11-01T03:05:00-08:00 | 20 | 20 | 0 | 2.1 | 2.3 | 3.1 | 0.31 |
| 2026-11-01T03:10:00-08:00 | 20 | 20 | 0 | 1.9 | 2.4 | 3.5 | 0.53 |
| 2026-11-01T03:15:00-08:00 | 20 | 20 | 0 | 2.0 | 2.2 | 2.8 | 0.26 |
| 2026-11-01T03:20:00-08:00 | 20 | 20 | 0 | 2.3 | 2.5 | 3.5 | 0.35 |
| 2026-11-01T03:25:00-08:00 | 20 | 20 | 0 | 2.2 | 2.5 | 2.9 | 0.24 |
| 2026-11-01T03:30:00-08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.0 | 0.27 |
| 2026-11-01T03:35:00-08:00 | 20 | 20 | 0 | 1.9 | 2.2 | 3.1 | 0.33 |
| 2026-11-01T03:40:00-08:00 | 20 | 20 | 0 | 2.1 | 2.4 | 3.3 | 0.48 |

… (8,595 more rows in the original file)

## ping\_ONT\_2026-11.csv

[Open the file](inputs/ping_ONT_2026-11.csv) · CSV table, 464 KB

| # probe: ont-edge1 wan1 (Ontario | ABN-BBI-909-31162)  target: Arroyo LA POP 198.51.100.1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # 20 pings per 5-minute interval; timestamp = start of interval | local time with UTC offset; blank = no data from probe |   |   |   |   |   |   |
| timestamp | sent | recv | loss\_pct | rtt\_min\_ms | rtt\_avg\_ms | rtt\_max\_ms | jitter\_ms |
| 2026-11-01T00:00:00-07:00 | 20 | 20 | 0 | 11.6 | 13.4 | 19.1 | 1.95 |
| 2026-11-01T00:05:00-07:00 | 20 | 20 | 0 | 12.6 | 13.6 | 17.0 | 1.39 |
| 2026-11-01T00:10:00-07:00 | 20 | 20 | 0 | 11.0 | 13.2 | 20.0 | 2.08 |
| 2026-11-01T00:15:00-07:00 | 20 | 20 | 0 | 12.2 | 13.8 | 19.9 | 1.56 |
| 2026-11-01T00:20:00-07:00 | 20 | 20 | 0 | 13.4 | 14.3 | 17.0 | 1.20 |
| 2026-11-01T00:25:00-07:00 | 20 | 20 | 0 | 12.6 | 15.1 | 23.3 | 2.41 |
| 2026-11-01T00:30:00-07:00 | 20 | 20 | 0 | 11.5 | 12.8 | 16.3 | 1.74 |
| 2026-11-01T00:35:00-07:00 | 20 | 20 | 0 | 12.2 | 14.0 | 20.8 | 2.10 |
| 2026-11-01T00:40:00-07:00 | 20 | 20 | 0 | 10.2 | 12.5 | 20.4 | 2.74 |
| 2026-11-01T00:45:00-07:00 | 20 | 20 | 0 | 13.3 | 14.4 | 17.4 | 1.52 |
| 2026-11-01T00:50:00-07:00 | 20 | 20 | 0 | 11.3 | 12.7 | 17.5 | 1.92 |
| 2026-11-01T00:55:00-07:00 | 20 | 20 | 0 | 12.3 | 13.5 | 16.3 | 1.22 |
| 2026-11-01T01:00:00-07:00 | 20 | 20 | 0 | 13.8 | 14.8 | 19.8 | 1.30 |
| 2026-11-01T01:05:00-07:00 | 20 | 20 | 0 | 12.0 | 13.0 | 15.5 | 1.16 |
| 2026-11-01T01:10:00-07:00 | 20 | 20 | 0 | 11.2 | 12.3 | 18.5 | 2.19 |
| 2026-11-01T01:15:00-07:00 | 20 | 20 | 0 | 11.1 | 12.5 | 18.6 | 2.26 |
| 2026-11-01T01:20:00-07:00 | 20 | 20 | 0 | 11.3 | 12.9 | 16.8 | 1.79 |
| 2026-11-01T01:25:00-07:00 | 20 | 20 | 0 | 14.0 | 14.6 | 17.2 | 1.19 |
| 2026-11-01T01:30:00-07:00 | 20 | 20 | 0 | 10.2 | 12.9 | 20.9 | 3.00 |
| 2026-11-01T01:35:00-07:00 | 20 | 20 | 0 | 12.3 | 13.3 | 17.5 | 1.50 |
| 2026-11-01T01:40:00-07:00 | 20 | 20 | 0 | 13.3 | 14.2 | 19.3 | 1.38 |
| 2026-11-01T01:45:00-07:00 | 20 | 20 | 0 | 13.8 | 14.2 | 17.2 | 0.86 |
| 2026-11-01T01:50:00-07:00 | 20 | 20 | 0 | 13.1 | 14.0 | 16.2 | 1.17 |
| 2026-11-01T01:55:00-07:00 | 20 | 20 | 0 | 12.7 | 14.1 | 22.7 | 2.55 |
| 2026-11-01T01:00:00-08:00 | 20 | 20 | 0 | 12.8 | 13.7 | 18.3 | 1.78 |
| 2026-11-01T01:05:00-08:00 | 20 | 20 | 0 | 12.1 | 13.1 | 18.5 | 1.65 |
| 2026-11-01T01:10:00-08:00 | 20 | 20 | 0 | 13.1 | 13.8 | 16.2 | 1.07 |
| 2026-11-01T01:15:00-08:00 | 20 | 20 | 0 | 13.9 | 15.0 | 17.5 | 1.64 |
| 2026-11-01T01:20:00-08:00 | 20 | 20 | 0 | 11.1 | 14.1 | 19.6 | 2.95 |
| 2026-11-01T01:25:00-08:00 | 20 | 20 | 0 | 13.0 | 14.4 | 18.8 | 1.55 |
| 2026-11-01T01:30:00-08:00 | 20 | 20 | 0 | 11.9 | 13.6 | 21.1 | 1.90 |
| 2026-11-01T01:35:00-08:00 | 20 | 20 | 0 | 13.8 | 14.9 | 19.6 | 1.71 |
| 2026-11-01T01:40:00-08:00 | 20 | 20 | 0 | 13.2 | 14.9 | 21.9 | 1.82 |
| 2026-11-01T01:45:00-08:00 | 20 | 20 | 0 | 13.1 | 14.3 | 19.6 | 1.95 |
| 2026-11-01T01:50:00-08:00 | 20 | 20 | 0 | 10.4 | 11.6 | 14.3 | 1.16 |
| 2026-11-01T01:55:00-08:00 | 20 | 20 | 0 | 11.9 | 13.5 | 19.1 | 1.50 |
| 2026-11-01T02:00:00-08:00 | 20 | 20 | 0 | 13.1 | 14.7 | 21.6 | 2.09 |
| 2026-11-01T02:05:00-08:00 | 20 | 20 | 0 | 11.9 | 14.0 | 20.8 | 1.93 |
| 2026-11-01T02:10:00-08:00 | 20 | 20 | 0 | 12.6 | 13.7 | 15.8 | 1.33 |
| 2026-11-01T02:15:00-08:00 | 20 | 20 | 0 | 12.2 | 13.6 | 19.9 | 2.35 |
| 2026-11-01T02:20:00-08:00 | 20 | 20 | 0 | 12.1 | 14.1 | 23.3 | 2.46 |
| 2026-11-01T02:25:00-08:00 | 20 | 20 | 0 | 12.3 | 13.4 | 18.4 | 1.75 |
| 2026-11-01T02:30:00-08:00 | 20 | 20 | 0 | 12.3 | 14.2 | 21.0 | 1.87 |
| 2026-11-01T02:35:00-08:00 | 20 | 20 | 0 | 10.3 | 13.4 | 24.1 | 2.82 |
| 2026-11-01T02:40:00-08:00 | 20 | 20 | 0 | 11.6 | 13.6 | 25.4 | 3.06 |
| 2026-11-01T02:45:00-08:00 | 20 | 20 | 0 | 13.1 | 13.8 | 17.9 | 1.27 |
| 2026-11-01T02:50:00-08:00 | 20 | 20 | 0 | 12.7 | 14.2 | 17.2 | 1.42 |
| 2026-11-01T02:55:00-08:00 | 20 | 20 | 0 | 11.6 | 13.3 | 18.6 | 2.34 |
| 2026-11-01T03:00:00-08:00 | 20 | 20 | 0 | 12.6 | 14.7 | 19.9 | 2.15 |
| 2026-11-01T03:05:00-08:00 | 20 | 20 | 0 | 11.7 | 13.2 | 19.4 | 1.84 |
| 2026-11-01T03:10:00-08:00 | 20 | 20 | 0 | 13.7 | 14.4 | 16.2 | 1.02 |
| 2026-11-01T03:15:00-08:00 | 20 | 20 | 0 | 12.6 | 14.2 | 22.2 | 2.02 |
| 2026-11-01T03:20:00-08:00 | 20 | 20 | 0 | 12.7 | 14.4 | 21.2 | 1.92 |
| 2026-11-01T03:25:00-08:00 | 20 | 20 | 0 | 11.8 | 13.0 | 19.8 | 2.20 |
| 2026-11-01T03:30:00-08:00 | 20 | 20 | 0 | 11.6 | 12.9 | 16.1 | 1.56 |
| 2026-11-01T03:35:00-08:00 | 20 | 20 | 0 | 12.1 | 13.8 | 19.1 | 1.56 |
| 2026-11-01T03:40:00-08:00 | 20 | 20 | 0 | 12.0 | 13.2 | 18.7 | 1.78 |

… (8,595 more rows in the original file)

## ping\_SPD\_2026-11.csv

[Open the file](inputs/ping_SPD_2026-11.csv) · CSV table, 445 KB

| # probe: spd-edge1 wan1 (San Pedro | ABN-DIA-310-20418)  target: Arroyo LA POP 198.51.100.1 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| # 20 pings per 5-minute interval; timestamp = start of interval | local time with UTC offset; blank = no data from probe |   |   |   |   |   |   |
| timestamp | sent | recv | loss\_pct | rtt\_min\_ms | rtt\_avg\_ms | rtt\_max\_ms | jitter\_ms |
| 2026-11-01T00:00:00-07:00 | 20 | 20 | 0 | 3.4 | 4.1 | 5.3 | 0.78 |
| 2026-11-01T00:05:00-07:00 | 20 | 20 | 0 | 3.7 | 4.0 | 4.8 | 0.46 |
| 2026-11-01T00:10:00-07:00 | 20 | 20 | 0 | 4.0 | 4.3 | 6.0 | 0.69 |
| 2026-11-01T00:15:00-07:00 | 20 | 20 | 0 | 3.7 | 4.2 | 5.3 | 0.54 |
| 2026-11-01T00:20:00-07:00 | 20 | 20 | 0 | 3.8 | 4.2 | 6.4 | 0.58 |
| 2026-11-01T00:25:00-07:00 | 20 | 20 | 0 | 3.5 | 4.0 | 6.5 | 0.67 |
| 2026-11-01T00:30:00-07:00 | 20 | 20 | 0 | 3.5 | 3.8 | 5.3 | 0.51 |
| 2026-11-01T00:35:00-07:00 | 20 | 20 | 0 | 3.8 | 4.1 | 4.8 | 0.43 |
| 2026-11-01T00:40:00-07:00 | 20 | 20 | 0 | 3.5 | 3.9 | 5.4 | 0.63 |
| 2026-11-01T00:45:00-07:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.42 |
| 2026-11-01T00:50:00-07:00 | 20 | 20 | 0 | 3.7 | 4.2 | 5.8 | 0.49 |
| 2026-11-01T00:55:00-07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.6 | 0.49 |
| 2026-11-01T01:00:00-07:00 | 20 | 20 | 0 | 3.7 | 4.0 | 5.4 | 0.39 |
| 2026-11-01T01:05:00-07:00 | 20 | 20 | 0 | 3.5 | 4.3 | 7.3 | 0.78 |
| 2026-11-01T01:10:00-07:00 | 20 | 20 | 0 | 3.6 | 4.0 | 6.4 | 0.68 |
| 2026-11-01T01:15:00-07:00 | 20 | 20 | 0 | 3.8 | 4.0 | 4.7 | 0.31 |
| 2026-11-01T01:20:00-07:00 | 20 | 20 | 0 | 3.6 | 4.1 | 6.2 | 0.66 |
| 2026-11-01T01:25:00-07:00 | 20 | 20 | 0 | 3.6 | 4.3 | 6.3 | 0.75 |
| 2026-11-01T01:30:00-07:00 | 20 | 20 | 0 | 3.9 | 4.4 | 5.9 | 0.53 |
| 2026-11-01T01:35:00-07:00 | 20 | 20 | 0 | 3.9 | 4.1 | 5.1 | 0.29 |
| 2026-11-01T01:40:00-07:00 | 20 | 20 | 0 | 3.8 | 4.0 | 4.7 | 0.23 |
| 2026-11-01T01:45:00-07:00 | 20 | 20 | 0 | 3.4 | 4.1 | 5.5 | 0.68 |
| 2026-11-01T01:50:00-07:00 | 20 | 20 | 0 | 4.0 | 4.3 | 5.4 | 0.39 |
| 2026-11-01T01:55:00-07:00 | 20 | 20 | 0 | 3.4 | 3.9 | 5.7 | 0.53 |
| 2026-11-01T01:00:00-08:00 | 20 | 20 | 0 | 3.6 | 4.1 | 5.7 | 0.50 |
| 2026-11-01T01:05:00-08:00 | 20 | 20 | 0 | 3.4 | 3.8 | 4.7 | 0.45 |
| 2026-11-01T01:10:00-08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5.6 | 0.51 |
| 2026-11-01T01:15:00-08:00 | 20 | 20 | 0 | 3.9 | 4.1 | 4.9 | 0.29 |
| 2026-11-01T01:20:00-08:00 | 20 | 20 | 0 | 3.1 | 3.7 | 5.0 | 0.77 |
| 2026-11-01T01:25:00-08:00 | 20 | 20 | 0 | 3.8 | 4.1 | 5.6 | 0.49 |
| 2026-11-01T01:30:00-08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5.3 | 0.33 |
| 2026-11-01T01:35:00-08:00 | 20 | 20 | 0 | 3.9 | 4.3 | 5.9 | 0.47 |
| 2026-11-01T01:40:00-08:00 | 20 | 20 | 0 | 3.7 | 3.9 | 5.1 | 0.33 |
| 2026-11-01T01:45:00-08:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.36 |
| 2026-11-01T01:50:00-08:00 | 20 | 20 | 0 | 3.6 | 4.0 | 5.4 | 0.54 |
| 2026-11-01T01:55:00-08:00 | 20 | 20 | 0 | 3.5 | 3.8 | 4.4 | 0.35 |
| 2026-11-01T02:00:00-08:00 | 20 | 20 | 0 | 3.7 | 4.2 | 6.7 | 0.68 |
| 2026-11-01T02:05:00-08:00 | 20 | 20 | 0 | 3.2 | 3.9 | 5.7 | 0.77 |
| 2026-11-01T02:10:00-08:00 | 20 | 20 | 0 | 3.8 | 4.2 | 6.1 | 0.57 |
| 2026-11-01T02:15:00-08:00 | 20 | 20 | 0 | 3.6 | 4.5 | 6.3 | 0.81 |
| 2026-11-01T02:20:00-08:00 | 20 | 20 | 0 | 4.0 | 4.2 | 5.2 | 0.43 |
| 2026-11-01T02:25:00-08:00 | 20 | 20 | 0 | 3.2 | 4.1 | 5.6 | 0.77 |
| 2026-11-01T02:30:00-08:00 | 20 | 20 | 0 | 3.9 | 4.2 | 6.3 | 0.53 |
| 2026-11-01T02:35:00-08:00 | 20 | 20 | 0 | 3.5 | 3.9 | 5.1 | 0.37 |
| 2026-11-01T02:40:00-08:00 | 20 | 20 | 0 | 4.3 | 4.5 | 5.4 | 0.41 |
| 2026-11-01T02:45:00-08:00 | 20 | 20 | 0 | 3.4 | 4.0 | 6.5 | 0.66 |
| 2026-11-01T02:50:00-08:00 | 20 | 20 | 0 | 4.2 | 4.4 | 5.3 | 0.32 |
| 2026-11-01T02:55:00-08:00 | 20 | 20 | 0 | 4.4 | 4.8 | 5.9 | 0.44 |
| 2026-11-01T03:00:00-08:00 | 20 | 20 | 0 | 3.8 | 4.2 | 5.8 | 0.69 |
| 2026-11-01T03:05:00-08:00 | 20 | 20 | 0 | 3.6 | 4.0 | 5.7 | 0.65 |
| 2026-11-01T03:10:00-08:00 | 20 | 20 | 0 | 3.6 | 4.1 | 6.3 | 0.58 |
| 2026-11-01T03:15:00-08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 5.0 | 0.45 |
| 2026-11-01T03:20:00-08:00 | 20 | 20 | 0 | 3.5 | 4.0 | 6.3 | 0.69 |
| 2026-11-01T03:25:00-08:00 | 20 | 20 | 0 | 3.7 | 4.1 | 4.9 | 0.45 |
| 2026-11-01T03:30:00-08:00 | 20 | 20 | 0 | 3.8 | 4.1 | 5.2 | 0.40 |
| 2026-11-01T03:35:00-08:00 | 20 | 20 | 0 | 3.9 | 4.3 | 5.5 | 0.50 |
| 2026-11-01T03:40:00-08:00 | 20 | 20 | 0 | 3.6 | 4.2 | 6.3 | 0.56 |

… (8,595 more rows in the original file)

## speedtests\_2026-11.csv

[Open the file](inputs/speedtests_2026-11.csv) · CSV table, 24 KB

| test\_time | device | path | test\_server | down\_mbps | up\_mbps | latency\_ms |
|---|---|---|---|---|---|---|
| 2026-11-01 06:00:21 | els-edge1 | wan1 | Los Angeles, CA | 485.4 | 482.0 | 3.8 |
| 2026-11-01 06:03:08 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95.0 | 5.4 |
| 2026-11-01 06:06:19 | car-edge1 | wan1 | Los Angeles, CA | 190.5 | 191.9 | 4.7 |
| 2026-11-01 06:09:05 | ont-edge1 | wan1 | Los Angeles, CA | 316.5 | 31.4 | 14.7 |
| 2026-11-01 12:30:21 | els-edge1 | wan1 | Los Angeles, CA | 477.3 | 473.8 | 3.3 |
| 2026-11-01 12:33:21 | spd-edge1 | wan1 | Los Angeles, CA | 95.6 | 95.3 | 5.8 |
| 2026-11-01 12:36:40 | car-edge1 | wan1 | Los Angeles, CA | 192.3 | 190.3 | 4.7 |
| 2026-11-01 12:39:32 | ont-edge1 | wan1 | Los Angeles, CA | 314.8 | 31.2 | 15.5 |
| 2026-11-01 20:00:05 | els-edge1 | wan1 | Los Angeles, CA | 473.1 | 472.7 | 4.0 |
| 2026-11-01 20:03:21 | spd-edge1 | wan1 | Los Angeles, CA | 95.7 | 95.1 | 5.8 |
| 2026-11-01 20:06:14 | car-edge1 | wan1 | Los Angeles, CA | 191.5 | 191.7 | 4.4 |
| 2026-11-01 20:09:30 | ont-edge1 | wan1 | Los Angeles, CA | 301.9 | 31.5 | 14.9 |
| 2026-11-02 06:00:14 | els-edge1 | wan1 | Los Angeles, CA | 476.3 | 477.3 | 3.9 |
| 2026-11-02 06:03:19 | spd-edge1 | wan1 | Los Angeles, CA | 94.8 | 95.1 | 5.3 |
| 2026-11-02 06:06:28 | car-edge1 | wan1 | Los Angeles, CA | 191.4 | 191.1 | 5.2 |
| 2026-11-02 06:09:12 | ont-edge1 | wan1 | Los Angeles, CA | 327.9 | 32.0 | 15.4 |
| 2026-11-02 12:30:12 | els-edge1 | wan1 | Los Angeles, CA | 485.1 | 475.7 | 3.4 |
| 2026-11-02 12:33:17 | spd-edge1 | wan1 | Los Angeles, CA | 95.1 | 95.3 | 5.4 |
| 2026-11-02 12:36:13 | car-edge1 | wan1 | Los Angeles, CA | 191.8 | 192.2 | 5.4 |
| 2026-11-02 12:39:38 | ont-edge1 | wan1 | Los Angeles, CA | 315.7 | 31.7 | 15.2 |
| 2026-11-02 20:00:39 | els-edge1 | wan1 | Los Angeles, CA | 478.6 | 480.5 | 3.3 |
| 2026-11-02 20:03:35 | spd-edge1 | wan1 | Los Angeles, CA | 94.8 | 95.3 | 5.2 |
| 2026-11-02 20:06:12 | car-edge1 | wan1 | Los Angeles, CA | 190.9 | 189.6 | 4.4 |
| 2026-11-02 20:09:29 | ont-edge1 | wan1 | Los Angeles, CA | 293.7 | 31.9 | 15.3 |
| 2026-11-03 06:00:05 | els-edge1 | wan1 | Los Angeles, CA | 480.3 | 485.4 | 4.0 |
| 2026-11-03 06:03:05 | spd-edge1 | wan1 | Los Angeles, CA | 95.2 | 94.5 | 5.8 |
| 2026-11-03 06:06:13 | car-edge1 | wan1 | Los Angeles, CA | 190.5 | 188.6 | 5.3 |
| 2026-11-03 06:09:35 | ont-edge1 | wan1 | Los Angeles, CA | 319.3 | 31.5 | 14.6 |
| 2026-11-03 12:30:28 | els-edge1 | wan1 | Los Angeles, CA | 477.4 | 468.6 | 3.5 |
| 2026-11-03 12:33:09 | spd-edge1 | wan1 | Los Angeles, CA | 95.6 | 94.4 | 5.4 |
| 2026-11-03 12:36:19 | car-edge1 | wan1 | Los Angeles, CA | 191.6 | 190.1 | 5.1 |
| 2026-11-03 12:39:24 | ont-edge1 | wan1 | Los Angeles, CA | 315.6 | 29.8 | 15.1 |
| 2026-11-03 20:00:26 | els-edge1 | wan1 | Los Angeles, CA | 478.3 | 476.0 | 3.5 |
| 2026-11-03 20:03:07 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95.7 | 6.0 |
| 2026-11-03 20:06:13 | car-edge1 | wan1 | Los Angeles, CA | 191.9 | 190.0 | 4.4 |
| 2026-11-03 20:09:32 | ont-edge1 | wan1 | Los Angeles, CA | 315.0 | 30.9 | 14.5 |
| 2026-11-04 06:00:10 | els-edge1 | wan1 | Los Angeles, CA | 473.1 | 474.2 | 3.3 |
| 2026-11-04 06:03:34 | spd-edge1 | wan1 | Los Angeles, CA | 96.1 | 94.8 | 4.9 |
| 2026-11-04 06:06:09 | car-edge1 | wan1 | Los Angeles, CA | 189.8 | 187.0 | 5.0 |
| 2026-11-04 06:09:37 | ont-edge1 | wan1 | Los Angeles, CA | 298.0 | 31.1 | 15.4 |
| 2026-11-04 12:30:17 | els-edge1 | wan1 | Los Angeles, CA | 475.1 | 475.5 | 3.5 |
| 2026-11-04 12:33:21 | spd-edge1 | wan1 | Los Angeles, CA | 95.8 | 95.3 | 5.9 |
| 2026-11-04 12:36:26 | car-edge1 | wan1 | Los Angeles, CA | 193.3 | 188.8 | 5.0 |
| 2026-11-04 12:39:04 | ont-edge1 | wan1 | Los Angeles, CA | 325.5 | 32.2 | 15.1 |
| 2026-11-04 20:00:19 | els-edge1 | wan1 | Los Angeles, CA | 485.7 | 480.9 | 4.1 |
| 2026-11-04 20:03:24 | spd-edge1 | wan1 | Los Angeles, CA | 94.9 | 95.5 | 5.4 |
| 2026-11-04 20:06:10 | car-edge1 | wan1 | Los Angeles, CA | 190.1 | 190.9 | 4.4 |
| 2026-11-04 20:09:20 | ont-edge1 | wan1 | Los Angeles, CA | 304.9 | 30.9 | 14.5 |
| 2026-11-05 06:00:25 | els-edge1 | wan1 | Los Angeles, CA | 488.9 | 482.8 | 3.6 |
| 2026-11-05 06:03:24 | spd-edge1 | wan1 | Los Angeles, CA | 94.7 | 95.7 | 5.9 |
| 2026-11-05 06:06:38 | car-edge1 | wan1 | Los Angeles, CA | 189.9 | 190.3 | 5.0 |
| 2026-11-05 06:09:33 | ont-edge1 | wan1 | Los Angeles, CA | 319.9 | 31.3 | 14.8 |
| 2026-11-05 12:30:14 | els-edge1 | wan1 | Los Angeles, CA | 476.4 | 482.5 | 3.2 |
| 2026-11-05 12:33:28 | spd-edge1 | wan1 | Los Angeles, CA | 94.2 | 94.4 | 5.1 |
| 2026-11-05 12:36:34 | car-edge1 | wan1 | Los Angeles, CA | 191.7 | 191.1 | 4.6 |
| 2026-11-05 12:39:10 | ont-edge1 | wan1 | Los Angeles, CA | 306.9 | 32.0 | 15.2 |
| 2026-11-05 20:00:33 | els-edge1 | wan1 | Los Angeles, CA | 480.4 | 485.7 | 3.4 |
| 2026-11-05 20:03:07 | spd-edge1 | wan1 | Los Angeles, CA | 94.5 | 95.4 | 5.2 |
| 2026-11-05 20:06:31 | car-edge1 | wan1 | Los Angeles, CA | 194.0 | 193.3 | 4.7 |

… (301 more rows in the original file)
