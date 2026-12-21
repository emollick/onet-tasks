# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2026-0147\_Activity\_Record.docx

[Open the file](output/CHG-2026-0147_Activity_Record.docx) · Word document, 119 KB

| Supplier | Berryessa Circuit Works, Inc., San Jose                    | Our reference | CHG-2026-0147                  |
|----------|------------------------------------------------------------|---------------|--------------------------------|
| To       | Maria Day, Supplier Quality, Vasona Cardiac, Inc.          | Agreement     | QA-VC-014 Rev D, section 7.4.3 |
| Work     | Replacement of the network switch serving Test, Building B | Times         | Pacific Daylight Time, 24-hour |

#### 1. Summary

On the night of August 8 to 9 we replaced the network switch that serves the test area in Building B. At 01:52:23 on August 9, six seconds after the new switch was connected, our central switch lost the settings for the five networks that serve the production floor. Assembly, test and shipping kept working and held their results at each station, but the results could not reach MES.

- **Missing results.** Yes, 78 results for your boards are missing from MES. All are from ICT-2, lot VC26-3317, sequence 48219 to 48296. Nothing is missing from AOI-3, FCT-3, FCT-4 or PACK-2 for that night.

- **Interruption.** All five Vasona stations had more than 60 minutes of counted time. The longest was PACK-2, at 2:18:56. AOI-3 and PACK-2 were not in our notice of July 31.

- **Cause.** The new switch was a spare that still held a network list from 2021. Our central switch took that list as the newer one and replaced its own.

- **Still open.** The temperature and humidity sensors in your consigned stores cage were not restored. The spare link to shipping (PACK-2) is still off, and the corrections made on the new switch were not saved. See section 6.

#### 2. Interruption at each Vasona station

The start is the last result MES received before the break and the end is the first it received after it (7.4.1). Fractions of a second are dropped.

| **Station** | **Start**       | **End**         | **Total time** | **Inside planned window** | **Counted time** |
|-------------|-----------------|-----------------|----------------|---------------------------|------------------|
| **ICT-2**   | Aug 8, 23:17:08 | Aug 9, 04:46:38 | 5:29:30        | 3:42:52                   | **1:46:38**      |
| **FCT-3**   | Aug 8, 23:16:15 | Aug 9, 04:46:33 | 5:30:18        | 3:43:45                   | **1:46:33**      |
| **FCT-4**   | Aug 8, 23:16:52 | Aug 9, 04:46:56 | 5:30:04        | 3:43:08                   | **1:46:56**      |
| **AOI-3**   | Aug 9, 01:51:33 | Aug 9, 04:08:04 | 2:16:31        | None: not in notice       | **2:16:31**      |
| **PACK-2**  | Aug 9, 01:50:02 | Aug 9, 04:08:58 | 2:18:56        | None: not in notice       | **2:18:56**      |

Debra Ford sent written notice on Friday, July 31 at 16:42, five full Business Days (August 3 to 7) before the window opened at 23:00 on August 8. It named in-circuit and functional test only. Time up to 03:00 is therefore not counted for ICT-2, FCT-3 and FCT-4 (7.4.2), and all of it is counted for AOI-3 and PACK-2.

(picture: Timeline from 23:00 to 05:00 showing when each Vasona station was interrupted, split into planned time and counted time, with four events marked A to D.)

Figure 1. Interruption by station. **A** 01:52:17, new switch connected. **B** 03:04:21, central switch restarted. **C** 04:07:34, first production network back on the central switch. **D** 04:46:29, test stations reconnected.

#### 3. Results not held in MES

| **Station** | **Lot**   | **Held at the station, then received** | **Not held in MES**                       |
|-------------|-----------|----------------------------------------|-------------------------------------------|
| **ICT-2**   | VC26-3317 | 202, received 04:46:38 to 04:48:22     | **78: sequence 48219 to 48296, unbroken** |
| **FCT-3**   | VC26-3315 | 85, received 04:46:33 to 04:47:16      | None                                      |
| **FCT-4**   | VC26-3315 | 84, received 04:46:56 to 04:47:39      | None                                      |
| **AOI-3**   | VC26-3321 | 149, received 04:08:04 to 04:09:20     | None                                      |
| **PACK-2**  | VC26-3309 | 55, received 04:08:58 to 04:09:26      | None                                      |

Each station can hold its latest 200 results. ICT-2 was off for 5:29:30 and tested 278 units in that time, 78 more than it can hold. The first result was lost at 03:14:35, when the 201st was stored, and from then on each new result pushed out the oldest. (The 202 received include two tested while the store was emptying.) MES has neither a pass nor a fail for these 78 units. They were tested between 23:17:07 on August 8 and 00:51:41 on August 9 by the station's clock.

Under section 7.4.4 the 78 units are treated as untested and do not ship until each result is recovered or the unit is retested. Lot VC26-3317 was in our plant on August 11. We checked sequence numbers in every result MES received from 21:00:08 on August 8 to 05:59:55 on August 9.

#### 4. Cause

**How the network is arranged.** Each area of the plant has its own separate network: assembly, test, shipping, handheld scanners, sensors, offices and phones. One central switch in Building A connects them all. Three smaller switches in Building B connect to it: closet B1 serves assembly (AOI-3), B2 serves test (ICT-2, FCT-3, FCT-4) and your stores cage, and B3 serves shipping (PACK-2). The switches share one list of networks. The list has a version number, and a switch that meets a higher number replaces its own list with the one it has met.

**What went wrong.** The new switch came from our Milpitas lab, which closed in 2021, and had been boxed since. It still held the lab's list, version 187. The plant's list was at version 63 and the lab had used the same group name, so the central switch took the 2021 list as the newer one. That list had none of the five production networks. They stopped at 01:52:23, and B1 and B3 lost them as well.

| **Network list**        | **New switch, before it was connected** | **Central switch, Aug 8, 02:00:07** | **Central switch, Aug 9, 02:43:24** |
|-------------------------|-----------------------------------------|-------------------------------------|-------------------------------------|
| **Version**             | 187                                     | 63                                  | 187                                 |
| **Last changed**        | Nov 19, 2021, 22:14:07                  | Feb 11, 2025, 10:41:56              | Nov 19, 2021, 22:14:07              |
| **Fingerprint begins**  | 5E1B C490                               | A347 19EE                           | 5E1B C490                           |
| **Production networks** | None                                    | All five                            | None                                |

**Why test came back later.** The settings file loaded on the new switch limited its link to the central switch to the office, server, phone and management networks. The old switch had no such limit. The test network was back on the central switch at 04:08:07, but the test stations stayed off until this limit was corrected at 04:46:29.

**Why it was not caught sooner.** The old list was on the screen when the spare was prepared, but the approved steps did not call for clearing or comparing it. From 02:09:40 to 02:24:08 the new switch was disconnected and nothing recovered, which was read as ruling it out. In fact the central switch had already replaced its own list, and disconnecting the new one could not undo that.

**What it was not.** The restart of the central switch at 03:04:21 neither caused nor cured the fault: the 02:43:24 reading in the table was taken before it. Our support vendor closed its case as a probable network loop. The switch readings do not support that, and they show no hardware fault.

#### 5. Actions taken, in order

The last column gives the main source and the row in our activity register, where the full source is recorded. The three shaded rows are the actions that took production or the whole site off the network. Steps 1 to 7 are those of the approved change.

