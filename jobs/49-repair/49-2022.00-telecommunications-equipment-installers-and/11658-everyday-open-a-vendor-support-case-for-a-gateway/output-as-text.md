# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TAC-SR-07\_WO-26-03187.docx

[Open the file](output/TAC-SR-07_WO-26-03187.docx) · Word document, 46 KB

**Talbridge Networks**

**TAC Service Request**

Form TAC-SR-07, Rev F. See guide TAC-G-002. Complete every field. Add table rows as needed.

##### 1. Customer and contract

| **Company**                    | Calloway Gulf Refining & Chemical                                        |
|--------------------------------|--------------------------------------------------------------------------|
| **Site name**                  | Ship Channel Complex (gateway is in Bldg 47, rm 104)                     |
| **Site address**               | 11800 Old Refinery Rd, Houston, TX 77015                                 |
| **TAC site ID**                | CGRC-HOU-01                                                              |
| **Contract number and line**   | TS-448210, line TS-448210-06 (TMG-B47)                                   |
| **Service level and end date** | Premium (24x7 TAC, 4-hour parts on chassis and modules). Ends 06/30/2026 |
| **Your reference number**      | WO-26-03187                                                              |
| **Date submitted**             | 03/13/2026                                                               |

##### 2. Contacts

[TABLE]

##### 3. Equipment

| **Gateway name and number**                      | TMG-B47, gateway 047                                                                         |
|--------------------------------------------------|----------------------------------------------------------------------------------------------|
| **Model and chassis serial no.**                 | TMG-450 (TMG-450-CH), serial TG45-21C30822                                                   |
| **Chassis HW rev / backplane rev**               | Chassis HW rev C / backplane rev 2                                                           |
| **Gateway firmware (active / standby)**          | Active 41.24 (bank A) / standby 41.16 (bank B). Config store schema 12, boot ROM 7.3         |
| **Call server release**                          | Concourse CS 8.1.3 (CCS-SHIP-A primary, CCS-SHIP-B secondary)                                |
| **Affected slot and module type**                | Slot 4, AM-24 (24-port analog)                                                               |
| **Module now in affected slot (serial, HW, FW)** | Serial 21TB30422, HW 3, FW 96. In slot 4 since 03/10/26 1033 local                           |
| **Other modules tried in that slot (serials)**   | 21TB30417 (original card, removed 03/05/26) and 23TB11183 (03/05 to 03/10/26, now in slot 5) |

##### 4. Severity

[TABLE]

##### 5. Problem description

[TABLE]

##### 6. Occurrences

*Unplanned occurrences only, oldest first.*

| **No.** | **Gateway time (UTC)** | **Local time**        | **Module serial in slot** | **Out of service (mm:ss)** | **Dump file, or "overwritten"** |
|---------|------------------------|-----------------------|---------------------------|----------------------------|---------------------------------|
| 1       | 2026-03-03 11:12:47    | 03/03/26 05:12:47 CST | 21TB30417                 | 03:51                      | overwritten                     |
| 2       | 2026-03-04 01:47:37    | 03/03/26 19:47:37 CST | 21TB30417                 | 04:05                      | overwritten                     |
| 3       | 2026-03-04 14:31:42    | 03/04/26 08:31:42 CST | 21TB30417                 | 03:38                      | overwritten                     |
| 4       | 2026-03-05 04:18:34    | 03/04/26 22:18:34 CST | 21TB30417                 | 04:21                      | overwritten                     |
| 5       | 2026-03-05 15:05:45    | 03/05/26 09:05:45 CST | 21TB30417                 | 03:28                      | overwritten                     |
| 6       | 2026-03-06 09:26:17    | 03/06/26 03:26:17 CST | 23TB11183                 | 03:57                      | overwritten                     |
| 7       | 2026-03-06 22:54:08    | 03/06/26 16:54:08 CST | 23TB11183                 | 04:00                      | overwritten                     |
| 8       | 2026-03-07 17:39:38    | 03/07/26 11:39:38 CST | 23TB11183                 | 04:02                      | overwritten                     |
| 9       | 2026-03-09 02:03:13    | 03/08/26 21:03:13 CDT | 23TB11183                 | 03:59                      | overwritten                     |
| 10      | 2026-03-10 04:50:34    | 03/09/26 23:50:34 CDT | 23TB11183                 | 03:43                      | am24_s4_20260310T045037Z.dmp    |
| 11      | 2026-03-10 12:22:16    | 03/10/26 07:22:16 CDT | 23TB11183                 | 03:28                      | am24_s4_20260310T122219Z.dmp    |
| 12      | 2026-03-10 22:41:36    | 03/10/26 17:41:36 CDT | 21TB30422                 | 03:35                      | am24_s4_20260310T224139Z.dmp    |
| 13      | 2026-03-11 09:08:54    | 03/11/26 04:08:54 CDT | 21TB30422                 | 04:22                      | am24_s4_20260311T090857Z.dmp    |
| 14      | 2026-03-11 13:57:48    | 03/11/26 08:57:48 CDT | 21TB30422                 | 03:52                      | am24_s4_20260311T135751Z.dmp    |
| 15      | 2026-03-11 23:36:33    | 03/11/26 18:36:33 CDT | 21TB30422                 | 03:57                      | am24_s4_20260311T233636Z.dmp    |
| 16      | 2026-03-12 17:14:24    | 03/12/26 12:14:24 CDT | 21TB30422                 | 03:55                      | am24_s4_20260312T171427Z.dmp    |
| 17      | 2026-03-13 11:29:04    | 03/13/26 06:29:04 CDT | 21TB30422                 | 03:28                      | am24_s4_20260313T112907Z.dmp    |

