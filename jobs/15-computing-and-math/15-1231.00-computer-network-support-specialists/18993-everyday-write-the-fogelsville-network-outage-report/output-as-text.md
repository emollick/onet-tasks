# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NIR-2026-07\_Network\_Incident\_Report.docx

[Open the file](output/NIR-2026-07_Network_Incident_Report.docx) · Word document, 47 KB

| **Report number**     | NIR-2026-07                                                                   | **Report date**    | Thursday, April 16, 2026                                 |
|-----------------------|-------------------------------------------------------------------------------|--------------------|----------------------------------------------------------|
| **Incident date**     | Tuesday, April 14, 2026                                                       | **Severity**       | 1 (whole site without service for more than 30 minutes)  |
| **Site(s)**           | Fogelsville distribution center (DC)                                          | **Status**         | Incident closed 11:30, April 14. Follow-up actions open. |
| **Services affected** | Warehouse system (WMS) scanning, label printing, desk phones, office internet | **Carrier ticket** | Kittatinny Fiber Networks TT-884213                      |
| **Prepared by**       | Kyle Banks                                                                    | **Worked by**      | Jacob Harper                                             |

#### 1. Summary

On Tuesday, April 14, the Fogelsville DC lost its network connection at 04:17. Scanners, label printers, desk phones and office internet were down for 1 hour 50 minutes, until 06:07. The floor picked from paper, and nine trucks left between 41 and 95 minutes late. One store on Route 22 refused its delivery and received it the next day. The cause was a contractor who, while repairing a water main, cut a cable belonging to Kittatinny, the company that supplies the line between the Allentown plant and the DC.

The DC has a cellular backup that should have taken over in about 15 seconds. The backup was working, but the setting that makes our equipment switch to it was left out when the line was upgraded on February 22, and the switch was not tested afterward. Jacob Harper moved the DC to the backup by hand just after 06:00. Scanning was slow for about half an hour from 06:39, and he moved the DC back to the repaired line at 10:48. The setting is still missing, so another line failure today would stop the DC again until someone switched it by hand. Kyle Banks will put it back and test it on Sunday night, April 19. Until then, whoever is on call will have the steps to switch by hand.

#### 2. Key times and durations

| **Event**                               | **Time** | **Source**                                                  |
|-----------------------------------------|----------|-------------------------------------------------------------|
| Failure began                           | 04:17    | Router logs; Kittatinny reason for outage                   |
| First alert                             | 04:19    | Alert 88219 (FOG-SW03). First page to on-call 04:21.        |
| On-call acknowledged                    | 04:43    | Alert 88245, after the second page                          |
| Carrier ticket opened                   | 05:16    | Kittatinny ticket email                                     |
| Service restored to users (by any path) | 06:07    | Alert 88268; channel 06:07. Network path was back at 06:03. |
| Carrier circuit repaired                | 10:26    | Kittatinny restored email and reason for outage             |
| Normal service path in use again        | 10:48    | Router logs                                                 |
| Incident closed                         | 11:30    | Jacob's notes                                               |

| **Duration**            | **Hours and minutes**       |
|-------------------------|-----------------------------|
| Users without service   | 1 h 50 min (04:17 to 06:07) |
| Users on backup service | 4 h 41 min (06:07 to 10:48) |
| Carrier circuit down    | 6 h 9 min (04:17 to 10:26)  |

#### 3. Timeline of events and support actions

Times are Eastern, with seconds dropped. The routers log in UTC, which was 4 hours ahead. Where Jacob's notes differ from a log or alert by a few minutes, the log or alert time is used.