| **Time**                    | **Person**                        | **What was done**                                                                                                                                                         | **Effect on service**                                                                                                                                                                  | **Source, register row**             |
|-----------------------------|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------|
| Aug 8, 16:05:33 to 16:33:15 | Dakota Munoz                      | Step 1. Prepared the spare on the bench: loaded its settings from a file, set its address, saved.                                                                         | No effect. Not yet connected.                                                                                                                                                          | Console; chat: 4, 5                  |
| 23:16:20                    | Dakota Munoz                      | Step 2. Asked Mei Mejia to confirm the test stations were set to hold results.                                                                                            | No effect.                                                                                                                                                                             | Chat: 8                              |
| 23:16:58                    | Mei Mejia                         | Step 2. Confirmed that all six were set to hold results.                                                                                                                  | No effect.                                                                                                                                                                             | Chat: 9                              |
| 23:17:52                    | Dakota Munoz                      | Step 3. Turned off the central switch's link to the old switch.                                                                                                           | Test stations, test office and stores cage sensors go off the network. **ICT-2, FCT-3 and FCT-4 stop reporting, as planned.**                                                          | Central switch log: 10               |
| 23:19:05 to Aug 9, 00:34:11 | Dakota Munoz                      | Step 4. Removed the old switch.                                                                                                                                           | No further effect.                                                                                                                                                                     | Chat: 11                             |
| 00:38:47 to 01:40:34        | Dakota Munoz                      | Step 4. Fetched other rails because the kit did not fit, then mounted the new switch and moved the cables.                                                                | No further effect.                                                                                                                                                                     | Badge; console: 13, 14               |
| 01:40:34 to 01:46:07        | Dakota Munoz                      | Step 5. Powered on the new switch, checked fans and power, saved.                                                                                                         | No effect. Not yet connected.                                                                                                                                                          | Console: 15, 16                      |
| 01:51:44                    | Dakota Munoz                      | Step 6. Turned on the central switch's link to the new switch. Link up at 01:52:17.                                                                                       | The central switch takes the 2021 list. At 01:52:23 assembly, shipping, scanners and sensors go off. **AOI-3 and PACK-2 stop reporting.** Test office returns. Test stations stay off. | Command log; central switch log: 17  |
| 01:58:40 to 02:02:20        | Dakota Munoz                      | Checked the B1 switch after Oscar Russell reported at 01:57:44 that assembly and shipping had stopped.                                                                    | No effect. Nothing changed.                                                                                                                                                            | Command log; chat: 19, 20            |
| 02:09:40                    | Dakota Munoz                      | Turned off the link to the new switch, to rule it out.                                                                                                                    | Nothing recovered. Test office off again.                                                                                                                                              | Central switch log: 23               |
| 02:24:08                    | Dakota Munoz                      | Turned the link to the new switch back on.                                                                                                                                | Test office back. No other change.                                                                                                                                                     | Central switch log: 25               |
| 02:26:05                    | Katherine Abernathy               | Asked Gabriel Fuller to go in. He reached the main network room at 02:55:58.                                                                                              | No effect.                                                                                                                                                                             | Chat; badge: 26, 35                  |
| 02:31:18                    | Dakota Munoz                      | Opened a case with our support vendor, Redwood Junction.                                                                                                                  | No effect.                                                                                                                                                                             | Vendor case: 27                      |
| 02:35:50                    | Astrid McDonald, Redwood Junction | Suspected a loop. Advised turning off one of the two links to B1 and to B3.                                                                                               | No effect.                                                                                                                                                                             | Vendor case: 28                      |
| 02:38:12                    | Dakota Munoz                      | Turned off the second link to B1.                                                                                                                                         | Nothing recovered. B1 left on one link.                                                                                                                                                | Central switch log: 30               |
| 02:38:51                    | Dakota Munoz                      | Turned off the second link to B3.                                                                                                                                         | Nothing recovered. B3 left on one link.                                                                                                                                                | Central switch log: 31               |
| 02:43:08 to 02:47:12        | Dakota Munoz                      | Copied readings from the central switch and sent them to the vendor.                                                                                                      | No effect. The readings show the 2021 list.                                                                                                                                            | Command log; vendor case: 33, 34     |
| 02:56:33                    | Astrid McDonald, Redwood Junction | Recommended restarting the central switch.                                                                                                                                | No effect.                                                                                                                                                                             | Vendor case: 36                      |
| 02:59:15                    | Dakota Munoz                      | Asked Katherine Abernathy to approve the restart.                                                                                                                         | No effect.                                                                                                                                                                             | Chat: 38                             |
| 03:03:48                    | Gabriel Fuller                    | Saved the central switch's settings.                                                                                                                                      | No effect.                                                                                                                                                                             | Command log: 39                      |
| 03:04:21                    | Gabriel Fuller                    | Restarted the central switch.                                                                                                                                             | **Whole site off the network, desk phones included, from 03:04:27 to 03:12:38.** Offices and phones then return. Production does not.                                                  | Central switch log: 40, 43           |
| 03:10:31                    | Katherine Abernathy               | Approved the restart, which had already begun.                                                                                                                            | No effect.                                                                                                                                                                             | Chat: 42                             |
| 03:22:47 to 03:30:41        | Gabriel Fuller and Dakota Munoz   | At the new switch: found the production networks missing, set it to keep its own list, and added assembly, test, shipping and scanners. The sensor network was not added. | Nothing recovered.                                                                                                                                                                     | Console; badge: 46                   |
| 03:56:30 to 03:57:50        | Gabriel Fuller                    | Checked B1 and found the same networks missing. Returned to the main network room.                                                                                        | No effect.                                                                                                                                                                             | Command log; badge: 48, 49           |
| 04:07:19 to 04:09:44        | Gabriel Fuller                    | Created the five production networks again on the central switch: assembly 04:07:19, test 04:07:51, shipping 04:08:28, scanners 04:08:58, sensors 04:09:31.               | **AOI-3 reports from 04:08:04 and PACK-2 from 04:08:58.** Scanners and other floor sensors return. Test stations and stores cage sensors stay off.                                     | Command log; MES: 51, 52, 53, 55, 56 |
| 04:33:10 to 04:46:31        | Dakota Munoz                      | At the new switch: found the limit on its link and added the production networks.                                                                                         | **FCT-3 reports from 04:46:33, ICT-2 from 04:46:38, FCT-4 from 04:46:56.** Last held result received at 04:48:22.                                                                      | Console; MES: 61, 63                 |
| 04:58:08                    | Gabriel Fuller                    | Turned the second link to B1 back on. The second link to B3 was not turned on.                                                                                            | B1 has its spare link again. B3 does not.                                                                                                                                              | Central switch log: 64               |
| 04:59:10                    | Gabriel Fuller                    | Saved the central switch's settings.                                                                                                                                      | No effect.                                                                                                                                                                             | Command log: 65                      |
| 05:10                       | Mei Mejia                         | Step 7. Checked the station queues: all six at zero.                                                                                                                      | No effect. An empty queue did not show the 78 results already lost.                                                                                                                    | Email: 67                            |
| 05:22:40                    | Gabriel Fuller                    | Acknowledged all 31 monitoring alerts from the night.                                                                                                                     | No effect on service. Four sensor alerts still active left the display.                                                                                                                | Monitoring: 69                       |
| 05:31                       | Dakota Munoz                      | Closed the change. Step 8, labeling and storing the old switch, was left open.                                                                                            | No effect. Condition as in section 6.                                                                                                                                                  | Change record: 70                    |

#### 6. Condition when work ended

Work ended at 05:31 on August 9. The evidence is the switch backups of August 12 (02:00 to 02:01) and the monitoring export of 08:00:14 that day.

| **Item**                                                | **Condition**                                                                                                                             | **What it means for Vasona**                                                                                                                                                      |
|---------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Reporting to MES**                                    | Working at all five Vasona stations. All production networks present on the central switch.                                               | Results received normally to the end of the MES data we reviewed, 05:59:55 on August 9.                                                                                           |
| **Stores cage sensors: dry cabinet DC-4 and open cage** | **Not restored.** Off the network since 23:17:52 on August 8. The sensor network was not added to the new switch. Still off on August 12. | The gap passed four hours at 03:17:52 on August 9, so section 6.3.2 applies. Our files do not show whether the sensors stored readings, or what control was used in the meantime. |
| **Second link to B3 (shipping)**                        | **Temporary measure still in place.** Turned off at 02:38:51 on August 9 for fault finding and not turned back on.                        | PACK-2 works, on one link. If that link fails, PACK-2 stops reporting.                                                                                                            |
| **New switch: settings not saved**                      | **Temporary.** The corrections made after 03:22:47 are in working memory only. The last save was at 01:46:07, before them.                | If the new switch loses power, ICT-2, FCT-3 and FCT-4 stop reporting until the link is corrected again.                                                                           |
| **New switch: own network list**                        | **Temporary measure still in place.** It no longer shares the central list.                                                               | No effect on results. Later network changes have to be made on it by hand.                                                                                                        |
| **New switch: logs, clock, logins**                     | **Not restored.** It does not send logs to our log server, its clock is not set, and it uses a shared login.                              | No effect on results. Work done on it is not recorded by name.                                                                                                                    |

#### 7. Where the times and names come from

| **Source**                    | **Used for**                           | **How it was put into Pacific time**                                                                                                        |
|-------------------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **Central switch log**        | Links, networks and restart            | Already Pacific. The reference for the others.                                                                                              |
| **Command log**               | Commands under a named login           | Its clock ran fast by 6 min 48 s, measured on seven logins recorded in both logs. Subtracted.                                               |
| **Console of the new switch** | Work at the new switch                 | It counts from power-on. Matched to five link events in the switch logs, good to one second. Session start times are from the laptop clock. |
| **MES gateway**               | Station start, end and missing results | Receipt time, converted from UTC.                                                                                                           |
| **Door badge**                | Who was where                          | The controller ignores daylight saving. One hour added.                                                                                     |
| **Vendor case; team chat**    | Advice, requests and approvals         | Two hours subtracted from US Central; chat converted from UTC.                                                                              |
| **Change record; email**      | 05:10 and 05:31 only                   | To the minute. No log gives these two.                                                                                                      |

People are named from their own login, badge or chat account. The new switch has a shared login, so work there is named from badge and chat. Both Gabriel Fuller and Dakota Munoz were at it from 03:22:47 to 03:30:41 and no source shows who typed, so both are named. Dakota Munoz is Network Technician, Gabriel Fuller is Systems and Network Administrator, Oscar Russell is Production Manager, nights, and Mei Mejia answered for the test stations. Astrid McDonald is a Redwood Junction engineer who worked remotely.