*Gateway time is UTC. Local is CST (UTC-6) through 03/07 and CDT (UTC-5) from 03/08/26, when daylight time started. No. 15 happened with the station cable unplugged from slot 4. Our own resets are left out: 03/04 reseat, 03/05 card change, 03/09 firmware reload, 03/10 card swap, 03/12 cold start.*

##### 7. Work done on site

| **Date / time (local)** | **Action**                                                                                                                       | **Result**                                                                                                                       | **By**   |
|-------------------------|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|----------|
| 03/04/26 1005-1052      | Procedure 7-4 step 1. Checked LEDs.                                                                                              | Normal. Trouble came back (No. 4).                                                                                               | L Mensah |
| 03/04/26 1005-1052      | Step 2. Checked power.                                                                                                           | PSU A and B OK, 119.6 VAC on both cords, UPS on line with no events. Trouble came back (No. 4).                                  | L Mensah |
| 03/04/26 1005-1052      | Step 3. Checked ground and room.                                                                                                 | Chassis to ground bar 0.2 ohm. Room 71 F, filter clean. Trouble came back (No. 4).                                               | L Mensah |
| 03/04/26 1052           | Step 4. Reseated the slot 4 card, 21TB30417.                                                                                     | No bent pins seen on the card or in the slot. Back up 1058. **Came back** 03/04 2218 (No. 4).                                    | L Mensah |
| 03/05/26 1340           | Step 5. Changed the slot 4 card. Out 21TB30417, in 23TB11183.                                                                    | Dial tone on all 22 working lines. **Came back** 03/06 0326 (No. 6).                                                             | L Mensah |
| 03/06/26 1605           | Checked the LAN port, SW-B47-01 Gi1/0/24.                                                                                        | 0 CRC, 0 input errors, 0 drops. Link had not gone down since the 02/21 upgrade. Trouble came back (No. 7).                       | S Ramos  |
| 03/08/26 2215           | Checked the log and the room door log.                                                                                           | Four drops so far with 23TB11183 (Nos. 6 to 9), same log sequence each time. Nobody was in the room. Trouble came back (No. 10). | H Fox    |
| 03/09/26 1415           | Step 6. Reloaded module firmware on slot 4, 23TB11183.                                                                           | FW 96, matches the 41.24 bundle. **Came back** 03/09 2350 (No. 10).                                                              | L Mensah |
| 03/09/26 1400-1500      | Pulled logs from TMG-ADM, TMG-B12 and TMG-B30, upgraded to 41.24 the same night.                                                 | No HBLOST on any of the three.                                                                                                   | L Mensah |
| 03/10/26 1030           | Step 7. Swapped the slot 4 and slot 5 cards. Slot 4 now 21TB30422, slot 5 now 23TB11183. Station cables stayed with their slots. | **Came back in slot 4** 03/10 1741 (No. 12), now with 21TB30422. Slot 5 has had no trouble with 23TB11183.                       | L Mensah |
| 03/11/26 0930-1100      | Moved the 8 critical lines from slot 4 to spare ports on slots 3 and 5.                                                          | Called each one, all good. Slot 4 still drops for the other 14.                                                                  | L Mensah |
| 03/11/26 1300-2010      | Step 8. Unplugged the 25-pair station cable from slot 4, 21TB30422, so the card had no lines on it.                              | **Came back with no cable connected,** 1836 (No. 15). Cable back on 2010, dial tone good.                                        | L Mensah |
| 03/12/26 0200           | Step 9. Cold start, both power cords out for 2 minutes. 21TB30422 in slot 4.                                                     | All modules up by 0208, test calls good, PRI up. **Came back** 03/12 1214 (No. 16) and 03/13 0629 (No. 17).                      | H Fox    |
| 03/13/26 0920           | Pulled the event log, show tech and all 8 dumps after No. 17.                                                                    | Procedure 7-4 is complete. Opening this case.                                                                                    | L Mensah |

