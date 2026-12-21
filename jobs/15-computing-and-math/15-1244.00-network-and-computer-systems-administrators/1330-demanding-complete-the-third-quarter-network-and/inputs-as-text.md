# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Exhibit\_F\_Systems\_Records\_and\_Availability.pdf

[Open the file](inputs/Exhibit_F_Systems_Records_and_Availability.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Agreement WT-2023-11, Exhibit F (as amended July 1, 2025)
F-1
EXHIBIT F
SYSTEMS RECORDS AND AVAILABILITY
Water Transportation Services Agreement No. WT-2023-11
between Bay Communities Transit Authority ("Authority") and Fort Point Harbor Lines, Inc. ("Operator")
F-1 Definitions
Covered Terminal means a terminal listed in Schedule F-1.
Operations Center means the Operator's data room and dispatch floor on Atlantic Avenue, Boston.
Available: a Covered Terminal is Available when the network equipment serving ticketing and
passenger information at that terminal can exchange traffic with the Operations Center by any path,
primary or backup.
Business Day means a day other than a Saturday, a Sunday or a Massachusetts legal holiday.
Reporting Period means a contract quarter. The third quarter of contract year 2025-26 runs from
00:00 on February 1, 2026 to 24:00 on April 30, 2026.
Planned Maintenance means work for which the Authority has received written notice under F-3.
F-2 Outages
(a) An Outage is a period in which a Covered Terminal is not Available.
(b) An Outage begins at the earliest record of the loss and ends at the earliest record that service was
restored, taken from whichever of the Operator's own systems holds that record.
(c) Interruptions at the same terminal that are separated by less than ten minutes of restored service are
one Outage, which runs from the first loss to the final restoration.
(d) After (c) is applied, an interruption of less than two minutes is recorded in the log but does not
count as downtime.
(e) Times are local prevailing time, stated to the minute with seconds disregarded. Duration is the
difference between the stated times.
(f) Where one fault affects more than one terminal, it is one event in the log and downtime is counted at
each terminal affected.
F-3 Notice of Planned Maintenance
Notice is in writing, names each terminal affected and states the date and the start and end of the window.
The Authority must receive it at least five Business Days before the work. Neither the day of receipt nor the
day on which the work begins is counted.
F-4 Excluded time
The following, and nothing else, is Excluded Time:
(a) loss of service caused by Planned Maintenance, at a terminal named in the notice and within the
window stated in the notice; and

--- page 2 of 2 ---
Agreement WT-2023-11, Exhibit F (as amended July 1, 2025)
F-2
(b) loss of service caused by failure of electrical supply at a terminal where Schedule F-1 makes the
Authority responsible for electrical supply.
Weather, carrier failure and equipment failure are not Excluded Time.
F-5 Availability
Availability for each Covered Terminal is calculated for the Reporting Period as:
Availability (%) = 100 x (M - E - D) / (M - E)
where M is the number of minutes in the Reporting Period, E is Excluded Time in minutes and D is all other
downtime in minutes. The result is stated to two decimal places.
The standard is 99.90% at each Covered Terminal. For each terminal below the standard the Operator credits
the Authority $750 for each 0.10 percentage point, or part of 0.10, by which the stated result falls short.
F-6 Records
The Operator keeps, and delivers within fifteen days after the end of each Reporting Period:
(a) a network event log showing for each event the start and end, duration, terminals and equipment
affected, cause, how service was restored, whether the time is counted or excluded, and the source of
the information;
(b) a maintenance and repair record showing for each job the date, equipment, asset tag and serial
number, work done and result, who did it, parts fitted and removed, and software version before and
after where it was changed;
(c) a network equipment register as it stood at the end of the Reporting Period; and
(d) an availability statement for each Covered Terminal with the calculation in F-5.
The log and the record cover all of the Operator's network equipment, including equipment at locations that
are not Covered Terminals. The Authority may inspect the underlying system records for three years.
Schedule F-1 Covered Terminals
Terminal
Property owner
Electrical supply
Long Wharf, Boston
City of Boston (leased)
Operator
Hingham, Hewitt's Cove
Authority
Authority
Hull, Pemberton Point
Town of Hull (leased)
Operator
Quincy, Marina Bay
Authority
Authority
```

## Network\_Log\_ContractQ3\_WC.xlsx

[Open the file](inputs/Network_Log_ContractQ3_WC.xlsx) · Excel workbook, 10 KB

**Sheet: Event Log**

| FORT POINT HARBOR LINES - NETWORK EVENT LOG - Contract Q3 (Feb-Apr 2026) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by W. Carpenter, Network Administration |   |   |   |   |   |   |   |   |
| No. | Date | Time | Site | Device | Event | Down time | Resolution | Entered |
| 311 | 2026-02-04 | 02:10-03:00 | Quincy | QCY-RTR1 | Shawmut planned maintenance on Quincy circuit (notice given) | 50 min | Came back by itself | WC 2/4 |
| 312 | 2026-02-10 | 09:36 | Hingham | HNG-SW1 | Kiosk 3 port went err-disabled, somebody plugged a desktop switch in behind the kiosk | none (1 kiosk) | Removed switch, bounced port 10:21 | WC 2/10 |
| 313 | 2026-02-17 | 01:00-02:00 | Ops Center | OPS-FW1/FW2 | FortiOS upgrade, one unit at a time. No loss of service | none | OK | WC 2/17 |
| 314 | 2026-02-23 | all night | Hull | HNG-RAD-A / HUL-RAD-B | Radio up and down all night in the snow | see NMS | Called Gregory to realign | WC 2/24 |
| 315 | 2026-02-26 | 10:20-11:10 | Hull | HUL-RAD-B | Realign by South Shore Marine Comms | 50 min | Levels good | WC 2/26 |
| 316 | 2026-03-06 | 05:55-14:40 | Hull | HUL-SW1 | Switch dead, no lights | 8h45 | Replaced, see Maint tab | WC 3/6 |
| 317 | 2026-03-11 | 11:18-11:26 | Hingham, Hull | HNG-RTR1 | Router crashed and restarted, crashinfo saved off | 8 min | Came back by itself | WC 3/11 |
| 318 | 2026-03-13 | 10:42 | Ops Center | OPS-FW1 | Conserve mode, HA flipped to FW2. Users did not notice | none | Rebooted FW1, failed back 3/16 | WC 3/16 |
| 319 | 2026-03-19 | 11:20-11:25 | All | OPS-CORE1 | Core rebooted itself. All sites down approx 5 min. Cause unknown | 5 min | Came back by itself. Want to replace member 1 | WC 3/19 |
| 320 | 2026-03-24 | 01:13-01:20 | Long Wharf | LW-SW1 | IOS-XE upgrade to 17.12.04 (notice given) | 7 min | Completed 01:32 | WC 3/24 |

**Sheet: Maint &amp; Repair**

| MAINTENANCE AND REPAIR RECORD |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Date | Asset tag | Device | Work done | By | Parts / serials | Ref | Result |
| 2026-02-10 | FPL-0112 | HNG-SW1 | Cleared err-disable on Gi1/0/11 | WC |   | HD-20418 | OK |
| 2026-02-17 | FPL-0102, 0103 | OPS-FW1, OPS-FW2 | FortiOS 7.4.7 to 7.4.9 | WC |   | CHG-0231 | OK |
| 2026-02-26 | FPL-0121 | HUL-RAD-B | Realigned, mount re-torqued | South Shore Marine Comms |   | SR 26-0219 | OK |
| 2026-03-03 | FPL-0101 | OPS-CORE1 | Switch 2 power supply B changed, hot swap | WC | New PSU DCC2951B0KW | HD-20466 | OK |
| 2026-03-06 | FPL-0115 | HUL-SW1 | Failed switch replaced under RMA 80441726 | WC / South Shore | New S/N JAE30061QDX | SR 26-0231 | OK |
| 2026-03-24 | FPL-0108 | LW-SW1 | IOS-XE 17.09.04a to 17.12.04 | WC |   | CHG-0238 | OK |

**Sheet: Equipment Register**

| NETWORK EQUIPMENT REGISTER (last updated WC 3/24/26) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Asset tag | Hostname | Location | Model | Serial no. | Software | In service | Notes |
| FPL-0101 | OPS-CORE1 | Ops Center | C9300-48P x2 (stack) | FOC2622Y1KD / FOC2622Y1LA | 17.06.05 | 2022-08-11 | Core / distribution. Sw2 PSU-B DCC2951B0KW |
| FPL-0102 | OPS-FW1 | Ops Center | FortiGate 100F | FG100FTK22014473 | 7.4.9 | 2022-09-01 | HA pair |
| FPL-0103 | OPS-FW2 | Ops Center | FortiGate 100F | FG100FTK22014529 | 7.4.9 | 2022-09-01 | HA pair |
| FPL-0104 | OPS-RTR1 | Ops Center | ISR4331/K9 | FDO2431M0PX | 17.09.05a | 2021-03-15 | WAN router, Shawmut handoff |
| FPL-0108 | LW-SW1 | Long Wharf | C9200L-24P-4G | JAE2533109T | 17.12.04 | 2021-11-02 |   |
| FPL-0109 | LW-AP1 | Long Wharf | C9120AXI-B | FJC2519M4PB | n/a | 2021-11-02 |   |
| FPL-0111 | HNG-RTR1 | Hingham | C1111-8PLTEEA | FGL2541L3VW | 17.09.05a | 2021-12-07 | LTE backup for Hingham |
| FPL-0112 | HNG-SW1 | Hingham | C9200L-24P-4G | JAE25331112 | 17.09.04a | 2021-12-07 |   |
| FPL-0113 | HNG-AP1 | Hingham | C9120AXI-B | FJC2519M4QK | n/a | 2021-12-07 |   |
| FPL-0114 | HNG-AP2 | Hingham | C9120AXI-B | FJC2519M4QZ | n/a | 2021-12-07 | Pier end |
| FPL-0115 | HUL-SW1 | Hull | C9200L-24P-4G | JAE30061QDX | 17.09.04a | 2026-03-06 | RMA replacement, was JAE2533110F |
| FPL-0116 | HUL-AP1 | Hull | C9120AXI-B | FJC2519M4RC | n/a | 2021-12-09 |   |
| FPL-0120 | HNG-RAD-A | Hingham | PTP 670 | 5VB09C81A2E4 | 04-01 | 2020-06-18 | Roof mast |
| FPL-0121 | HUL-RAD-B | Hull | PTP 670 | 5VB09C81A31F | 04-01 | 2020-06-18 | Pier shed roof |
| FPL-0125 | QCY-RTR1 | Quincy | C1111-8P | FGL2541L3X8 | 17.09.05a | 2021-12-14 |   |
| FPL-0126 | QCY-SW1 | Quincy | C9200L-48P-4G | JAE25330Z7N | 17.09.04a | 2021-12-14 |   |
| FPL-0127 | QCY-AP1 | Quincy | C9120AXI-B | FJC2519M4RX | n/a | 2021-12-14 |   |
| FPL-0128 | QCY-UPS1 | Quincy | SMT1500RM2UC | AS2138162907 | n/a | 2021-12-14 | Feeds comms rack only |
| FPL-0131 | CNY-RTR1 | Charlestown | C1111-8P | FGL2541L3YC | 17.09.05a | 2021-12-16 | Maintenance base |
| FPL-0132 | CNY-SW1 | Charlestown | C9300-24P | FOC2740Q02H | 17.09.04a | 2023-11-20 | Maintenance base |
| FPL-0147 | (spare) | Charlestown cage | C9200L-24P-4G | JAE25481R6K | 17.06.05 | 2022-02-01 | Cold spare, not configured |

## OPS-LOG1\_syslog\_20260131-20260502.log

[Open the file](inputs/OPS-LOG1_syslog_20260131-20260502.log) · log, 2.6 MB

```
2026-01-31T23:11:54.202Z HUL-SW1 015111: Jan 31 18:11:54.185: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/6, changed state to down
2026-01-31T23:11:55.089Z HUL-SW1 015112: Jan 31 18:11:55.072: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to down
2026-01-31T23:12:33.269Z HUL-SW1 015113: Jan 31 18:12:33.252: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to up
2026-01-31T23:12:34.976Z HUL-SW1 015114: Jan 31 18:12:34.959: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/6, changed state to up
2026-01-31T23:13:44.123Z CNY-SW1 016745: Jan 31 18:13:44.097: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on GigabitEthernet1/0/19 (60), with CNY-SHOP-SW GigabitEthernet0/1 (1).
2026-01-31T23:57:53.561Z OPS-CORE1 188215: Jan 31 18:57:53.549: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/36, changed state to down
2026-01-31T23:57:54.149Z OPS-CORE1 188216: Jan 31 18:57:54.139: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to down
2026-02-01T00:12:52.296Z OPS-CORE1 188217: Jan 31 19:12:52.283: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to up
2026-02-01T00:12:54.311Z OPS-CORE1 188218: Jan 31 19:12:54.293: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/36, changed state to up
2026-02-01T00:12:58.497Z OPS-CORE1 188219: Jan 31 19:12:58.467: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/6, changed state to down
2026-02-01T00:12:59.595Z OPS-CORE1 188220: Jan 31 19:12:59.572: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to down
2026-02-01T00:16:07.320Z OPS-CORE1 188221: Jan 31 19:16:07.306: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to up
2026-02-01T00:16:09.329Z OPS-CORE1 188222: Jan 31 19:16:09.316: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/6, changed state to up
2026-02-01T01:25:28.613Z LW-SW1 020878: Jan 31 20:25:28.600: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/13, changed state to down
2026-02-01T01:25:29.754Z LW-SW1 020879: Jan 31 20:25:29.726: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to down
2026-02-01T01:32:49.348Z LW-SW1 020880: Jan 31 20:32:49.319: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to down
2026-02-01T01:32:49.677Z LW-SW1 020881: Jan 31 20:32:49.651: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-02-01T01:32:50.988Z LW-SW1 020882: Jan 31 20:32:50.980: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-02-01T01:32:52.856Z LW-SW1 020883: Jan 31 20:32:52.848: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to up
2026-02-01T01:40:27.895Z LW-SW1 020884: Jan 31 20:40:27.885: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to up
2026-02-01T01:40:29.740Z LW-SW1 020885: Jan 31 20:40:29.733: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/13, changed state to up
2026-02-01T03:14:39.034Z OPS-CORE1 188223: Jan 31 22:14:39.004: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/18, changed state to down
2026-02-01T03:14:40.427Z OPS-CORE1 188224: Jan 31 22:14:40.423: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to down
2026-02-01T03:14:41.617Z OPS-CORE1 188225: Jan 31 22:14:41.595: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/18, changed state to up
2026-02-01T03:14:43.614Z OPS-CORE1 188226: Jan 31 22:14:43.590: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/18, changed state to up
2026-02-01T05:14:09.979Z CNY-SW1 016746: Feb  1 00:14:09.971: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on GigabitEthernet1/0/19 (60), with CNY-SHOP-SW GigabitEthernet0/1 (1).
2026-02-01T07:12:33.328Z HNG-RTR1 009934: Feb  1 07:12:33.314: %SEC_LOGIN-4-LOGIN_FAILED: Login failed [user: admin] [Source: 10.20.5.50] [localport: 22] [Reason: Login Authentication Failed]
2026-02-01T07:13:09.754Z OPS-FW1 date=2026-02-01 time=02:13:09 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=193.134.17.67 user="helpdesk" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T07:22:40.896Z OPS-FW1 date=2026-02-01 time=02:22:40 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=45.167.139.5 user="guest" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T07:44:54.626Z CNY-SW1 016747: Feb  1 02:44:54.621: %SW_MATM-4-MACFLAP_NOTIF: Host 8c1d.9642.10fe in vlan 31 is flapping between port Gi1/0/9 and port Gi1/0/5
2026-02-01T09:04:07.356Z OPS-FW1 date=2026-02-01 time=04:04:07 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=91.188.130.32 user="helpdesk" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T09:40:00.696Z OPS-CORE1 188227: Feb  1 04:40:00.678: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:00 EST Sun Feb 1 2026
2026-02-01T09:40:11.383Z OPS-RTR1 040123: Feb  1 09:40:11.356: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:11 EST Sun Feb 1 2026
2026-02-01T09:40:22.584Z LW-SW1 020886: Feb  1 04:40:22.559: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:22 EST Sun Feb 1 2026
2026-02-01T09:40:33.354Z HNG-RTR1 009935: Feb  1 09:40:33.351: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:33 EST Sun Feb 1 2026
2026-02-01T09:40:44.317Z HNG-SW1 019803: Feb  1 04:40:44.303: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:44 EST Sun Feb 1 2026
2026-02-01T09:40:55.374Z HUL-SW1 015115: Feb  1 04:40:55.370: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:40:55 EST Sun Feb 1 2026
2026-02-01T09:41:06.508Z QCY-RTR1 007751: Feb  1 09:41:06.485: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:41:06 EST Sun Feb 1 2026
2026-02-01T09:41:17.956Z QCY-SW1 021407: Feb  1 04:41:17.932: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:41:17 EST Sun Feb 1 2026
2026-02-01T09:41:28.478Z CNY-RTR1 008121: Feb  1 09:41:28.470: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:41:28 EST Sun Feb 1 2026
2026-02-01T09:41:39.403Z CNY-SW1 016748: Feb  1 04:41:39.393: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc-backup] [Source: 10.20.5.8] [localport: 22] at 04:41:39 EST Sun Feb 1 2026
2026-02-01T10:16:41.674Z QCY-SW1 021408: Feb  1 05:16:41.647: %SW_MATM-4-MACFLAP_NOTIF: Host 8c1d.9642.10fe in vlan 20 is flapping between port Gi1/0/3 and port Gi1/0/3
2026-02-01T10:44:30.410Z OPS-FW1 date=2026-02-01 time=05:44:30 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=91.139.189.128 user="vpn" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T11:02:55.484Z LW-SW1 020887: Feb  1 06:02:55.463: %ILPOWER-5-IEEE_DISCONNECT: Interface Gi1/0/4: PD removed
2026-02-01T11:03:04.136Z LW-SW1 020888: Feb  1 06:03:04.114: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/4: Power granted
2026-02-01T11:17:18.749Z OPS-FW1 date=2026-02-01 time=06:17:18 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=103.39.15.53 user="vpn" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T11:17:58.243Z CNY-SW1 016749: Feb  1 06:17:58.220: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on GigabitEthernet1/0/19 (60), with CNY-SHOP-SW GigabitEthernet0/1 (1).
2026-02-01T11:36:35.522Z CNY-SW1 016750: Feb  1 06:36:35.513: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/14, changed state to down
2026-02-01T11:36:36.345Z CNY-SW1 016751: Feb  1 06:36:36.325: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to down
2026-02-01T11:36:38.964Z CNY-SW1 016752: Feb  1 06:36:38.937: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
2026-02-01T11:36:40.925Z CNY-SW1 016753: Feb  1 06:36:40.900: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/14, changed state to up
2026-02-01T11:38:32.936Z HNG-SW1 019804: Feb  1 06:38:32.919: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/12, changed state to down
2026-02-01T11:38:33.422Z HNG-SW1 019805: Feb  1 06:38:33.408: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2026-02-01T11:38:35.713Z HNG-SW1 019806: Feb  1 06:38:35.707: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2026-02-01T11:38:37.806Z HNG-SW1 019807: Feb  1 06:38:37.784: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/12, changed state to up
2026-02-01T11:42:14.901Z QCY-SW1 021409: Feb  1 06:42:14.876: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to down
2026-02-01T11:42:16.158Z QCY-SW1 021410: Feb  1 06:42:16.145: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2026-02-01T13:05:04.927Z HUL-SW1 015116: Feb  1 08:05:04.901: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/5, changed state to down
2026-02-01T13:05:05.581Z HUL-SW1 015117: Feb  1 08:05:05.570: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to down
2026-02-01T13:05:07.912Z HUL-SW1 015118: Feb  1 08:05:07.895: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
2026-02-01T13:05:10.430Z HUL-SW1 015119: Feb  1 08:05:10.402: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/5, changed state to up
2026-02-01T13:05:10.836Z OPS-FW1 date=2026-02-01 time=08:05:10 devname="OPS-FW1" devid="FG100FTK22014473" tz="-0500" logid="0101039426" type="event" subtype="vpn" level="alert" vd="root" logdesc="SSL VPN login fail" action="ssl-login-fail" remip=103.86.71.219 user="guest" reason="sslvpn_login_unknown_user" msg="SSL user failed to logged in"
2026-02-01T13:05:33.771Z QCY-SW1 021411: Feb  1 08:05:33.768: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2026-02-01T13:05:35.806Z QCY-SW1 021412: Feb  1 08:05:35.782: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/4, changed state to up
2026-02-01T13:29:03.602Z HUL-SW1 015120: Feb  1 08:29:03.576: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/2, changed state to down
2026-02-01T13:29:04.302Z HUL-SW1 015121: Feb  1 08:29:04.291: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to down
2026-02-01T13:44:02.309Z HUL-SW1 015122: Feb  1 08:44:02.279: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to up
2026-02-01T13:44:04.113Z HUL-SW1 015123: Feb  1 08:44:04.090: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/2, changed state to up
2026-02-01T13:46:56.898Z OPS-CORE1 188228: Feb  1 08:46:56.882: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/34, changed state to down
2026-02-01T13:46:57.857Z OPS-CORE1 188229: Feb  1 08:46:57.838: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down

