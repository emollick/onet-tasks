# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NAL-2026-W06\_closed.xlsx

[Open the file](inputs/NAL-2026-W06_closed.xlsx) · Excel workbook, 10 KB

**Sheet: Log**

| Network Activity Log 2026-W06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monday 2 February to Sunday 8 February 2026. Closed 2026-02-09, M. Jenkins |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry | Start (Pacific) | End (Pacific) | Duration | Site | Device or circuit | What happened | Type | Planned? | Planned min in week | Unplanned min in week | Also affected | Reference | Evidence (file, message no.) | Time basis |
| W06-001 | 2026-02-02 10:41 | 2026-02-02 10:41 |   | LAX | lax-as-03 | Configuration session by wjohnson from 10.10.9.40 | Configuration | No change found |   |   |   |   | log-a 054102 | Recorded |
| W06-002 | 2026-02-03 16:07 | 2026-02-03 16:08 | 0:00:28 | Ontario | ont-ds-1 to ont-as-1 | Uplink dropped once and came back | Interruption | Unplanned |   | 0.5 | ont-as-1 |   | log-a, ont-ds-1 051377 and 051381 | Recorded |
| W06-003 | 2026-02-03 22:08 | 2026-02-03 22:08 |   | LAX | lax-as-01 | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2603 | log-a 027655 | Recorded |
| W06-004 | 2026-02-03 22:31 | 2026-02-03 22:31 |   | LAX | lax-as-02 | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2603 | log-a 045390 | Recorded |
| W06-005 | 2026-02-04 07:55 | 2026-02-04 07:55 | 0:00:23 | Vernon | vrn-as-2 | 3 failed sign-ins, user mjenkins, from 10.20.9.50 | Sign-in |   |   |   |   |   | log-a 046102 to 046104 | Recorded |
| W06-006 | 2026-02-04 14:08 | 2026-02-04 14:34 | 0:26:28 | Long Beach | AFN/EVPL/004436 on lgb-wan-1 | Circuit down, whole site cut off. Carrier says splice work nearby | Interruption | Unplanned |   | 26.5 | lgb-wan-1, lgb-as-1, TG-LGB-01 | Carrier ticket AFN-558120 | log-a, lax-wan-1 044118 and 044121 | Recorded. Start from the hub routers losing the site |
| W06-007 | 2026-02-05 01:22 | 2026-02-05 02:05 | 0:43:14 | LAX | lax-wan-2 | Router down for fan tray. Primary carried all traffic | Redundancy lost | Planned |   |   | none | CHG-2605, NMS 883702 | log-a, lax-core-2 076911 and 076925 | Recorded |
| W06-008 | 2026-02-06 10:19 | 2026-02-06 10:19 |   | Ontario | ont-as-1 | Configuration session by wjohnson from 10.10.9.40 | Configuration | Planned |   |   |   | CHG-2607 | log-a 052214 | Recorded |
| W06-009 | 2026-02-07 06:12 | 2026-02-07 06:31 | 0:18:35 | Vernon | vrn-as-1 Gi1/0/8 | Gateway port down, unit moved to new bracket | Interruption | Unplanned |   | 18.6 | TG-VRN-02 |   | log-a 044902 and 044910 | Recorded |
| W06-010 | 2026-02-08 21:10 | 2026-02-08 21:10 |   | LAX | lax-as-04 | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2608 | log-a 081658 | Recorded |
| W06-011 | 2026-02-08 23:50 | Open at close |   | Long Beach | AFN/EVPL/004436 on lgb-wan-1 | Site not answering. Carried to W07 | Interruption | Unplanned |   | 9.5 | lgb-wan-1, lgb-as-1, TG-LGB-01 | NMS 884108 | NMS 884108 | From NMS alert |

**Sheet: Logging interruptions**

| Periods when logging was interrupted |   |   |   |   |
|---|---|---|---|---|
| Source | Start (Pacific) | End (Pacific) | What was not recorded | How filled |
| none this week |   |   |   |   |

**Sheet: Cold rooms**

| Cold room readings missing from the historian |   |   |   |   |   |
|---|---|---|---|---|---|
| Gateway | Cold room | First missing reading | Last missing reading | Readings missing | Log entry |
| TG-LGB-01 | Commissary walk-in | 2026-02-04 14:09 | 2026-02-04 14:24 | 16 | W06-006 |
| TG-VRN-02 | Produce cooler | 2026-02-07 06:13 | 2026-02-07 06:32 | 20 | W06-009 |
| TG-LGB-01 | Commissary walk-in | 2026-02-08 23:51 | open at close |   | W06-011 |

**Sheet: NMS alerts**

| NMS alerts accounted for (Node Down, Node Rebooted, Interface Down) |   |   |   |   |
|---|---|---|---|---|
| NMS event | Time | Node | Alert | Outcome |
| 883702 | 2026-02-05 01:35 | lax-wan-2 | Node Down | W06-007 |
| 883719 | 2026-02-05 02:10 | lax-wan-2 | Node Rebooted | W06-007 |
| 883655 | 2026-02-04 14:20 | lgb-wan-1 | Node Down | W06-006 |
| 883657 | 2026-02-04 14:20 | lgb-as-1 | Node Down | W06-006 |
| 884108 | 2026-02-08 23:50 | lgb-wan-1 | Node Down | W06-011 |
| 884110 | 2026-02-08 23:50 | lgb-as-1 | Node Down | W06-011 |

**Sheet: Week totals**

| Service interruptions, week totals |   |   |
|---|---|---|
|   | Count | Minutes in week |
| Planned | 0 | 0 |
| Unplanned | 4 | 55.1 |

## NET-07\_network\_activity\_log\_v3.2.docx

[Open the file](inputs/NET-07_network_activity_log_v3.2.docx) · Word document, 38 KB

Centinela Inflight Services, Network Operations. Version 3.2, effective 1 October 2025. Owner: Dana Herrera

##### 1. What the log is for

The Network Activity Log (NAL) is the company's record of what the network did each week. Network Operations writes it. Food Safety uses it to find gaps in cold room temperature records. Customer Quality uses it to answer airline questions, and airline auditors may ask for a copy. It must stand on its own for a reader who has no access to our systems.

##### 2. Period and file

One log covers Monday 00:00:00 to Sunday 23:59:59 Pacific and is named NAL-year-week, for example NAL-2026-W06. It is built from the syslog files of both collectors, the NMS exports, the change calendar, carrier notices and shift notes. Source files are kept unchanged.

##### 3. What gets an entry

- Interruption: a site, circuit, uplink or network device stops passing traffic, for any length of time.

- Redundancy lost: a link, circuit or device is down but traffic keeps flowing another way.

- Configuration: each configuration session by a person on a network device.

- Sign-in: failed sign-ins to a network device. One entry per device per day, with user, source address and count.

- Cold room gateway port: a switch port serving a gateway is down for more than 60 seconds. Log it as an interruption.

- Logging: any period when a collector was not recording, or when messages from a site or device were not being captured.

- Correction: see section 7.

Ordinary user ports, PoE messages for user ports, MAC moves, duplex and VLAN mismatch messages, address conflicts and the nightly svc_ncm backup sign-ins are not logged.

##### 4. One cause, one entry

Write one entry per cause, however many messages or devices reported it. List the devices and cold room gateways affected in the entry. A link that bounces is one entry with the number of times it went down.

##### 5. Times

- All times are Pacific, to the second where the evidence supports it.

- Start is when the traffic stopped, not when somebody or something noticed. End is when traffic could pass again.

- Time basis says how each time was obtained: Recorded (read from a message), Derived (worked out from other evidence, say how) or Estimated (say why and how far it could be out).

- An event that was already open when the week began, or is still open when it ends, is logged in both weeks. Week totals count only the minutes inside the week.

##### 6. Planned and unplanned

Minutes are planned if they fall inside an approved change window, or inside a carrier notice, that covers that device or circuit. Minutes outside the window are unplanned, even when the same work caused them. Where one event has both, split the minutes.

##### 7. Corrections

A closed log is not edited. If a later week shows that a closed entry was wrong, add a Correction entry to the current log that names the old entry and gives the old and new values.

##### 8. Columns and sheets

Use the columns in the most recent closed log. Evidence must let another person find the message: name the file or device and give the message number printed after the hostname. Besides the log itself, the workbook carries logging interruptions, cold rooms, NMS alerts and week totals. Every Node Down, Node Rebooted and Interface Down alert in the week is matched to an entry or given a reason why it has none.

##### 9. Keeping

Closed logs are kept for three years. Raw source files are kept for 13 months.

| **Version** | **Date**   | **Change**                                                    |
|-------------|------------|---------------------------------------------------------------|
| 3.0         | 2024-11-04 | Cold room gateways added at the request of Food Safety        |
| 3.1         | 2025-03-17 | Planned and unplanned minutes split                           |
| 3.2         | 2025-10-01 | Corrections section added; Customer Quality added as a reader |

## TG-10\_gateway\_datasheet.pdf

[Open the file](inputs/TG-10_gateway_datasheet.pdf) · PDF, 3 KB