[TABLE]

##### 8. Current state

[TABLE]

##### 9. Support requested

[TABLE]

[TABLE]

##### 10. Access

[TABLE]

##### 11. Attachments

| **File name**                  | **What it is**                                                                           |
|--------------------------------|------------------------------------------------------------------------------------------|
| TMG-B47_events_20260313.log    | Event log, complete export, 2026-03-02T00:06:52Z to 2026-03-13T14:17:36Z. Times are UTC. |
| WO-26-03187_extract.txt        | Event log extract for the three most recent occurrences, Nos. 15, 16 and 17.             |
| TMG-B47_show_tech_20260313.txt | Show tech, taken 2026-03-13T14:21:48Z, after No. 17.                                     |
| B47_dumps_0313.zip             | All 8 module dumps on flash, Nos. 10 to 17.                                              |
| None                           | No packet capture. TAC-G-002 section 5 says only if TAC asks.                            |

##### For TAC use

| **Case number**       |     |
|-----------------------|-----|
| **Engineer assigned** |     |
| **Received**          |     |

## WO-26-03187\_extract.txt

[Open the file](output/WO-26-03187_extract.txt) · text, 5 KB

```
=== Occurrence 15 (HBLOST 2026-03-11T23:36:33.400Z, slot 4, sn 21TB30422) ===
2026-03-11T23:31:44.366Z 120814 LINE-5-ROH slot=3 port=15 off-hook timeout, port in lockout
2026-03-11T23:34:49.531Z 120815 LINE-6-ROHCLR slot=3 port=15 on-hook
2026-03-11T23:35:00.840Z 120816 BPLINK-4-CRCERR slot=4 window=30s errs=13
2026-03-11T23:35:32.820Z 120817 BPLINK-4-CRCERR slot=4 window=30s errs=129
2026-03-11T23:36:04.448Z 120818 BPLINK-4-CRCERR slot=4 window=30s errs=326
2026-03-11T23:36:29.400Z 120819 MODMGR-4-HBMISS slot=4 miss=1
2026-03-11T23:36:31.400Z 120820 MODMGR-4-HBMISS slot=4 miss=2
2026-03-11T23:36:33.400Z 120821 MODMGR-2-HBLOST slot=4 type=AM-24 sn=21TB30422 miss=3 module not responding
2026-03-11T23:36:33.412Z 120822 MODMGR-3-MODDOWN slot=4 ports=01-24 state=out-of-service
2026-03-11T23:36:33.457Z 120823 H248-5-SVCCHG slot=4 ports=01-24 method=forced reason=905 sent peer=10.47.0.21 ack=ok
2026-03-11T23:36:36.500Z 120824 DUMP-5-WRITE file=/flash/dump/am24_s4_20260311T233636Z.dmp bytes=1522409
2026-03-11T23:36:39.400Z 120825 MODMGR-3-RESET slot=4 reason=HB_TIMEOUT(0x21) action=auto
2026-03-11T23:36:54.559Z 120826 MODMGR-6-BOOT slot=4 type=AM-24 sn=21TB30422
2026-03-11T23:37:11.493Z 120827 MODMGR-6-FWLOAD slot=4 fw=96 source=flash verify=ok
2026-03-11T23:39:44.061Z 120828 ENV-6-POLL inlet=22.7C psuA=ok psuB=ok rail5=5.02 rail3v3=3.31 railneg48=-48.1 fan=ok
2026-03-11T23:39:54.313Z 120829 MODMGR-6-SELFTEST slot=4 result=pass
2026-03-11T23:40:21.317Z 120830 LINE-6-PORTINIT slot=4 ports=01-24
2026-03-11T23:40:25.502Z 120831 H248-6-STATS peer=10.47.0.21 link=up timeouts=0 rtt=1ms
2026-03-11T23:40:30.400Z 120832 MODMGR-5-INSVC slot=4 type=AM-24 sn=21TB30422 state=in-service down_for=03:57

=== Occurrence 16 (HBLOST 2026-03-12T17:14:24.214Z, slot 4, sn 21TB30422) ===
2026-03-12T17:06:36.332Z 121037 NTP-6-SYNC server=10.47.2.10 stratum=3 offset=-0.32ms
2026-03-12T17:09:43.464Z 121038 ENV-6-POLL inlet=21.4C psuA=ok psuB=ok rail5=5.03 rail3v3=3.31 railneg48=-48.4 fan=ok
2026-03-12T17:10:24.881Z 121039 H248-6-STATS peer=10.47.0.21 link=up timeouts=0 rtt=2ms
2026-03-12T17:12:40.500Z 121040 LINE-5-ROH slot=5 port=19 off-hook timeout, port in lockout
2026-03-12T17:12:53.917Z 121041 BPLINK-4-CRCERR slot=4 window=30s errs=6
2026-03-12T17:13:22.708Z 121042 BPLINK-4-CRCERR slot=4 window=30s errs=64
2026-03-12T17:13:53.348Z 121043 BPLINK-4-CRCERR slot=4 window=30s errs=372
2026-03-12T17:14:20.214Z 121044 MODMGR-4-HBMISS slot=4 miss=1
2026-03-12T17:14:22.214Z 121045 MODMGR-4-HBMISS slot=4 miss=2
2026-03-12T17:14:24.214Z 121046 MODMGR-2-HBLOST slot=4 type=AM-24 sn=21TB30422 miss=3 module not responding
2026-03-12T17:14:24.226Z 121047 MODMGR-3-MODDOWN slot=4 ports=01-24 state=out-of-service
2026-03-12T17:14:24.271Z 121048 H248-5-SVCCHG slot=4 ports=01-24 method=forced reason=905 sent peer=10.47.0.21 ack=ok
2026-03-12T17:14:27.350Z 121049 DUMP-5-WRITE file=/flash/dump/am24_s4_20260312T171427Z.dmp bytes=1515675
2026-03-12T17:14:30.214Z 121050 MODMGR-3-RESET slot=4 reason=HB_TIMEOUT(0x21) action=auto
2026-03-12T17:14:45.183Z 121051 MODMGR-6-BOOT slot=4 type=AM-24 sn=21TB30422
2026-03-12T17:14:55.754Z 121052 LINE-6-ROHCLR slot=5 port=19 on-hook
2026-03-12T17:15:02.166Z 121053 MODMGR-6-FWLOAD slot=4 fw=96 source=flash verify=ok
2026-03-12T17:17:36.063Z 121054 DSP-6-USAGE slot=8 in_use=13 peak_hr=14 of=160 denied=0
2026-03-12T17:17:43.672Z 121055 MODMGR-6-SELFTEST slot=4 result=pass
2026-03-12T17:18:10.144Z 121056 LINE-6-PORTINIT slot=4 ports=01-24
2026-03-12T17:18:19.214Z 121057 MODMGR-5-INSVC slot=4 type=AM-24 sn=21TB30422 state=in-service down_for=03:55

=== Occurrence 17 (HBLOST 2026-03-13T11:29:04.865Z, slot 4, sn 21TB30422) ===
2026-03-13T11:25:37.359Z 121223 DS1-6-PMHOUR slot=2 span=1 es=0 ses=0 uas=0 slips=0
2026-03-13T11:27:33.670Z 121224 BPLINK-4-CRCERR slot=4 window=30s errs=8
2026-03-13T11:28:03.540Z 121225 BPLINK-4-CRCERR slot=4 window=30s errs=125
2026-03-13T11:28:33.545Z 121226 BPLINK-4-CRCERR slot=4 window=30s errs=811
2026-03-13T11:29:00.865Z 121227 MODMGR-4-HBMISS slot=4 miss=1
2026-03-13T11:29:02.865Z 121228 MODMGR-4-HBMISS slot=4 miss=2
2026-03-13T11:29:04.865Z 121229 MODMGR-2-HBLOST slot=4 type=AM-24 sn=21TB30422 miss=3 module not responding
2026-03-13T11:29:04.877Z 121230 MODMGR-3-MODDOWN slot=4 ports=01-24 state=out-of-service
2026-03-13T11:29:04.922Z 121231 H248-5-SVCCHG slot=4 ports=01-24 method=forced reason=905 sent peer=10.47.0.21 ack=ok
2026-03-13T11:29:07.950Z 121232 DUMP-5-WRITE file=/flash/dump/am24_s4_20260313T112907Z.dmp bytes=1490914
2026-03-13T11:29:10.865Z 121233 MODMGR-3-RESET slot=4 reason=HB_TIMEOUT(0x21) action=auto
2026-03-13T11:29:25.713Z 121234 MODMGR-6-BOOT slot=4 type=AM-24 sn=21TB30422
2026-03-13T11:29:42.885Z 121235 MODMGR-6-FWLOAD slot=4 fw=96 source=flash verify=ok
2026-03-13T11:31:56.036Z 121236 MODMGR-6-SELFTEST slot=4 result=pass
2026-03-13T11:32:23.417Z 121237 LINE-6-PORTINIT slot=4 ports=01-24
2026-03-13T11:32:32.865Z 121238 MODMGR-5-INSVC slot=4 type=AM-24 sn=21TB30422 state=in-service down_for=03:28
```