**Approved for issue**

[TABLE]

## CHG-2026-0147\_Activity\_Register.xlsx

[Open the file](output/CHG-2026-0147_Activity_Register.xlsx) · Excel workbook, 37 KB

**Sheet: Register**

| Activity register, CHG-2026-0147: replacement of switch SJ-IDF-B2, August 8 to 9, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In house only. Backs the activity record, which cites these row numbers. All times are Pacific Daylight Time, 24-hour, cut to the whole second. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Until is filled where the action ran over a span or only its limits are known. Times shown without seconds come from a form or email that gives none. A read-only session is one row; each change is its own row. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row | Date | Local time | Until | Person | Device or place | What was done | What came of it | Source | Time as written in the source | Correction applied | Kind of time | How the person was identified | Change record step |
| 1 | 2026-08-08 14:40 | 2026-08-08 14:40 | 2026-08-08 14:43 | Dakota Munoz | SJ-IDF-B2, old (IT-2206) | Checked fans, ports and neighbors on the old switch (read only). | Fan 1 at zero rpm, reported in chat at 14:49:02. No effect on service. | tacacs\_acct.log, line 5; end: tacacs\_acct.log, line 9; net-ops\_channel\_export.json, message 3 | Aug  8 14:47:39 to Aug  8 14:50:19 | Minus 6 min 48 s | Logged, corrected | Own login | Before staging |
| 2 | 2026-08-08 15:12 | 2026-08-08 15:12 | 2026-08-08 15:14 | Dakota Munoz | SJ-CORE-1 (core) | Checked neighbors and port Te1/0/6 (read only). | No change. No effect on service. | tacacs\_acct.log, line 10; end: tacacs\_acct.log, line 13; loghost\_2026-08-08\_09.log, line 506 | Aug  8 15:18:52 to Aug  8 15:20:52 | Minus 6 min 48 s | Logged, corrected | Own login | Before staging |
| 3 | 2026-08-08 15:40 | 2026-08-08 15:40 |   | Dakota Munoz | MDF-A | Entered MDF-A, where the spare was staged. | Start of staging. The config file on the USB stick is stamped 15:41:10. | site\_exports\_2026-08-12.xlsx, Door badge row 11; NET-LT-03\_putty.log, line 89 | 2026-08-08 14:40:19 | Plus 1 h | Logged, corrected | Badge | Step 1 |
| 4 | 2026-08-08 16:05 | 2026-08-08 16:05 |   | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Opened the console on spare IT-3381 (S/N FDO1734R0K2) and ran show version, show vtp status and show vlan brief. | Screen showed VLAN list revision 187, group BCW-SJ, client mode, last changed 11-19-21 by 10.40.99.1, with no VLAN 30, 35, 40, 60 or 70. Not connected to the network, so no effect on service. | NET-LT-03\_putty.log, line 1; lines 42 to 88 | 2026.08.08 16:05:33 | None | Laptop clock | Chat and change record step 1; console login carries no name | Step 1 |
| 5 | 2026-08-08 16:05 | 2026-08-08 16:05 | 2026-08-08 16:33 | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Loaded BCW-ACC-B2.cfg from USB, set the netadmin login, removed the lab login, set address 10.20.99.12 and gateway, checked fans, saved. | Saved. The VLAN list was not cleared or compared. The file limited the uplink to VLANs 1, 10, 15, 20, 99 and pointed logging and time to 10.40.15.x. No effect on service. | NET-LT-03\_putty.log, line 1; end: net-ops\_channel\_export.json, message 5; NET-LT-03\_putty.log, lines 92 to 115 and 260 to 264; SJ-IDF-B2\_backups.txt, Aug 12 pull; CHG-2026-0147.pdf, step 1 gives 16:30 | 2026.08.08 16:05:33 to ts 1786231995.157081 | None | Laptop clock | Chat and change record step 1 | Step 1 |
| 6 | 2026-08-08 22:47 | 2026-08-08 22:47 |   | Dakota Munoz | Building B | Reported going into Building B. | Badge shows B-WEST 22:49:06 and IDF-B2 22:53:21. | net-ops\_channel\_export.json, message 6; site\_exports\_2026-08-12.xlsx, Door badge rows 14, 15 | ts 1786254450.621400 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 7 | 2026-08-08 23:14 | 2026-08-08 23:14 |   | Dakota Munoz | SJ-CORE-1 (core) | Logged in and checked port status and neighbors (read only). | No change. | loghost\_2026-08-08\_09.log, line 1705; tacacs\_acct.log, lines 14 to 16 | Aug  8 23:14:08.657 PDT | None | Logged | Own login | Step 3 |
| 8 | 2026-08-08 23:16 | 2026-08-08 23:16 |   | Dakota Munoz | Six test stations | Asked Mei Mejia to confirm the test stations were set to hold results locally. | Answered at 23:16:58. | net-ops\_channel\_export.json, message 7 | ts 1786256180.462804 | Epoch to PDT | Chat message time | Chat name | Step 2 |
| 9 | 2026-08-08 23:16 | 2026-08-08 23:16 |   | Mei Mejia | Six test stations | Confirmed that all six test stations were set to hold results locally. | Go-ahead given. Each station holds its latest 200 results. | net-ops\_channel\_export.json, message 8; CHG-2026-0147.pdf, section 3 | ts 1786256218.522502 | Epoch to PDT | Chat message time | Chat name | Step 2 |
| 10 | 2026-08-08 23:17 | 2026-08-08 23:17 |   | Dakota Munoz | SJ-CORE-1 (core) | Shut port Te1/0/6, the uplink to the old switch. | Six test stations, test office desks and phones, stores cage and test area sensors, four access points went off the network. ICT-2, FCT-3 and FCT-4 stopped reporting, as planned. | loghost\_2026-08-08\_09.log, line 1712; tacacs\_acct.log, line 19; change record gives 23:18 | Aug  8 23:17:52.949 PDT | None | Logged | Own login | Step 3 |
| 11 | 2026-08-08 23:19 | 2026-08-08 23:19 | 2026-08-09 00:34 | Dakota Munoz | SJ-IDF-B2, old (IT-2206) | Removed the old switch. | Out by 00:34:11. Rail kit was the wrong type. No further effect on service. | net-ops\_channel\_export.json, message 9; end: net-ops\_channel\_export.json, message 10 | ts 1786256345.403262 to ts 1786260851.474228 | Epoch to PDT | Chat message time | Chat name | Step 4 |
| 12 | 2026-08-09 00:36 | 2026-08-09 00:36 |   | Katherine Abernathy | Chat channel | Asked how long the delay would be. | Dakota Munoz answered at 00:36:40: an hour maybe, still inside the window. | net-ops\_channel\_export.json, message 11; net-ops\_channel\_export.json, message 12 | ts 1786260962.180004 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 13 | 2026-08-09 00:38 | 2026-08-09 00:38 |   | Dakota Munoz | A-STORE | Went to A-STORE for replacement rails. | Back in B-WEST 00:57:15 and IDF-B2 00:59:02. | site\_exports\_2026-08-12.xlsx, Door badge row 16; Door badge rows 17, 18; net-ops\_channel\_export.json, message 10 | 2026-08-08 23:38:47 | Plus 1 h | Logged, corrected | Badge | Step 4 |
| 14 | 2026-08-09 00:59 | 2026-08-09 00:59 | 2026-08-09 01:40 | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Racked the new switch, fitted two power supplies and moved the patching. | Change record gives 01:40. Switch powered on at 01:40:34. | site\_exports\_2026-08-12.xlsx, Door badge row 18; end: NET-LT-03\_putty.log, lines 152, 311, 312, 315, 316; CHG-2026-0147.pdf, step 4 | 2026-08-08 23:59:02 to uptime zero | Plus 1 h | Logged, corrected | Badge and change record step 4 | Step 4 |
| 15 | 2026-08-09 01:40 | 2026-08-09 01:40 |   | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Powered on the new switch. | Started normally. Reported racked and booted at 01:43:08. | NET-LT-03\_putty.log, lines 152, 311, 312, 315, 316 matched to loghost\_2026-08-08\_09.log (see Clocks); net-ops\_channel\_export.json, message 13 | Uptime zero | Plus 01:40:34.8 | Switch uptime, converted | Badge (alone in IDF-B2) and chat | Step 5 |
| 16 | 2026-08-09 01:46 | 2026-08-09 01:46 |   | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Checked fans and power supplies, set the uplink description, saved. | All fans and both supplies OK. This is the last time the new switch was saved. | NET-LT-03\_putty.log, line 148; SJ-IDF-B2\_backups.txt, NVRAM line in the Aug 12 pull; change record gives 01:46 | \*Mar 1 00:05:33 | Plus 01:40:34.8 | Switch uptime, converted | Badge (alone in IDF-B2) and chat; shared netadmin login | Step 5 |
| 17 | 2026-08-09 01:51 | 2026-08-09 01:51 |   | Dakota Munoz | SJ-CORE-1 (core) | Brought up port Te1/0/6, connecting the new switch. | Link up 01:52:17. At 01:52:23 VLANs 30, 35, 40, 60 and 70 went down on the core: it had taken the spare's older list. SMT, shipping, scanners and floor sensors went off the network. AOI-3 and PACK-2 stopped reporting. Test office came back. | tacacs\_acct.log, line 26; loghost\_2026-08-08\_09.log, lines 2102, 2104, 2105, 2106, 2107, 2108 | Aug  9 01:58:32 | Minus 6 min 48 s | Logged, corrected | Own login | Step 6 |
| 18 | 2026-08-09 01:53 | 2026-08-09 01:53 |   | Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Pinged the core from the new switch and reported the uplink up. | 4 of 5 pings answered. Test stations did not come back. | net-ops\_channel\_export.json, message 14; NET-LT-03\_putty.log, lines 154 to 158 | ts 1786265610.245123 | Epoch to PDT | Chat message time | Chat name | Step 6 |
| 19 | 2026-08-09 01:57 | 2026-08-09 01:57 |   | Oscar Russell | SMT, shipping | Reported that SMT lines 1 to 3 and shipping had stopped posting to MES. | Dakota Munoz answered at 01:58:20: different closet, looking at B1. | net-ops\_channel\_export.json, message 15; net-ops\_channel\_export.json, message 16 | ts 1786265864.913058 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 20 | 2026-08-09 01:58 | 2026-08-09 01:58 | 2026-08-09 02:02 | Dakota Munoz | SJ-IDF-B1 | Checked ports, VLAN list and log on closet switch B1 (read only). | No change made. No effect on service. Badge shows IDF-B1 at 01:58:51. | tacacs\_acct.log, line 29; end: tacacs\_acct.log, line 33; lines 30 to 32; site\_exports\_2026-08-12.xlsx, Door badge row 19 | Aug  9 02:05:28 to Aug  9 02:09:08 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 21 | 2026-08-09 02:03 | 2026-08-09 02:03 |   | Oscar Russell | Scanners | Reported that the scanners were also out. | Mei Mejia answered at 02:04:02 that lines can keep running, AOI holds results as test does. | net-ops\_channel\_export.json, message 17; net-ops\_channel\_export.json, message 18 | ts 1786266190.532106 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 22 | 2026-08-09 02:04 | 2026-08-09 02:04 | 2026-08-09 02:06 | Dakota Munoz | SJ-CORE-1 (core) | Checked port status and IP interfaces (read only). | No change. | tacacs\_acct.log, line 34; end: tacacs\_acct.log, line 35 | Aug  9 02:11:28 to Aug  9 02:13:03 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 23 | 2026-08-09 02:09 | 2026-08-09 02:09 |   | Dakota Munoz | SJ-CORE-1 (core) | Shut port Te1/0/6 to take the new switch off the network. | SMT and shipping did not recover, because the core had already replaced its list. Test office went off again. | loghost\_2026-08-08\_09.log, line 2135; tacacs\_acct.log, line 38; net-ops\_channel\_export.json, message 19; site\_exports\_2026-08-12.xlsx, Door badge row 20 (back in IDF-B2 02:08:20) | Aug  9 02:09:40.939 PDT | None | Logged | Own login | Not in section 4 |
| 24 | 2026-08-09 02:12 | 2026-08-09 02:12 | 2026-08-09 02:18 | Dakota Munoz | SJ-CORE-1 (core) | Checked IP interfaces, then the spanning-tree summary (read only). | No change. | tacacs\_acct.log, line 39; end: tacacs\_acct.log, line 40 | Aug  9 02:18:50 to Aug  9 02:25:21 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 25 | 2026-08-09 02:24 | 2026-08-09 02:24 |   | Dakota Munoz | SJ-CORE-1 (core) | Brought Te1/0/6 back up. | Test office back. Nothing else changed. Reported at 02:24:51 as "Not the new switch". | loghost\_2026-08-08\_09.log, line 2163; tacacs\_acct.log, line 42; net-ops\_channel\_export.json, message 20 | Aug  9 02:24:08.307 PDT | None | Logged | Own login | Not in section 4 |
| 26 | 2026-08-09 02:26 | 2026-08-09 02:26 |   | Katherine Abernathy | Chat channel | Asked Gabriel Fuller to go to site. | He answered at 02:27:18, arrived A-LOBBY 02:52:30. | net-ops\_channel\_export.json, message 21; net-ops\_channel\_export.json, message 22; site\_exports\_2026-08-12.xlsx, Door badge row 21 | ts 1786267565.117101 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 27 | 2026-08-09 02:31 | 2026-08-09 02:31 |   | Dakota Munoz | Redwood Junction case RJ-558231 | Opened a support case by phone. | Vendor was told the new switch had been ruled out. | RJN\_case\_RJ-558231.pdf, entry 8/9 04:31:18; net-ops\_channel\_export.json, message 23 | 8/9 04:31:18 CDT | Minus 2 h | Vendor log, converted | Vendor case contact | Not in section 4 |
| 28 | 2026-08-09 02:35 | 2026-08-09 02:35 |   | Astrid McDonald (Redwood Junction) | Core and closets B1, B3 | Advised shutting one leg of each pair of uplinks, on the theory of a loop. | Done at 02:38:12 and 02:38:51. | RJN\_case\_RJ-558231.pdf, entry 8/9 04:35:50 | 8/9 04:35:50 CDT | Minus 2 h | Vendor log, converted | Vendor case | Not in section 4 |
| 29 | 2026-08-09 02:36 | 2026-08-09 02:36 |   | Dakota Munoz | SJ-CORE-1 (core) | Checked trunks (read only). | No change. | tacacs\_acct.log, line 43 | Aug  9 02:43:38 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 30 | 2026-08-09 02:38 | 2026-08-09 02:38 |   | Dakota Munoz | SJ-CORE-1 (core) | Shut Te1/0/4, the second uplink to B1. | Spare path to B1 lost. No change in symptoms. | loghost\_2026-08-08\_09.log, line 2204; tacacs\_acct.log, line 46; loghost\_2026-08-08\_09.log, line 2205 | Aug  9 02:38:12.847 PDT | None | Logged | Own login | Not in section 4 |
| 31 | 2026-08-09 02:38 | 2026-08-09 02:38 |   | Dakota Munoz | SJ-CORE-1 (core) | Shut Te1/0/9, the second uplink to B3. | Spare path to B3 lost. No change in symptoms. Never turned back on. | loghost\_2026-08-08\_09.log, line 2207; tacacs\_acct.log, line 48; loghost\_2026-08-08\_09.log, line 2209 | Aug  9 02:38:51.496 PDT | None | Logged | Own login | Not in section 4 |
| 32 | 2026-08-09 02:40 | 2026-08-09 02:40 |   | Dakota Munoz | Redwood Junction case RJ-558231 | Told the vendor that both links were shut. | No change in symptoms. | RJN\_case\_RJ-558231.pdf, entry 8/9 04:40:27; net-ops\_channel\_export.json, message 24 (02:40:12) | 8/9 04:40:27 CDT | Minus 2 h | Vendor log, converted | Vendor case | Not in section 4 |
| 33 | 2026-08-09 02:43 | 2026-08-09 02:43 | 2026-08-09 02:43 | Dakota Munoz | SJ-CORE-1 (core) | Captured the VLAN list, VTP status, CPU and spanning-tree summary. | VTP status was run at 02:43:24. Output shows revision 187, the 2021 list and no floor VLANs, 20 minutes before the restart. CPU 4%, no blocked ports. | tacacs\_acct.log, line 49; end: tacacs\_acct.log, line 53; RJN\_case\_RJ-558231.pdf, Attachment 1 | Aug  9 02:49:56 to Aug  9 02:50:37 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 34 | 2026-08-09 02:47 | 2026-08-09 02:47 |   | Dakota Munoz | Redwood Junction case RJ-558231 | Uploaded the captured output. | File core1\_0247.txt. The missing VLANs were not remarked on. | RJN\_case\_RJ-558231.pdf, entry 8/9 04:47:12 | 8/9 04:47:12 CDT | Minus 2 h | Vendor log, converted | Vendor case | Not in section 4 |
| 35 | 2026-08-09 02:55 | 2026-08-09 02:55 |   | Gabriel Fuller | MDF-A | Arrived in MDF-A. | Reported in chat at 02:57:36. | site\_exports\_2026-08-12.xlsx, Door badge row 22; net-ops\_channel\_export.json, message 25 | 2026-08-09 01:55:58 | Plus 1 h | Logged, corrected | Badge | Not a change step |
| 36 | 2026-08-09 02:56 | 2026-08-09 02:56 |   | Astrid McDonald (Redwood Junction) | SJ-CORE-1 (core) | Recommended restarting the core, at the customer's discretion. | Vendor expected 8 to 10 minutes down for the whole site. | RJN\_case\_RJ-558231.pdf, entry 8/9 04:56:33 | 8/9 04:56:33 CDT | Minus 2 h | Vendor log, converted | Vendor case | Not in section 4 |
| 37 | 2026-08-09 02:59 | 2026-08-09 02:59 |   | Gabriel Fuller | SJ-CORE-1 (core) | Logged in and checked port status and log (read only). | No change. | loghost\_2026-08-08\_09.log, line 2269; tacacs\_acct.log, lines 55 to 57 | Aug  9 02:59:02.219 PDT | None | Logged | Own login | Not in section 4 |
| 38 | 2026-08-09 02:59 | 2026-08-09 02:59 |   | Dakota Munoz | SJ-CORE-1 (core) | Asked Katherine Abernathy to approve the restart. | Answered at 03:10:31, after the restart had begun. | net-ops\_channel\_export.json, message 26 | ts 1786269555.407938 | Epoch to PDT | Chat message time | Chat name | Not in section 4 |
| 39 | 2026-08-09 03:03 | 2026-08-09 03:03 |   | Gabriel Fuller | SJ-CORE-1 (core) | Saved the core configuration. | Saved with Te1/0/4 and Te1/0/9 shut, so both stayed off after the restart. | tacacs\_acct.log, line 58 | Aug  9 03:10:36 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 40 | 2026-08-09 03:04 | 2026-08-09 03:04 |   | Gabriel Fuller | SJ-CORE-1 (core) | Restarted the core. | Links dropped at 03:04:27. Whole site off the network, desk phones included, until 03:12:38. The floor VLANs did not come back. | loghost\_2026-08-08\_09.log, line 2280; tacacs\_acct.log, line 59; loghost\_2026-08-08\_09.log, line 2304 | Aug  9 03:04:21.309 PDT | None | Logged | Own login | Not in section 4 |
| 41 | 2026-08-09 03:05 | 2026-08-09 03:05 |   | Oscar Russell | Phones, office network | Reported the desk phones and office network gone. | Gabriel Fuller answered at 03:05:49: core is rebooting, 8 to 10 minutes. | net-ops\_channel\_export.json, message 27; net-ops\_channel\_export.json, message 28 | ts 1786269902.199782 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 42 | 2026-08-09 03:10 | 2026-08-09 03:10 |   | Katherine Abernathy | SJ-CORE-1 (core) | Approved the restart. | Given 6 min 10 s after the restart command. | net-ops\_channel\_export.json, message 29 | ts 1786270231.954665 | Epoch to PDT | Chat message time | Chat name | Not in section 4 |
| 43 | 2026-08-09 03:14 | 2026-08-09 03:14 |   | Gabriel Fuller | SJ-CORE-1 (core) | Logged in after the restart and checked interfaces and ports (read only). | Office, server, phone and management networks up at 03:12:38. Floor networks still missing. Reported "Core is back" at 03:13:44. | loghost\_2026-08-08\_09.log, line 2312; tacacs\_acct.log, lines 60 to 62; loghost\_2026-08-08\_09.log, line 2300; net-ops\_channel\_export.json, message 30 | Aug  9 03:14:02.553 PDT | None | Logged | Own login | Not in section 4 |
| 44 | 2026-08-09 03:14 | 2026-08-09 03:14 |   | Oscar Russell | SMT, phones | Reported phones back, SMT still not posting. | Confirms the restart did not cure the fault. | net-ops\_channel\_export.json, message 31 | ts 1786270460.704438 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 45 | 2026-08-09 03:20 | 2026-08-09 03:20 |   | Dakota Munoz | Redwood Junction case RJ-558231 | Told the vendor the core was restarted, offices fine, plant areas still down. | Work continued on site without the vendor. | RJN\_case\_RJ-558231.pdf, entry 8/9 05:20:05 | 8/9 05:20:05 CDT | Minus 2 h | Vendor log, converted | Vendor case | Not in section 4 |
| 46 | 2026-08-09 03:22 | 2026-08-09 03:22 | 2026-08-09 03:30 | Gabriel Fuller and Dakota Munoz | SJ-IDF-B2, new (IT-3381) | Found the floor VLANs missing on the new switch. Changed it to keep its own list (VTP transparent) and created VLANs 30, 35, 40 and 60. | Configuration closed at 03:30:41. VLAN 70 (sensors) was not created. No station came back. Not saved. | NET-LT-03\_putty.log, line 161; end: NET-LT-03\_putty.log, line 209; lines 193 to 207; site\_exports\_2026-08-12.xlsx, Door badge rows 24, 25; net-ops\_channel\_export.json, messages 32, 33 | 2026.08.09 03:22:47 to \*Mar 1 01:50:06.324 | None | Laptop clock | Shared netadmin login: both badged into IDF-B2 (03:18:05, 03:18:49), cannot tell who typed | Not in section 4 |
| 47 | 2026-08-09 03:47 | 2026-08-09 03:47 |   | Mei Mejia | Test stations | Reported no change at the test stations. | ICT-2, FCT-3 and FCT-4 still off. | net-ops\_channel\_export.json, message 34 | ts 1786272446.351329 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 48 | 2026-08-09 03:55 | 2026-08-09 03:55 |   | Gabriel Fuller | SJ-IDF-B1 | Went to closet IDF-B1. | Arrived. | site\_exports\_2026-08-12.xlsx, Door badge row 26 | 2026-08-09 02:55:12 | Plus 1 h | Logged, corrected | Badge | Not in section 4 |
| 49 | 2026-08-09 03:56 | 2026-08-09 03:56 | 2026-08-09 03:57 | Gabriel Fuller | SJ-IDF-B1 | Checked the VLAN list on B1 (read only). | Found the floor VLANs missing there too. Reported at 03:58:40 and went back to MDF-A (badge 04:04:31). | tacacs\_acct.log, line 64; end: tacacs\_acct.log, line 66; line 65; net-ops\_channel\_export.json, message 35; site\_exports\_2026-08-12.xlsx, Door badge row 28 | Aug  9 04:03:18 to Aug  9 04:04:38 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 50 | 2026-08-09 04:05 | 2026-08-09 04:05 |   | Gabriel Fuller | SJ-CORE-1 (core) | Logged in and checked the VLAN list (read only). | Floor VLANs missing on the core. | loghost\_2026-08-08\_09.log, line 2427; tacacs\_acct.log, lines 67, 68 | Aug  9 04:05:20.402 PDT | None | Logged | Own login | Not in section 4 |
| 51 | 2026-08-09 04:07 | 2026-08-09 04:07 | 2026-08-09 04:07 | Gabriel Fuller | SJ-CORE-1 (core) | Created VLAN 30 (SMT) again on the core. | Network up 04:07:34. First held results: AOI-3 at 04:08:04. | tacacs\_acct.log, line 70; end: tacacs\_acct.log, line 72; loghost\_2026-08-08\_09.log, line 2431 | Aug  9 04:14:07 to Aug  9 04:14:20 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 52 | 2026-08-09 04:07 | 2026-08-09 04:07 | 2026-08-09 04:08 | Gabriel Fuller | SJ-CORE-1 (core) | Created VLAN 35 (TEST) again on the core. | Network up 04:08:07 on the core. Test stations still off: the new switch's uplink did not carry it. | tacacs\_acct.log, line 73; end: tacacs\_acct.log, line 75; loghost\_2026-08-08\_09.log, line 2433 | Aug  9 04:14:39 to Aug  9 04:14:53 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 53 | 2026-08-09 04:08 | 2026-08-09 04:08 | 2026-08-09 04:08 | Gabriel Fuller | SJ-CORE-1 (core) | Created VLAN 40 (WHSE-SHIP) again on the core. | Network up 04:08:43. First held result from PACK-2 at 04:08:58. | tacacs\_acct.log, line 76; end: tacacs\_acct.log, line 78; loghost\_2026-08-08\_09.log, line 2434 | Aug  9 04:15:16 to Aug  9 04:15:29 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 54 | 2026-08-09 04:08 | 2026-08-09 04:08 |   | Oscar Russell | SMT | Reported SMT posting again. | AOI-3 held results received 04:08:04 to 04:09:20. | net-ops\_channel\_export.json, message 36; mes\_gateway\_receipts.csv, msg\_id 8842694 to 8843113 | ts 1786273713.009093 | Epoch to PDT | Chat message time | Chat name | Not a change step |
| 55 | 2026-08-09 04:08 | 2026-08-09 04:08 | 2026-08-09 04:09 | Gabriel Fuller | SJ-CORE-1 (core) | Created VLAN 60 (FLOOR-WIFI) again on the core. | Network up 04:09:12. Scanners reported back at 04:11:12. | tacacs\_acct.log, line 79; end: tacacs\_acct.log, line 81; loghost\_2026-08-08\_09.log, line 2436 | Aug  9 04:15:46 to Aug  9 04:15:58 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |
| 56 | 2026-08-09 04:09 | 2026-08-09 04:09 | 2026-08-09 04:09 | Gabriel Fuller | SJ-CORE-1 (core) | Created VLAN 70 (ENV-MON) again on the core. | Network up 04:09:46. Sensors on B1 and B3 cleared in monitoring at 04:10. The four sensors on B2 did not come back. | tacacs\_acct.log, line 82; end: tacacs\_acct.log, line 84; loghost\_2026-08-08\_09.log, line 2439 | Aug  9 04:16:19 to Aug  9 04:16:32 | Minus 6 min 48 s | Logged, corrected | Own login | Not in section 4 |