| **Time** | **Who**        | **Event or action**                                                                                                                                   | **Source**                                      |
|----------|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------|
| 04:17    | Routers        | Circuit between the plant and the DC fails. Both routers record the far end as unreachable. Neither switches to LTE.                                  | Router logs 08:17:56 and 08:17:58 UTC           |
| 04:19    | Monitoring     | First alert: FOG-SW03 not answering. By 04:20, all 22 monitored FOG devices and the circuit itself are in alarm.                                      | Alerts 88219 to 88241                           |
| 04:21    | Monitoring     | First page to on-call (Jacob). Not acknowledged.                                                                                                      | Alert 88242                                     |
| 04:22    | Monitoring     | WMS alert: no scanner transactions from FOG for 5 minutes.                                                                                            | Alert 88243                                     |
| 04:24    | Jeffrey Henry  | Reports all scanners and label printers down. At 04:31 adds desk phones and office internet.                                                          | Channel                                         |
| 04:36    | Monitoring     | Second page to on-call, after 15 minutes without an acknowledgement.                                                                                  | Alert 88244                                     |
| 04:39    | Jeffrey Henry  | Moves the floor to paper, using the pick sheets printed at 03:00. No rack labels.                                                                     | Channel                                         |
| 04:43    | Jacob Harper   | Acknowledges the page.                                                                                                                                | Alert 88245                                     |
| 04:52    | Jacob Harper   | On VPN. Nothing at FOG answers. The plant end of the circuit shows up with no errors, but he cannot ping across it.                                   | Jacob's notes                                   |
| 05:01    | Jacob Harper   | Calls Jeffrey. Power is on and the router and switches are lit, so power is ruled out.                                                                | Jacob's notes                                   |
| 05:08    | Jeffrey Henry  | At Jacob's request, power cycles the Kittatinny box (NID) at FOG. Link drops and returns at 05:10. **Did not work:** still no traffic.                | FOG log 09:08:21 to 09:10:05 UTC; channel 05:10 |
| 05:12    | Jacob Harper   | Calls the Kittatinny NOC. They already have alarms.                                                                                                   | Jacob's notes                                   |
| 05:16    | Kittatinny NOC | Opens TT-884213, priority 1.                                                                                                                          | Ticket email                                    |
| 05:27    | Kittatinny NOC | Reports fiber down between its Trexlertown and Kuhnsville hubs. Technician on the way, no repair time.                                                | Update 1                                        |
| 05:31    | Jacob Harper   | Finds the LTE backup up and answering, but carrying no traffic.                                                                                       | Jacob's notes                                   |
| 05:34    | Jacob Harper   | Logs in to FOG-RTR01 over LTE. Its main route still points at the dead circuit. Saves the router output.                                              | FOG log 09:34:41 UTC; capture A                 |
| 05:52    | Jacob Harper   | Shuts the circuit port on FOG-RTR01 to force traffic to LTE. **Did not work on its own:** ALN-RTR01 was still sending its half down the dead circuit. | FOG log 09:52:10 UTC; notes                     |
| 06:03    | Jacob Harper   | Shuts the circuit port on ALN-RTR01. Traffic now runs both ways over LTE. All FOG devices answer by 06:04.                                            | ALN log 10:03:12 UTC; alerts 88246 to 88267     |
| 06:07    | Jeffrey Henry  | **Service back.** Confirms scanners, label printers and desk phone are working.                                                                       | Channel; alert 88268                            |
| 06:12    | Jacob Harper   | Pauses the circuit sensor to stop repeat alarms.                                                                                                      | Alert 88269                                     |
| 06:39    | Monitoring     | DC slows down. Latency averages 612 ms. At 06:41 WMS response is 11.8 seconds and Jeffrey reports 10 seconds or more per scan.                        | Alerts 88270, 88271; channel                    |
| 06:41    | Jacob Harper   | Finds the LTE upload full. The hourly camera copy from FOG-NVR01 to the plant had started at 06:35.                                                   | Jacob's notes                                   |
| 06:44    | Kittatinny NOC | Damage found on Schantz Road at a water main excavation. Splice crew due 07:45.                                                                       | Update 2                                        |
| 07:04    | Jacob Harper   | Pauses the camera copy. Latency clears at 07:07 and WMS response at 07:08. Jeffrey reports normal speed at 07:11.                                     | Notes; alerts 88272, 88273; channel             |
| 08:05    | Kittatinny NOC | Splice crew on site since 07:50. Cable section must be replaced. Repair estimated for 11:00.                                                          | Update 3                                        |
| 08:38    | Jeffrey Henry  | All paper picks keyed in: 212 lines, 3 mispicks found.                                                                                                | Channel                                         |
| 10:26    | Kittatinny NOC | **Circuit repaired.** NOC emails at 10:31 asking us to verify.                                                                                        | Restored email                                  |
| 10:44    | Jacob Harper   | Resumes the circuit sensor.                                                                                                                           | Alert 88278                                     |
| 10:47    | Jacob Harper   | Turns the circuit port back on at FOG-RTR01, then at ALN-RTR01 at 10:48. DC drops for under a minute between the two.                                 | FOG log 14:47:29 UTC; ALN log 14:48:12 UTC      |
| 10:48    | Routers        | **Normal path in use.** Both routers record the far end as reachable. Jeffrey confirms at 10:49.                                                      | Router logs 14:48:47 and 14:48:48 UTC; channel  |
| 11:20    | Jacob Harper   | No loss for half an hour. Tells Kittatinny it can close the ticket.                                                                                   | Notes; email 11:21                              |
| 11:25    | Jacob Harper   | Turns the camera copy back on.                                                                                                                        | Jacob's notes                                   |
| 11:30    | Jacob Harper   | **Closes the incident.**                                                                                                                              | Jacob's notes                                   |