… (the rest is in the original file)
```

## QCY-UPS1\_event.txt

[Open the file](inputs/QCY-UPS1_event.txt) · text, 2 KB

```
Network Management Card AOS  v2.5.2.5
Smart-UPS APP  v2.5.2.5
Name	QCY-UPS1
Model	SMT1500RM2UC
Serial	AS2138162907
Location	Quincy terminal comms closet
Contact	IT 617-555-0140

Date	Time	Event	Code
05/05/2026	08:31:40	System: Web user 'asanders' logged in from 10.20.5.31.	0x0014
04/28/2026	07:00:24	UPS: Passed a self-test.	0x0106
04/28/2026	07:00:14	UPS: Started a self-test.	0x0105
04/14/2026	07:00:24	UPS: Passed a self-test.	0x0106
04/14/2026	07:00:14	UPS: Started a self-test.	0x0105
04/08/2026	09:57:41	UPS: Passed a self-test.	0x0106
04/08/2026	09:57:30	UPS: Started a self-test.	0x0105
04/08/2026	09:52:06	UPS: Battery is attached.	0x011A
04/08/2026	09:31:20	UPS: No batteries are attached.	0x0119
04/08/2026	09:24:51	System: Web user 'wcarpenter' logged in from 10.20.5.23.	0x0014
04/06/2026	10:05:30	System: Web user 'wcarpenter' logged in from 10.20.5.23.	0x0014
04/03/2026	14:09:12	UPS: No longer on battery power.	0x010A
04/03/2026	14:02:37	UPS: On battery power in response to an input power problem.	0x0109
03/31/2026	10:20:44	System: Web user 'wcarpenter' logged in from 10.20.5.23.	0x0014
03/31/2026	07:00:23	UPS: A discharged battery failed the self-test. Battery needs replacing.	0x0107
03/31/2026	07:00:14	UPS: Started a self-test.	0x0105
03/26/2026	04:41:58	UPS: No longer on battery power.	0x010A
03/26/2026	04:41:10	UPS: On battery power in response to an input power problem.	0x0109
03/17/2026	07:00:24	UPS: Passed a self-test.	0x0106
03/17/2026	07:00:14	UPS: Started a self-test.	0x0105
03/03/2026	07:00:24	UPS: Passed a self-test.	0x0106
03/03/2026	07:00:14	UPS: Started a self-test.	0x0105
02/18/2026	16:26:48	UPS: No longer on battery power.	0x010A
02/18/2026	16:20:11	UPS: On battery power in response to an input power problem.	0x0109
02/17/2026	07:00:24	UPS: Passed a self-test.	0x0106
02/17/2026	07:00:14	UPS: Started a self-test.	0x0105
02/11/2026	10:02:15	System: Web user 'wcarpenter' logged in from 10.20.5.23.	0x0014
02/03/2026	07:00:24	UPS: Passed a self-test.	0x0106
02/03/2026	07:00:14	UPS: Started a self-test.	0x0105
```

## as\_found\_2026-05-05.txt

[Open the file](inputs/as_found_2026-05-05.txt) · text, 10 KB

```
AS-FOUND CAPTURE - network equipment
A. Sanders, Tuesday 2026-05-05, console/SSH sessions. Times are my laptop clock (Eastern).
Read only, nothing changed.