… (17 more rows in the original file)

**Sheet: Clocks**

| How each source's time was turned into Pacific time |   |   |   |   |
|---|---|---|---|---|
| The core switch log is the reference: it was synchronized to our time server before and after the restart. Everything else was checked against it. |   |   |   |   |
| Source | What it is | Correction | Basis | Limits and use |
| loghost\_2026-08-08\_09.log | Central log server. Line prefix in UTC; each switch also stamps its own time in PDT. | Switch stamp used as written | Device stamp and server receipt agree to within 0.1 s while the core was synchronized. | After the restart the core was not synchronized until 03:13:22. Its 03:11:49 to 03:12:38 stamps carry a \*. B1, which stayed powered, logged the same link up at 03:12:22, as did the core. |
| tacacs\_acct.log | Command log for named logins on the core and B1. | Minus 6 min 48 s | Stamped PDT, but the server clock ran fast. Seven core logins appear in both logs, all 6 min 48 s apart. See the check below. | Used for the command itself where the core log has no entry. |
| NET-LT-03\_putty.log, \*Mar 1 stamps | Console of the new switch. The switch had no valid clock and counted from power-on. | Plus 01:40:34.8 | Five uplink events appear both here and in the core or B1 log. The median difference is used; the five lie between 01:40:34.0 and 01:40:35.2. See the check below. | Converted times are good to one second either way. |
| NET-LT-03\_putty.log, session headers | Crash cart laptop clock. | None | Consistent with chat and badge to within a minute; no exact match is available. | Used for the start of a console session only. |
| net-ops\_channel\_export.json | Team chat, epoch seconds. | Epoch to PDT | Server time. A message marks when it was sent, not when the work was done. | Used for requests, approvals and reports, and for limits where no log exists. |
| site\_exports, Door badge | Access controller AC-02. | Plus 1 h | The export says the controller is fixed at UTC-08:00 with daylight saving off. Gabriel Fuller's MDF-A entry becomes 02:55:58; his chat "In the MDF." is 02:57:36. | Entries only. Exits are not recorded. |
| site\_exports, NMS alerts | Monitoring server. | None (PDT) | Polls every 5 min and alerts after 3 misses, so raised and cleared times lag the event. | Not used for the start or end of any outage. |
| RJN\_case\_RJ-558231.pdf | Vendor case log, US Central (CDT). | Minus 2 h | Stated in the case header. Done at 02:40:27; chat says the same at 02:40:12. |   |
| mes\_gateway\_receipts.csv | Receipt time at the MES gateway, UTC. | UTC minus 7 h | Agreement 7.4.1 makes receipt time govern. Last receipts stop before 01:52:23 and resume after the networks return. | Station time is used for one thing only: when ICT-2 began to lose results. |
| CHG-2026-0147.pdf | Form, to the minute. | None | Differs from the logs by up to a minute where both exist. | Used only where nothing better exists. |
| mail\_CHG-0147.pdf | Email. | None | Dakota Munoz's write-up says its times are from memory. | No time in the record rests on his email. |
| Check: command log against core log (same login, both files) |   |   |   |   |
| Lines compared | Core log (PDT) | Command log (as written) | Difference |   |
| Core log line 506, command log line 10 | 2026-08-08 15:12 | 2026-08-08 15:18 | 00:06 |   |
| Core log line 1705, command log line 14 | 2026-08-08 23:14 | 2026-08-08 23:20 | 00:06 |   |
| Core log line 2093, command log line 21 | 2026-08-09 01:50 | 2026-08-09 01:57 | 00:06 |   |
| Core log line 2269, command log line 55 | 2026-08-09 02:59 | 2026-08-09 03:05 | 00:06 |   |
| Core log line 2312, command log line 60 | 2026-08-09 03:14 | 2026-08-09 03:20 | 00:06 |   |
| Core log line 2427, command log line 67 | 2026-08-09 04:05 | 2026-08-09 04:12 | 00:06 |   |
| Core log line 3368, command log line 94 | 2026-08-09 11:02 | 2026-08-09 11:09 | 00:06 |   |
| Check: new switch uptime against core and B1 logs (same uplink event) |   |   |   |   |
| Event | Core or B1 log (PDT) | New switch uptime | Difference (power-on time) |   |
| Uplink up (console line 152; core log) | 01:52 | 00:11 | 01:40 |   |
| Uplink down (console line 311; core log) | 02:09 | 00:29 | 01:40 |   |
| Uplink up (console line 312; core log) | 02:24 | 00:43 | 01:40 |   |
| Uplink down at restart (console line 315; B1 log, own uplink) | 03:04 | 01:23 | 01:40 |   |
| Uplink up after restart (console line 316; core log) | 03:12 | 01:31 | 01:40 |   |
| Median, used for conversion |   |   | 01:40 |   |