```
TG-10 Temperature Gateway
Norvane Instruments. Data sheet DS-TG10, revision F
Overview
The TG-10 reads up to four probes in a cold room and sends one room reading each minute to a central historian
over Ethernet. It is meant for walk-in coolers, freezers and blast chillers in food production and distribution.
Measurement
Probe inputs
4 x PT100, 3-wire, averaged per room
Range
-60 to +90 °C
Accuracy
±0.2 °C from -30 to +30 °C with class A probes
Reading interval
60 s, taken on the whole minute
Clock
Set by the historian at start-up and once an hour
Reporting and buffering
Protocol
MQTT over TLS, TCP port 8883, with acknowledgement
Local buffer
10 readings, ring buffer in volatile memory. The newest reading replaces the
oldest.
After loss of contact
The unit goes on reading. When the historian answers again, the readings in the
buffer are sent with their original times.
Historian gaps
Minutes for which no reading is received are stored as 'no data'
Electrical and network
Ethernet
1 x 10/100BASE-TX, RJ45, auto-MDIX
Power
Power over Ethernet, IEEE 802.3af class 2, 4.9 W maximum. No other supply
input.
Start-up time
75 s from power to first reading, then on the next whole minute
Indicators
Power, link, historian contact, probe fault
Mechanical
Enclosure
Polycarbonate, IP66, wash-down rated with cable gland fitted
Size and weight
162 x 118 x 61 mm, 480 g
Operating temperature
-20 to +50 °C. Mount outside freezers.
Approvals
CE, FCC Part 15 class B, NSF/ANSI 2 splash zone
Ordering: TG-10-4P (four probe inputs), TG-10-BRK (stainless bracket), TG-10-GL (spare gland). Calibration
certificate supplied with each unit; recalibrate every 12 months.
```

## carrier\_notice\_MW-2026-0219.eml

[Open the file](inputs/carrier_notice_MW-2026-0219.eml) · email, 1 KB

```
From: Arroyo Fiber Networks NOC <maintenance@arroyofiber.net>
To: Network Operations <netops@centinelainflight.com>
Date: Wed, 04 Feb 2026 18:22:07 +0000
Subject: [AFN MW-2026-0219] Scheduled maintenance, circuit AFN/EVPL/004417

Dear customer,

Arroyo Fiber Networks will carry out scheduled maintenance that affects the
service listed below.

  Reference:         MW-2026-0219
  Start:             2026-02-11 10:00 UTC
  End:               2026-02-11 13:00 UTC
  Location:          Vernon, CA, Soto Street hub
  Reason:            Aggregation switch replacement
  Expected impact:   One loss of service, up to 60 minutes, within the window

  Circuit:           AFN/EVPL/004417
  Customer site:     Centinela Inflight Services, Vernon

No action is needed from you. If service has not returned by the end of the
window, please open a ticket with the NOC and quote the reference above.

Regards,
Arroyo Fiber Networks, Network Operations Center
24 x 7   213-555-0142
```

## change\_calendar\_2026-02.xlsx

[Open the file](inputs/change_calendar_2026-02.xlsx) · Excel workbook, 6 KB

**Sheet: February 2026**

| Network change calendar, February 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change | Window start (Pacific) | Window end (Pacific) | Device or system | Work | Owner | Approved by | Status |
| CHG-2603 | 2026-02-03 22:00 | 2026-02-03 23:30 | lax-as-01, lax-as-02 | Move office voice ports to VLAN 64 | E. Davis | D. Herrera | Closed, completed |
| CHG-2605 | 2026-02-05 01:00 | 2026-02-05 03:00 | lax-wan-2 | Replace fan tray | R. Ruiz | D. Herrera | Closed, completed |
| CHG-2607 | 2026-02-06 10:00 | 2026-02-06 11:00 | ont-as-1 | Add two badge printer ports | W. Johnson | D. Herrera | Closed, completed |
| CHG-2608 | 2026-02-08 21:00 | 2026-02-08 22:00 | lax-as-04 | Port descriptions and unused port cleanup | E. Davis | D. Herrera | Closed, completed |
| CHG-2609 | 2026-02-09 09:00 | 2026-02-09 10:00 | lax-as-05 | Add stores label printer VLAN | E. Davis | D. Herrera | Closed, completed |
| CHG-2611 | 2026-02-10 10:30 | 2026-02-10 11:30 | vrn-as-1 | New scale station, ports 31 and 32 | W. Johnson | D. Herrera | Closed, completed |
| CHG-2612 | 2026-02-10 19:00 | 2026-02-10 20:00 | esx-vrn-02 | Memory add. Guests on the host paused and resumed, not shut down | J. Rojas (server team cover) | D. Herrera | Closed, completed |
| CHG-2614 | 2026-02-11 01:00 | 2026-02-11 02:00 | bur-ds-1, bur-as-2 | Replace failing SFP and patch on the bur-as-2 uplink | G. Silva | D. Herrera | Closed, completed in window |
| CHG-2615 | 2026-02-11 15:00 | 2026-02-11 16:00 | ont-as-3 | Dock scanner ports, VLAN change | W. Johnson | D. Herrera | Closed, completed |
| CHG-2616 | 2026-02-12 14:00 | 2026-02-12 15:00 | lax-wan-1, lax-wan-2 | Monitoring read string change, hub routers | R. Ruiz | D. Herrera | Closed, completed |
| CHG-2618 | 2026-02-12 22:00 | 2026-02-13 00:00 | lax-ds-dock | Software upgrade, one reload expected | E. Davis | D. Herrera | Closed, completed. Second reload needed to clear a stuck PoE controller |
| CHG-2619 | 2026-02-13 10:00 | 2026-02-13 11:00 | vrn-ds-1 | Trunk cleanup toward vrn-as-2 | W. Johnson | D. Herrera | Closed, completed |
| CHG-2621 | 2026-02-18 22:00 | 2026-02-18 23:30 | lax-core-2 | Replace power supply B | E. Davis | D. Herrera | Approved |
| CHG-2623 | 2026-02-24 01:00 | 2026-02-24 03:00 | lgb-wan-1 | Software upgrade | R. Ruiz |   | Submitted |

## log-a\_2026-02-09\_2026-02-15.log

[Open the file](inputs/log-a_2026-02-09_2026-02-15.log) · log, 1.2 MB