========== 09:04  OPS-CORE1 ==========
OPS-CORE1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.06.05
Cisco IOS Software [Bengaluru], Version 17.6.5, RELEASE SOFTWARE
OPS-CORE1 uptime is 1 year, 25 weeks, 4 days, 10 minutes
System image file is "flash:packages.conf"
Last reload reason: Reload Command
Processor board ID FOC2622Y1KD

OPS-CORE1#show inventory
NAME: "Switch 1", DESCR: "C9300-48P"
PID: C9300-48P         , VID: V03  , SN: FOC2622Y1KD
NAME: "Switch 1 - Power Supply A", DESCR: "Switch 1 - Power Supply A"
PID: PWR-C1-715WAC-P   , VID: V01  , SN: DCC2622A1PW
NAME: "Switch 1 - Power Supply B", DESCR: "Switch 1 - Power Supply B"
PID: PWR-C1-715WAC-P   , VID: V01  , SN: DCC2622A1Q3
NAME: "Switch 2", DESCR: "C9300-48P"
PID: C9300-48P         , VID: V03  , SN: FOC2622Y1LA
NAME: "Switch 2 - Power Supply A", DESCR: "Switch 2 - Power Supply A"
PID: PWR-C1-715WAC-P   , VID: V01  , SN: DCC2622A1Q9
NAME: "Switch 2 - Power Supply B", DESCR: "Switch 2 - Power Supply B"
PID: PWR-C1-715WAC-P   , VID: V01  , SN: DCC2951B0KW

========== 09:08  OPS-RTR1 ==========
OPS-RTR1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.12.04a
Cisco IOS Software [Dublin], Version 17.12.4a, RELEASE SOFTWARE
OPS-RTR1 uptime is 2 weeks, 7 hours, 38 minutes
System image file is "bootflash:isr4300-universalk9.17.12.04a.SPA.bin"
Last reload reason: Reload Command
Processor board ID FDO2431M0PX

OPS-RTR1#show inventory
NAME: "Chassis", DESCR: "ISR4331/K9"
PID: ISR4331/K9        , VID: V02  , SN: FDO2431M0PX
NAME: "NIM subslot 0/1", DESCR: "NIM-2GE-CU-SFP"
PID: NIM-2GE-CU-SFP    , VID: V01  , SN: FOC2351A0T4
NAME: "NIM subslot 0/2", DESCR: "NIM-2GE-CU-SFP"
PID: NIM-2GE-CU-SFP    , VID: V01  , SN: FOC29417TQ3

========== 09:12  LW-SW1 ==========
LW-SW1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Version 17.9.4a, RELEASE SOFTWARE
LW-SW1 uptime is 6 weeks, 5 hours, 56 minutes
System image file is "flash:packages.conf"
Last reload reason: Image Install
Processor board ID JAE2533109T

LW-SW1#show inventory
NAME: "c92xx Stack", DESCR: "C9200L-24P-4G"
PID: C9200L-24P-4G     , VID: V02  , SN: JAE2533109T

LW-SW1#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
------------------------------------------------------------------
Type  St   Filename/Version
------------------------------------------------------------------
IMG   I    17.12.04.0.4716
IMG   C    17.09.04a.0.6
------------------------------------------------------------------
Auto abort timer: inactive
------------------------------------------------------------------

========== 09:15  HNG-RTR1 ==========
HNG-RTR1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.05a
Cisco IOS Software [Cupertino], Version 17.9.5a, RELEASE SOFTWARE
HNG-RTR1 uptime is 7 weeks, 6 days, 1 hour, 52 minutes
System image file is "bootflash:c1100-universalk9.17.09.05a.SPA.bin"
Last reload reason: Critical process fman_fp_image fault on fp_0_0 (rc=134)
Processor board ID FGL2541L3VW

HNG-RTR1#show inventory
NAME: "Chassis", DESCR: "C1111-8PLTEEA"
PID: C1111-8PLTEEA     , VID: V02  , SN: FGL2541L3VW

========== 09:18  HNG-SW1 ==========
HNG-SW1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], Version 17.12.4, RELEASE SOFTWARE
HNG-SW1 uptime is 3 weeks, 8 hours, 2 minutes
System image file is "flash:packages.conf"
Last reload reason: Image Install
Processor board ID JAE25331112

HNG-SW1#show inventory
NAME: "c92xx Stack", DESCR: "C9200L-24P-4G"
PID: C9200L-24P-4G     , VID: V02  , SN: JAE25331112

HNG-SW1#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
------------------------------------------------------------------
Type  St   Filename/Version
------------------------------------------------------------------
IMG   C    17.12.04.0.4716
------------------------------------------------------------------
Auto abort timer: inactive
------------------------------------------------------------------

========== 09:21  HUL-SW1 ==========
HUL-SW1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.06.05
Cisco IOS Software [Bengaluru], Version 17.6.5, RELEASE SOFTWARE
HUL-SW1 uptime is 3 weeks, 2 days, 6 hours, 18 minutes
System image file is "flash:packages.conf"
Last reload reason: Power Failure or Unknown
Processor board ID JAE25481R6K

HUL-SW1#show inventory
NAME: "c92xx Stack", DESCR: "C9200L-24P-4G"
PID: C9200L-24P-4G     , VID: V02  , SN: JAE25481R6K

HUL-SW1#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
------------------------------------------------------------------
Type  St   Filename/Version
------------------------------------------------------------------
IMG   C    17.06.05.0.6126
------------------------------------------------------------------
Auto abort timer: inactive
------------------------------------------------------------------

========== 09:24  QCY-RTR1 ==========
QCY-RTR1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.05a
Cisco IOS Software [Cupertino], Version 17.9.5a, RELEASE SOFTWARE
QCY-RTR1 uptime is 31 weeks, 8 hours, 14 minutes
System image file is "bootflash:c1100-universalk9.17.09.05a.SPA.bin"
Last reload reason: Reload Command
Processor board ID FGL2541L3X8

QCY-RTR1#show inventory
NAME: "Chassis", DESCR: "C1111-8P"
PID: C1111-8P          , VID: V02  , SN: FGL2541L3X8