**Sheet: Vasona stations**

| Interruption at each Vasona station (agreement 7.4.1 to 7.4.3) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Start and end are MES gateway receipt times, cut to the whole second. Totals and counted time are formulas on this sheet. |   |   |   |   |   |   |   |   |
| Notice: Debra Ford to Maria Day, Friday July 31, 2026, 16:42. Full Business Days before the window opened: August 3, 4, 5, 6, 7 (five). Area named: Test, Building B (in-circuit and functional test stations). |   |   |   |   |   |   |   |   |
| Planned window opens |   | 2026-08-08 23:00 |   |   |   |   |   |   |
| Planned window closes |   | 2026-08-09 03:00 |   |   |   |   |   |   |
| Reporting limit |   | 1:00:00 |   |   |   |   |   |   |
| Station | Named in notice | Last result before | First result after | Total time | In window, not counted | Counted time | Over 60 min? | Source: mes\_gateway\_receipts.csv (UTC as written) |
| ICT-2 | Yes | 2026-08-08 23:17 | 2026-08-09 04:46 | 5:29:30 | 3:42:52 | 1:46:38 | Yes | msg\_id 8842054 (2026-08-09T06:17:08.017Z) to 8843340 (2026-08-09T11:46:38.923Z) |
| FCT-3 | Yes | 2026-08-08 23:16 | 2026-08-09 04:46 | 5:30:18 | 3:43:45 | 1:46:33 | Yes | msg\_id 8842047 (2026-08-09T06:16:15.094Z) to 8843315 (2026-08-09T11:46:33.021Z) |
| FCT-4 | Yes | 2026-08-08 23:16 | 2026-08-09 04:46 | 5:30:04 | 3:43:08 | 1:46:56 | Yes | msg\_id 8842052 (2026-08-09T06:16:52.213Z) to 8843493 (2026-08-09T11:46:56.634Z) |
| AOI-3 | No | 2026-08-09 01:51 | 2026-08-09 04:08 | 2:16:31 | 0:00:00 | 2:16:31 | Yes | msg\_id 8842643 (2026-08-09T08:51:33.427Z) to 8842694 (2026-08-09T11:08:04.559Z) |
| PACK-2 | No | 2026-08-09 01:50 | 2026-08-09 04:08 | 2:18:56 | 0:00:00 | 2:18:56 | Yes | msg\_id 8842637 (2026-08-09T08:50:02.943Z) to 8843011 (2026-08-09T11:08:58.654Z) |
| Completeness of results, receipts from 21:00:08 August 8 to 05:59:55 August 9 (the whole export) |   |   |   |   |   |   |   |   |
| Station | Lot | First seq | Last seq | Expected | Received | Missing | Held, then received | Note |
| ICT-2 | VC26-3317 | 48102 | 48558 | 457 | 379 | 78 | 202 | Held results received 04:46:38 to 04:48:22; missing seq 48219 to 48296 |
| FCT-3 | VC26-3315 | 12066 | 12205 | 140 | 140 | 0 | 85 | Held results received 04:46:33 to 04:47:16; none missing |
| FCT-4 | VC26-3315 | 11731 | 11869 | 139 | 139 | 0 | 84 | Held results received 04:46:56 to 04:47:39; none missing |
| AOI-3 | VC26-3321 | 38804 | 39396 | 593 | 593 | 0 | 149 | Held results received 04:08:04 to 04:09:20; none missing |
| PACK-2 | VC26-3309 | 28419 | 28635 | 217 | 217 | 0 | 55 | Held results received 04:08:58 to 04:09:26; none missing |
| This check covers the export only. It does not show whether results for these lots from other shifts are complete. |   |   |   |   |   |   |   |   |