```
2026-02-09T00:06:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T00:19:17.618-08:00 lax-as-04 081662: Feb  9 00:19:17.609 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/15, changed state to up
2026-02-09T00:19:18.545-08:00 lax-as-04 081663: Feb  9 00:19:18.518 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/15, changed state to up
2026-02-09T00:21:14.626-08:00 lgb-wan-1 068587: Feb  9 00:21:14.600 PST: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/0, changed state to up
2026-02-09T00:21:15.558-08:00 lgb-wan-1 068588: Feb  9 00:21:15.517 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/0, changed state to up
2026-02-09T00:21:17.723-08:00 vrn-as-2 046210: Feb  9 00:21:17.682 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
2026-02-09T00:21:51.639-08:00 lgb-wan-1 068589: Feb  9 00:21:51.620 PST: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.11 on GigabitEthernet0/0/0.105 from LOADING to FULL, Loading Done
2026-02-09T00:21:51.672-08:00 lgb-wan-1 068590: Feb  9 00:21:51.633 PST: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.12 on GigabitEthernet0/0/0.205 from LOADING to FULL, Loading Done
2026-02-09T00:21:52.023-08:00 lax-wan-2 063560: Feb  9 00:21:51.984 PST: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.5 on GigabitEthernet0/0/0.105 from LOADING to FULL, Loading Done
2026-02-09T00:21:52.295-08:00 lax-wan-1 044765: Feb  9 00:21:52.249 PST: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.5 on GigabitEthernet0/0/0.105 from LOADING to FULL, Loading Done
2026-02-09T00:26:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T00:26:13.777-08:00 lax-as-03 054773: Feb  9 00:26:13.742 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/39, changed state to down
2026-02-09T00:26:14.814-08:00 lax-as-03 054774: Feb  9 00:26:14.780 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2026-02-09T00:26:17.712-08:00 lax-as-03 054776: Feb  9 00:26:17.682 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/39, changed state to up
2026-02-09T00:27:30.037-08:00 vrn-as-4 010867: Feb  9 00:27:30.006 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/28, changed state to down
2026-02-09T00:27:30.923-08:00 vrn-as-4 010868: Feb  9 00:27:30.911 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to down
2026-02-09T00:27:54.532-08:00 vrn-as-4 010869: Feb  9 00:27:54.517 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to up
2026-02-09T00:27:55.476-08:00 vrn-as-4 010870: Feb  9 00:27:55.466 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/28, changed state to up
2026-02-09T00:30:38.020-08:00 lax-as-07 019052: Feb  9 00:30:37.970 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/38, changed state to down
2026-02-09T00:30:38.969-08:00 lax-as-07 019053: Feb  9 00:30:38.926 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
2026-02-09T00:46:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T00:52:07.458-08:00 vrn-as-2 046211: Feb  9 00:52:07.439 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
2026-02-09T00:53:13.763-08:00 lax-as-07 019054: Feb  9 00:53:13.727 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
2026-02-09T00:53:14.729-08:00 lax-as-07 019055: Feb  9 00:53:14.712 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/38, changed state to up
2026-02-09T00:57:47.775-08:00 vrn-ds-1 043304: Feb  9 00:57:47.736 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/2, changed state to down
2026-02-09T00:57:48.666-08:00 vrn-ds-1 043305: Feb  9 00:57:48.658 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to down
2026-02-09T00:59:55.248-08:00 vrn-ds-1 043306: Feb  9 00:59:55.216 PST: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/2: Power granted
2026-02-09T00:59:56.948-08:00 vrn-ds-1 043307: Feb  9 00:59:56.927 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/2, changed state to up
2026-02-09T00:59:58.052-08:00 vrn-ds-1 043308: Feb  9 00:59:58.012 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/2, changed state to up
2026-02-09T01:06:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T01:23:00.906-08:00 lax-as-01 027800: Feb  9 01:23:00.892 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/37, changed state to down
2026-02-09T01:23:01.863-08:00 lax-as-01 027801: Feb  9 01:23:01.843 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/37, changed state to down
2026-02-09T01:23:03.339-08:00 lax-as-01 027802: Feb  9 01:23:03.319 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/37, changed state to up
2026-02-09T01:23:04.259-08:00 lax-as-01 027803: Feb  9 01:23:04.239 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/37, changed state to up
2026-02-09T01:23:15.937-08:00 vrn-as-2 046212: Feb  9 01:23:15.894 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
2026-02-09T01:26:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T01:31:26.444-08:00 lax-core-2 077249: Feb  9 01:31:26.433 PST: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on TenGigabitEthernet1/0/17 (1), with esx-lax-02 vmnic3 (999).
2026-02-09T01:45:45.106-08:00 lax-as-01 027804: Feb  9 01:45:45.092 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/39, changed state to down
2026-02-09T01:45:46.115-08:00 lax-as-01 027805: Feb  9 01:45:46.071 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2026-02-09T01:45:52.102-08:00 lax-as-01 027806: Feb  9 01:45:52.070 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to up
2026-02-09T01:45:53.160-08:00 lax-as-01 027807: Feb  9 01:45:53.119 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/39, changed state to up
2026-02-09T01:46:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T01:53:05.657-08:00 lgb-as-1 016994: Feb  9 01:53:05.607 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to down
2026-02-09T01:53:06.544-08:00 lgb-as-1 016995: Feb  9 01:53:06.531 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
2026-02-09T01:53:13.391-08:00 lgb-as-1 016996: Feb  9 01:53:13.359 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
2026-02-09T01:53:14.419-08:00 lgb-as-1 016997: Feb  9 01:53:14.394 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/22, changed state to up
2026-02-09T01:54:01.916-08:00 vrn-as-2 046213: Feb  9 01:54:01.892 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
2026-02-09T01:59:37.640-08:00 lax-as-02 045540: Feb  9 01:59:37.607 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/44, changed state to down
2026-02-09T01:59:38.662-08:00 lax-as-02 045541: Feb  9 01:59:38.640 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to down
2026-02-09T01:59:40.437-08:00 lax-as-02 045542: Feb  9 01:59:40.409 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
2026-02-09T01:59:41.444-08:00 lax-as-02 045543: Feb  9 01:59:41.401 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/44, changed state to up
2026-02-09T02:06:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T02:24:59.443-08:00 vrn-as-2 046214: Feb  9 02:24:59.419 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
2026-02-09T02:26:11.000-08:00 log-a rsyslogd: -- MARK --
2026-02-09T02:28:31.975-08:00 bur-as-1 024197: Feb  9 02:08:49.419: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to down
2026-02-09T02:28:32.921-08:00 bur-as-1 024198: Feb  9 02:08:50.370: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to down
2026-02-09T02:28:35.555-08:00 bur-as-1 024199: Feb  9 02:08:53.007: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/21, changed state to up
2026-02-09T02:28:36.535-08:00 bur-as-1 024200: Feb  9 02:08:54.008: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/21, changed state to up
2026-02-09T02:40:05.511-08:00 lax-core-1 087685: Feb  9 02:40:05.486 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:40:05 PST Mon Feb 9 2026
2026-02-09T02:40:14.881-08:00 lax-core-1 087686: Feb  9 02:40:14.869 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:40:26.397-08:00 lax-core-2 077250: Feb  9 02:40:26.382 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:40:26 PST Mon Feb 9 2026
2026-02-09T02:40:37.208-08:00 lax-core-2 077251: Feb  9 02:40:37.200 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:40:54.048-08:00 lax-ds-dock 085312: Feb  9 02:40:53.998 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:40:53 PST Mon Feb 9 2026
2026-02-09T02:41:07.742-08:00 lax-ds-dock 085313: Feb  9 02:41:07.720 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:41:18.163-08:00 lax-wan-1 044766: Feb  9 02:41:18.122 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:41:18 PST Mon Feb 9 2026
2026-02-09T02:41:28.554-08:00 lax-wan-1 044767: Feb  9 02:41:28.516 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:41:40.661-08:00 lax-wan-2 063561: Feb  9 02:41:40.652 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:41:40 PST Mon Feb 9 2026
2026-02-09T02:41:52.454-08:00 lax-wan-2 063562: Feb  9 02:41:52.406 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:42:07.596-08:00 lax-as-01 027808: Feb  9 02:42:07.586 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:42:07 PST Mon Feb 9 2026
2026-02-09T02:42:19.327-08:00 lax-as-01 027809: Feb  9 02:42:19.307 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:42:31.595-08:00 lax-as-02 045544: Feb  9 02:42:31.555 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:42:31 PST Mon Feb 9 2026
2026-02-09T02:42:42.918-08:00 lax-as-02 045545: Feb  9 02:42:42.888 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:42:56.188-08:00 lax-as-03 054777: Feb  9 02:42:56.176 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:42:56 PST Mon Feb 9 2026
2026-02-09T02:43:09.104-08:00 lax-as-03 054778: Feb  9 02:43:09.064 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:43:17.722-08:00 lax-as-04 081664: Feb  9 02:43:17.706 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:43:17 PST Mon Feb 9 2026
2026-02-09T02:43:28.762-08:00 lax-as-04 081665: Feb  9 02:43:28.738 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
2026-02-09T02:43:41.727-08:00 lax-as-05 043094: Feb  9 02:43:41.686 PST: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 02:43:41 PST Mon Feb 9 2026
2026-02-09T02:43:54.104-08:00 lax-as-05 043095: Feb  9 02:43:54.083 PST: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)

… (the rest is in the original file)
```

## log-b\_2026-02-09\_2026-02-15.log

[Open the file](inputs/log-b_2026-02-09_2026-02-15.log) · log, 1.1 MB