========== 09:27  QCY-SW1 ==========
QCY-SW1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Version 17.9.4a, RELEASE SOFTWARE
QCY-SW1 uptime is 36 weeks, 5 days, 6 hours, 7 minutes
System image file is "flash:packages.conf"
Last reload reason: Image Install
Processor board ID JAE25330Z7N

QCY-SW1#show inventory
NAME: "c92xx Stack", DESCR: "C9200L-48P-4G"
PID: C9200L-48P-4G     , VID: V02  , SN: JAE25330Z7N

QCY-SW1#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
------------------------------------------------------------------
Type  St   Filename/Version
------------------------------------------------------------------
IMG   C    17.09.04a.0.6
------------------------------------------------------------------
Auto abort timer: inactive
------------------------------------------------------------------


----- 09:31  QCY-UPS1 web page: logged in and downloaded event.txt, saved to the folder -----

========== 09:36  CNY-RTR1 ==========
CNY-RTR1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.05a
Cisco IOS Software [Cupertino], Version 17.9.5a, RELEASE SOFTWARE
CNY-RTR1 uptime is 31 weeks, 7 hours, 14 minutes
System image file is "bootflash:c1100-universalk9.17.09.05a.SPA.bin"
Last reload reason: Reload Command
Processor board ID FGL2541L3YC

CNY-RTR1#show inventory
NAME: "Chassis", DESCR: "C1111-8P"
PID: C1111-8P          , VID: V02  , SN: FGL2541L3YC

========== 09:39  CNY-SW1 ==========
CNY-SW1#show version | include Software, Version|uptime|System returned|image file|Last reload|System Serial|Processor board
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Version 17.9.4a, RELEASE SOFTWARE
CNY-SW1 uptime is 24 weeks, 5 days, 15 hours, 58 minutes
System image file is "flash:packages.conf"
Last reload reason: Reload Command
Processor board ID FOC2740Q02H

CNY-SW1#show inventory
NAME: "c92xx Stack", DESCR: "C9300-24P"
PID: C9300-24P         , VID: V02  , SN: FOC2740Q02H

CNY-SW1#show install summary
[ Switch 1 ] Installed Package(s) Information:
State (St): I - Inactive, U - Activated & Uncommitted,
            C - Activated & Committed, D - Deactivated & Uncommitted
------------------------------------------------------------------
Type  St   Filename/Version
------------------------------------------------------------------
IMG   C    17.09.04a.0.6
------------------------------------------------------------------
Auto abort timer: inactive
------------------------------------------------------------------

========== 09:44  OPS-FW1 / OPS-FW2 ==========
OPS-FW1 # get system status
Version: FortiGate-100F v7.4.9,build2829
Serial-Number: FG100FTK22014473
Current HA mode: a-p, primary
Cluster uptime: see GUI
OPS-FW2 # get system status
Version: FortiGate-100F v7.4.9,build2829
Serial-Number: FG100FTK22014529
Current HA mode: a-p, secondary

========== 13:20  Charlestown cage, spares shelf (walked over) ==========
1 x Cisco C9200L-24P-4G, sealed carton, S/N on label JAE30061QDX, no FPL tag
1 x Cisco C9200L-24P-4G, loose, "DEAD - HULL" in marker, S/N JAE2533110F, tag FPL-0115 still on it
2 x PTP 670 PoE injector, 4 x SFP-10G-LR
No tag FPL-0147 on the shelf.
```

## field\_service\_reports\_Feb-Apr2026.pdf

[Open the file](inputs/field_service_reports_Feb-Apr2026.pdf) · PDF, 7 KB

```
--- page 1 of 4 ---
South Shore Marine Communications
Radio, radar and wireless   |   Weymouth, MA
SR 26-0219
CUSTOMER
Fort Point Harbor Lines
DATE
Thu 2/26/2026
SITE
Hull, pier shed roof
EQUIPMENT
PTP 670 "B" end, FPL-0121
Work carried out
Found dish off axis about 3 degrees, lower U-bolt slack.
Re-aimed on Hingham mast, torqued mount, taped connectors.
RSL before -61 dBm, after -52 dBm. Both polarities good.
Unit restarted once after re-aiming.
Parts and equipment
1 set stainless U-bolts
1 roll self-amalgamating tape
Times on site (local)
Arrived 10:05    Link down 10:20    Link up 11:05    Left 11:35
Charges
Labor 2.0 h, call-out, materials      $1,150.00
Technician
Accepted for customer
G. Olson
W. Carpenter

--- page 2 of 4 ---
South Shore Marine Communications
Radio, radar and wireless   |   Weymouth, MA
SR 26-0231
CUSTOMER
Fort Point Harbor Lines
DATE
Fri 3/6/2026
SITE
Hull, pier shed
EQUIPMENT
Cisco 9200L, FPL-0115
Work carried out
Switch dead on both supplies. Tried known good cord, still dead.
Collected customer spare from Charlestown, tag FPL-0147.
Fitted spare, powered up 14:19, blank. W.C. loaded config over
console, first try failed, link bounced, second try good.
Kiosks 1 and 2 and ticket PC tested OK 14:37.
Dead switch dropped at Charlestown for customer to return.
Parts and equipment
Customer-supplied switch, FPL-0147. None of ours.
Times on site (local)
Arrived 11:10    To Charlestown and back 11:45-14:05    Left 15:00
Charges
Labor 4.0 h, travel      $640.00
Technician
Accepted for customer
G. Olson
W. Carpenter

--- page 3 of 4 ---
Beacon Power Services
UPS sales and service   |   Braintree, MA
WO 58117
CUSTOMER
Fort Point Harbor Lines
DATE
Wed 4/8/2026
SITE
Quincy, landside comms closet
EQUIPMENT
APC SMT1500RM2UC, AS2138162907
Work carried out
Battery swollen, came out with some persuasion.
Fitted new RBC133 with unit on line. Load stayed up throughout.
Ran self test, passed. Set battery date in front panel.
Parts and equipment
1 x APCRBC133, date code 2609
Old battery taken for recycling
Times on site (local)
Arrived 10:15    Old battery out 10:31    New in 10:52    Left 11:10
Charges
Battery $287.00, labor $125.00      $412.00
Technician
Accepted for customer
Tech 14
W. Carpenter