**Sheet: Missing results**

| 78 results not held in MES: ICT-2, lot VC26-3317, sequence 48219 to 48296 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Neither a pass nor a fail is recorded. Agreement 7.4.4: the units are treated as untested and do not ship until the result is recovered or the unit is retested. |   |   |   |   |   |   |
| Last result before the gap: seq 48218, unit VC433915, 23:17:08. First after: seq 48297, unit VC434031, tested 00:51:41 by station time. The missing units' serials lie between those two, but numbers are skipped, so MES cannot say which. |   |   |   |   |   |   |
| ICT-2 holds its latest 200 results. The 201st since the cut (seq 48419) was stored at 03:14:35 station time and pushed out seq 48219. 278 were tested before the station reconnected at 04:46:38: 278 less 200 is 78. |   |   |   |   |   |   |
| Station | Lot | Sequence | Result in MES | Unit serial (from ICT-2 or retest) | Recovered or retested, date | By |
| ICT-2 | VC26-3317 | 48219 | None |   |   |   |
| ICT-2 | VC26-3317 | 48220 | None |   |   |   |
| ICT-2 | VC26-3317 | 48221 | None |   |   |   |
| ICT-2 | VC26-3317 | 48222 | None |   |   |   |
| ICT-2 | VC26-3317 | 48223 | None |   |   |   |
| ICT-2 | VC26-3317 | 48224 | None |   |   |   |
| ICT-2 | VC26-3317 | 48225 | None |   |   |   |
| ICT-2 | VC26-3317 | 48226 | None |   |   |   |
| ICT-2 | VC26-3317 | 48227 | None |   |   |   |
| ICT-2 | VC26-3317 | 48228 | None |   |   |   |
| ICT-2 | VC26-3317 | 48229 | None |   |   |   |
| ICT-2 | VC26-3317 | 48230 | None |   |   |   |
| ICT-2 | VC26-3317 | 48231 | None |   |   |   |
| ICT-2 | VC26-3317 | 48232 | None |   |   |   |
| ICT-2 | VC26-3317 | 48233 | None |   |   |   |
| ICT-2 | VC26-3317 | 48234 | None |   |   |   |
| ICT-2 | VC26-3317 | 48235 | None |   |   |   |
| ICT-2 | VC26-3317 | 48236 | None |   |   |   |
| ICT-2 | VC26-3317 | 48237 | None |   |   |   |
| ICT-2 | VC26-3317 | 48238 | None |   |   |   |
| ICT-2 | VC26-3317 | 48239 | None |   |   |   |
| ICT-2 | VC26-3317 | 48240 | None |   |   |   |
| ICT-2 | VC26-3317 | 48241 | None |   |   |   |
| ICT-2 | VC26-3317 | 48242 | None |   |   |   |
| ICT-2 | VC26-3317 | 48243 | None |   |   |   |
| ICT-2 | VC26-3317 | 48244 | None |   |   |   |
| ICT-2 | VC26-3317 | 48245 | None |   |   |   |
| ICT-2 | VC26-3317 | 48246 | None |   |   |   |
| ICT-2 | VC26-3317 | 48247 | None |   |   |   |
| ICT-2 | VC26-3317 | 48248 | None |   |   |   |
| ICT-2 | VC26-3317 | 48249 | None |   |   |   |
| ICT-2 | VC26-3317 | 48250 | None |   |   |   |
| ICT-2 | VC26-3317 | 48251 | None |   |   |   |
| ICT-2 | VC26-3317 | 48252 | None |   |   |   |
| ICT-2 | VC26-3317 | 48253 | None |   |   |   |
| ICT-2 | VC26-3317 | 48254 | None |   |   |   |
| ICT-2 | VC26-3317 | 48255 | None |   |   |   |
| ICT-2 | VC26-3317 | 48256 | None |   |   |   |
| ICT-2 | VC26-3317 | 48257 | None |   |   |   |
| ICT-2 | VC26-3317 | 48258 | None |   |   |   |
| ICT-2 | VC26-3317 | 48259 | None |   |   |   |
| ICT-2 | VC26-3317 | 48260 | None |   |   |   |
| ICT-2 | VC26-3317 | 48261 | None |   |   |   |
| ICT-2 | VC26-3317 | 48262 | None |   |   |   |
| ICT-2 | VC26-3317 | 48263 | None |   |   |   |
| ICT-2 | VC26-3317 | 48264 | None |   |   |   |
| ICT-2 | VC26-3317 | 48265 | None |   |   |   |
| ICT-2 | VC26-3317 | 48266 | None |   |   |   |
| ICT-2 | VC26-3317 | 48267 | None |   |   |   |
| ICT-2 | VC26-3317 | 48268 | None |   |   |   |
| ICT-2 | VC26-3317 | 48269 | None |   |   |   |
| ICT-2 | VC26-3317 | 48270 | None |   |   |   |
| ICT-2 | VC26-3317 | 48271 | None |   |   |   |
| ICT-2 | VC26-3317 | 48272 | None |   |   |   |
| ICT-2 | VC26-3317 | 48273 | None |   |   |   |