```
Feb  9 00:04:13 lax-as-01 027787: Feb  8 16:04:13.246 PST: %SW_MATM-4-MACFLAP_NOTIF: Host 6c4b.9012.aa0d in vlan 60 is flapping between port Gi1/0/10 and port Gi1/0/13
Feb  9 00:07:00 vrn-as-2 046186: Feb  8 16:07:00.000 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 00:10:05 bur-ds-1 086815: .Feb  8 15:50:24.987: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/16, changed state to down
Feb  9 00:10:06 bur-ds-1 086816: .Feb  8 15:50:25.949: %LINK-3-UPDOWN: Interface GigabitEthernet0/16, changed state to down
Feb  9 00:13:26 bur-ds-1 086817: .Feb  8 15:53:46.404: %LINK-3-UPDOWN: Interface GigabitEthernet0/16, changed state to up
Feb  9 00:13:27 bur-ds-1 086818: .Feb  8 15:53:47.397: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/16, changed state to up
Feb  9 00:13:37 log-b rsyslogd: -- MARK --
Feb  9 00:18:41 lax-as-08 052092: Feb  8 16:18:41.741 PST: %SW_MATM-4-MACFLAP_NOTIF: Host 0024.9b7f.12ab in vlan 40 is flapping between port Gi1/0/39 and port Gi1/0/22
Feb  9 00:33:37 log-b rsyslogd: -- MARK --
Feb  9 00:34:37 ont-as-1 052270: Feb  9 00:34:37.168: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Feb  9 00:34:38 ont-as-1 052271: Feb  9 00:34:38.145: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Feb  9 00:38:03 vrn-as-2 046187: Feb  8 16:38:03.869 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 00:38:20 lax-as-01 027788: Feb  8 16:38:20.216 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/43, changed state to down
Feb  9 00:38:21 lax-as-01 027789: Feb  8 16:38:21.187 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/43, changed state to down
Feb  9 00:39:31 ont-as-1 052272: Feb  9 00:39:31.289: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Feb  9 00:39:32 ont-as-1 052273: Feb  9 00:39:32.314: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Feb  9 00:40:38 lax-as-01 027790: Feb  8 16:40:38.343 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/43, changed state to up
Feb  9 00:40:39 lax-as-01 027791: Feb  8 16:40:39.258 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/43, changed state to up
Feb  9 00:44:20 vrn-as-3 048630: Feb  8 16:44:20.952 PST: %SW_MATM-4-MACFLAP_NOTIF: Host 6c4b.9012.aa0c in vlan 40 is flapping between port Gi1/0/22 and port Gi1/0/37
Feb  9 00:45:35 vrn-as-3 048631: Feb  8 16:45:34.983 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/14, changed state to down
Feb  9 00:45:36 vrn-as-3 048632: Feb  8 16:45:36.063 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to down
Feb  9 00:45:40 vrn-as-3 048633: Feb  8 16:45:40.411 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
Feb  9 00:45:41 vrn-as-3 048634: Feb  8 16:45:41.425 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/14, changed state to up
Feb  9 00:53:37 log-b rsyslogd: -- MARK --
Feb  9 01:08:46 vrn-as-2 046188: Feb  8 17:08:46.765 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 01:13:37 log-b rsyslogd: -- MARK --
Feb  9 01:22:00 lax-core-2 077245: Feb  8 17:22:00.264 PST: %DHCPD-4-PING_CONFLICT: DHCP address conflict:  server pinged 10.10.65.239.
Feb  9 01:33:37 log-b rsyslogd: -- MARK --
Feb  9 01:35:16 vrn-as-2 046189: Feb  8 17:35:16.338 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to down
Feb  9 01:35:17 vrn-as-2 046190: Feb  8 17:35:17.291 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
Feb  9 01:35:22 vrn-as-2 046191: Feb  8 17:35:22.936 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
Feb  9 01:35:23 vrn-as-2 046192: Feb  8 17:35:23.855 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/23, changed state to up
Feb  9 01:39:13 lax-as-06 034714: Feb  8 17:39:13.218 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/10, changed state to down
Feb  9 01:39:14 lax-as-06 034715: Feb  8 17:39:14.140 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to down
Feb  9 01:39:21 lax-as-06 034716: Feb  8 17:39:21.871 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
Feb  9 01:39:22 lax-as-06 034717: Feb  8 17:39:22.809 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/10, changed state to up
Feb  9 01:39:35 ont-as-3 018942: Feb  9 01:39:35.017: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/36, changed state to down
Feb  9 01:39:36 ont-as-3 018943: Feb  9 01:39:36.013: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to down
Feb  9 01:39:42 ont-as-3 018944: Feb  9 01:39:42.422: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to up
Feb  9 01:39:42 vrn-as-2 046193: Feb  8 17:39:42.931 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 01:39:43 ont-as-3 018945: Feb  9 01:39:43.389: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/36, changed state to up
Feb  9 01:41:44 lax-core-2 077246: Feb  8 17:41:44.023 PST: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on TenGigabitEthernet1/0/17 (1), with esx-lax-01 vmnic3 (999).
Feb  9 01:53:37 log-b rsyslogd: -- MARK --
Feb  9 01:56:18 bur-as-2 046811: Feb  8 17:36:37.846: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/12, changed state to down
Feb  9 01:56:19 bur-as-2 046812: Feb  8 17:36:38.754: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
Feb  9 01:58:52 bur-as-1 024183: Feb  8 17:39:12.147: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to down
Feb  9 01:58:53 bur-as-1 024184: Feb  8 17:39:13.052: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
Feb  9 02:00:17 lax-as-04 081652: Feb  8 18:00:17.621 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/40, changed state to down
Feb  9 02:00:18 lax-as-04 081653: Feb  8 18:00:18.620 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to down
Feb  9 02:01:45 lax-as-04 081654: Feb  8 18:01:45.735 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to up
Feb  9 02:01:46 lax-as-04 081655: Feb  8 18:01:46.655 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/40, changed state to up
Feb  9 02:10:25 lax-core-2 077247: Feb  8 18:10:25.229 PST: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on TenGigabitEthernet1/0/17 (1), with esx-lax-02 vmnic3 (999).
Feb  9 02:10:46 vrn-as-2 046194: Feb  8 18:10:46.845 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 02:13:37 log-b rsyslogd: -- MARK --
Feb  9 02:15:50 lax-as-03 054764: Feb  8 18:15:50.858 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/32, changed state to down
Feb  9 02:15:51 lax-as-03 054765: Feb  8 18:15:51.767 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/32, changed state to down
Feb  9 02:18:18 lax-as-03 054766: Feb  8 18:18:18.641 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/32, changed state to up
Feb  9 02:18:19 lax-as-03 054767: Feb  8 18:18:19.699 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/32, changed state to up
Feb  9 02:21:08 lax-as-07 019040: Feb  8 18:21:08.291 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/17, changed state to down
Feb  9 02:21:09 lax-as-07 019041: Feb  8 18:21:09.279 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to down
Feb  9 02:24:21 lax-as-06 034718: Feb  8 18:24:21.161 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/44, changed state to down
Feb  9 02:24:22 lax-as-06 034719: Feb  8 18:24:22.182 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to down
Feb  9 02:25:08 lax-as-06 034720: Feb  8 18:25:08.738 PST: %ILPOWER-5-POWER_GRANTED: Interface Gi1/0/44: Power granted
Feb  9 02:25:10 lax-as-06 034721: Feb  8 18:25:10.649 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
Feb  9 02:25:11 lax-as-06 034722: Feb  8 18:25:11.557 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/44, changed state to up
Feb  9 02:32:57 lax-as-07 019042: Feb  8 18:32:57.828 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/17, changed state to up
Feb  9 02:32:58 lax-as-07 019043: Feb  8 18:32:58.781 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/17, changed state to up
Feb  9 02:33:37 log-b rsyslogd: -- MARK --
Feb  9 02:41:34 vrn-as-2 046195: Feb  8 18:41:34.009 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 02:53:37 log-b rsyslogd: -- MARK --
Feb  9 02:55:05 lax-as-01 027792: Feb  8 18:55:05.090 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to down
Feb  9 02:55:06 lax-as-01 027793: Feb  8 18:55:06.173 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
Feb  9 02:57:03 lax-as-01 027794: Feb  8 18:57:03.817 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
Feb  9 02:57:04 lax-as-01 027795: Feb  8 18:57:04.840 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/27, changed state to up
Feb  9 03:12:15 lax-core-2 077248: Feb  8 19:12:15.949 PST: %CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on TenGigabitEthernet1/0/17 (1), with esx-lax-02 vmnic3 (999).
Feb  9 03:12:34 vrn-as-2 046196: Feb  8 19:12:34.056 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).
Feb  9 03:13:37 log-b rsyslogd: -- MARK --
Feb  9 03:17:40 lax-as-08 052093: Feb  8 19:17:40.512 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to down
Feb  9 03:17:41 lax-as-08 052094: Feb  8 19:17:41.486 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
Feb  9 03:21:59 lax-as-08 052095: Feb  8 19:21:59.793 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
Feb  9 03:22:00 lax-as-08 052096: Feb  8 19:22:00.791 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/25, changed state to up
Feb  9 03:25:56 lax-as-07 019044: Feb  8 19:25:56.173 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/38, changed state to down
Feb  9 03:25:57 lax-as-07 019045: Feb  8 19:25:57.109 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
Feb  9 03:27:08 bur-as-2 046813: Feb  8 19:07:27.518: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
Feb  9 03:27:09 bur-as-2 046814: Feb  8 19:07:28.573: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/12, changed state to up
Feb  9 03:30:52 lax-as-07 019046: Feb  8 19:30:51.982 PST: %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
Feb  9 03:30:52 lax-as-07 019047: Feb  8 19:30:52.918 PST: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/0/38, changed state to up
Feb  9 03:33:37 log-b rsyslogd: -- MARK --
Feb  9 03:43:45 vrn-as-2 046197: Feb  8 19:43:45.698 PST: %CDP-4-DUPLEX_MISMATCH: duplex mismatch discovered on GigabitEthernet1/0/33 (not half duplex), with SEP00562B04A1D7 Port 1 (half duplex).

… (the rest is in the original file)
```

## network\_inventory.xlsx