#### 4. Effect on operations

**Work stopped or slowed.** From 04:17 to 06:07 the DC had no scanning, label printing, desk phones or internet. It was slow again for about half an hour, from 06:39 to 07:08, at 10 seconds or more per scan.

**Nine trucks left late because of the outage,** a total of 584 minutes, or 65 minutes each on average. Late means more than 15 minutes after the scheduled time, as in the dispatch log.

| **Route** | **Area**                      | **Racks** | **Sched.** | **Actual** | **Min. late** | **Reason in the dock notes**           |
|-----------|-------------------------------|-----------|------------|------------|---------------|----------------------------------------|
| 4         | Easton / Phillipsburg         | 20        | 04:30      | 05:12      | 42            | Scanners down, finished load off paper |
| 7         | Bethlehem south               | 19        | 04:30      | 05:26      | 56            | Scanners down                          |
| 11        | Bethlehem north / Nazareth    | 21        | 04:45      | 05:48      | 63            | Paper pick                             |
| 12        | Allentown east                | 18        | 05:00      | 06:09      | 69            | Paper pick                             |
| 15        | Emmaus / Macungie             | 19        | 05:15      | 06:31      | 76            | Paper pick, no labels until 06:07      |
| 16        | Whitehall / Catasauqua        | 20        | 05:15      | 06:38      | 83            | Paper pick, no labels until 06:07      |
| 22        | Pottsville / Schuylkill Haven | 24        | 05:30      | 07:05      | 95            | Paper pick, no labels until 06:07      |
| 17        | Kutztown / Fleetwood          | 15        | 05:45      | 06:44      | 59            | Paper pick, 2 racks relabeled          |
| 18        | Lehighton / Jim Thorpe        | 14        | 06:00      | 06:41      | 41            | Waited for dock behind 22 and 16       |
|           | **Total: 9 trucks**           | **170**   |            |            | **584**       |                                        |

Route 18 is counted because the trucks ahead of it at the dock were late from the outage. Two other late trucks are not counted: Route 8 (17 minutes, driver late, gone before the outage began) and Route 21 (48 minutes, liftgate fault).

**One refused delivery.** Route 22 missed the 08:00 receiving cutoff at the Schuylkill Haven store, which refused the load. Its 5 racks were redelivered on Wednesday, April 15.

**Extra work.** 212 lines were picked on paper and keyed in by 08:38. Three mispicks were found, and customer service has them. The floor worked 14.5 hours of overtime on picking and keying.

**No camera footage was lost.** The cameras kept recording at the DC, and the delayed copy to the plant caught up by about 13:10.

#### 5. Cause

##### 5a. What failed

A contractor making an emergency water main repair on Schantz Road cut Kittatinny's 144-count fiber cable between its Trexlertown and Kuhnsville hubs. This took down circuit KFN.EPL.0041773, the main link between the plant and the DC. Kittatinny says the contractor did not have the line marked. Its crew replaced about 120 ft of cable and spliced both ends.

Nothing failed at our sites. The DC had power, both routers were up, the circuit ports showed no errors, and Kittatinny found no damage to the local loop at either site.

##### 5b. What made it last longer

**The site did not switch to LTE by itself.** The main route on each router was no longer tied to the test that detects a dead circuit, so neither router stopped using the dead circuit.