--- page 4 of 4 ---
Tremont Structured Cabling
Fiber and copper   |   Boston, MA
Job 4406-C
CUSTOMER
Fort Point Harbor Lines
DATE
Thu 4/16/2026
SITE
Long Wharf ticket office
EQUIPMENT
LW-SW1 uplink, Te1/1/1
Work carried out
Jumper kinked behind rack by electrician moving conduit.
Replaced jumper, cleaned and scoped both ends.
Loss to Ops Center 1.9 dB, within budget.
Parts and equipment
1 x LC-LC duplex OS2 jumper, 3 m
Damaged jumper discarded
Times on site (local)
Called 10:10    Light restored 10:31    Left 10:50
Charges
Minimum charge      $385.00
Technician
Accepted for customer
Crew 3
W. Carpenter
```

## helpdesk\_tickets\_Feb-Apr2026.xlsx

[Open the file](inputs/helpdesk_tickets_Feb-Apr2026.xlsx) · Excel workbook, 15 KB

**Sheet: Tickets**

| Ticket | Opened | Closed | Requester | Location | Category | Summary | Notes | Status | Assigned |
|---|---|---|---|---|---|---|---|---|---|
| HD-20393 | 2026-02-02 16:15 | 2026-02-03 16:25 | Shop foreman, Charlestown | Charlestown | Desktop | Laptop will not dock | Dock firmware. | Closed | asanders |
| HD-20394 | 2026-02-03 14:40 | 2026-02-03 15:55 | Opening agent, Hull | Hull | Printing | Cannot print boarding manifests | Cleared queue. | Closed | asanders |
| HD-20396 | 2026-02-04 09:18 | 2026-02-04 09:58 | Opening agent, Hull | Hull | Desktop | VPN client install | Installed. | Closed | asanders |
| HD-20397 | 2026-02-05 08:36 | 2026-02-05 08:48 | Shirley Jensen | Ops Center | Desktop | Laptop will not dock | Dock firmware. | Closed | wcarpenter |
| HD-20398 | 2026-02-05 08:45 | 2026-02-05 09:10 | Crew scheduling | Ops Center | Printing | Scanner not emailing | Updated address. | Closed | wcarpenter |
| HD-20402 | 2026-02-05 11:24 | 2026-02-05 14:24 | Ticket window, Long Wharf | Long Wharf | Printing | Cannot print boarding manifests | Cleared queue. | Closed | asanders |
| HD-20407 | 2026-02-05 12:50 | 2026-02-06 13:00 | Opening agent, Hull | Hull | Desktop | VPN client install | Installed. | Closed | asanders |
| HD-20412 | 2026-02-05 13:12 | 2026-02-05 16:12 | Ticket window, Hingham | Hingham | Security | CCTV playback request | Exported clip to USB. | Closed | asanders |
| HD-20413 | 2026-02-05 15:13 | 2026-02-06 15:23 | HR office | Ops Center | Accounts | Share drive access for payroll | Added to group, Shirley Jensen approved. | Closed | asanders |
| HD-20414 | 2026-02-05 15:26 | 2026-02-05 15:51 | Parts counter | Charlestown | Accounts | Leaver account closure | Disabled. | Closed | asanders |
| HD-20415 | 2026-02-05 16:29 | 2026-02-05 19:29 | Ticket window, Long Wharf | Long Wharf | Accounts | Share drive access for payroll | Added to group, Shirley Jensen approved. | Closed | asanders |
| HD-20416 | 2026-02-09 10:42 | 2026-02-09 11:57 | Opening agent, Hull | Hull | Email | Outlook keeps asking for password | Token refresh. | Closed | wcarpenter |
| HD-20417 | 2026-02-09 16:48 | 2026-02-09 19:48 | Parts counter | Charlestown | Desktop | Request second screen | Fitted. | Closed | asanders |
| HD-20418 | 2026-02-10 09:41 | 2026-02-10 10:25 | Ticket window, Hingham | Hingham | Network | Kiosk 3 says no network | Small desktop switch had been plugged in behind the kiosk for a phone charger station. Port shut itself off. Removed it and re-enabled the port. | Closed | wcarpenter |
| HD-20421 | 2026-02-11 11:02 | 2026-02-11 11:27 | Parts counter | Charlestown | Desktop | Excel file locked for editing | Closed stale session. | Closed | asanders |
| HD-20423 | 2026-02-12 11:24 | 2026-02-12 12:39 | Shop foreman, Charlestown | Charlestown | Printing | Scanner not emailing | Updated address. | Closed | asanders |
| HD-20424 | 2026-02-12 14:08 | 2026-02-13 14:18 | Opening agent, Hull | Hull | Desktop | Request second screen | Fitted. | Closed | asanders |
| HD-20425 | 2026-02-13 12:22 | 2026-02-13 13:02 | Ticket window, Long Wharf | Long Wharf | Desktop | Laptop will not dock | Dock firmware. | Closed | asanders |
| HD-20428 | 2026-02-13 12:26 | 2026-02-13 12:51 | Danielle Stevens | Quincy | Desktop | Excel file locked for editing | Closed stale session. | Closed | asanders |
| HD-20434 | 2026-02-13 16:04 | 2026-02-13 16:44 | Ticket window, Hingham | Hingham | Accounts | Share drive access for payroll | Added to group, Shirley Jensen approved. | Closed | asanders |
| HD-20435 | 2026-02-16 12:22 | 2026-02-16 13:37 | Ticket window, Hingham | Hingham | Desktop | Monitor flickering | New cable. | Closed | asanders |
| HD-20436 | 2026-02-16 13:58 | 2026-02-16 14:10 | Ticket window, Hingham | Hingham | Email | Outlook keeps asking for password | Token refresh. | Closed | asanders |
| HD-20438 | 2026-02-16 14:17 | 2026-02-16 14:29 | Danielle Stevens | Quincy | Kiosk | Card reader declined everything | Processor side. Cleared in 10 min. | Closed | asanders |
| HD-20439 | 2026-02-16 16:11 | 2026-02-17 16:21 | Opening agent, Hull | Hull | Accounts | Leaver account closure | Disabled. | Closed | asanders |
| CHG-0231 | 2026-02-17 00:55 | 2026-02-17 01:50 | wcarpenter | Ops Center | Change | FortiOS 7.4.9 on both firewalls | Window 01:00-03:00. FW2 first then FW1. No drops seen at terminals. | Closed | wcarpenter |
| HD-20440 | 2026-02-17 11:56 | 2026-02-17 14:56 | Ticket window, Hingham | Hingham | Printing | Cannot print boarding manifests | Cleared queue. | Closed | wcarpenter |
| HD-20445 | 2026-02-18 08:39 | 2026-02-18 11:39 | Parts counter | Charlestown | Kiosk | Card reader declined everything | Processor side. Cleared in 10 min. | Closed | asanders |
| HD-20446 | 2026-02-18 14:50 | 2026-02-18 17:50 | Dispatch desk | Ops Center | Email | Outlook keeps asking for password | Token refresh. | Closed | asanders |
| HD-20447 | 2026-02-20 08:09 | 2026-02-20 11:09 | Payroll | Ops Center | Printing | Receipt printer out of line | Replaced roll, reseated. | Closed | asanders |
| HD-20448 | 2026-02-20 10:49 | 2026-02-20 13:49 | Shirley Jensen | Ops Center | Desktop | Excel file locked for editing | Closed stale session. | Closed | asanders |
| HD-20449 | 2026-02-20 13:05 | 2026-02-20 13:17 | Danielle Stevens | Quincy | Accounts | New starter account, deckhand | Created per HR form. | Closed | wcarpenter |
| HD-20451 | 2026-02-22 22:52 | 2026-02-24 09:15 | Night dock lead | Hull | Network | Hull keeps dropping off | Radio link, wind and wet snow. See log. Asked South Shore Marine to come out. | Closed | wcarpenter |
| HD-20453 | 2026-02-23 10:05 | 2026-02-23 10:30 | Parts counter | Charlestown | Desktop | Excel file locked for editing | Closed stale session. | Closed | wcarpenter |
| HD-20455 | 2026-02-24 09:29 | 2026-02-24 12:29 | HR office | Ops Center | Printing | Cannot print boarding manifests | Cleared queue. | Closed | asanders |
| HD-20458 | 2026-02-25 08:41 | 2026-02-25 08:53 | Danielle Stevens | Quincy | Printing | Scanner not emailing | Updated address. | Closed | asanders |
| HD-20460 | 2026-02-25 09:47 | 2026-02-25 10:27 | Ticket window, Long Wharf | Long Wharf | Printing | Scanner not emailing | Updated address. | Closed | wcarpenter |
| HD-20461 | 2026-02-26 08:18 | 2026-02-26 08:30 | Danielle Stevens | Quincy | Desktop | Excel file locked for editing | Closed stale session. | Closed | asanders |
| HD-20463 | 2026-02-26 12:01 | 2026-02-27 12:11 | Opening agent, Hull | Hull | Accounts | Password reset | Reset, user back in. | Closed | wcarpenter |
| HD-20466 | 2026-03-02 19:58 | 2026-03-03 10:40 | wcarpenter | Ops Center | Network | Amber light on core switch, power supply | Sw 2 PSU B faulted. Supply A carried it. Swapped with stock supply 3/3 about 10:15, no interruption. Old supply DCC2622A1QF to e-waste. | Closed | wcarpenter |
| HD-20468 | 2026-03-03 11:14 | 2026-03-03 12:29 | Opening agent, Hull | Hull | Desktop | Teams sound not working | Driver. | Closed | asanders |
| HD-20470 | 2026-03-04 09:30 | 2026-03-04 09:42 | Parts counter | Charlestown | Security | CCTV playback request | Exported clip to USB. | Closed | wcarpenter |
| HD-20472 | 2026-03-04 12:27 | 2026-03-04 12:52 | Ticket window, Long Wharf | Long Wharf | Accounts | New starter account, deckhand | Created per HR form. | Closed | asanders |
| HD-20477 | 2026-03-06 06:04 | 2026-03-06 15:10 | Opening agent, Hull | Hull | Network | Nothing works at Hull, kiosks and ticket PC offline | Switch in pier shed dead. Gregory on site with our spare from Charlestown. Config loaded from nightly backup. Kiosks selling again 14:37. | Closed | wcarpenter |
| HD-20478 | 2026-03-06 12:50 | 2026-03-06 13:30 | Shirley Jensen | Ops Center | Kiosk | Schedule display shows last month | Refreshed feed. | Closed | wcarpenter |
| HD-20479 | 2026-03-06 13:33 | 2026-03-06 13:58 | Ticket window, Long Wharf | Long Wharf | Kiosk | Kiosk 2 screen frozen | Restarted kiosk. | Closed | asanders |
| HD-20480 | 2026-03-06 16:36 | 2026-03-06 16:48 | Danielle Stevens | Quincy | Desktop | Excel file locked for editing | Closed stale session. | Closed | wcarpenter |
| HD-20486 | 2026-03-09 09:45 | 2026-03-09 10:25 | Ticket window, Long Wharf | Long Wharf | Email | Outlook keeps asking for password | Token refresh. | Closed | asanders |
| HD-20487 | 2026-03-09 12:56 | 2026-03-09 13:36 | Ticket window, Long Wharf | Long Wharf | Accounts | Password reset | Reset, user back in. | Closed | asanders |
| HD-20489 | 2026-03-09 14:17 | 2026-03-10 14:27 | Parts counter | Charlestown | Desktop | Excel file locked for editing | Closed stale session. | Closed | asanders |
| HD-20494 | 2026-03-09 14:55 | 2026-03-09 15:20 | Danielle Stevens | Quincy | Accounts | New starter account, deckhand | Created per HR form. | Closed | asanders |
| HD-20495 | 2026-03-10 08:09 | 2026-03-10 08:49 | Ticket window, Long Wharf | Long Wharf | Accounts | Leaver account closure | Disabled. | Closed | asanders |
| HD-20502 | 2026-03-10 15:51 | 2026-03-11 16:01 | Opening agent, Hull | Hull | Printing | Scanner not emailing | Updated address. | Closed | asanders |
| HD-20503 | 2026-03-11 07:22 | 2026-03-11 09:05 | Ticket window, Hingham | Hingham | Network | Lost everything for a few minutes | Router crashed and restarted. Crashinfo saved to the share. Known defect per supplier, no action unless it repeats. | Closed | wcarpenter |
| HD-20506 | 2026-03-11 09:36 | 2026-03-11 10:01 | Opening agent, Hull | Hull | Desktop | Monitor flickering | New cable. | Closed | asanders |
| HD-20507 | 2026-03-12 09:24 | 2026-03-12 12:24 | Payroll | Ops Center | Accounts | Password reset | Reset, user back in. | Closed | asanders |
| HD-20509 | 2026-03-12 11:36 | 2026-03-12 12:02 | asanders | Charlestown | Network | Box from Back Bay Systems delivered to Charlestown | Cisco 9200L, S/N JAE30061QDX. Put it on the spares shelf in the cage, still sealed. William said he would tag it. | Closed | asanders |
| HD-20511 | 2026-03-12 15:43 | 2026-03-12 15:55 | Shop foreman, Charlestown | Charlestown | Email | Outlook keeps asking for password | Token refresh. | Closed | asanders |
| HD-20513 | 2026-03-13 09:49 | 2026-03-13 10:14 | Ticket window, Hingham | Hingham | Phones | Phone extension move | Moved to new desk. | Closed | wcarpenter |
| HD-20517 | 2026-03-13 10:44 | 2026-03-16 08:20 | asanders | Ops Center | Network | Firewall alarm, FW1 | FW1 in conserve mode, FW2 took over. VPN users stayed on. Rebooted FW1, failed back Monday 08:00. | Closed | wcarpenter |

… (60 more rows in the original file)

## network\_overview\_rev7.pdf

[Open the file](inputs/network_overview_rev7.pdf) · PDF, 39 KB

```
Fort Point Harbor Lines - network overview
Drawn W. Carpenter, rev 7, 12/2025. Circuits by Shawmut Fiber Networks
OPERATIONS CENTER, Atlantic Ave
LONG WHARF
HINGHAM
HULL
QUINCY
CHARLESTOWN maintenance base (not a passenger terminal)
Dark fiber
Te1/1/1
SFN-EL-104409
SFN-EL-104417
SFN-EL-104431
5 GHz
radio
LTE backup tunnel HNG-LTE
to OPS-FW (dotted line)
Notes
1. Hull has no circuit of its own. It reaches Ops
    through the radio and the Hingham circuit.
