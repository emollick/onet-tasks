# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NAL-2026-W07.xlsx

[Open the file](output/NAL-2026-W07.xlsx) · Excel workbook, 19 KB

**Sheet: Log**

| Network Activity Log 2026-W07 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monday 9 February to Sunday 15 February 2026. Closed 2026-02-17, J. Rojas |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Entry | Start (Pacific) | End (Pacific) | Duration | Site | Device or circuit | What happened | Type | Planned? | Planned min in week | Unplanned min in week | Also affected | Reference | Evidence (file, message no.) | Time basis |
| W07-001 | 2026-02-08 23:37 | 2026-02-09 00:21 | 0:43:53 | Long Beach | AFN/EVPL/004436 on lgb-wan-1 | Circuit down, whole site cut off. Carrier says a card was reset. Carried over from week 6 (W06-011) | Interruption | Unplanned |   | 21.9 | lgb-wan-1, lgb-as-1, TG-LGB-01 | Carrier ticket AFN-558204, NMS 884108, 884110 | log-b, lax-wan-2 063559 and lax-wan-1 044764 (start); log-a, lax-wan-1 044765 (end) | Start derived: the hub routers gave the site up at 23:38:37 and 23:38:39, 40 s after last hearing from it. Could be up to 9 s later. End recorded |
| W07-002 | 2026-02-09 09:14 | 2026-02-09 09:14 |   | LAX | lax-as-05 | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2609 | log-a 043110 | Recorded |
| W07-003 | 2026-02-09 11:20 | 2026-02-09 11:20 |   | LAX | lax-as-02 | 1 failed sign-in, user wjohnson, from 10.10.9.40 | Sign-in |   |   |   |   |   | log-a 045582 | Recorded |
| W07-004 | 2026-02-09 14:02 | 2026-02-09 14:47 | 0:45:42 | LAX | lax-core-1 Te1/0/3 to lax-ds-dock Te1/1/1 | One of the two dock building fibers down. Connector cleaned and reseated. The other fiber carried all traffic | Redundancy lost | Unplanned |   |   | none | NMS 884166 | log-a, lax-core-1 087691 and 087696 | Recorded |
| W07-005 | 2026-02-10 08:33 | 2026-02-10 08:33 |   | LAX | lax-as-03 | 1 failed sign-in from 10.10.9.34. The text entered was not a user name and is withheld here. User rruiz signed in from the same address 14 s later | Sign-in |   |   |   |   |   | log-a 054865 | Recorded |
| W07-006 | 2026-02-10 10:52 | 2026-02-10 10:52 |   | Vernon | vrn-as-1 | Configuration session by wjohnson from 10.20.9.12 | Configuration | Planned |   |   |   | CHG-2611 | log-a 044959 | Recorded |
| W07-007 | 2026-02-10 19:01 | 2026-02-10 19:24 | 0:23:18 | Vernon | log-b (log server) | log-b paused while memory was added to the machine it runs on. No message was lost, log-a recorded throughout. log-b then ran with its clock 23 min 18 s slow until it was reset on 02-12 at 10:40:11. Its times for that period are corrected in this log | Logging | Planned |   |   | none | CHG-2612, NMS 884222 | log-a, lax-core-2 077266 (missed by log-b); log-b, lax-as-02 045656 (first after pause); log-b, its own system lines of 02-12 18:16:53 and 18:40:11 UTC | Derived from NMS polls, the first message recorded afterwards and the size of the clock error. Start and end could each be out by 51 s. The length is exact to 1 s |
| W07-008 | 2026-02-11 01:11 | 2026-02-11 05:06 | 3:54:19 | LAX | log-a (log server) | log-a stopped recording until its host was restarted. log-b covered this period, except as shown in W07-012 | Logging | Unplanned |   |   | none | NMS 884240 | log-a, bur-as-1 024294 (last before) and log-a system line "Started System Logging Service"; log-b, lax-as-03 054918 (first missed by log-a) | Start is the last message recorded; the stop could be up to 3 min 19 s later. End recorded |
| W07-009 | 2026-02-11 01:47 | 2026-02-11 02:20 |   | Burbank | bur-ds-1 | Configuration session by gsilva from 10.40.9.15. Two changes saved in one session, the second 20 min 32 s after the window closed | Configuration | Planned |   |   |   | CHG-2614 | log-b 086853 and 086858 | Derived: switch clock was 19 min 54 s slow. See W07-010 |
| W07-010 | 2026-02-11 01:47 | 2026-02-11 02:19 | 0:32:09 | Burbank | bur-ds-1 Gi0/22 to bur-as-2 | Uplink down while its optic and patch lead were replaced. Production and dock network cut off. Approved window ended 02:00:00; the link came back 19 min 22 s after that | Interruption | Planned and unplanned | 12.8 | 19.4 | bur-as-2, TG-BUR-02, TG-BUR-03 | CHG-2614, NMS 884247 | log-b, bur-ds-1 086854 and 086857 | Derived: log-b clock was 23 min 18 s slow and the switch clock 19 min 54 s slow. Corrected separately, the two agree within 1 s. (The switch's own clock showed the link back at 01:59.) |
| W07-011 | 2026-02-11 02:31 | 2026-02-11 03:19 | 0:48:24 | Vernon | AFN/EVPL/004417 on vrn-wan-1 | Circuit down for carrier maintenance (switch replacement), whole site cut off. Inside the carrier's window of 02:00 to 05:00 | Interruption | Planned | 48.4 |   | vrn-wan-1, vrn-ds-1, vrn-as-1, vrn-as-2, vrn-as-3, vrn-as-4, log-b, TG-VRN-01 to TG-VRN-05 | Carrier notice MW-2026-0219, NMS 884252 to 884271 | log-b, vrn-wan-1 081214 and lax-wan-1 044773 | Recorded, from the routers' own clocks (log-b clock was slow) |
| W07-012 | 2026-02-11 02:31 | 2026-02-11 03:19 | 0:48:24 | LAX, Ontario, Burbank, Long Beach | log-a and log-b (log servers) | No messages from these four sites were recorded anywhere: log-a was stopped (W07-008) and log-b was cut off with Vernon (W07-011). Message numbers show 73 messages missing, not counting start-up messages from ont-ds-1; 8 were recovered from the Ontario router. Nightly backups, the Vernon outage and … | Logging | Unplanned |   |   | All devices at the four sites. Vernon was recorded | W07-008, W07-011 | Gaps in message numbers between log-a and log-b, for example bur-wan-1 077807 to 077816; ont-wan-1\_show-logging\_2026-02-11.txt 009860 to 009867; nms\_sysuptime\_2026-W07.csv | Derived from W07-011: the time log-b could not be reached |
| W07-013 | 2026-02-11 02:43 | 2026-02-11 02:49 | 0:06:39 | Ontario | ont-ds-1 | Main switch restarted by itself and cut off the whole kitchen network. Cause not confirmed. A guard saw lights blink in that hallway at about 02:45, which points to a brief loss of power | Interruption | Unplanned |   | 6.7 | ont-as-1, ont-as-2, ont-as-3, TG-ONT-01, TG-ONT-02, TG-ONT-03 | NMS 884274 | ont-wan-1\_show-logging\_2026-02-11.txt, 009860 and 009867; nms\_sysuptime\_2026-W07.csv (ont-ds-1 running since 02:45:41) | Recorded, from the router's own memory. Neither log server has it, see W07-012 |
| W07-014 | 2026-02-11 04:08 | 2026-02-11 04:12 | 0:04:21 | Vernon | vrn-as-3 | Freezer hall switch lost power or restarted by itself. First of two this week, see W07-027 | Interruption | Unplanned |   | 4.4 | TG-VRN-03, TG-VRN-04 | NMS 884301 | log-b, vrn-ds-1 043334 and 043337 | Recorded, from the neighboring switch's own clock (log-b clock was slow) |
| W07-015 | 2026-02-11 15:20 | 2026-02-11 15:20 |   | Ontario | ont-as-3 | Configuration session by wjohnson from 10.10.9.40 | Configuration | Planned |   |   |   | CHG-2615 | log-a 019086 | Recorded |
| W07-016 | 2026-02-11 17:02 | 2026-02-11 17:02 | 0:00:11 | Ontario | ont-wan-1 | 2 failed sign-ins, user rruiz, from 10.10.9.34 | Sign-in |   |   |   |   |   | log-a 009868 and 009869 | Recorded |
| W07-017 | 2026-02-11 17:05 | 2026-02-11 17:05 |   | Ontario | ont-wan-1 | Configuration session by rruiz from 10.10.9.34 | Configuration | No change found |   |   |   |   | log-a 009871 | Recorded |
| W07-018 | 2026-02-12 14:31 | 2026-02-12 14:31 |   | LAX | lax-wan-1 | Configuration session by rruiz from 10.10.9.34 | Configuration | Planned |   |   |   | CHG-2616 | log-a 044779 | Recorded |
| W07-019 | 2026-02-12 14:38 | 2026-02-12 14:38 |   | LAX | lax-wan-2 | Configuration session by rruiz from 10.10.9.34 | Configuration | Planned |   |   |   | CHG-2616 | log-a 063574 | Recorded |
| W07-020 | 2026-02-12 20:06 | 2026-02-12 20:14 | 0:07:54 | Burbank | bur-as-1 Gi1/0/11 | Gateway unplugged or disconnected at the switch port, then reconnected. No reason recorded | Interruption | Unplanned |   | 7.9 | TG-BUR-01 |   | log-a, bur-as-1 024411 and 024416 | Recorded by log-a. (The switch's own clock, 20 min slow, shows 19:46 to 19:54.) |
| W07-021 | 2026-02-12 22:06 | 2026-02-12 22:06 |   | LAX | lax-ds-dock | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2618 | log-a 085391 | Recorded |
| W07-022 | 2026-02-12 22:18 | 2026-02-12 22:26 | 0:08:15 | LAX | lax-ds-dock | Dock building switch restarted for a software upgrade. Dock coolers, dock offices and dispatch cut off | Interruption | Planned | 8.3 |   | lax-as-07, lax-as-08, TG-LAX-01 to TG-LAX-04 (no readings lost) | CHG-2618, NMS 884378 | log-a, lax-core-1 087732 and 087745 | Recorded |
| W07-023 | 2026-02-12 23:54 | 2026-02-12 23:54 |   | LAX | lax-ds-dock | Configuration session by edavis from 10.10.9.21 | Configuration | Planned |   |   |   | CHG-2618 | log-a 000037 | Recorded |
| W07-024 | 2026-02-13 00:02 | 2026-02-13 00:08 | 0:06:21 | LAX | lax-ds-dock | Second restart, to clear a fault in the switch's power-over-cable controller. Same areas cut off. Began after the approved window ended at 00:00:00, so it counts as unplanned | Interruption | Unplanned |   | 6.4 | lax-as-07, lax-as-08, TG-LAX-01 to TG-LAX-04 (no readings lost) | CHG-2618, NMS 884391 | log-a, lax-core-1 087746 and 087759 | Recorded |
| W07-025 | 2026-02-13 00:41 | 2026-02-13 01:06 | 0:25:16 | Long Beach | lgb-as-1 Gi1/0/9 | Gateway unplugged by the sanitation crew to wash the wall, then plugged back in | Interruption | Unplanned |   | 25.3 | TG-LGB-01 |   | log-a, lgb-as-1 017155 and 017160 | Recorded |
| W07-026 | 2026-02-13 10:24 | 2026-02-13 10:24 |   | Vernon | vrn-ds-1 | Configuration session by wjohnson from 10.20.9.12 | Configuration | Planned |   |   |   | CHG-2619 | log-a 043373 | Recorded |
| W07-027 | 2026-02-13 16:20 | 2026-02-13 16:25 | 0:04:24 | Vernon | vrn-as-3 | Freezer hall switch lost power or restarted by itself again. Its power unit is suspected; a spare is on order | Interruption | Unplanned |   | 4.4 | TG-VRN-03, TG-VRN-04 | NMS 884424, PO 40-11826 | log-a, vrn-ds-1 043383 and 043386 | Recorded |
| W07-028 | 2026-02-13 23:44 | 2026-02-13 23:44 | 0:00:23 | Vernon | vrn-as-2 | 3 failed sign-ins, user mjenkins, from 10.20.9.50 | Sign-in |   |   |   |   |   | log-a 046776 to 046778 | Recorded |
| W07-029 | 2026-02-14 00:12 | 2026-02-14 00:12 | 0:00:11 | Burbank | bur-as-1 | 2 failed sign-ins, user gsilva, from 10.40.9.15 | Sign-in |   |   |   |   |   | log-a 024472 and 024473 | Recorded by log-a. (The switch's own clock, 20 min slow, shows 23:52 on 02-13.) |
| W07-030 | 2026-02-14 05:12 | 2026-02-14 05:31 | 0:18:23 | LAX | lax-as-03 Gi1/0/21 | Gateway unplugged or disconnected at the switch port, then reconnected. No reason recorded | Interruption | Unplanned |   | 18.4 | TG-LAX-05 |   | log-a, lax-as-03 055095 and 055100 | Recorded |
| W07-031 | 2026-02-14 10:52 | 2026-02-14 13:33 | 2:40:50 | LAX | AFN/EVPL/004402 on lax-wan-1 | Primary carrier circuit went down 24 times, the last from 11:05:03 to 13:32:27. Carrier found a bad patch in its cabinet. Traffic moved to the secondary circuit (lax-wan-2). The four branch sites may have paused for up to 35 s at the first drop | Redundancy lost | Unplanned |   |   | none. No readings lost | Carrier ticket AFN-558377, NMS 884466 | log-a, lax-wan-1 044785 (first drop), 044883 (last drop), 044886 (link up) and 044890 (end); lax-wan-2 063580 | Recorded. End is when all four branch sites were using the circuit again |
| W07-032 | 2026-02-15 18:12 | 2026-02-15 18:12 |   | LAX | lax-core-1 | Configuration session by wjohnson from 10.10.9.40 | Configuration | No change found |   |   |   |   | log-a 087790 | Recorded |
| W07-033 | 2026-02-15 23:41 | Open at close |   | Ontario | AFN/EVPL/004418 on ont-wan-1 | Whole site stopped answering. Carrier ticket opened, cause not known when the week ended. Carried to W08 | Interruption | Unplanned |   | 19 | ont-wan-1, ont-ds-1, ont-as-1, ont-as-2, ont-as-3, TG-ONT-01, TG-ONT-02, TG-ONT-03 | Carrier ticket AFN-558402, NMS 884558 to 884571 | log-a, lax-wan-2 063585 and lax-wan-1 044894 | Start derived: the hub routers gave the site up at 23:41:42 and 23:41:43, 40 s after last hearing from it. Could be up to 10 s later |
| W07-034 |   |   |   | Long Beach | Corrects closed entry W06-011 | Start: was 2026-02-08 23:50:33, is 2026-02-08 23:37:59. Unplanned min in week 6: was 9.5, is 22.0. Week 6 unplanned total: was 55.1, is 67.6. Cold rooms sheet, TG-LGB-01, first missing reading: was 2026-02-08 23:51, is 2026-02-08 23:38 | Correction |   |   |   | TG-LGB-01 | W06-011, W07-001 | log-b, lax-wan-2 063559 and lax-wan-1 044764 | Was the time of the NMS alert, which comes after three missed polls. Now derived as in W07-001 |
| How to read this log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| log-a and log-b are the two servers that record messages from every network device. NMS is the monitoring system; it asks each device for an answer every 5 minutes and raises "Node Down" after 3 misses, so its alerts come later than the event. TG- numbers are the cold room temperature gateways, … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes are counted for interruptions only. "No change found" means no approved change in the calendar matches the session. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Logging interruptions**

| Periods when logging was interrupted |   |   |   |   |
|---|---|---|---|---|
| Source | Start (Pacific) | End (Pacific) | What was not recorded | How filled |
| log-b (Vernon) | 2026-02-10 19:01 | 2026-02-10 19:24 | Everything sent to log-b in these 23 min 18 s (W07-007). Start and end could each be out by 51 s | Fully, from log-a. No message numbers are missing |
| log-a (LAX) | 2026-02-11 01:11 | 2026-02-11 05:06 | Everything sent to log-a (W07-008) | From log-b, except for the next line |
| log-a and log-b together | 2026-02-11 02:31 | 2026-02-11 03:19 | All messages from LAX, Ontario, Burbank and Long Beach (W07-012). Vernon was recorded by log-b | In part. Ontario: the router's own memory (8 messages). All four sites: NMS polls every 5 minutes, and message numbers. These show no other site cut off and no cold room gateway port down at LAX, Burbank or Long Beach. A short event that left no other trace cannot be ruled out. 8 messages from … |
| Notes |   |   |   |   |
| 1. Not a gap: log-b shows no messages from 10:17 to 10:40 on 2026-02-12. Its clock had been 23 min 18 s slow since 02-10 19:24 and was set forward at 10:40:11. Message numbers run on without a break. Times that rest on log-b alone in that period are corrected in this log. |   |   |   |   |
| 2. log-b writes its times in UTC, which is 8 hours ahead of Pacific. The log-b file ends at 15:58:39 Pacific on Sunday 02-15. The last 8 hours of the week rest on log-a alone; no message numbers are missing from it. |   |   |   |   |
| 3. A site or switch that is cut off cannot reach either log server. Those periods are the interruptions in the Log sheet. Ontario was still in that state at the end of the week (W07-033). |   |   |   |   |

**Sheet: Cold rooms**

| Cold room readings missing from the historian |   |   |   |   |   |
|---|---|---|---|---|---|
| Gateway | Cold room | First missing reading | Last missing reading | Readings missing | Log entry |
| TG-LGB-01 | Long Beach: Commissary walk-in | 2026-02-08 23:38 | 2026-02-09 00:11 | 34 | W07-001 |
| TG-BUR-02 | Burbank: Production cooler | 2026-02-11 01:48 | 2026-02-11 02:09 | 22 | W07-010 |
| TG-BUR-03 | Burbank: Walk-in freezer | 2026-02-11 01:48 | 2026-02-11 02:09 | 22 | W07-010 |
| TG-VRN-01 | Vernon: Raw protein cooler | 2026-02-11 02:32 | 2026-02-11 03:09 | 38 | W07-011 |
| TG-VRN-02 | Vernon: Produce cooler | 2026-02-11 02:32 | 2026-02-11 03:09 | 38 | W07-011 |
| TG-VRN-03 | Vernon: Freezer hall north | 2026-02-11 02:32 | 2026-02-11 03:09 | 38 | W07-011 |
| TG-VRN-04 | Vernon: Freezer hall south | 2026-02-11 02:32 | 2026-02-11 03:09 | 38 | W07-011 |
| TG-VRN-05 | Vernon: Dock staging cooler | 2026-02-11 02:32 | 2026-02-11 03:09 | 38 | W07-011 |
| TG-ONT-03 | Ontario: Walk-in freezer (estimated, see note 4) | 2026-02-11 02:44 | 2026-02-11 02:50 | 7 | W07-013 |
| TG-VRN-03 | Vernon: Freezer hall north | 2026-02-11 04:09 | 2026-02-11 04:13 | 5 | W07-014 |
| TG-VRN-04 | Vernon: Freezer hall south | 2026-02-11 04:09 | 2026-02-11 04:13 | 5 | W07-014 |
| TG-BUR-01 | Burbank: Tray-set holding cooler | 2026-02-12 20:07 | 2026-02-12 20:15 | 9 | W07-020 |
| TG-LGB-01 | Long Beach: Commissary walk-in | 2026-02-13 00:42 | 2026-02-13 01:07 | 26 | W07-025 |
| TG-VRN-03 | Vernon: Freezer hall north | 2026-02-13 16:21 | 2026-02-13 16:25 | 5 | W07-027 |
| TG-VRN-04 | Vernon: Freezer hall south | 2026-02-13 16:21 | 2026-02-13 16:25 | 5 | W07-027 |
| TG-LAX-05 | LAX: Blast chiller hall | 2026-02-14 05:13 | 2026-02-14 05:32 | 20 | W07-030 |
| TG-ONT-01 | Ontario: Production cooler | 2026-02-15 23:42 | open at close |   | W07-033 |
| TG-ONT-02 | Ontario: Finished-tray cooler | 2026-02-15 23:42 | open at close |   | W07-033 |
| TG-ONT-03 | Ontario: Walk-in freezer | 2026-02-15 23:42 | open at close |   | W07-033 |
| Notes |   |   |   |   |   |
| 1. Every room and minute listed here needs the paper chart. "Missing" means the reading did not reach the historian. It says nothing about the temperature in the room. |   |   |   |   |   |
| 2. These minutes are worked out from the network record, not read from the historian. Each gateway keeps its last 10 readings and sends them when the connection returns, so a gap from a lost connection ends 10 readings before the connection came back. A gateway that loses power loses those readings … |   |   |   |   |   |
| 3. TG-LGB-01, 2026-02-08: the week 6 log gave the first missing reading as 23:51. It is 23:38. See W07-034. The connection stopped between 23:37:59 and 23:38:08, so the 23:38 reading is included to be safe. |   |   |   |   |   |
| 4. TG-ONT-03, 2026-02-11: the first missing reading is certain, the last is estimated. The moment the gateway got power back was not recorded. 02:50 is a cautious estimate, based on the switch's own connection returning at 02:48:57; the gap could have ended up to 3 readings sooner. |   |   |   |   |   |
| 5. TG-ONT-01, -02 and -03, 2026-02-15: Ontario was still cut off when the week ended. The last missing reading will be in the week 8 log. |   |   |   |   |   |
| 6. No readings missing all week: TG-LAX-01, -02, -03, -04 and -06. The dock coolers were cut off for 8 and 6 minutes (W07-022, W07-024), short enough for the gateways to send everything afterwards. The same is true of TG-ONT-01 and -02 on 2026-02-11 (W07-013), and of drops of under 30 seconds on … |   |   |   |   |   |

**Sheet: NMS alerts**

| NMS alerts accounted for (Node Down, Node Rebooted, Interface Down) |   |   |   |   |
|---|---|---|---|---|
| NMS event | Time | Node | Alert | Outcome |
| 884166 | 2026-02-09 14:05 | lax-core-1 | Interface Down | W07-004 |
| 884199 | 2026-02-10 04:15 | lax-core-2 | Node Rebooted | No entry: not a restart. The uptime counter reached its maximum after 497 days and began again from zero. The switch's message numbers carried on without resetting and none of its links dropped |
| 884222 | 2026-02-10 19:15 | log-b | Node Down | W07-007 |
| 884240 | 2026-02-11 01:25 | log-a | Node Down | W07-008 |
| 884247 | 2026-02-11 02:00 | bur-as-2 | Node Down | W07-010 |
| 884252 | 2026-02-11 02:45 | vrn-wan-1 | Node Down | W07-011 |
| 884255 | 2026-02-11 02:45 | vrn-ds-1 | Node Down | W07-011 |
| 884258 | 2026-02-11 02:45 | vrn-as-1 | Node Down | W07-011 |
| 884262 | 2026-02-11 02:45 | vrn-as-2 | Node Down | W07-011 |
| 884265 | 2026-02-11 02:45 | vrn-as-3 | Node Down | W07-011 |
| 884267 | 2026-02-11 02:45 | vrn-as-4 | Node Down | W07-011 |
| 884271 | 2026-02-11 02:45 | log-b | Node Down | W07-011 |
| 884274 | 2026-02-11 02:50 | ont-ds-1 | Node Rebooted | W07-013 |
| 884301 | 2026-02-11 04:15 | vrn-as-3 | Node Rebooted | W07-014 |
| 884378 | 2026-02-12 22:30 | lax-ds-dock | Node Rebooted | W07-022 |
| 884391 | 2026-02-13 00:10 | lax-ds-dock | Node Rebooted | W07-024 |
| 884424 | 2026-02-13 16:25 | vrn-as-3 | Node Rebooted | W07-027 |
| 884466 | 2026-02-14 11:10 | lax-wan-1 | Interface Down | W07-031 |
| 884558 | 2026-02-15 23:55 | ont-wan-1 | Node Down | W07-033 |
| 884562 | 2026-02-15 23:55 | ont-ds-1 | Node Down | W07-033 |
| 884565 | 2026-02-15 23:55 | ont-as-1 | Node Down | W07-033 |
| 884567 | 2026-02-15 23:55 | ont-as-2 | Node Down | W07-033 |
| 884571 | 2026-02-15 23:55 | ont-as-3 | Node Down | W07-033 |

**Sheet: Week totals**

| Service interruptions, week totals |   |   |
|---|---|---|
|   | Count | Minutes in week |
| Planned | 3 | 69.5 |
| Unplanned | 10 | 133.8 |
| 12 interruptions in all. W07-010 has both planned and unplanned minutes and is counted in both rows. |   |   |
| W07-001 began in week 6 and W07-033 was still open at the end of week 7. Only the minutes inside week 7 are counted. |   |   |
| Minutes are added across events, also where two sites were down at the same time. |   |   |

## NAL-2026-W07\_cover\_note.docx

[Open the file](output/NAL-2026-W07_cover_note.docx) · Word document, 38 KB

**To:** Guadalupe Wong, Food Safety; Danielle Kowalski, Customer Quality  
**From:** Josiah Rojas, Network Operations  
**Date:** February 17, 2026

Part of the network was cut off 12 times last week. In 13 of our 18 cold rooms this left minutes with no reading in the temperature historian. One interruption, at Ontario, was still open when the week ended. A missing reading means the record did not arrive. It does not tell us the room was warm.

##### What happened

- **Long Beach** lost its carrier line from 11:38 pm on Sunday, February 8 to 12:21 am on Monday.

- **Wednesday, early morning:** Burbank’s production area was cut off from 1:47 to 2:19 am for a planned part replacement, all of Vernon from 2:31 to 3:19 am for planned carrier work, and Ontario from 2:43 to 2:49 am when a switch restarted by itself.

- **Vernon freezer hall:** its switch restarted by itself on Wednesday at 4:08 am and Friday at 4:20 pm, about 4 minutes each time. We suspect its power unit. A spare is on order.

- **Three temperature units were unplugged or disconnected:** Burbank tray-set holding cooler (Thursday, 8:06 pm), Long Beach walk-in (Friday, 12:41 am, for wall washing) and LAX blast chiller hall (Saturday, 5:12 am).

- **LAX:** the dock network was restarted twice, late Thursday and just after midnight, and the main carrier line failed on Saturday while a second line carried the traffic. Neither cost us any cold room readings.

- **Ontario** lost its connection at 11:41 pm on Sunday, February 15.

##### What you need to act on

1.  **Guadalupe:** please pull the paper charts for the 19 gaps on the Cold rooms sheet.

2.  **Guadalupe:** the Long Beach gap on February 8 began at 11:38 pm, not 11:51 pm as the week 6 log said. If you have already pulled that chart, please add 11:38 to 11:50 pm.

3.  **Guadalupe:** all three Ontario rooms have readings missing from 11:42 pm on Sunday. This log cannot give the end. Please keep pulling charts until the historian shows readings again; the end time will be in the week 8 log.

4.  **Guadalupe:** we have no reason on record for the Burbank and LAX units being disconnected. Please ask the teams in those rooms.

5.  **Danielle:** we do not edit a closed log, so the week 6 correction is the last entry in this one (W07-034). Anyone who has the week 6 log needs week 7 with it. If you are asked about planned work: two jobs ran past their approved time, Burbank by 19 minutes and the second LAX dock restart by 8. Those minutes are logged as unplanned.

##### How far you can rely on the log

- **Times** are read from equipment records, mostly to the second. Where we had to work one out, the log says how and how far it could be off. One log server’s clock ran 23 minutes slow from Tuesday evening to Thursday morning, and we corrected for it.

- **One blind spot:** on Wednesday from 2:31 to 3:19 am neither log server received anything from LAX, Ontario, Burbank or Long Beach. Other records cover most of it and show no further cold room affected, but a short event could have gone unseen. Eight messages from the Burbank router are lost and we do not know what they said.

- **Cold room minutes** are worked out from network records, not read from the historian. One end time is an estimate (Ontario walk-in freezer, Wednesday). If the historian shows “no data” for a minute next to a gap, please pull that minute too.

## reply\_to\_dana.md

[Open the file](output/reply_to_dana.md) · text, 3 KB

**To:** Dana Herrera
**Subject:** RE: Network activity log for last week

Hi Dana,

The week 7 log and the cover note are finished and can go out as they are. Guadalupe needs to see two things first: the Long Beach gap on February 8 starts 13 minutes earlier than week 6 said, and Ontario was still down when the week ended. Please don't send the raw syslog files to anyone outside, because of the first two items below.

**Please act on today**

1. **A password is readable in both syslog files.** On Tuesday at 8:33 am someone typed what looks like a password into the user name box on lax-as-03. Ravi signed in from the same address 14 seconds later, so he should change his. The log says only that the text is withheld.
2. **The new monitoring read string is readable too.** Both hub routers logged it in plain text during CHG-2616 on Thursday. It needs changing again, with command logging set to hide it. We keep raw files for 13 months, so please also limit who can open them.
3. **Ontario (AFN-558402).** My files stop at midnight Sunday. Guadalupe needs the end time as soon as you have it.

**Your records to correct**

4. **Two changes ran past their windows.** CHG-2614 is marked completed in window, but the Burbank link came back at 2:19 am, not 1:59. Gabriel read the time off a switch whose clock is 20 minutes slow. For CHG-2618, the second dock restart began at 12:02 am. I logged 19.4 and 6.4 minutes as unplanned.
5. **Two configuration sessions have no change on the calendar:** Ravi on ont-wan-1 (Wednesday, 5:05 pm) and William on lax-core-1 (Sunday, 6:12 pm). The logs don't show what they changed.

**Where the log differs from the shift notes**

6. **lax-core-2 did not restart on Tuesday.** Its uptime counter rolled over after 497 days. It has nothing to do with tomorrow's power supply job (CHG-2621).
7. **The guard at Ontario was right.** ont-ds-1 restarted at 2:43 am Wednesday and the kitchen was offline for almost 7 minutes, too short for a Node Down alert. Please have its power feed or UPS checked.
8. **log-b has no 23-minute gap on Thursday.** My memory job on Tuesday paused it, and its clock then ran 23 minutes slow until Gabriel reset it. I should have checked the clock afterwards.

**Follow-ups**

9. **vrn-as-3** restarted twice last week, and the inventory shows another restart on January 23. Please chase PO 40-11826. Until it arrives, the two freezer hall gateways could move to another switch.
10. **bur-wan-1** wrote 8 messages during Wednesday's blind spot that nobody has. Could Gabriel pull its log buffer and interface history? The buffer has probably been overwritten by now.
11. **The three Burbank switches** are not syncing their clocks and lose about 5 seconds a day.
12. **Week 6, two entries I could not check without that week's files.** W06-006 may start about 40 seconds late, which would add a missing 14:08 reading at Long Beach on February 4. W06-007 says lax-wan-2 was down for a fan tray, but its uptime shows no restart since June 2025.

Josiah