… (23 more rows in the original file)

**Sheet: Cause evidence**

| What shows that the new switch replaced the core's network list |   |   |   |   |   |
|---|---|---|---|---|---|
| The list is shared between switches by VTP, version 2. The copy with the higher revision number wins, whatever its age. |   |   |   |   |   |
|   | Spare, before it was connected (Aug 8, 16:05 session) | Core, before (Aug 8, 02:00:07) | Core, during (Aug 9, 02:43:24) | Core, after (Aug 12, 02:00:08) | New switch, after (Aug 12, 02:01:20) |
| Revision number | 187 | 63 | 187 | 192 | 0 |
| Group (VTP domain) | BCW-SJ | BCW-SJ | BCW-SJ | BCW-SJ | BCW-SJ |
| Mode | Client | Server | Server | Server | Transparent (keeps its own list) |
| Last changed | 11-19-21 22:14:07 by 10.40.99.1 | 2-11-25 10:41:56 by 10.20.99.1 | 11-19-21 22:14:07 by 10.40.99.1 | 8-9-26 04:09:44 by 10.20.99.1 | 3-1-93 01:49:58 by 10.20.99.12 (no valid clock) |
| Fingerprint (MD5), first 8 bytes | 5E 1B C4 90 7D 2F A8 33 | A3 47 19 EE 52 8C 01 7B | 5E 1B C4 90 7D 2F A8 33 | 21 D8 6F 04 B9 3E 77 C5 | 6C 92 3B D7 18 FA 45 0E |
| VLANs 30, 35, 40, 60, 70 | None | All five | None | All five | 30, 35, 40, 60. No 70 |
| Source | NET-LT-03\_putty.log, lines 42 to 88 | SJ-CORE-1\_backups.txt, lines 8 to 45 | RJN case, Attachment 1; tacacs\_acct.log, lines 50, 51 | SJ-CORE-1\_backups.txt, Aug 12 pull | SJ-IDF-B2\_backups.txt, Aug 12 pull |
| Timing: the new switch's link came up at 01:52:17 and the five floor networks went down on the core at 01:52:23 (loghost lines 2102 to 2108). |   |   |   |   |   |
| Not the restart: the 02:43:24 capture shows the list already replaced, 20 min 57 s before the restart at 03:04:21. |   |   |   |   |   |
| Not a loop: the same capture shows CPU at 4% and no blocked ports. Shutting the spare links changed nothing, and the fault ended when the networks were created again. |   |   |   |   |   |
| Not core hardware: the core took the five networks back at 04:07 to 04:09 and held them in the August 12 backup. No hardware fault is logged. |   |   |   |   |   |
| Second fault, test stations only: the loaded file limited the new switch's uplink to VLANs 1, 10, 15, 20, 99 (console lines 260 to 264). The old switch had no limit (Aug 8 backup). VLAN 35 was back on the core at 04:08:07; test stations returned from 04:46:29, when the limit was widened. |   |   |   |   |   |

**Sheet: End condition**