2. LTE tunnel carries 10.30.0.0/24 (Hingham) only.
    10.31.0.0/24 (Hull) is not routed over it.
3. Radios drop their Ethernet port when the path
    or the far-end Ethernet port is lost.
4. NMS polls every 5 minutes. Syslog box clock and
    stamps are UTC.
OPS-FW1 / OPS-FW2
FortiGate 100F (HA)
Internet
(separate provider)
OPS-CORE1
C9300-48P x2
OPS-RTR1
ISR4331 WAN
OPS-VH1: NMS (VM)
OPS-LOG1: syslog
LW-SW1
C9200L-24P
LW-AP1
kiosks, tickets
HNG-RTR1
(LTE modem)
HNG-SW1
HNG-RAD-A
Gi1/0/24
HUL-RAD-B
HUL-SW1
no UPS
HUL-AP1
kiosks
QCY-RTR1
QCY-SW1
QCY-UPS1
router+switch
QCY-AP1, kiosks
(wall power)
CNY-RTR1
CNY-SW1
```

## nms\_alert\_history\_Feb-Apr2026.csv

[Open the file](inputs/nms_alert_history_Feb-Apr2026.csv) · CSV table, 16 KB

| alert\_id | raised\_at | cleared\_at | device | ip | severity | check | message | duration |
|---|---|---|---|---|---|---|---|---|
| 88121 | 2026-02-02 07:03:38 | 2026-02-02 07:23:38 | OPS-FW1 | 10.20.0.5 | warning | MEM | Memory utilization 88% &gt; 80% | 0:20:00 |
| 88122 | 2026-02-04 02:15:59 | 2026-02-04 03:00:59 | QCY-RTR1 | 10.50.0.1 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88125 | 2026-02-04 02:16:03 | 2026-02-04 03:01:03 | QCY-SW1 | 10.50.0.2 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88128 | 2026-02-04 02:16:07 | 2026-02-04 03:01:07 | QCY-AP1 | 10.50.0.11 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88129 | 2026-02-07 10:56:36 | 2026-02-07 11:16:36 | OPS-CORE1 | 10.20.0.2 | warning | CPU | CPU utilization 97% &gt; 80% | 0:20:00 |
| 88130 | 2026-02-11 10:07:46 | 2026-02-11 10:22:46 | OPS-RTR1 | 10.20.0.1 | warning | CPU | CPU utilization 92% &gt; 80% | 0:15:00 |
| 88132 | 2026-02-11 11:38:46 | 2026-02-11 11:53:46 | OPS-FW1 | 10.20.0.5 | warning | MEM | Memory utilization 88% &gt; 80% | 0:15:00 |
| 88134 | 2026-02-13 11:52:29 | 2026-02-13 11:57:29 | OPS-FW1 | 10.20.0.5 | warning | MEM | Memory utilization 90% &gt; 80% | 0:05:00 |
| 88137 | 2026-02-16 08:48:42 | 2026-02-16 08:53:42 | OPS-RTR1 | 10.20.0.1 | warning | MEM | Memory utilization 86% &gt; 80% | 0:05:00 |
| 88140 | 2026-02-17 01:15:15 | 2026-02-17 01:20:15 | OPS-FW2 | 10.20.0.6 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88142 | 2026-02-17 01:20:15 |   | OPS-FW2 | 10.20.0.6 | warning | UPTIME | Device rebooted - sysUpTime lower than last poll |   |
| 88143 | 2026-02-17 01:35:11 | 2026-02-17 01:45:11 | OPS-FW1 | 10.20.0.5 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88145 | 2026-02-17 01:45:11 |   | OPS-FW1 | 10.20.0.5 | warning | UPTIME | Device rebooted - sysUpTime lower than last poll |   |
| 88147 | 2026-02-22 22:35:47 | 2026-02-22 22:40:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88149 | 2026-02-22 22:35:51 | 2026-02-22 22:40:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88150 | 2026-02-22 22:35:55 | 2026-02-22 22:40:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88153 | 2026-02-22 22:45:47 | 2026-02-22 23:00:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88154 | 2026-02-22 22:45:51 | 2026-02-22 23:00:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88156 | 2026-02-22 22:45:55 | 2026-02-22 23:00:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88158 | 2026-02-23 00:20:47 | 2026-02-23 00:45:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88160 | 2026-02-23 00:20:51 | 2026-02-23 00:45:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88163 | 2026-02-23 00:20:55 | 2026-02-23 00:45:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88165 | 2026-02-23 02:05:47 | 2026-02-23 02:15:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88167 | 2026-02-23 02:05:51 | 2026-02-23 02:15:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88169 | 2026-02-23 02:05:55 | 2026-02-23 02:15:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88172 | 2026-02-23 02:30:47 | 2026-02-23 03:20:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:50:00 |
| 88175 | 2026-02-23 02:30:51 | 2026-02-23 03:20:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:50:00 |
| 88177 | 2026-02-23 02:30:55 | 2026-02-23 03:20:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:50:00 |
| 88178 | 2026-02-23 03:30:47 | 2026-02-23 03:35:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88180 | 2026-02-23 03:30:51 | 2026-02-23 03:35:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88181 | 2026-02-23 03:30:55 | 2026-02-23 03:35:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88183 | 2026-02-23 06:40:47 | 2026-02-23 06:55:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88186 | 2026-02-23 06:40:51 | 2026-02-23 06:55:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88187 | 2026-02-23 06:40:55 | 2026-02-23 06:55:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:15:00 |
| 88190 | 2026-02-23 07:00:47 | 2026-02-23 07:25:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88193 | 2026-02-23 07:00:51 | 2026-02-23 07:25:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88194 | 2026-02-23 07:00:55 | 2026-02-23 07:25:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:25:00 |
| 88197 | 2026-02-23 09:15:47 | 2026-02-23 09:20:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88199 | 2026-02-23 09:15:51 | 2026-02-23 09:20:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88201 | 2026-02-23 09:15:55 | 2026-02-23 09:20:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88204 | 2026-02-23 11:10:47 | 2026-02-23 11:15:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88207 | 2026-02-23 11:10:51 | 2026-02-23 11:15:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88210 | 2026-02-23 11:10:55 | 2026-02-23 11:15:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:05:00 |
| 88213 | 2026-02-23 16:33:05 | 2026-02-23 16:53:05 | OPS-RTR1 | 10.20.0.1 | warning | CPU | CPU utilization 92% &gt; 80% | 0:20:00 |
| 88214 | 2026-02-25 06:51:27 | 2026-02-25 06:56:27 | HNG-RTR1 | 10.30.0.1 | warning | PORT | Interface error rate &gt; 0.1% on Gi1/0/18 | 0:05:00 |
| 88215 | 2026-02-26 10:25:47 | 2026-02-26 11:10:47 | HUL-RAD-B | 10.31.0.8 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88217 | 2026-02-26 10:25:51 | 2026-02-26 11:10:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88219 | 2026-02-26 10:25:55 | 2026-02-26 11:10:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 0:45:00 |
| 88222 | 2026-02-26 11:10:47 |   | HUL-RAD-B | 10.31.0.8 | warning | UPTIME | Device rebooted - sysUpTime lower than last poll |   |
| 88225 | 2026-02-27 10:20:40 | 2026-02-27 10:25:40 | OPS-RTR1 | 10.20.0.1 | warning | MEM | Memory utilization 81% &gt; 80% | 0:05:00 |
| 88226 | 2026-03-06 05:55:51 | 2026-03-06 14:40:51 | HUL-SW1 | 10.31.0.2 | critical | ICMP | Device down - no response to ping | 8:45:00 |
| 88228 | 2026-03-06 05:55:55 | 2026-03-06 14:40:55 | HUL-AP1 | 10.31.0.11 | critical | ICMP | Device down - no response to ping | 8:45:00 |
| 88231 | 2026-03-06 14:40:51 |   | HUL-SW1 | 10.31.0.2 | warning | UPTIME | Device rebooted - sysUpTime lower than last poll |   |
| 88234 | 2026-03-06 14:40:55 |   | HUL-AP1 | 10.31.0.11 | warning | UPTIME | Device rebooted - sysUpTime lower than last poll |   |
| 88235 | 2026-03-11 07:20:27 | 2026-03-11 07:30:27 | HNG-RTR1 | 10.30.0.1 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88236 | 2026-03-11 07:20:31 | 2026-03-11 07:30:31 | HNG-SW1 | 10.30.0.2 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88239 | 2026-03-11 07:20:35 | 2026-03-11 07:30:35 | HNG-RAD-A | 10.30.0.8 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88242 | 2026-03-11 07:20:39 | 2026-03-11 07:30:39 | HNG-AP1 | 10.30.0.11 | critical | ICMP | Device down - no response to ping | 0:10:00 |
| 88245 | 2026-03-11 07:20:43 | 2026-03-11 07:30:43 | HNG-AP2 | 10.30.0.12 | critical | ICMP | Device down - no response to ping | 0:10:00 |

… (78 more rows in the original file)

## nms\_sysuptime\_4h\_Feb-Apr2026.csv

[Open the file](inputs/nms_sysuptime_4h_Feb-Apr2026.csv) · CSV table, 424 KB

| polled\_at | device | sysUpTime\_timeticks | status |
|---|---|---|---|
| 2026-02-01 00:00:03 | OPS-CORE1 | 3893797600 | ok |
| 2026-02-01 00:00:07 | OPS-RTR1 | 2004347700 | ok |
| 2026-02-01 00:00:11 | OPS-FW1 | 1675975100 | ok |
| 2026-02-01 00:00:15 | OPS-FW2 | 1676089500 | ok |
| 2026-02-01 00:00:19 | LW-SW1 | 1433634700 | ok |
| 2026-02-01 00:00:23 | LW-AP1 | 1433618300 | ok |
| 2026-02-01 00:00:27 | HNG-RTR1 | 1053977400 | ok |
| 2026-02-01 00:00:31 | HNG-SW1 | 1425287100 | ok |
| 2026-02-01 00:00:35 | HNG-RAD-A | 2320443500 | ok |
| 2026-02-01 00:00:39 | HNG-AP1 | 1425273900 | ok |
| 2026-02-01 00:00:43 | HNG-AP2 | 1425274300 | ok |
| 2026-02-01 00:00:47 | HUL-RAD-B | 2319814700 | ok |
| 2026-02-01 00:00:51 | HUL-SW1 | 1416531900 | ok |
| 2026-02-01 00:00:55 | HUL-AP1 | 1416515500 | ok |
| 2026-02-01 00:00:59 | QCY-RTR1 | 1071307500 | ok |
| 2026-02-01 00:01:03 | QCY-SW1 | 1416125800 | ok |
| 2026-02-01 00:01:07 | QCY-AP1 | 1416108700 | ok |
| 2026-02-01 00:01:11 | CNY-RTR1 | 1070873300 | ok |
| 2026-02-01 00:01:15 | CNY-SW1 | 693842400 | ok |
| 2026-02-01 04:00:03 | OPS-CORE1 | 3895237600 | ok |
| 2026-02-01 04:00:07 | OPS-RTR1 | 2005787700 | ok |
| 2026-02-01 04:00:11 | OPS-FW1 | 1677415100 | ok |
| 2026-02-01 04:00:15 | OPS-FW2 | 1677529500 | ok |
| 2026-02-01 04:00:19 | LW-SW1 | 1435074700 | ok |
| 2026-02-01 04:00:23 | LW-AP1 | 1435058300 | ok |
| 2026-02-01 04:00:27 | HNG-RTR1 | 1055417400 | ok |
| 2026-02-01 04:00:31 | HNG-SW1 | 1426727100 | ok |
| 2026-02-01 04:00:35 | HNG-RAD-A | 2321883500 | ok |
| 2026-02-01 04:00:39 | HNG-AP1 | 1426713900 | ok |
| 2026-02-01 04:00:43 | HNG-AP2 | 1426714300 | ok |
| 2026-02-01 04:00:47 | HUL-RAD-B | 2321254700 | ok |
| 2026-02-01 04:00:51 | HUL-SW1 | 1417971900 | ok |
| 2026-02-01 04:00:55 | HUL-AP1 | 1417955500 | ok |
| 2026-02-01 04:00:59 | QCY-RTR1 | 1072747500 | ok |
| 2026-02-01 04:01:03 | QCY-SW1 | 1417565800 | ok |
| 2026-02-01 04:01:07 | QCY-AP1 | 1417548700 | ok |
| 2026-02-01 04:01:11 | CNY-RTR1 | 1072313300 | ok |
| 2026-02-01 04:01:15 | CNY-SW1 | 695282400 | ok |
| 2026-02-01 08:00:03 | OPS-CORE1 | 3896677600 | ok |
| 2026-02-01 08:00:07 | OPS-RTR1 | 2007227700 | ok |
| 2026-02-01 08:00:11 | OPS-FW1 | 1678855100 | ok |
| 2026-02-01 08:00:15 | OPS-FW2 | 1678969500 | ok |
| 2026-02-01 08:00:19 | LW-SW1 | 1436514700 | ok |
| 2026-02-01 08:00:23 | LW-AP1 | 1436498300 | ok |
| 2026-02-01 08:00:27 | HNG-RTR1 | 1056857400 | ok |
| 2026-02-01 08:00:31 | HNG-SW1 | 1428167100 | ok |
| 2026-02-01 08:00:35 | HNG-RAD-A | 2323323500 | ok |
| 2026-02-01 08:00:39 | HNG-AP1 | 1428153900 | ok |
| 2026-02-01 08:00:43 | HNG-AP2 | 1428154300 | ok |
| 2026-02-01 08:00:47 | HUL-RAD-B | 2322694700 | ok |
| 2026-02-01 08:00:51 | HUL-SW1 | 1419411900 | ok |
| 2026-02-01 08:00:55 | HUL-AP1 | 1419395500 | ok |
| 2026-02-01 08:00:59 | QCY-RTR1 | 1074187500 | ok |
| 2026-02-01 08:01:03 | QCY-SW1 | 1419005800 | ok |
| 2026-02-01 08:01:07 | QCY-AP1 | 1418988700 | ok |
| 2026-02-01 08:01:11 | CNY-RTR1 | 1073753300 | ok |
| 2026-02-01 08:01:15 | CNY-SW1 | 696722400 | ok |
| 2026-02-01 12:00:03 | OPS-CORE1 | 3898117600 | ok |
| 2026-02-01 12:00:07 | OPS-RTR1 | 2008667700 | ok |

… (10,049 more rows in the original file)

## wcarpenter\_network\_folder.mbox

[Open the file](inputs/wcarpenter_network_folder.mbox) · MBOX file, 18 KB

```
From carmstrong@shawmutfiber.net Mon Jan 26 15:12:00 2026
From: Christine Armstrong <carmstrong@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Planned work, circuit SFN-EL-104417 (Quincy)
Date: Mon, 26 Jan 2026 10:12:00 -0500
Message-ID: <20260000.1769440320@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