- **The circuit port stayed up.** The cut was inside Kittatinny's network, so the port at each end kept link. Link loss forwarding is not enabled on this circuit (service order and reason for outage). At about 05:40, FOG-RTR01 showed Gi0/0/0 up/up but with no input for 1 h 23 min. A router drops a plain static route only when its port goes down, so failover here depends on the reachability test (IP SLA 10 and track 10).

- **The test worked.** Both routers saw the failure within seconds (08:17 UTC is 04:17 Eastern):

> FOG 08:17:56.871 UTC: %TRACK-6-STATE: 10 ip sla 10 reachability Up -\> Down
>
> ALN 08:17:58.240 UTC: %TRACK-6-STATE: 10 ip sla 10 reachability Up -\> Down

- **The route was not tied to the test.** The main route needs “track 10” at the end so that the router withdraws it when the test fails. Both routers had it in the January 11 backups. Neither had it on April 14:

| **Router** | **Date** | **Main route line**                                                          |
|------------|----------|------------------------------------------------------------------------------|
| FOG-RTR01  | Jan 11   | ip route 0.0.0.0 0.0.0.0 10.250.8.1 name KFN-EPL-PRIMARY **track 10**        |
|            | Apr 14   | ip route 0.0.0.0 0.0.0.0 10.250.10.1 name KFN-EPL-PRIMARY                    |
|            | Needed   | ip route 0.0.0.0 0.0.0.0 10.250.10.1 name KFN-EPL-PRIMARY **track 10**       |
| ALN-RTR01  | Jan 11   | ip route 10.20.0.0 255.255.0.0 10.250.8.2 name FOG-VIA-KFN-EPL **track 10**  |
|            | Apr 14   | ip route 10.20.0.0 255.255.0.0 10.250.10.2 name FOG-VIA-KFN-EPL              |
|            | Needed   | ip route 10.20.0.0 255.255.0.0 10.250.10.2 name FOG-VIA-KFN-EPL **track 10** |

- **So the LTE route was never used.** It has a distance of 250, so a router uses it only when the main route (distance 1) is gone. With track 10 already Down, FOG-RTR01 still showed:

> S\* 0.0.0.0/0 \[1/0\] via 10.250.10.1

- **When it was lost.** The circuit addresses changed at the cutover to the 100 Mbps circuit (CHG-0219) on Sunday, February 22. The last configuration change on each router was that night, at 22:33 on ALN-RTR01 and 22:41 on FOG-RTR01 (03:33 and 03:41 UTC on February 23, when Eastern was 5 hours behind). The routes were most likely re-entered with the new addresses and without “track 10”.

- **Why it was not caught.** The last known failover test was on Sunday, December 7, 2025. It passed in about 15 seconds. None is known to have been run after the cutover.

- **LTE itself was sound.** Tunnel10 was up/up at both ends, and a ping across it from FOG succeeded 5 out of 5 (average 66 ms).

**Other things that added time:**

- **Paging.** Only Jacob's phone is paged. The first page went out at 04:21 and the second at 04:36, and he acknowledged at 04:43. No one else is paged.

- **No alert on the earliest sign.** ALN-RTR01 sent its “unreachable” message to the syslog server at 04:17, but no alert is set on it.

- **Both ends had to be moved by hand.** Each router had the same fault. Moving FOG at 05:52 did nothing until ALN was moved at 06:03.

- **The camera copy filled the LTE link.** FOG-NVR01 copies footage to ALN-NVR02 at 35 minutes past every hour. The 06:35 run caused the slow period and will do so again whenever the DC is on LTE.

#### 6. Temporary changes made during the incident

All five were put back the same morning. Jacob did not change the route statements on either router.

| **Device**                 | **Change**                                                     | **Made** | **Put back** |
|----------------------------|----------------------------------------------------------------|----------|--------------|
| Kittatinny NID at FOG      | Power removed and restored by Jeffrey Henry at Jacob's request | 05:08    | Yes, 05:10   |
| FOG-RTR01                  | Gi0/0/0 (circuit port) shut down                               | 05:52    | Yes, 10:47   |
| ALN-RTR01                  | Gi0/0/2 (circuit port) shut down                               | 06:03    | Yes, 10:48   |
| Monitoring, sensor KFN-EPL | Circuit ping sensor paused                                     | 06:12    | Yes, 10:44   |
| FOG-NVR01                  | Hourly camera copy to ALN-NVR02 paused                         | 07:04    | Yes, 11:25   |