| Condition when the change was closed (05:31, August 9) and latest evidence (August 12 exports) |   |   |   |   |
|---|---|---|---|---|
| Nothing here has been checked on the equipment. It comes from the backups and the monitoring export. |   |   |   |   |
| Item | State | Detail | Source | Meaning |
| Sensors ENV-B-07 (dry cabinet DC-4) and ENV-B-08 (open cage), Vasona consigned stores | Not restored | Off the network since 23:17:52 August 8. VLAN 70 was not created on the new switch. No cleared time in monitoring at 08:00:14 August 12. | site\_exports NMS alerts rows 49, 53 (IDs 60464, 60468); SJ-IDF-B2 Aug 12 pull, VLAN list | Agreement 6.3.2 applies: gap passed four hours at 03:17:52 August 9. Written report due Friday August 14. |
| Sensors ENV-B-09 (test bay) and ENV-B-10 (ICT fixture store) | Not restored | Same cause, same state. | NMS alerts rows 51, 58 (IDs 60466, 60473) | Not Vasona material. |
| Te1/0/9, second uplink to B3 | Temporary measure in place | Shut 02:38:51 August 9. Saved that way at 04:59:10. Disabled in the August 12 backup. | SJ-CORE-1 Aug 12 pull, interface list and running configuration | Shipping, PACK-2 included, has no spare path. |
| Saved configuration of the new switch | Not saved | Last saved 01:46:07 August 9, before the network list and uplink were corrected. | SJ-IDF-B2 Aug 12 pull: last change 03:05:56 uptime, NVRAM 00:05:33 uptime | On loss of power the uplink returns to VLANs 1, 10, 15, 20, 99 and all six test stations go off MES. Battery work in IDF-B2 is booked for Saturday August 15, 06:30 to 08:30. |
| Network list on the new switch | Temporary measure in place | Keeps its own list and no longer takes changes from the core. | SJ-IDF-B2 Aug 12 pull, VTP status | Any network change must be made there by hand. |
| Logging, time and logins on the new switch | Not restored | Logs to 10.40.15.6 and takes time from 10.40.15.5, both old lab addresses. Shared local login; no command log. | SJ-IDF-B2 Aug 12 pull against Aug 8 pull | No central log, no valid clock, no record of who typed. |
| Old switch IT-2206 | Open | Step 8 (label, photograph, return to A-STORE) not signed off. | CHG-2026-0147, section 4 | Location not shown in any file. |
| Core network list; B1 second uplink; offices, phones, SMT, shipping, scanners | Restored | All five floor networks present. Te1/0/4 connected. | SJ-CORE-1 Aug 12 pull | Working. |

**Sheet: Accounts against logs**

| Where an account or form differs from the logs |   |   |   |
|---|---|---|---|
| The record follows the logs in every case. |   |   |   |
| Who or what | What it says | What the logs show | Register row or sheet |
| Mei Mejia, email Aug 9 05:52 | "Everything that was held has gone up to MES. No results lost." | Everything still held went up. 78 ICT-2 results had already been pushed out of the buffer. | Missing results |
| CHG-2026-0147, section 3 | Latest 200 results held; "a full four-hour window should still fit." | ICT-2 was off for 5:29:30 and tested 278 units before it reconnected. The first result was pushed out at 03:14:35. | Vasona stations |
| CHG-2026-0147, section 3 | SMT, shipping and Building A: no effect. | SMT and shipping off from 01:52:23 to 04:07:34 and 04:08:43. Whole site off 03:04:27 to 03:12:38. | 17, 40, 51, 53 |
| Debra Ford, notice of July 31 | "No other area is affected." | AOI-3 (SMT) and PACK-2 (shipping) were interrupted. | 17 |
| CHG-2026-0147, section 6 | Deviations and emergency work: "None." | Changes outside section 4 were made in these rows, the restart among them. | 23, 25, 30, 31, 39, 40, 46, 51, 52, 53, 55, 56, 61, 64, 65 |
| CHG-2026-0147, section 7 | "Completed successfully. All services confirmed." | Four sensors, one uplink and the new switch's saved configuration were not right at closing. | End condition |
| CHG-2026-0147, section 5 | Decision point for backing out: 02:15. | No decision is recorded. The new switch was disconnected at that moment and the old one was not refitted. | 23 |
| Dakota Munoz, email and chat | 15 minutes with the switch off and nothing changed, "so it was not the new switch." | Off from 02:09:40 to 02:24:08. The core had replaced its list at 01:52:23 and kept it; unplugging could not undo that. | 23, 25 |
| Dakota Munoz, email | "You approved it and Gabriel reloaded it." | Restart command 03:04:21. Approval 03:10:31. | 38, 40, 42 |
| Dakota Munoz, email; Gabriel Fuller, chat | The restart lost the networks, or the core was failing. | They were gone at 01:52:23, and the capture before the restart shows it. | 17, 33, 40 |
| Dakota Munoz, email; Gabriel Fuller, chat | "We put the uplinks back." "Uplinks back on." | Only Te1/0/4 was turned on. Te1/0/9 is still off. | 64, 65 |
| Dakota Munoz, email | "Checked that all the VLANs were there." | True of the core. The new switch had no VLAN 70 and was not checked. | 57 |
| Dakota Munoz, email | Everything back to normal before 5:30. | See End condition. | 70 |
| Redwood Junction, case closure | Probable transient Layer 2 loop, cleared by the restart. | The vendor's own attachment shows the 2021 list in place and no sign of a loop. The fault was still there when the core came back at 03:12:38 and lasted until 04:07:34. | 33, 72 |
| Monitoring acknowledgments | All 31 alerts noted "Aug 9 B2 swap". | 14 of the 31 were on B1 and B3, not B2. Four never cleared. | 69 |
| Oscar Russell, email | Scanners out from about 1:50 until just after 4; phones and PCs out about ten minutes. | Scanner network down 01:52:23 to 04:09:12. Site down 03:04:27 to 03:12:38. A line lead could not reach the emergency number from a desk phone. | 17, 55, 40 |

## CHG-2026-0147\_Note\_to\_K\_Abernathy.docx

[Open the file](output/CHG-2026-0147_Note_to_K_Abernathy.docx) · Word document, 38 KB

**To:** Katherine Abernathy **From:** Network Support **Date:** Thursday, August 13, 2026

**Subject:** Before you sign the CHG-2026-0147 record

The record is ready for your signature once you have settled items 1 and 2. Items 1 to 3 cannot wait for Dakota and Gabriel on Monday. I touched no equipment.

#### Decide before you sign on Friday

1\. **Hold lot VC26-3317, booked on Friday's 15:00 truck.** 78 ICT-2 results (sequence 48219 to 48296) never reached MES, and under 7.4.4 those units cannot ship. Mei's "No results lost" is wrong: the station keeps only its latest 200. Have Test look for the results on ICT-2 before anything there is cleared. Otherwise the units need retesting. The record says they do not ship until then. Lot VC26-3309, which shipped Monday, has no gap that night, nor do 3315 and 3321.

2\. **The sensors in Vasona's stores cage have been off the network since 23:17:52 Saturday.** ENV-B-07 and ENV-B-08 were still off in Wednesday's 08:00 monitoring export, and the bulk acknowledgment hid their alerts. Section 6.3.2 requires a written report by this Friday as well, naming the control used meanwhile. I found none in the files. Have the cage read by hand today and give Debra the control to report. The record states the gap and says the control is not known.

#### Act before Saturday 06:30

3\. **Donna's battery work will take the test stations down again.** It cuts power to the new switch, whose fixes were never saved. It will restart with the six test stations off MES. Either approve an emergency change now and name someone to do it while Dakota and Gabriel are off, or take IDF-B2 out of Saturday's job. The change: on SJ-IDF-B2 add VLAN 70, confirm the four sensors answer, save. On SJ-CORE-1 turn on Te1/0/9 (shipping's second link, off since 02:38:51), save. If it is done before you sign, add the time to section 6.

#### Know before you sign

4\. **The cause is not what Dakota or Redwood Junction reported.** The spare's 2021 network list overwrote the core's at 01:52:23. A capture at 02:43:24, before the reload, shows it. Do not open a hardware case on the core; ask Redwood to correct theirs. Keep the second spare, IT-3382, off the network until its list is wiped: it is from the same lab. The record also tells Vasona that the steps you approved did not call for checking the list.

5\. **The reload started before you approved it.** Reload 03:04:21, your approval 03:10:31. The record gives both. I found no approval for the other unplanned changes (register rows 23, 25, 30, 31, 46, 51, 52, 53, 55, 56, 61 and 64).

6\. **The change record is wrong as closed.** Section 6 says "None" and section 7 says "All services confirmed". Section 6 entries were due by the end of Monday. Reopen it and enter them late, under their real date.

7\. **A password is exposed.** The console capture shows the netadmin password in plain text. Keep that file in house and change the password wherever it is used. The new switch also lacks named logins, central logging and a correct clock.

8\. **Emergency calls failed.** All desk phones were dead from 03:04:27 to 03:12:38, and Oscar says a line lead could not reach the emergency number. The record mentions the phones but not the call. It needs an owner.

9\. **One name is unproven.** Gabriel and Dakota were both at the new switch from 03:22:47 to 03:30:41 on a shared login, so the record names both. Ask them Monday. A correction after issue needs a revision letter (9.1).

10\. **Left out of the record on purpose:** other customers' names, network addresses, Saturday's battery work, and any promise of corrective action, which is yours to make. The register names our equipment and addresses, so do not forward it.