William,

We will be moving circuit SFN-EL-104417 (Quincy terminal) to a new card. Window is Wednesday February 4, 06:00 to 10:00 UTC. Expect one interruption of up to 60 minutes inside that window.

Christine Armstrong
Service Manager, Shawmut Fiber Networks

From wcarpenter@fortpointharborlines.com Tue Jan 27 14:30:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Planned maintenance notice - Quincy, Feb 4
Date: Tue, 27 Jan 2026 09:30:00 -0500
Message-ID: <20260037.1769524200@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Notice under Exhibit F of planned maintenance:
Terminal: Quincy
Date: Wednesday February 4
Window: 01:00 to 05:00
Work: carrier moving our circuit to a new card

William

From dburke@baycommunitiestransit.org Tue Jan 27 16:02:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Planned maintenance notice - Quincy, Feb 4
Date: Tue, 27 Jan 2026 11:02:00 -0500
Message-ID: <20260074.1769529720@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Received today, thank you.

Denise Burke
Contract Compliance, Bay Communities Transit Authority

From wcarpenter@fortpointharborlines.com Thu Feb 05 19:20:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Planned maintenance notice - Feb 17
Date: Thu, 05 Feb 2026 14:20:00 -0500
Message-ID: <20260111.1770319200@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Notice under Exhibit F of planned maintenance:
Terminals: all four
Date: Tuesday February 17
Window: 01:00 to 03:00
Work: firewall software, one unit at a time. We do not expect any interruption.

William

From dburke@baycommunitiestransit.org Thu Feb 05 20:41:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Planned maintenance notice - Feb 17
Date: Thu, 05 Feb 2026 15:41:00 -0500
Message-ID: <20260148.1770324060@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Received today.

Denise

From ybutler@backbaysystems.com Thu Feb 12 14:00:00 2026
From: Yolanda Butler <ybutler@backbaysystems.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Support contract renewal
Date: Thu, 12 Feb 2026 09:00:00 -0500
Message-ID: <20260185.1770904800@backbaysystems.com>
Content-Type: text/plain; charset=us-ascii

William,

Your switch and router support runs to September 30. I will send the renewal quote in July. Nothing to do now.

Yolanda

From wcarpenter@fortpointharborlines.com Tue Feb 24 13:50:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Gregory Olson <golson@southshoremarinecomms.com>
Subject: Hull radio
Date: Tue, 24 Feb 2026 08:50:00 -0500
Message-ID: <20260222.1771941000@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Gregory,

Hull was in and out from Sunday night to Monday lunchtime with the snow. RSL on the B end is 9 dB under where you left it. Can you get out there this week?

William

From golson@southshoremarinecomms.com Tue Feb 24 17:15:00 2026
From: Gregory Olson <golson@southshoremarinecomms.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Hull radio
Date: Tue, 24 Feb 2026 12:15:00 -0500
Message-ID: <20260259.1771953300@southshoremarinecomms.com>
Content-Type: text/plain; charset=us-ascii

Thursday morning, about 10. I will need it down for most of an hour while I swing the dish.

Gregory Olson
South Shore Marine Communications

From wcarpenter@fortpointharborlines.com Wed Feb 25 21:05:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Hull tomorrow
Date: Wed, 25 Feb 2026 16:05:00 -0500
Message-ID: <20260296.1772053500@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Our radio contractor will have Hull down for up to an hour tomorrow (Thursday 2/26) between 10:00 and 12:00 to realign the dish.

William

From dburke@baycommunitiestransit.org Wed Feb 25 21:40:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Hull tomorrow
Date: Wed, 25 Feb 2026 16:40:00 -0500
Message-ID: <20260333.1772055600@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Thanks for letting us know. Received today.

Denise

From wcarpenter@fortpointharborlines.com Fri Mar 06 13:22:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Yolanda Butler <ybutler@backbaysystems.com>
Subject: Dead 9200L at Hull, need RMA
Date: Fri, 06 Mar 2026 08:22:00 -0500
Message-ID: <20260370.1772803320@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Yolanda,

C9200L-24P-4G, S/N JAE2533110F, no lights on either supply. Under contract. Please ship a replacement to Charlestown, I will get Hull going with something else meanwhile.

William

From ybutler@backbaysystems.com Fri Mar 06 16:48:00 2026
From: Yolanda Butler <ybutler@backbaysystems.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Dead 9200L at Hull, need RMA
Date: Fri, 06 Mar 2026 11:48:00 -0500
Message-ID: <20260407.1772815680@backbaysystems.com>
Content-Type: text/plain; charset=us-ascii

William,

RMA 80441726 approved. Replacement ships from the depot next week, I will send the tracking. Please return the failed unit with the RMA number on the carton.

Yolanda Butler
Back Bay Systems

From returns@backbaysystems.com Thu Mar 12 15:31:00 2026
From: Back Bay Systems Returns <returns@backbaysystems.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Delivered: RMA 80441726
Date: Thu, 12 Mar 2026 11:31:00 -0400
Message-ID: <20260444.1773329460@backbaysystems.com>
Content-Type: text/plain; charset=us-ascii

Delivered Mar 12 2026 11:24, Charlestown receiving, signed A SANDERS
1 x C9200L-24P-4G   S/N JAE30061QDX

Defective unit due back: 1 x C9200L-24P-4G   S/N JAE2533110F
Return within 30 days of delivery.