[Open the file](inputs/network_inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Devices**

| Centinela Inflight Services: network devices |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Reviewed 2026-02-06, W. Johnson |   |   |   |   |   |   |
| Hostname | Model | Role | Location | Mgmt IP | Software | Last restart (Pacific) |
| lax-core-1 | C9500-40X | Core switch | LAX Kitchen 1, MDF rack A2 | 10.10.0.1 | 17.9.4a | 2025-09-14 02:22 |
| lax-core-2 | C9500-40X | Core switch | LAX Kitchen 1, MDF rack A3 | 10.10.0.2 | 17.9.4a | 2024-10-01 02:43 |
| lax-ds-dock | C9300-48UN | Distribution, dock building | LAX Dock Bldg, IDF D1 | 10.10.0.11 | 17.6.5 | 2025-03-02 00:41 |
| lax-wan-1 | ISR4451-X | WAN hub router, primary | LAX Kitchen 1, MDF rack A4 | 10.10.0.21 | 17.9.4a | 2025-06-22 00:12 |
| lax-wan-2 | ISR4451-X | WAN hub router, secondary | LAX Kitchen 1, MDF rack A5 | 10.10.0.22 | 17.9.4a | 2025-06-22 00:48 |
| lax-as-01 | C9300-48P | Access, offices 1F | LAX Kitchen 1, IDF 1A | 10.10.0.31 | 17.6.5 | 2025-08-03 03:10 |
| lax-as-02 | C9300-48P | Access, offices 2F | LAX Kitchen 1, IDF 2A | 10.10.0.32 | 17.6.5 | 2025-08-03 03:31 |
| lax-as-03 | C9300-48P | Access, hot kitchen | LAX Kitchen 1, IDF 1B | 10.10.0.33 | 17.6.5 | 2025-08-03 03:52 |
| lax-as-04 | C9300-48P | Access, cold kitchen | LAX Kitchen 1, IDF 1C | 10.10.0.34 | 17.6.5 | 2025-08-03 04:11 |
| lax-as-05 | C9300-48P | Access, dish room and stores | LAX Kitchen 1, IDF 1D | 10.10.0.35 | 17.6.5 | 2025-08-03 04:30 |
| lax-as-06 | C9300-48P | Access, bonded stores | LAX Kitchen 1, IDF 1E | 10.10.0.36 | 17.6.5 | 2025-11-09 04:05 |
| lax-as-07 | C9300-48P | Access, dock coolers | LAX Dock Bldg, IDF D2 | 10.10.0.37 | 17.6.5 | 2025-03-02 01:16 |
| lax-as-08 | C9300-48P | Access, dock offices and dispatch | LAX Dock Bldg, IDF D3 | 10.10.0.38 | 17.6.5 | 2025-03-02 01:34 |
| ont-wan-1 | ISR4331 | WAN router | Ontario Kitchen, MDF | 10.30.0.21 | 16.12.8 | 2025-04-18 23:03 |
| ont-ds-1 | WS-C3560X-24P-L | Distribution and access, MDF | Ontario Kitchen, MDF | 10.30.0.11 | 15.2(4)E10 | 2025-12-19 05:47 |
| ont-as-1 | WS-C2960X-48FPS-L | Access, offices | Ontario Kitchen, IDF 1 | 10.30.0.31 | 15.2(7)E7 | 2024-11-22 11:14 |
| ont-as-2 | WS-C2960X-48FPS-L | Access, production | Ontario Kitchen, IDF 2 | 10.30.0.32 | 15.2(7)E7 | 2025-07-08 04:26 |
| ont-as-3 | WS-C2960X-48FPS-L | Access, dock | Ontario Kitchen, IDF 3 | 10.30.0.33 | 15.2(7)E7 | 2025-07-08 04:44 |
| bur-wan-1 | ISR4331 | WAN router | Burbank Kitchen, MDF | 10.40.0.21 | 16.12.8 | 2025-05-27 22:39 |
| bur-ds-1 | WS-C3560X-24P-L | Distribution and access, MDF | Burbank Kitchen, MDF | 10.40.0.11 | 15.2(4)E10 | 2025-07-01 05:20 |
| bur-as-1 | WS-C2960X-48FPS-L | Access, offices and dish room | Burbank Kitchen, IDF 1 | 10.40.0.31 | 15.2(7)E7 | 2025-07-01 05:41 |
| bur-as-2 | WS-C2960X-48FPS-L | Access, production and dock | Burbank Kitchen, IDF 2 | 10.40.0.32 | 15.2(7)E7 | 2025-07-01 06:02 |
| vrn-wan-1 | ISR4331 | WAN router | Vernon Plant, MDF | 10.20.0.21 | 16.12.8 | 2025-04-11 23:17 |
| vrn-ds-1 | C9300-24P | Distribution and access, MDF | Vernon Plant, MDF | 10.20.0.11 | 17.6.5 | 2025-10-05 02:08 |
| vrn-as-1 | WS-C2960X-48FPS-L | Access, production | Vernon Plant, IDF 1 | 10.20.0.31 | 15.2(7)E7 | 2025-02-15 03:33 |
| vrn-as-2 | WS-C2960X-48FPS-L | Access, offices | Vernon Plant, IDF 2 | 10.20.0.32 | 15.2(7)E7 | 2025-02-15 03:51 |
| vrn-as-3 | WS-C2960X-48FPS-L | Access, freezer hall | Vernon Plant, IDF 3 | 10.20.0.33 | 15.2(7)E7 | 2026-01-23 13:05 |
| vrn-as-4 | WS-C2960X-48FPS-L | Access, dock | Vernon Plant, IDF 4 | 10.20.0.34 | 15.2(7)E7 | 2025-02-15 04:28 |
| lgb-wan-1 | ISR4331 | WAN router | Long Beach Commissary, telecom closet | 10.50.0.21 | 16.12.8 | 2024-06-06 23:54 |
| lgb-as-1 | WS-C2960X-48FPS-L | Access | Long Beach Commissary, telecom closet | 10.50.0.31 | 15.2(7)E7 | 2024-06-07 00:20 |

**Sheet: Uplinks**

| Uplinks between network devices |   |   |   |   |
|---|---|---|---|---|
| Device | Port | Connects to | Port | Notes |
| lax-ds-dock | Te1/1/1 + Te1/1/2 (Po12) | lax-core-1 | Te1/0/3 + Te1/0/4 (Po12) | 2 x 10G fiber, separate trays |
| lax-as-07 | Te1/1/1 | lax-ds-dock | Te1/1/3 | single uplink |
| lax-as-08 | Te1/1/1 | lax-ds-dock | Te1/1/4 | single uplink |
| lax-as-01 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/11 on each | dual uplink |
| lax-as-02 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/12 on each | dual uplink |
| lax-as-03 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/13 on each | dual uplink |
| lax-as-04 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/14 on each | dual uplink |
| lax-as-05 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/15 on each | dual uplink |
| lax-as-06 | Te1/1/1, Te1/1/2 | lax-core-1, lax-core-2 | Te1/0/16 on each | dual uplink |
| lax-core-1 | Te1/0/1, Te1/0/2 | lax-core-2 | Te1/0/1, Te1/0/2 | core interconnect |
| lax-wan-1 | Gi0/0/1 | lax-core-1 | Te1/0/21 | Gi0/0/2 is the HSRP group 10 LAN side |
| lax-wan-2 | Gi0/0/1 | lax-core-2 | Te1/0/21 | Gi0/0/2 is the HSRP group 10 LAN side |
| ont-ds-1 | Gi0/1 | ont-wan-1 | Gi0/0/1 | single uplink |
| ont-as-1 | Gi1/0/49 | ont-ds-1 | Gi0/21 | single uplink, SFP |
| ont-as-2 | Gi1/0/49 | ont-ds-1 | Gi0/22 | single uplink, SFP |
| ont-as-3 | Gi1/0/49 | ont-ds-1 | Gi0/23 | single uplink, SFP |
| bur-ds-1 | Gi0/1 | bur-wan-1 | Gi0/0/1 | single uplink |
| bur-as-1 | Gi1/0/49 | bur-ds-1 | Gi0/21 | single uplink, SFP |
| bur-as-2 | Gi1/0/49 | bur-ds-1 | Gi0/22 | single uplink, SFP |
| vrn-ds-1 | Gi1/0/1 | vrn-wan-1 | Gi0/0/1 | single uplink |
| vrn-as-1 | Gi1/0/49 | vrn-ds-1 | Gi1/0/13 | single uplink, SFP |
| vrn-as-2 | Gi1/0/49 | vrn-ds-1 | Gi1/0/14 | single uplink, SFP |
| vrn-as-3 | Gi1/0/49 | vrn-ds-1 | Gi1/0/15 | single uplink, SFP |
| vrn-as-4 | Gi1/0/49 | vrn-ds-1 | Gi1/0/16 | single uplink, SFP |
| lgb-as-1 | Gi1/0/49 | lgb-wan-1 | Gi0/0/1 | single uplink |

**Sheet: WAN circuits**

| WAN circuits |   |   |   |   |   |
|---|---|---|---|---|---|
| Site | Router and port | Carrier | Circuit ID | Service | Notes |
| LAX Kitchen 1 (hub, primary) | lax-wan-1 Gi0/0/0 | Arroyo Fiber Networks | AFN/EVPL/004402 | Metro Ethernet 1 Gb/s | carries all branch VLANs 102 to 105 |
| LAX Kitchen 1 (hub, secondary) | lax-wan-2 Gi0/0/0 | Coastline Metro Ethernet | CME-LA-77120 | Metro Ethernet 1 Gb/s | takes over on loss of primary |
| Vernon Plant | vrn-wan-1 Gi0/0/0 | Arroyo Fiber Networks | AFN/EVPL/004417 | Metro Ethernet 500 Mb/s | only circuit at site |
| Ontario Kitchen | ont-wan-1 Gi0/0/0 | Arroyo Fiber Networks | AFN/EVPL/004418 | Metro Ethernet 500 Mb/s | only circuit at site |
| Burbank Kitchen | bur-wan-1 Gi0/0/0 | Arroyo Fiber Networks | AFN/EVPL/004431 | Metro Ethernet 200 Mb/s | only circuit at site |
| Long Beach Commissary | lgb-wan-1 Gi0/0/0 | Arroyo Fiber Networks | AFN/EVPL/004436 | Metro Ethernet 100 Mb/s | only circuit at site |

**Sheet: Servers**

| Network operations servers |   |   |   |   |
|---|---|---|---|---|
| Server | IP | Where it runs | Location | Purpose |
| log-a | 10.10.1.11 | VM on esx-lax-04 | LAX Kitchen 1 server room | Syslog collector, primary. Every network device sends to both collectors. |
| log-b | 10.20.1.11 | VM on esx-vrn-02 | Vernon Plant MDF | Syslog collector, second copy |
| nms-1 | 10.10.1.20 | physical | LAX Kitchen 1 server room | Monitoring (polling, alerts) and nightly device configuration backups |
| hist-1 | 10.10.1.31 | VM on esx-lax-02 | LAX Kitchen 1 server room | Cold room temperature historian; all gateways report here |
| ntp-1 | 10.10.1.5 | appliance | LAX Kitchen 1 server room | GPS time source |

**Sheet: Cold room gateways**

| Cold room temperature gateways (TG-10) |   |   |   |   |
|---|---|---|---|---|
| One gateway per cold room. Ports checked against labels 2026-01-22, G. Silva |   |   |   |   |
| Gateway | Cold room | Site | Switch | Port |
| TG-LAX-01 | Dock cooler 1 (outbound, narrowbody) | LAX Kitchen 1 | lax-as-07 | Gi1/0/3 |
| TG-LAX-02 | Dock cooler 2 (outbound, widebody) | LAX Kitchen 1 | lax-as-07 | Gi1/0/4 |
| TG-LAX-03 | Dock cooler 3 (dairy) | LAX Kitchen 1 | lax-as-07 | Gi1/0/5 |
| TG-LAX-04 | Dock freezer 1 | LAX Kitchen 1 | lax-as-07 | Gi1/0/6 |
| TG-LAX-05 | Blast chiller hall | LAX Kitchen 1 | lax-as-03 | Gi1/0/21 |
| TG-LAX-06 | Cold kitchen walk-in A | LAX Kitchen 1 | lax-as-04 | Gi1/0/14 |
| TG-VRN-01 | Raw protein cooler | Vernon Plant | vrn-as-1 | Gi1/0/7 |
| TG-VRN-02 | Produce cooler | Vernon Plant | vrn-as-1 | Gi1/0/8 |
| TG-VRN-03 | Freezer hall north | Vernon Plant | vrn-as-3 | Gi1/0/5 |
| TG-VRN-04 | Freezer hall south | Vernon Plant | vrn-as-3 | Gi1/0/6 |
| TG-VRN-05 | Dock staging cooler | Vernon Plant | vrn-as-4 | Gi1/0/17 |
| TG-ONT-01 | Production cooler | Ontario Kitchen | ont-as-2 | Gi1/0/11 |
| TG-ONT-02 | Finished-tray cooler | Ontario Kitchen | ont-as-2 | Gi1/0/12 |
| TG-ONT-03 | Walk-in freezer | Ontario Kitchen | ont-ds-1 | Gi0/9 |
| TG-BUR-01 | Tray-set holding cooler | Burbank Kitchen | bur-as-1 | Gi1/0/11 |
| TG-BUR-02 | Production cooler | Burbank Kitchen | bur-as-2 | Gi1/0/15 |
| TG-BUR-03 | Walk-in freezer | Burbank Kitchen | bur-as-2 | Gi1/0/16 |
| TG-LGB-01 | Commissary walk-in | Long Beach Commissary | lgb-as-1 | Gi1/0/9 |

## nms\_events\_2026-W07.csv

[Open the file](inputs/nms_events_2026-W07.csv) · CSV table, 16 KB

| NMS event export | nms-1.centinelainflight.com | Generated 2/17/2026 7:40:12 AM |   |   |   |
|---|---|---|---|---|---|
| Polling interval 300 s | Node Down after 3 consecutive missed polls | Range 2/9/2026 12:00:00 AM - 2/15/2026 11:59:59 PM |   |   |   |
| EventID | EventTime | Node | EventType | Severity | Message |
| 884121 | 2/9/2026 12:20:28 AM | vrn-as-1 | Response Time High | Warning | Average response 179 ms over threshold 80 ms |
| 884124 | 2/9/2026 12:25:33 AM | lgb-wan-1 | Node Up | Informational | Responding to poll |
| 884127 | 2/9/2026 12:25:34 AM | lgb-as-1 | Node Up | Informational | Responding to poll |
| 884129 | 2/9/2026 1:15:17 AM | ont-ds-1 | Response Time High | Warning | Average response 116 ms over threshold 80 ms |
| 884133 | 2/9/2026 1:35:07 AM | lax-as-01 | Response Time High | Warning | Average response 116 ms over threshold 80 ms |
| 884136 | 2/9/2026 2:53:49 AM | nms-1 | Config Backup Job | Informational | NCM nightly job finished: 30 of 30 devices |
| 884139 | 2/9/2026 4:35:05 AM | lax-wan-1 | Response Time High | Warning | Average response 129 ms over threshold 80 ms |
| 884142 | 2/9/2026 4:50:17 AM | ont-ds-1 | Response Time High | Warning | Average response 122 ms over threshold 80 ms |
| 884144 | 2/9/2026 4:50:31 AM | vrn-as-4 | Response Time High | Warning | Average response 160 ms over threshold 80 ms |
| 884147 | 2/9/2026 5:20:02 AM | lax-core-1 | Response Time High | Warning | Average response 188 ms over threshold 80 ms |
| 884151 | 2/9/2026 5:35:31 AM | vrn-as-4 | Response Time High | Warning | Average response 129 ms over threshold 80 ms |
| 884154 | 2/9/2026 6:55:04 AM | lax-ds-dock | Response Time High | Warning | Average response 107 ms over threshold 80 ms |
| 884156 | 2/9/2026 7:20:11 AM | lax-as-05 | Response Time High | Warning | Average response 232 ms over threshold 80 ms |
| 884160 | 2/9/2026 9:40:14 AM | esx-lax-04 | CPU Load High | Warning | CPU 93% over threshold 85% |
| 884162 | 2/9/2026 1:00:04 PM | lax-ds-dock | Response Time High | Warning | Average response 127 ms over threshold 80 ms |
| 884166 | 2/9/2026 2:05:02 PM | lax-core-1 | Interface Down | Warning | ifOperStatus TenGigabitEthernet1/0/3 |
| 884168 | 2/9/2026 2:50:02 PM | lax-core-1 | Interface Up | Informational | ifOperStatus TenGigabitEthernet1/0/3 |
| 884171 | 2/9/2026 3:13:26 PM | esx-vrn-02 | CPU Load High | Warning | CPU 93% over threshold 85% |
| 884174 | 2/9/2026 5:15:15 PM | lax-as-08 | Response Time High | Warning | Average response 190 ms over threshold 80 ms |
| 884178 | 2/9/2026 7:45:19 PM | ont-as-2 | Response Time High | Warning | Average response 226 ms over threshold 80 ms |
| 884180 | 2/9/2026 11:47:46 PM | esx-vrn-02 | CPU Load High | Warning | CPU 95% over threshold 85% |
| 884184 | 2/10/2026 12:40:30 AM | vrn-as-3 | Response Time High | Warning | Average response 234 ms over threshold 80 ms |
| 884187 | 2/10/2026 12:45:19 AM | ont-as-2 | Response Time High | Warning | Average response 127 ms over threshold 80 ms |
| 884190 | 2/10/2026 1:00:29 AM | vrn-as-2 | Response Time High | Warning | Average response 130 ms over threshold 80 ms |
| 884192 | 2/10/2026 2:54:15 AM | nms-1 | Config Backup Job | Informational | NCM nightly job finished: 30 of 30 devices |
| 884196 | 2/10/2026 4:00:05 AM | lax-wan-1 | Response Time High | Warning | Average response 140 ms over threshold 80 ms |
| 884199 | 2/10/2026 4:15:03 AM | lax-core-2 | Node Rebooted | Warning | sysUpTime lower than at last poll: 4294957938 -&gt; 20621 |
| 884201 | 2/10/2026 5:05:03 AM | lax-core-2 | Response Time High | Warning | Average response 132 ms over threshold 80 ms |
| 884204 | 2/10/2026 6:45:27 AM | vrn-ds-1 | Response Time High | Warning | Average response 190 ms over threshold 80 ms |
| 884207 | 2/10/2026 10:50:04 AM | lax-ds-dock | Response Time High | Warning | Average response 166 ms over threshold 80 ms |
| 884211 | 2/10/2026 10:55:26 AM | vrn-wan-1 | Response Time High | Warning | Average response 236 ms over threshold 80 ms |
| 884213 | 2/10/2026 12:10:27 PM | vrn-ds-1 | Response Time High | Warning | Average response 215 ms over threshold 80 ms |
| 884216 | 2/10/2026 12:20:26 PM | vrn-wan-1 | Response Time High | Warning | Average response 231 ms over threshold 80 ms |
| 884220 | 2/10/2026 4:10:18 PM | ont-as-1 | Response Time High | Warning | Average response 90 ms over threshold 80 ms |
| 884222 | 2/10/2026 7:15:36 PM | log-b | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884225 | 2/10/2026 7:25:36 PM | log-b | Node Up | Informational | Responding to poll |
| 884229 | 2/10/2026 8:10:05 PM | hist-1 | CPU Load High | Warning | CPU 86% over threshold 85% |
| 884232 | 2/10/2026 8:25:13 PM | lax-as-06 | Response Time High | Warning | Average response 174 ms over threshold 80 ms |
| 884234 | 2/10/2026 9:05:09 PM | lax-as-03 | Response Time High | Warning | Average response 133 ms over threshold 80 ms |
| 884237 | 2/11/2026 12:20:03 AM | lax-core-2 | Response Time High | Warning | Average response 166 ms over threshold 80 ms |
| 884240 | 2/11/2026 1:25:35 AM | log-a | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884244 | 2/11/2026 1:45:04 AM | lax-ds-dock | Response Time High | Warning | Average response 171 ms over threshold 80 ms |
| 884247 | 2/11/2026 2:00:25 AM | bur-as-2 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884250 | 2/11/2026 2:20:25 AM | bur-as-2 | Node Up | Informational | Responding to poll |
| 884252 | 2/11/2026 2:45:26 AM | vrn-wan-1 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884255 | 2/11/2026 2:45:27 AM | vrn-ds-1 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884258 | 2/11/2026 2:45:28 AM | vrn-as-1 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884262 | 2/11/2026 2:45:30 AM | vrn-as-2 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884265 | 2/11/2026 2:45:30 AM | vrn-as-3 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884267 | 2/11/2026 2:45:32 AM | vrn-as-4 | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884271 | 2/11/2026 2:45:36 AM | log-b | Node Down | Critical | No response to ICMP/SNMP, 3 of 3 polls |
| 884274 | 2/11/2026 2:50:17 AM | ont-ds-1 | Node Rebooted | Warning | sysUpTime lower than at last poll: 465437676 -&gt; 27627 |
| 884277 | 2/11/2026 2:54:03 AM | nms-1 | Config Backup Job | Informational | NCM nightly job finished: 20 of 30 devices |
| 884280 | 2/11/2026 3:20:26 AM | vrn-wan-1 | Node Up | Informational | Responding to poll |
| 884283 | 2/11/2026 3:20:28 AM | vrn-ds-1 | Node Up | Informational | Responding to poll |
| 884285 | 2/11/2026 3:20:28 AM | vrn-as-1 | Node Up | Informational | Responding to poll |
| 884289 | 2/11/2026 3:20:29 AM | vrn-as-2 | Node Up | Informational | Responding to poll |

… (94 more rows in the original file)

## nms\_sysuptime\_2026-W07.csv

[Open the file](inputs/nms_sysuptime_2026-W07.csv) · CSV table, 226 KB

| NMS poller export: SNMPv2-MIB::sysUpTime.0 (raw TimeTicks), every third poll cycle, blank = no response |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PollTime | lax-core-1 | lax-core-2 | lax-ds-dock | lax-wan-1 | lax-wan-2 | lax-as-01 | lax-as-02 | lax-as-03 | lax-as-04 | lax-as-05 | lax-as-06 | lax-as-07 | lax-as-08 | ont-wan-1 | ont-ds-1 |
| 2/9/2026 12:00:00 AM | 1278227000 | 4284817554 | 2971910300 | 2004762500 | 2004551100 | 1640815600 | 1640693800 | 1640566200 | 1640448400 | 1640337300 | 793408700 | 2971702000 | 2971590900 | 2558138000 | 447195900 |
| 2/9/2026 12:15:00 AM | 1278317000 | 4284907554 | 2972000300 | 2004852500 | 2004641100 | 1640905600 | 1640783800 | 1640656200 | 1640538400 | 1640427300 | 793498700 | 2971792000 | 2971680900 | 2558228000 | 447285900 |
| 2/9/2026 12:30:00 AM | 1278407000 | 4284997554 | 2972090300 | 2004942500 | 2004731100 | 1640995600 | 1640873800 | 1640746200 | 1640628400 | 1640517300 | 793588700 | 2971882000 | 2971770900 | 2558318000 | 447375900 |
| 2/9/2026 12:45:00 AM | 1278497000 | 4285087554 | 2972180300 | 2005032500 | 2004821100 | 1641085600 | 1640963800 | 1640836200 | 1640718400 | 1640607300 | 793678700 | 2971972000 | 2971860900 | 2558408000 | 447465900 |
| 2/9/2026 1:00:00 AM | 1278587000 | 4285177554 | 2972270300 | 2005122500 | 2004911100 | 1641175600 | 1641053800 | 1640926200 | 1640808400 | 1640697300 | 793768700 | 2972062000 | 2971950900 | 2558498000 | 447555900 |
| 2/9/2026 1:15:00 AM | 1278677000 | 4285267554 | 2972360300 | 2005212500 | 2005001100 | 1641265600 | 1641143800 | 1641016200 | 1640898400 | 1640787300 | 793858700 | 2972152000 | 2972040900 | 2558588000 | 447645900 |
| 2/9/2026 1:30:00 AM | 1278767000 | 4285357554 | 2972450300 | 2005302500 | 2005091100 | 1641355600 | 1641233800 | 1641106200 | 1640988400 | 1640877300 | 793948700 | 2972242000 | 2972130900 | 2558678000 | 447735900 |
| 2/9/2026 1:45:00 AM | 1278857000 | 4285447554 | 2972540300 | 2005392500 | 2005181100 | 1641445600 | 1641323800 | 1641196200 | 1641078400 | 1640967300 | 794038700 | 2972332000 | 2972220900 | 2558768000 | 447825900 |
| 2/9/2026 2:00:00 AM | 1278947000 | 4285537554 | 2972630300 | 2005482500 | 2005271100 | 1641535600 | 1641413800 | 1641286200 | 1641168400 | 1641057300 | 794128700 | 2972422000 | 2972310900 | 2558858000 | 447915900 |
| 2/9/2026 2:15:00 AM | 1279037000 | 4285627554 | 2972720300 | 2005572500 | 2005361100 | 1641625600 | 1641503800 | 1641376200 | 1641258400 | 1641147300 | 794218700 | 2972512000 | 2972400900 | 2558948000 | 448005900 |
| 2/9/2026 2:30:00 AM | 1279127000 | 4285717554 | 2972810300 | 2005662500 | 2005451100 | 1641715600 | 1641593800 | 1641466200 | 1641348400 | 1641237300 | 794308700 | 2972602000 | 2972490900 | 2559038000 | 448095900 |
| 2/9/2026 2:45:00 AM | 1279217000 | 4285807554 | 2972900300 | 2005752500 | 2005541100 | 1641805600 | 1641683800 | 1641556200 | 1641438400 | 1641327300 | 794398700 | 2972692000 | 2972580900 | 2559128000 | 448185900 |
| 2/9/2026 3:00:00 AM | 1279307000 | 4285897554 | 2972990300 | 2005842500 | 2005631100 | 1641895600 | 1641773800 | 1641646200 | 1641528400 | 1641417300 | 794488700 | 2972782000 | 2972670900 | 2559218000 | 448275900 |
| 2/9/2026 3:15:00 AM | 1279397000 | 4285987554 | 2973080300 | 2005932500 | 2005721100 | 1641985600 | 1641863800 | 1641736200 | 1641618400 | 1641507300 | 794578700 | 2972872000 | 2972760900 | 2559308000 | 448365900 |
| 2/9/2026 3:30:00 AM | 1279487000 | 4286077554 | 2973170300 | 2006022500 | 2005811100 | 1642075600 | 1641953800 | 1641826200 | 1641708400 | 1641597300 | 794668700 | 2972962000 | 2972850900 | 2559398000 | 448455900 |
| 2/9/2026 3:45:00 AM | 1279577000 | 4286167554 | 2973260300 | 2006112500 | 2005901100 | 1642165600 | 1642043800 | 1641916200 | 1641798400 | 1641687300 | 794758700 | 2973052000 | 2972940900 | 2559488000 | 448545900 |
| 2/9/2026 4:00:00 AM | 1279667000 | 4286257554 | 2973350300 | 2006202500 | 2005991100 | 1642255600 | 1642133800 | 1642006200 | 1641888400 | 1641777300 | 794848700 | 2973142000 | 2973030900 | 2559578000 | 448635900 |
| 2/9/2026 4:15:00 AM | 1279757000 | 4286347554 | 2973440300 | 2006292500 | 2006081100 | 1642345600 | 1642223800 | 1642096200 | 1641978400 | 1641867300 | 794938700 | 2973232000 | 2973120900 | 2559668000 | 448725900 |
| 2/9/2026 4:30:00 AM | 1279847000 | 4286437554 | 2973530300 | 2006382500 | 2006171100 | 1642435600 | 1642313800 | 1642186200 | 1642068400 | 1641957300 | 795028700 | 2973322000 | 2973210900 | 2559758000 | 448815900 |
| 2/9/2026 4:45:00 AM | 1279937000 | 4286527554 | 2973620300 | 2006472500 | 2006261100 | 1642525600 | 1642403800 | 1642276200 | 1642158400 | 1642047300 | 795118700 | 2973412000 | 2973300900 | 2559848000 | 448905900 |
| 2/9/2026 5:00:00 AM | 1280027000 | 4286617554 | 2973710300 | 2006562500 | 2006351100 | 1642615600 | 1642493800 | 1642366200 | 1642248400 | 1642137300 | 795208700 | 2973502000 | 2973390900 | 2559938000 | 448995900 |
| 2/9/2026 5:15:00 AM | 1280117000 | 4286707554 | 2973800300 | 2006652500 | 2006441100 | 1642705600 | 1642583800 | 1642456200 | 1642338400 | 1642227300 | 795298700 | 2973592000 | 2973480900 | 2560028000 | 449085900 |
| 2/9/2026 5:30:00 AM | 1280207000 | 4286797554 | 2973890300 | 2006742500 | 2006531100 | 1642795600 | 1642673800 | 1642546200 | 1642428400 | 1642317300 | 795388700 | 2973682000 | 2973570900 | 2560118000 | 449175900 |
| 2/9/2026 5:45:00 AM | 1280297000 | 4286887554 | 2973980300 | 2006832500 | 2006621100 | 1642885600 | 1642763800 | 1642636200 | 1642518400 | 1642407300 | 795478700 | 2973772000 | 2973660900 | 2560208000 | 449265900 |
| 2/9/2026 6:00:00 AM | 1280387000 | 4286977554 | 2974070300 | 2006922500 | 2006711100 | 1642975600 | 1642853800 | 1642726200 | 1642608400 | 1642497300 | 795568700 | 2973862000 | 2973750900 | 2560298000 | 449355900 |
| 2/9/2026 6:15:00 AM | 1280477000 | 4287067554 | 2974160300 | 2007012500 | 2006801100 | 1643065600 | 1642943800 | 1642816200 | 1642698400 | 1642587300 | 795658700 | 2973952000 | 2973840900 | 2560388000 | 449445900 |
| 2/9/2026 6:30:00 AM | 1280567000 | 4287157554 | 2974250300 | 2007102500 | 2006891100 | 1643155600 | 1643033800 | 1642906200 | 1642788400 | 1642677300 | 795748700 | 2974042000 | 2973930900 | 2560478000 | 449535900 |
| 2/9/2026 6:45:00 AM | 1280657000 | 4287247554 | 2974340300 | 2007192500 | 2006981100 | 1643245600 | 1643123800 | 1642996200 | 1642878400 | 1642767300 | 795838700 | 2974132000 | 2974020900 | 2560568000 | 449625900 |
| 2/9/2026 7:00:00 AM | 1280747000 | 4287337554 | 2974430300 | 2007282500 | 2007071100 | 1643335600 | 1643213800 | 1643086200 | 1642968400 | 1642857300 | 795928700 | 2974222000 | 2974110900 | 2560658000 | 449715900 |
| 2/9/2026 7:15:00 AM | 1280837000 | 4287427554 | 2974520300 | 2007372500 | 2007161100 | 1643425600 | 1643303800 | 1643176200 | 1643058400 | 1642947300 | 796018700 | 2974312000 | 2974200900 | 2560748000 | 449805900 |
| 2/9/2026 7:30:00 AM | 1280927000 | 4287517554 | 2974610300 | 2007462500 | 2007251100 | 1643515600 | 1643393800 | 1643266200 | 1643148400 | 1643037300 | 796108700 | 2974402000 | 2974290900 | 2560838000 | 449895900 |
| 2/9/2026 7:45:00 AM | 1281017000 | 4287607554 | 2974700300 | 2007552500 | 2007341100 | 1643605600 | 1643483800 | 1643356200 | 1643238400 | 1643127300 | 796198700 | 2974492000 | 2974380900 | 2560928000 | 449985900 |
| 2/9/2026 8:00:00 AM | 1281107000 | 4287697554 | 2974790300 | 2007642500 | 2007431100 | 1643695600 | 1643573800 | 1643446200 | 1643328400 | 1643217300 | 796288700 | 2974582000 | 2974470900 | 2561018000 | 450075900 |
| 2/9/2026 8:15:00 AM | 1281197000 | 4287787554 | 2974880300 | 2007732500 | 2007521100 | 1643785600 | 1643663800 | 1643536200 | 1643418400 | 1643307300 | 796378700 | 2974672000 | 2974560900 | 2561108000 | 450165900 |
| 2/9/2026 8:30:00 AM | 1281287000 | 4287877554 | 2974970300 | 2007822500 | 2007611100 | 1643875600 | 1643753800 | 1643626200 | 1643508400 | 1643397300 | 796468700 | 2974762000 | 2974650900 | 2561198000 | 450255900 |
| 2/9/2026 8:45:00 AM | 1281377000 | 4287967554 | 2975060300 | 2007912500 | 2007701100 | 1643965600 | 1643843800 | 1643716200 | 1643598400 | 1643487300 | 796558700 | 2974852000 | 2974740900 | 2561288000 | 450345900 |
| 2/9/2026 9:00:00 AM | 1281467000 | 4288057554 | 2975150300 | 2008002500 | 2007791100 | 1644055600 | 1643933800 | 1643806200 | 1643688400 | 1643577300 | 796648700 | 2974942000 | 2974830900 | 2561378000 | 450435900 |
| 2/9/2026 9:15:00 AM | 1281557000 | 4288147554 | 2975240300 | 2008092500 | 2007881100 | 1644145600 | 1644023800 | 1643896200 | 1643778400 | 1643667300 | 796738700 | 2975032000 | 2974920900 | 2561468000 | 450525900 |
| 2/9/2026 9:30:00 AM | 1281647000 | 4288237554 | 2975330300 | 2008182500 | 2007971100 | 1644235600 | 1644113800 | 1643986200 | 1643868400 | 1643757300 | 796828700 | 2975122000 | 2975010900 | 2561558000 | 450615900 |
| 2/9/2026 9:45:00 AM | 1281737000 | 4288327554 | 2975420300 | 2008272500 | 2008061100 | 1644325600 | 1644203800 | 1644076200 | 1643958400 | 1643847300 | 796918700 | 2975212000 | 2975100900 | 2561648000 | 450705900 |
| 2/9/2026 10:00:00 AM | 1281827000 | 4288417554 | 2975510300 | 2008362500 | 2008151100 | 1644415600 | 1644293800 | 1644166200 | 1644048400 | 1643937300 | 797008700 | 2975302000 | 2975190900 | 2561738000 | 450795900 |
| 2/9/2026 10:15:00 AM | 1281917000 | 4288507554 | 2975600300 | 2008452500 | 2008241100 | 1644505600 | 1644383800 | 1644256200 | 1644138400 | 1644027300 | 797098700 | 2975392000 | 2975280900 | 2561828000 | 450885900 |
| 2/9/2026 10:30:00 AM | 1282007000 | 4288597554 | 2975690300 | 2008542500 | 2008331100 | 1644595600 | 1644473800 | 1644346200 | 1644228400 | 1644117300 | 797188700 | 2975482000 | 2975370900 | 2561918000 | 450975900 |
| 2/9/2026 10:45:00 AM | 1282097000 | 4288687554 | 2975780300 | 2008632500 | 2008421100 | 1644685600 | 1644563800 | 1644436200 | 1644318400 | 1644207300 | 797278700 | 2975572000 | 2975460900 | 2562008000 | 451065900 |
| 2/9/2026 11:00:00 AM | 1282187000 | 4288777554 | 2975870300 | 2008722500 | 2008511100 | 1644775600 | 1644653800 | 1644526200 | 1644408400 | 1644297300 | 797368700 | 2975662000 | 2975550900 | 2562098000 | 451155900 |
| 2/9/2026 11:15:00 AM | 1282277000 | 4288867554 | 2975960300 | 2008812500 | 2008601100 | 1644865600 | 1644743800 | 1644616200 | 1644498400 | 1644387300 | 797458700 | 2975752000 | 2975640900 | 2562188000 | 451245900 |
| 2/9/2026 11:30:00 AM | 1282367000 | 4288957554 | 2976050300 | 2008902500 | 2008691100 | 1644955600 | 1644833800 | 1644706200 | 1644588400 | 1644477300 | 797548700 | 2975842000 | 2975730900 | 2562278000 | 451335900 |
| 2/9/2026 11:45:00 AM | 1282457000 | 4289047554 | 2976140300 | 2008992500 | 2008781100 | 1645045600 | 1644923800 | 1644796200 | 1644678400 | 1644567300 | 797638700 | 2975932000 | 2975820900 | 2562368000 | 451425900 |
| 2/9/2026 12:00:00 PM | 1282547000 | 4289137554 | 2976230300 | 2009082500 | 2008871100 | 1645135600 | 1645013800 | 1644886200 | 1644768400 | 1644657300 | 797728700 | 2976022000 | 2975910900 | 2562458000 | 451515900 |
| 2/9/2026 12:15:00 PM | 1282637000 | 4289227554 | 2976320300 | 2009172500 | 2008961100 | 1645225600 | 1645103800 | 1644976200 | 1644858400 | 1644747300 | 797818700 | 2976112000 | 2976000900 | 2562548000 | 451605900 |
| 2/9/2026 12:30:00 PM | 1282727000 | 4289317554 | 2976410300 | 2009262500 | 2009051100 | 1645315600 | 1645193800 | 1645066200 | 1644948400 | 1644837300 | 797908700 | 2976202000 | 2976090900 | 2562638000 | 451695900 |
| 2/9/2026 12:45:00 PM | 1282817000 | 4289407554 | 2976500300 | 2009352500 | 2009141100 | 1645405600 | 1645283800 | 1645156200 | 1645038400 | 1644927300 | 797998700 | 2976292000 | 2976180900 | 2562728000 | 451785900 |
| 2/9/2026 1:00:00 PM | 1282907000 | 4289497554 | 2976590300 | 2009442500 | 2009231100 | 1645495600 | 1645373800 | 1645246200 | 1645128400 | 1645017300 | 798088700 | 2976382000 | 2976270900 | 2562818000 | 451875900 |
| 2/9/2026 1:15:00 PM | 1282997000 | 4289587554 | 2976680300 | 2009532500 | 2009321100 | 1645585600 | 1645463800 | 1645336200 | 1645218400 | 1645107300 | 798178700 | 2976472000 | 2976360900 | 2562908000 | 451965900 |
| 2/9/2026 1:30:00 PM | 1283087000 | 4289677554 | 2976770300 | 2009622500 | 2009411100 | 1645675600 | 1645553800 | 1645426200 | 1645308400 | 1645197300 | 798268700 | 2976562000 | 2976450900 | 2562998000 | 452055900 |
| 2/9/2026 1:45:00 PM | 1283177000 | 4289767554 | 2976860300 | 2009712500 | 2009501100 | 1645765600 | 1645643800 | 1645516200 | 1645398400 | 1645287300 | 798358700 | 2976652000 | 2976540900 | 2563088000 | 452145900 |
| 2/9/2026 2:00:00 PM | 1283267000 | 4289857554 | 2976950300 | 2009802500 | 2009591100 | 1645855600 | 1645733800 | 1645606200 | 1645488400 | 1645377300 | 798448700 | 2976742000 | 2976630900 | 2563178000 | 452235900 |
| 2/9/2026 2:15:00 PM | 1283357000 | 4289947554 | 2977040300 | 2009892500 | 2009681100 | 1645945600 | 1645823800 | 1645696200 | 1645578400 | 1645467300 | 798538700 | 2976832000 | 2976720900 | 2563268000 | 452325900 |

… (614 more rows and more columns in the original file)

## ont-wan-1\_show-logging\_2026-02-11.txt

[Open the file](inputs/ont-wan-1_show-logging_2026-02-11.txt) · text, 3 KB

```
ont-wan-1#terminal length 0
ont-wan-1#show clock
17:21:02.885 UTC Wed Feb 11 2026
ont-wan-1#show logging
Syslog logging: enabled (0 messages dropped, 3 messages rate-limited, 0 flushes, 0 overruns, xml disabled, filtering disabled)

No Active Message Discriminator.

No Inactive Message Discriminator.

    Console logging: level critical, 0 messages logged, xml disabled,
                     filtering disabled
    Monitor logging: level debugging, 0 messages logged, xml disabled,
                     filtering disabled
    Buffer logging:  level debugging, 9867 messages logged, xml disabled,
                    filtering disabled
    Exception Logging: size (4096 bytes)
    Count and timestamp logging messages: disabled
    Persistent logging: disabled

    Trap logging: level informational, 9870 message lines logged
        Logging to 10.10.1.11  (udp port 514, audit disabled,
              link up),
              9870 message lines logged,
              0 message lines rate-limited,
              0 message lines dropped-by-MD,
              xml disabled, sequence number enabled
              filtering disabled
        Logging to 10.20.1.11  (udp port 514, audit disabled,
              link up),
              9870 message lines logged,
              0 message lines rate-limited,
              0 message lines dropped-by-MD,
              xml disabled, sequence number enabled
              filtering disabled
        Logging Source-Interface:       VRF Name:
        Loopback0

Log Buffer (4096 bytes):
009856: Feb  9 10:45:18.775: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 10:45:18 UTC Mon Feb 9 2026
009857: Feb  9 10:45:29.408: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
009858: Feb 10 10:45:23.217: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 10:45:23 UTC Tue Feb 10 2026
009859: Feb 10 10:45:33.611: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
009860: Feb 11 10:43:10.402: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/1, changed state to down
009861: Feb 11 10:43:10.452: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.31 on GigabitEthernet0/0/1 from FULL to DOWN, Neighbor Down: Interface down or detached
009862: Feb 11 10:43:11.320: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/1, changed state to down
009863: Feb 11 10:45:24.187: %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_ncm] [Source: 10.10.1.20] [localport: 22] at 10:45:24 UTC Wed Feb 11 2026
009864: Feb 11 10:45:38.141: %SYS-6-LOGOUT: User svc_ncm has exited tty session 2(10.10.1.20)
009865: Feb 11 10:48:57.215: %LINK-3-UPDOWN: Interface GigabitEthernet0/0/1, changed state to up
009866: Feb 11 10:48:58.273: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0/1, changed state to up
009867: Feb 11 10:49:49.215: %OSPF-5-ADJCHG: Process 10, Nbr 10.255.0.31 on GigabitEthernet0/0/1 from LOADING to FULL, Loading Done
ont-wan-1#
```

## shift\_notes\_2026-W07.docx

[Open the file](inputs/shift_notes_2026-W07.docx) · Word document, 38 KB

Shared handover page, copied out Monday 16 February. Nights run 11 pm to 7 am and are filed under the date the shift starts.

[TABLE]