The saved output does not show whether the routers' startup configurations match what is running now. Action 3 checks this, so that a reboot cannot bring a circuit port back shut down.

#### 7. Carrier and service credit

| **Carrier and account number**      | Kittatinny Fiber Networks, account 330-7718 (service order KFN-SO-20418)                                                                                                                                                |
|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Circuit ID**                      | KFN.EPL.0041773                                                                                                                                                                                                         |
| **Trouble ticket**                  | TT-884213                                                                                                                                                                                                               |
| **Outage start and end for credit** | Start 05:16, when the ticket was opened. End 10:26, when the NOC recorded service restored. Both Tuesday, April 14, 2026, Eastern (Schedule B.2).                                                                       |
| **Outage length for credit**        | 5 hours 10 minutes (310 minutes)                                                                                                                                                                                        |
| **Credit rate and monthly charge**  | 25% (more than 4 hours, up to 8 hours; Schedule B.3) of the \$1,185.00 monthly charge                                                                                                                                   |
| **Credit due**                      | **\$296.25** (\$1,185.00 x 0.25), before taxes and fees                                                                                                                                                                 |
| **Claim by (date) and how**         | By **Thursday, May 14, 2026** (30 calendar days after service was restored). Write to billing@kittatinnyfiber.net with the account number, circuit ID, ticket number, and the start and end times above (Schedule B.5). |

The circuit failed at 04:17, but under the service order the credit period starts when the ticket is opened. Counting from 04:17 (6 h 9 min) would give the same 25%. A cable cut by a third party still qualifies (Schedule B.4). An approved credit appears on the next monthly invoice.

#### 8. Follow-up actions

| **No.** | **Action**                                                                                                                                                                                                                                   | **Owner**         | **Due**                    |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|----------------------------|
| 1       | **Change on-call paging.** Page Kyle while Jacob is off (until April 27), and page Christina if nobody acknowledges within 5 minutes.                                                                                                        | Kyle Banks        | Fri, Apr 17                |
| 2       | **Give on-call the steps to switch by hand** until action 3 is done: shut Gi0/0/0 on FOG-RTR01 (reach it at 10.250.99.2), shut Gi0/0/2 on ALN-RTR01, then pause the camera copy on FOG-NVR01.                                                | Kyle Banks        | Fri, Apr 17                |
| 3       | **Restore “track 10”** on the main route of both routers, using the “Needed” lines in 5b and not the January addresses. First compare each full configuration with its January 11 backup, and check that startup matches running.            | Kyle Banks        | Sun, Apr 19 (22:00 window) |
| 4       | **Test failover after action 3.** Shut the circuit port at one end, so that the other router must detect the loss with its own port still up. Repeat from the other end. Pass: traffic moves to LTE within 30 seconds and returns by itself. | Kyle Banks        | Sun, Apr 19 (same window)  |
| 5       | **Keep the camera copy off LTE.** Block FOG-NVR01 to ALN-NVR02 traffic on Tunnel10 at FOG-RTR01, and confirm it during the failover test.                                                                                                    | Kyle Banks        | Sun, Apr 19 (same window)  |
| 6       | **Request link loss forwarding** from Kittatinny on KFN.EPL.0041773, so that our ports drop when the path is lost. No charge.                                                                                                                | Christina Hussain | Fri, Apr 24                |
| 7       | **Send section 7 to Gloria Montgomery in AP** and confirm that the claim is filed. Kittatinny's deadline is May 14.                                                                                                                          | Christina Hussain | Fri, Apr 24                |
| 8       | **Page on-call when either router logs track 10 Down.** This catches a circuit failure sooner and tells us when the DC is running on LTE.                                                                                                    | Jacob Harper      | Fri, May 1                 |
| 9       | **Update the WAN change checklist.** Before closing a change, compare the configuration with the last backup and test failover. Add a failover test every quarter.                                                                           | Jacob Harper      | Fri, May 8                 |

#### 9. Review

|             | **Name**          | **Signature** | **Date** |
|-------------|-------------------|---------------|----------|
| Prepared by | Kyle Banks        |               |          |
| IT Manager  | Christina Hussain |               |          |