From wcarpenter@fortpointharborlines.com Fri Mar 13 17:15:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Planned maintenance notice - Long Wharf, Mar 24
Date: Fri, 13 Mar 2026 13:15:00 -0400
Message-ID: <20260481.1773422100@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Notice under Exhibit F of planned maintenance:
Terminal: Long Wharf
Date: Tuesday March 24
Window: 01:00 to 03:00
Work: switch software upgrade, one interruption of about 10 minutes

William

From dburke@baycommunitiestransit.org Fri Mar 13 18:02:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Planned maintenance notice - Long Wharf, Mar 24
Date: Fri, 13 Mar 2026 14:02:00 -0400
Message-ID: <20260518.1773424920@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Received today.

Denise

From wcarpenter@fortpointharborlines.com Thu Mar 19 15:52:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Lori Friedman <lfriedman@fortpointharborlines.com>
Subject: Core switch
Date: Thu, 19 Mar 2026 11:52:00 -0400
Message-ID: <20260555.1773935520@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Lori,

The core rebooted on its own at 11:25 this morning. NMS caught it. Nobody called, so we got away with it, but I would like to replace member 1 before the summer schedule. About $9,800.

William

From lfriedman@fortpointharborlines.com Thu Mar 19 18:10:00 2026
From: Lori Friedman <lfriedman@fortpointharborlines.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Core switch
Date: Thu, 19 Mar 2026 14:10:00 -0400
Message-ID: <20260592.1773943800@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Put it in the log and a ticket with the quote. I will look at it with the July budget.

Lori

From asanders@fortpointharborlines.com Wed Mar 25 12:15:00 2026
From: Alejandra Sanders <asanders@fortpointharborlines.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Kiosk image
Date: Wed, 25 Mar 2026 08:15:00 -0400
Message-ID: <20260629.1774440900@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Kiosk vendor wants to push the new image to Long Wharf next month. OK with you if they do it in the daytime?

Alejandra

From wcarpenter@fortpointharborlines.com Wed Mar 25 13:02:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Alejandra Sanders <asanders@fortpointharborlines.com>
Subject: RE: Kiosk image
Date: Wed, 25 Mar 2026 09:02:00 -0400
Message-ID: <20260666.1774443720@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Fine, any weekday after ten.

William

From noc@shawmutfiber.net Mon Mar 30 15:05:00 2026
From: Shawmut Fiber NOC <noc@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Closed: ticket 771302, SFN-EL-104431
Date: Mon, 30 Mar 2026 11:05:00 -0400
Message-ID: <20260703.1774883100@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

Circuit: SFN-EL-104431 (Charlestown Navy Yard)
Start: 2026-03-30 13:11 UTC
End: 2026-03-30 14:05 UTC
Cause: patch panel disturbed during work in our Charlestown hut. Reseated.

From wcarpenter@fortpointharborlines.com Tue Mar 31 15:40:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Yolanda Butler <ybutler@backbaysystems.com>
Subject: UPS battery
Date: Tue, 31 Mar 2026 11:40:00 -0400
Message-ID: <20260740.1774971600@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Do you still do APC batteries? Need an RBC133 for Quincy. Failed its self test this morning.

William

From ybutler@backbaysystems.com Tue Mar 31 17:22:00 2026
From: Yolanda Butler <ybutler@backbaysystems.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: UPS battery
Date: Tue, 31 Mar 2026 13:22:00 -0400
Message-ID: <20260777.1774977720@backbaysystems.com>
Content-Type: text/plain; charset=us-ascii

Not any more. Beacon Power Services in Braintree will fit one for you.

Yolanda

From wcarpenter@fortpointharborlines.com Thu Apr 02 14:18:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Planned maintenance notice - Hingham and Hull, Apr 14
Date: Thu, 02 Apr 2026 10:18:00 -0400
Message-ID: <20260814.1775139480@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Notice under Exhibit F of planned maintenance:
Terminals: Hingham and Hull
Date: Tuesday April 14
Window: 01:00 to 03:00
Work: switch software upgrade at Hingham, one interruption of about 10 minutes. Hull is fed through Hingham so it drops too.

William

From dburke@baycommunitiestransit.org Thu Apr 02 15:30:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Planned maintenance notice - Hingham and Hull, Apr 14
Date: Thu, 02 Apr 2026 11:30:00 -0400
Message-ID: <20260851.1775143800@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Received today.

Denise

From carmstrong@shawmutfiber.net Mon Apr 06 14:05:00 2026
From: Christine Armstrong <carmstrong@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Reason for outage: ticket 772018, SFN-EL-104417
Date: Mon, 06 Apr 2026 10:05:00 -0400
Message-ID: <20260888.1775484300@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

William,

Circuit: SFN-EL-104417 (Quincy terminal)
Start: 2026-04-03 18:01 UTC
End: 2026-04-03 18:48 UTC

We ran tests on the circuit after it restored and found no fault. It cleared without any action on our side. The most likely cause is loss of power to the equipment at your premises. No credit is due and the ticket is closed.

Christine Armstrong

From wcarpenter@fortpointharborlines.com Mon Apr 06 15:20:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Christine Armstrong <carmstrong@shawmutfiber.net>
Subject: RE: Reason for outage: ticket 772018, SFN-EL-104417
Date: Mon, 06 Apr 2026 11:20:00 -0400
Message-ID: <20260925.1775488800@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

That fits. I just pulled the UPS log and it went on battery at 14:02 that day. Fine to close.

William

From wcarpenter@fortpointharborlines.com Mon Apr 06 15:34:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Quincy, April 3
Date: Mon, 06 Apr 2026 11:34:00 -0400
Message-ID: <20260962.1775489640@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

The Quincy outage on Friday afternoon (about 14:00 to 14:50) was utility power at the terminal. The carrier says so and our UPS log has it on battery at 14:02. That is your building, so it should be excluded under F-4(b).

William

From dburke@baycommunitiestransit.org Tue Apr 07 13:12:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Quincy, April 3
Date: Tue, 07 Apr 2026 09:12:00 -0400
Message-ID: <20260999.1775567520@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Noted. Please put it in the quarterly record with whatever supports it and I will review it then.

Denise

From noc@shawmutfiber.net Thu Apr 09 12:00:00 2026
From: Shawmut Fiber NOC <noc@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Customer notice: network event NE-26-0417
Date: Thu, 09 Apr 2026 08:00:00 -0400
Message-ID: <20261036.1775736000@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

This notice goes to all customers with a circuit on the equipment below.

Event: unplanned restart of aggregation router BRT-AGG-02, Braintree
Start: 2026-04-03 17:59 UTC
End: 2026-04-03 18:50 UTC, individual circuits restored between 18:44 and 18:50
Cause: line card failure. The card was replaced on April 7.

Circuits affected:
SFN-EL-103877   SFN-EL-103902   SFN-EL-104055
SFN-EL-104386   SFN-EL-104417   SFN-EL-104420
SFN-EL-105113   SFN-IA-220754   SFN-IA-220761

Shawmut Fiber NOC

From noc@shawmutfiber.net Sun Apr 12 04:20:00 2026
From: Shawmut Fiber NOC <noc@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Closed: ticket 772644, SFN-EL-104417
Date: Sun, 12 Apr 2026 00:20:00 -0400
Message-ID: <20261073.1775967600@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

Circuit: SFN-EL-104417 (Quincy terminal)
Start: 2026-04-12 01:57 UTC
End: 2026-04-12 02:39 UTC
Cause: failed optic at Quincy hut. Optic replaced.

From wcarpenter@fortpointharborlines.com Mon Apr 13 20:22:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Denise Burke <dburke@baycommunitiestransit.org>
Subject: Planned maintenance notice - Apr 21
Date: Mon, 13 Apr 2026 16:22:00 -0400
Message-ID: <20261110.1776111720@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Denise,

Notice under Exhibit F of planned maintenance:
Terminals: Hingham, Hull and Quincy
Date: Tuesday April 21
Window: 00:30 to 02:30
Work: WAN router software and a second fiber module at the Ops Center, up to 60 minutes

William

From dburke@baycommunitiestransit.org Mon Apr 13 20:45:00 2026
From: Denise Burke <dburke@baycommunitiestransit.org>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: RE: Planned maintenance notice - Apr 21
Date: Mon, 13 Apr 2026 16:45:00 -0400
Message-ID: <20261147.1776113100@baycommunitiestransit.org>
Content-Type: text/plain; charset=us-ascii

Received today.

Denise

From returns@backbaysystems.com Fri Apr 17 13:00:00 2026
From: Back Bay Systems Returns <returns@backbaysystems.com>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Second reminder: RMA 80441726
Date: Fri, 17 Apr 2026 09:00:00 -0400
Message-ID: <20261184.1776430800@backbaysystems.com>
Content-Type: text/plain; charset=us-ascii

We have not received the defective unit, S/N JAE2533110F. If it does not reach us by May 22 2026 we will invoice the list price of $3,140.00.

From wcarpenter@fortpointharborlines.com Wed Apr 22 21:10:00 2026
From: William Carpenter <wcarpenter@fortpointharborlines.com>
To: Lori Friedman <lfriedman@fortpointharborlines.com>
Subject: Handover
Date: Wed, 22 Apr 2026 17:10:00 -0400
Message-ID: <20261221.1776892200@fortpointharborlines.com>
Content-Type: text/plain; charset=us-ascii

Lori,

Things you will want:
- Passwords are in the vault, Alejandra has access.
- Nightly config backups run at 04:40 and go to the share.
- All the 9200Ls except Quincy are on 17.12.04 now. Quincy is next.
- The log is behind. I have not touched it since the Long Wharf upgrade. Everything is in syslog and the tickets if anyone asks.
- Core switch still needs replacing, see my ticket.

Friday is my last day.

William

From noc@shawmutfiber.net Tue Apr 28 13:40:00 2026
From: Shawmut Fiber NOC <noc@shawmutfiber.net>
To: William Carpenter <wcarpenter@fortpointharborlines.com>
Subject: Reason for outage: ticket 773390, SFN-EL-104409
Date: Tue, 28 Apr 2026 09:40:00 -0400
Message-ID: <20261258.1777383600@shawmutfiber.net>
Content-Type: text/plain; charset=us-ascii

Circuit: SFN-EL-104409 (Hingham terminal)
Start: 2026-04-27 17:01 UTC
End: 2026-04-27 21:46 UTC
Cause: fiber cut by a paving contractor, Route 3A, Weymouth. Spliced.
```
