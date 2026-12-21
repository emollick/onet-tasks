# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2606-014\_command\_files.zip

[Open the file](output/CHG-2606-014_command_files.zip) · ZIP archive, 48 KB

```
CAY-ACC-01.txt  (7,247 bytes)
CAY-DIST-01.txt  (8,704 bytes)
CAY-DOCK-01.txt  (6,430 bytes)
CAY-FRZ-01.txt  (8,104 bytes)
CAY-WAN-01.txt  (5,981 bytes)
COL-ACC-01.txt  (8,114 bytes)
COL-ACC-02.txt  (8,309 bytes)
COL-CORE-01.txt  (6,317 bytes)
COL-CORE-02.txt  (6,625 bytes)
COL-DOCK-01.txt  (7,780 bytes)
COL-DOCK-02.txt  (5,653 bytes)
COL-FRZ-01.txt  (6,056 bytes)
COL-FRZ-02.txt  (6,527 bytes)
COL-WAN-01.txt  (5,009 bytes)
FLO-ACC-01.txt  (6,658 bytes)
FLO-DIST-01.txt  (6,139 bytes)
FLO-DOCK-01.txt  (5,340 bytes)
FLO-FRZ-01.txt  (6,122 bytes)
FLO-WAN-01.txt  (6,803 bytes)
ORB-ACC-01.txt  (8,970 bytes)
ORB-DIST-01.txt  (6,403 bytes)
ORB-FRZ-01.txt  (6,065 bytes)
ORB-WAN-01.txt  (6,903 bytes)
```

## CHG-2606-014\_memo.docx

[Open the file](output/CHG-2606-014_memo.docx) · Word document, 38 KB

**To:** Earl Medina **Date:** 16 June 2026 **About:** Q2 flash clean-up and staging, Thursday 18 June, 22:00

The plan fits the window. It finishes at about 03:15 with nothing reloaded and nothing activated, and every flash ends above 15% free (lowest 18.3%). It covers 23 devices, not 24. The commands are written from the 15 June captures and have not been tried on a switch.

#### Needed before Thursday

| **You**   | **OK three boot-setting changes.** They are outside the change request, but without them a power cut does not bring these back as they are today. **ORB-WAN-01** would ignore its config, left that way by September's password recovery, and Orangeburg would stay dark. **CAY-DIST-01** switch 2 would boot 16.12.08 and not rejoin its stack. **FLO-WAN-01** has no boot line and could pick up the new release. They are in the files, first in the run. The first two are exposed now, so I would do those tonight (steps 1 and 2 of their files). If you say no to the third, do not stage FLO-WAN-01. |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **You**   | **Name the 24th device.** The change request lists 23, and the captures and nightly backups cover the same 23. Orangeburg is the only site with no dock switch. If one exists, I need a capture to write its file.                                                                                                                                                                                                                                                                                                                                                                                           |
| **Minh**  | **Create the backup folders on COL-NMS-01 by Thursday noon.** Backups fail without them, and nothing gets deleted without a backup. The commands are in the workbook, sheet "Before Thursday".                                                                                                                                                                                                                                                                                                                                                                                                               |
| **Anita** | **Decide on the Cayce log limit by 26 June.** The folder fills between about 28 June and 3 July, then the switch deletes the oldest file. The insurer comes the week of 6 July. One line raises the limit. I left it out because she asked for logging to stay as it is. Also tell her the contractor loses Cayce access for a few seconds at about 22:15 Thursday.                                                                                                                                                                                                                                          |
| **Thuy**  | **Tell TAC their trace file is cut short** (188 of 453 MB). The full one goes up Thursday night to the same path.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

#### Held back

- **CAY-FRZ-01 log folder.** All of it stays and logging is not touched. Austin takes a copy.

- **CAY-DIST-01 final save.** No write memory at close-out. It would make the contractor's access line (INC-20871) permanent.

- **ORB-ACC-01 trace file.** It is deleted only after a full copy is read back and matches. If it does not match, the trace stays and this stack is not staged.

- **COL-ACC-02 unpacking.** This stack runs straight from its .bin, which was on Austin's delete list. The file stays. The new image is copied and checked but not unpacked, and the 27th needs different steps for it.

- **Three more files from Austin's list** that configs use: snoopdb.txt, static-leases.txt and lte-failover.tcl.

#### Outside NS-07, and one change to the method

- **Rule 1.1, all nine C9200L switches.** The previous release, 17.06.05, is not kept on flash. There is no room to unpack the new one beside it. COL-NMS-01 has the master, and the fallback on the 27th is 17.09.04a, which stays.

- **Rule 4.1, CAY-FRZ-01.** The new .bin is deleted once it is checked and unpacked. With the log folder there, keeping both would leave 6% free.

- **HTTP instead of TFTP.** The change request says to repeat the February 2024 method. Over the Florence link it would take about 22 hours per C9300 image. HTTP takes 28 minutes and stays under the cap.

## CHG-2606-014\_workbook.xlsx

[Open the file](output/CHG-2606-014_workbook.xlsx) · Excel workbook, 88 KB

**Sheet: Run order**

| CHG-2606-014 run order, Thursday 18 June 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Planned finish 03:13, 47 minutes inside the 04:00 limit. No more than 4 sessions open at once (the change allows 6). |   |   |   |   |   |   |   |   |   |   |
| Times are estimates for one person at the keyboard. How they were worked out is on the Timing basis sheet. |   |   |   |   |   |   |   |   |   |   |
| # | Device | Site | Model | Open | Close | Minutes | Staging | Image copy (min) | Install add (min) | What to know |
| 1 | ORB-WAN-01 | Orangeburg | ISR4331 | 2026-06-18 22:00 | 2026-06-18 22:21 | 22 | 17.09.05a | 6.7 | none | First because of step 2. Today a power cut would bring it up with no config. |
| 2 | CAY-DIST-01 | Cayce | C9300-48P x2 | 2026-06-18 22:08 | 2026-06-18 22:43 | 34 | 17.12.05 | 4.6 | 9 | Step 2 fixes the boot setting on switch 2. Contractor access drops for a few seconds. No write memory at close-out. |
| 3 | FLO-WAN-01 | Florence | ISR4331 | 2026-06-18 22:22 | 2026-06-18 22:59 | 37 | 17.09.05a | 16.6 | none | Step 2 names the boot image before the new one arrives. Look at the bytes/sec it prints and use the Florence check below. |
| 4 | COL-CORE-02 | Columbia | C9500-40X | 2026-06-18 22:28 | 2026-06-18 23:01 | 33 | 17.12.05 | 4.3 | 7 | The two cores are never open together. |
| 5 | CAY-ACC-01 | Cayce | C9200L-48P-4G | 2026-06-18 22:43 | 2026-06-18 23:36 | 53 | 17.12.05 | 1.9 | 9 | Sends the missing 17.09.04a master to COL-NMS-01 and reads it back. |
| 6 | ORB-DIST-01 | Orangeburg | C9300-24P | 2026-06-18 22:50 | 2026-06-18 23:38 | 48 | 17.12.05 | 11.4 | 7 | static-leases.txt stays. |
| 7 | COL-ACC-01 | Columbia | C9300-48P x3 | 2026-06-18 23:05 | 2026-06-18 23:42 | 37 | 17.12.05 | 4.3 | 11 | Stack of 3. snoopdb.txt stays. |
| 8 | FLO-DOCK-01 | Florence | WS-C2960X-48LPD-L | 2026-06-18 23:13 | 2026-06-18 23:31 | 19 | 15.2(7)E10 | 0.6 | none |   |
| 9 | FLO-DIST-01 | Florence | C9300-24P x2 | 2026-06-18 23:31 | 2026-06-19 00:29 | 58 | 17.12.05 | 28.1 | 9 | Longest copy of the night. |
| 10 | COL-DOCK-01 | Columbia | C9200L-48P-4G x2 | 2026-06-18 23:44 | 2026-06-19 00:14 | 30 | 17.12.05 | 1.8 | 12 | Clears the withdrawn 17.12.04 from both members. |
| 11 | ORB-ACC-01 | Orangeburg | C9200L-48P-4G x3 | 2026-06-18 23:53 | 2026-06-19 01:05 | 72 | 17.12.05 | 4.7 | 14 | TAC trace goes up and comes back first, about 30 minutes. If the MD5s differ, this stack is not staged. |
| 12 | COL-ACC-02 | Columbia | C9300-48P x2 | 2026-06-19 00:06 | 2026-06-19 00:42 | 36 | 17.12.05 | 4.3 | none | Bundle mode. Keep cat9k\_iosxe.17.09.04a.SPA.bin. No install add. |
| 13 | CAY-WAN-01 | Cayce | ISR4331 | 2026-06-19 00:14 | 2026-06-19 00:44 | 30 | 17.09.05a | 2.7 | none |   |
| 14 | CAY-FRZ-01 | Cayce | C9200L-24P-4G | 2026-06-19 00:30 | 2026-06-19 01:07 | 38 | 17.12.05 | 1.9 | 9 | Text Bradley first. First freezer. Log folder is under hold. The new .bin comes off after install add. |
| 15 | COL-CORE-01 | Columbia | C9500-40X | 2026-06-19 00:45 | 2026-06-19 01:21 | 36 | 17.12.05 | 4.3 | 7 |   |
| 16 | FLO-ACC-01 | Florence | C9200L-48P-4G | 2026-06-19 00:56 | 2026-06-19 01:50 | 54 | 17.12.05 | 11.6 | 9 |   |
| 17 | CAY-DOCK-01 | Cayce | WS-C2960X-48LPD-L x2 | 2026-06-19 01:09 | 2026-06-19 01:36 | 27 | 15.2(7)E10 | 0.1 | none | Stack of 2. The image is copied to both members. |
| 18 | COL-FRZ-01 | Columbia | C9200L-24P-4G | 2026-06-19 01:11 | 2026-06-19 01:38 | 27 | 17.12.05 | 1.8 | 9 | Text Bradley first. |
| 19 | COL-DOCK-02 | Columbia | WS-C2960X-48LPD-L | 2026-06-19 01:29 | 2026-06-19 01:58 | 29 | 15.2(7)E10 | 0.1 | none |   |
| 20 | ORB-FRZ-01 | Orangeburg | C9200L-24P-4G | 2026-06-19 01:40 | 2026-06-19 02:12 | 31 | 17.12.05 | 4.7 | 9 | Text Bradley first. |
| 21 | COL-WAN-01 | Columbia | ISR4331 | 2026-06-19 01:52 | 2026-06-19 02:10 | 18 | 17.09.05a | 2.5 | none |   |
| 22 | FLO-FRZ-01 | Florence | C9200L-24P-4G | 2026-06-19 02:14 | 2026-06-19 02:47 | 33 | 17.12.05 | 11.6 | 9 | Text Bradley first. |
| 23 | COL-FRZ-02 | Columbia | C9200L-24P-4G | 2026-06-19 02:49 | 2026-06-19 03:13 | 24 | 17.12.05 | 1.8 | 9 | Text Bradley first. Last on purpose. It is the easiest one to leave for another night. |
| Amber: boot setting fixed first. Blue: freezer switch, one at a time, not before 00:30. |   |   |   |   |   |   |   |   |   |   |
| Rules for the night |   |   |   |   |   |   |   |   |   |   |
| 1 | Freezers: open the next one only after the last one is logged off. Text Bradley Holmes before each. His number is not in the change papers, so have it ready. |   |   |   |   |   |   |   |   |   |
| 2 | Cayce, Orangeburg, Florence: one big copy at a time per site. Each copy is held under the cap by the window setting in the file, and two at once would break it. |   |   |   |   |   |   |   |   |   |
| 3 | Florence check: FLO-WAN-01 should report about 760,000 bytes/sec. If it is under 300,000, do FLO-DIST-01 next, then FLO-FRZ-01 when its turn comes, and leave FLO-ACC-01 to last. |   |   |   |   |   |   |   |   |   |
| 4 | If you are more than 30 minutes behind at 02:00, drop COL-FRZ-02. Next to drop are COL-WAN-01 and COL-DOCK-02. |   |   |   |   |   |   |   |   |   |
| 5 | Open nothing new after 03:20. At 03:50 close out whatever is open. Off by 04:00. |   |   |   |   |   |   |   |   |   |
| 6 | Anything left over is safe as it stands. It still runs and boots what it runs today, and can be staged another night before the 27th. |   |   |   |   |   |   |   |   |   |
| 7 | If every copy runs 50% slower and the typing 25% slower, the last close is 03:50 with COL-FRZ-02 dropped, or 04:08 with it. |   |   |   |   |   |   |   |   |   |
| 8 | Expect 104 password prompts, about 4 to 5 a device. |   |   |   |   |   |   |   |   |   |

**Sheet: Timeline**

| Timeline in 5-minute blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H = Austin typing or checking.  C = copy running.  W = switch busy (check, unpack).  Pale = open, waiting its turn. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device | 22:00 |   |   |   |   |   | 22:30 |   |   |   |   |   | 23:00 |   |   |
| ORB-WAN-01 | H | H | C | W | H |   |   |   |   |   |   |   |   |   |   |
| CAY-DIST-01 |   | H | H | H | C | W | W | W | H |   |   |   |   |   |   |
| FLO-WAN-01 |   |   |   |   | H | H | H | C | C | C | C | H |   |   |   |
| COL-CORE-02 |   |   |   |   |   | H |   | H | C | W | W | W | H |   |   |
| CAY-ACC-01 |   |   |   |   |   |   |   |   | H | H | H | C | C | C | C |
| ORB-DIST-01 |   |   |   |   |   |   |   |   |   |   | H |   | H | C | C |
| COL-ACC-01 |   |   |   |   |   |   |   |   |   |   |   |   |   | H | H |
| FLO-DOCK-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   | H |
| FLO-DIST-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-DOCK-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ORB-ACC-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-ACC-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CAY-WAN-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CAY-FRZ-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-CORE-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FLO-ACC-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CAY-DOCK-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-FRZ-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-DOCK-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ORB-FRZ-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-WAN-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| FLO-FRZ-01 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| COL-FRZ-02 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Freezers may start at 00:30. Cap reasons: WMS replication 23:00 to 03:00 at all three sites. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Before Thursday**

| What has to be settled, by whom, and by when |   |   |   |
|---|---|---|---|
| Who | What | Why | By when |
| Earl Medina | OK three boot-setting changes. They are outside the scope of CHG-2606-014. | ORB-WAN-01: the register is 0x2142, left from the September password recovery (INC-20114). After a power cut it ignores its config and Orangeburg stays off the network. Goes to 0x2102.<br>CAY-DIST-01 switch 2: set to boot 16.12.08, from the RMA sheet (INC-20588). After a power cut it comes up on … | Before 22:00 Thursday |
| Earl Medina | Which is the 24th device? | The change request says 24 and lists 23. The captures and the nightly backups also cover 23. Orangeburg is the only site with no dock switch. If there is one, I need a capture to write its file. | Wednesday |
| Minh Garcia | Create the folders below on COL-NMS-01, writable by svcnet. Confirm svcnet can write to /images/archive/ and /tac/SR698412207/, and that HTTP serves /images/approved/ and /images/archive/. | SCP does not create folders. The server listing shows no /configs/prechange/ and nothing under /devicefiles/ for four of the devices. | Thursday noon |
| Anita Hughes | Say yes or no to raising the size limit on the log folder. Know that contractor access to Cayce drops for a few seconds at about 22:15 on Thursday. | The folder holds 244.1 MB of a 268.4 MB limit and grows 1.4 to 1.9 MB a day. It fills between about 28 June and 3 July. After that the switch deletes the oldest file each time it starts a new one. The insurer is due the week of 6 July. The line is not in Thursday's file because she asked for … | 26 June for the limit. Thursday for the contractor. |
| Thuy Park | Tell TAC the trace they were sent on 2 June is cut short: 187,695,104 bytes of 452,876,341. Send the link again on Friday. | The full file goes to the same path on Thursday night, so the link still works. | Friday morning |
| Bradley Holmes | Expect five texts, between 00:30 and about 02:50. Order: CAY-FRZ-01, COL-FRZ-01, ORB-FRZ-01, FLO-FRZ-01, COL-FRZ-02. | One freezer switch at a time. No outage planned on any of them. | Thursday |
| For Minh, on COL-NMS-01. Folders that already exist are left alone. |   |   |   |
| mkdir -p /srv/netops/configs/prechange/CHG-2606-014 |   |   |   |
| cd /srv/netops/devicefiles &amp;&amp; mkdir -p CAY-ACC-01 CAY-DIST-01 CAY-DOCK-01 CAY-FRZ-01 CAY-WAN-01 COL-ACC-01 COL-ACC-02 COL-CORE-01 COL-CORE-02 COL-DOCK-01 COL-DOCK-02 COL-FRZ-02 FLO-ACC-01 FLO-WAN-01 ORB-ACC-01 ORB-WAN-01 |   |   |   |
| chown svcnet /srv/netops/configs/prechange /srv/netops/configs/prechange/CHG-2606-014 /srv/netops/devicefiles/{COL-CORE-02,COL-DOCK-02,COL-FRZ-02,FLO-WAN-01} |   |   |   |
| For CAY-FRZ-01, only if Anita says yes. Raises the limit to 402.7 MB, about 10 weeks more. The switch stays at about 25% free. |   |   |   |
| dir flash:/syslog |   |   |   |
| configure terminal |   |   |   |
| logging persistent url flash:/syslog size 402653184 filesize 16777216 |   |   |   |
| end |   |   |   |
| write memory |   |   |   |
| dir flash:/syslog |   |   |   |

**Sheet: Free space**

| Free space on every flash, before and after |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bytes. "Deleted" adds up the Files sheet. "Before" is from the 15 June captures. NS-07 3.1 needs 15% free after the work. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The unpacked release is counted at the size of its .bin. On 17.06.05, 17.09.04a and 17.12.04 the packages add up to within 0.2 MB of the .bin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Lowest during install add" allows for the installer putting a copy of the .bin on every stack member. If it leaves that copy there, this is also where the flash ends up, and all of those still pass. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Device | Flash | Total | Free before | Free before % | Deleted | New .bin | New release, unpacked | Free after | Free after % | 15% line | Meets 15%? | Lowest during install add | Lowest % | Note |
| COL-ACC-01 | flash-1 | 11353194496 | 6940708864 | 0.6113 | 2083930830 | 1287416832 | 1287416832 | 6449806030 | 0.5681 | 1,702,979,174.40 | Yes | 6449806030 | 0.5681 |   |
| COL-ACC-01 | flash-2 | 11353194496 | 8127942656 | 0.7159 | 901421815 | 0 | 1287416832 | 7741947639 | 0.6819 | 1,702,979,174.40 | Yes | 6454530807 | 0.5685 |   |
| COL-ACC-01 | flash-3 | 11353194496 | 9024131072 | 0.7949 | 40704 | 0 | 1287416832 | 7736754944 | 0.6815 | 1,702,979,174.40 | Yes | 6449338112 | 0.5681 |   |
| COL-ACC-02 | flash-1 | 11353194496 | 6950629376 | 0.6122 | 2077880133 | 1287416832 | 0 | 7741092677 | 0.6818 | 1,702,979,174.40 | Yes | 7741092677 | 0.6818 | Bundle mode. Not unpacked. |
| COL-ACC-02 | flash-2 | 11353194496 | 7836454912 | 0.6902 | 1180287601 | 1287416832 | 0 | 7729325681 | 0.6808 | 1,702,979,174.40 | Yes | 7729325681 | 0.6808 | Bundle mode. Not unpacked. |
| COL-CORE-01 | flash | 11353194496 | 5851971584 | 0.5154 | 3176479897 | 1287416832 | 1287416832 | 6453617817 | 0.5684 | 1,702,979,174.40 | Yes | 6453617817 | 0.5684 |   |
| COL-CORE-02 | flash | 11353194496 | 6933630976 | 0.6107 | 2077836863 | 1287416832 | 1287416832 | 6436634175 | 0.5669 | 1,702,979,174.40 | Yes | 6436634175 | 0.5669 |   |
| COL-DOCK-01 | flash-1 | 1955000320 | 381251584 | 0.195 | 1052715603 | 529268736 | 529268736 | 375429715 | 0.192 | 293250048 | Yes | 375429715 | 0.192 |   |
| COL-DOCK-01 | flash-2 | 1955000320 | 382668800 | 0.1957 | 1052748786 | 0 | 529268736 | 906148850 | 0.4635 | 293250048 | Yes | 376880114 | 0.1928 |   |
| COL-DOCK-02 | flash | 122185728 | 46524416 | 0.3808 | 21992068 | 26296320 | 0 | 42220164 | 0.3455 | 18,327,859.20 | Yes | 42220164 | 0.3455 |   |
| COL-FRZ-01 | flash | 1955000320 | 518762496 | 0.2654 | 910144463 | 529268736 | 529268736 | 370369487 | 0.1894 | 293250048 | Yes | 370369487 | 0.1894 |   |
| COL-FRZ-02 | flash | 1955000320 | 555917312 | 0.2844 | 876535449 | 529268736 | 529268736 | 373915289 | 0.1913 | 293250048 | Yes | 373915289 | 0.1913 |   |
| COL-WAN-01 | bootflash | 3249049600 | 1779216384 | 0.5476 | 12794 | 761528320 | 0 | 1017700858 | 0.3132 | 487357440 | Yes | 1017700858 | 0.3132 |   |
| CAY-ACC-01 | flash | 1955000320 | 521773056 | 0.2669 | 914202110 | 529268736 | 529268736 | 377437694 | 0.1931 | 293250048 | Yes | 377437694 | 0.1931 |   |
| CAY-DIST-01 | flash-1 | 11353194496 | 6735724544 | 0.5933 | 2278877629 | 1287416832 | 1287416832 | 6439768509 | 0.5672 | 1,702,979,174.40 | Yes | 6439768509 | 0.5672 |   |
| CAY-DIST-01 | flash-2 | 11353194496 | 8121008128 | 0.7153 | 897581056 | 0 | 1287416832 | 7731172352 | 0.681 | 1,702,979,174.40 | Yes | 6443755520 | 0.5676 |   |
| CAY-DOCK-01 | flash1 | 122185728 | 45336576 | 0.371 | 21973679 | 26296320 | 0 | 41013935 | 0.3357 | 18,327,859.20 | Yes | 41013935 | 0.3357 |   |
| CAY-DOCK-01 | flash2 | 122185728 | 67622912 | 0.5534 | 1243026 | 26296320 | 0 | 42569618 | 0.3484 | 18,327,859.20 | Yes | 42569618 | 0.3484 |   |
| CAY-FRZ-01 | flash | 1955000320 | 268210176 | 0.1372 | 911499433 | 0 | 529268736 | 650440873 | 0.3327 | 293250048 | Yes | 121172137 | 0.062 | New .bin removed after unpacking. Log folder can grow to its 268 MB limit, which still leaves about 32% free. |
| CAY-WAN-01 | bootflash | 3249049600 | 1180073984 | 0.3632 | 521918129 | 761528320 | 0 | 940463793 | 0.2895 | 487357440 | Yes | 940463793 | 0.2895 |   |
| ORB-ACC-01 | flash-1 | 1955000320 | 527888384 | 0.27 | 910156935 | 529268736 | 529268736 | 379507847 | 0.1941 | 293250048 | Yes | 379507847 | 0.1941 |   |
| ORB-ACC-01 | flash-2 | 1955000320 | 998555648 | 0.5108 | 438274268 | 0 | 529268736 | 907561180 | 0.4642 | 293250048 | Yes | 378292444 | 0.1935 |   |
| ORB-ACC-01 | flash-3 | 1955000320 | 545288192 | 0.2789 | 891131730 | 0 | 529268736 | 907151186 | 0.464 | 293250048 | Yes | 377882450 | 0.1933 | Lowest if the TAC trace has been moved off. |
| ORB-DIST-01 | flash | 11353194496 | 7230238720 | 0.6368 | 1795185341 | 1287416832 | 1287416832 | 6450590397 | 0.5682 | 1,702,979,174.40 | Yes | 6450590397 | 0.5682 |   |
| ORB-FRZ-01 | flash | 1955000320 | 986615808 | 0.5047 | 438250946 | 529268736 | 529268736 | 366329282 | 0.1874 | 293250048 | Yes | 366329282 | 0.1874 |   |
| ORB-WAN-01 | bootflash | 3249049600 | 1789513728 | 0.5508 | 812185 | 761528320 | 0 | 1028797593 | 0.3166 | 487357440 | Yes | 1028797593 | 0.3166 |   |
| FLO-ACC-01 | flash | 1955000320 | 519311360 | 0.2656 | 916976580 | 529268736 | 529268736 | 377750468 | 0.1932 | 293250048 | Yes | 377750468 | 0.1932 |   |
| FLO-DIST-01 | flash-1 | 11353194496 | 6549659648 | 0.5769 | 2464453684 | 1287416832 | 1287416832 | 6439279668 | 0.5672 | 1,702,979,174.40 | Yes | 6439279668 | 0.5672 |   |
| FLO-DIST-01 | flash-2 | 11353194496 | 8129200128 | 0.716 | 897604974 | 0 | 1287416832 | 7739388270 | 0.6817 | 1,702,979,174.40 | Yes | 6451971438 | 0.5683 |   |
| FLO-DOCK-01 | flash | 122185728 | 44857344 | 0.3671 | 22899381 | 26296320 | 0 | 41460405 | 0.3393 | 18,327,859.20 | Yes | 41460405 | 0.3393 |   |
| FLO-FRZ-01 | flash | 1955000320 | 539402240 | 0.2759 | 876564403 | 529268736 | 529268736 | 357429171 | 0.1828 | 293250048 | Yes | 357429171 | 0.1828 |   |
| FLO-WAN-01 | bootflash | 3249049600 | 1196449792 | 0.3682 | 520137197 | 761528320 | 0 | 955058669 | 0.294 | 487357440 | Yes | 955058669 | 0.294 |   |
| All 32 |   | 173183279104 | 101326540800 |   | 31131769692 | 17684783104 | 19225393152 | 95548134236 | 0.1828 | lowest % |   |   |   |   |

**Sheet: Files**

| Every file on every flash |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the 15 June captures. Ages are counted to 18 June 2026, so "over 90 days" means dated before 20 March 2026. System folders and the log folder are grouped, one row each. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Device | Flash | File or folder | Items | Size (bytes) | Date on device | What it is | Decision | Why | NS-07 | Copied Thursday to COL-NMS-01 | On Austin's list |
| Columbia | COL-ACC-01 | flash-1 | cap\_20240819.pcap | 1 | 6108183 | 2024-08-19 23:41 | Engineer file | Copy off first, then delete | Over 90 days old and not on COL-NMS-01. | 2.2 | /devicefiles/COL-ACC-01/ | Yes |
| Columbia | COL-ACC-01 | flash-1 | cat9k\_iosxe.16.12.08.SPA.bin | 1 | 897581056 | 2022-09-13 22:18 | Old release | Delete | Older than the previous release. | 2.1 |   | Yes |
| Columbia | COL-ACC-01 | flash-1 | cat9k\_iosxe.17.09.04a.SPA.bin | 1 | 1180213248 | 2024-02-21 22:14 | Running release, unused form | Delete | Duplicate. The device boots the unpacked release. | 1.2 |   | Yes |
| Columbia | COL-ACC-01 | flash-1 | run\_20251121.cfg | 1 | 28343 | 2025-11-21 15:47 | Engineer file | Delete | Over 90 days old. COL-NMS-01 has it, same name and size. | 2.2 |   | Yes |
| Columbia | COL-ACC-01 | flash-1 | .installer/ | 4 | 3609 | 2024-02-28 22:04 | System folder | Keep | Made and used by the device. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | boothelper.log | 1 | 77 | 2025-12-27 14:35 | Device file | Keep | Written by the device. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | bootloader\_evt\_handle.log | 1 | 34385 | 2025-09-07 20:10 | Device file | Keep | Written by the device. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-cc\_srdriver.17.06.05.SPA.pkg | 1 | 14941184 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-cc\_srdriver.17.09.04a.SPA.pkg | 1 | 16050176 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-espbase.17.06.05.SPA.pkg | 1 | 86792192 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-espbase.17.09.04a.SPA.pkg | 1 | 93236224 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-guestshell.17.06.05.SPA.pkg | 1 | 2416640 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-guestshell.17.09.04a.SPA.pkg | 1 | 2595840 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-lni.17.06.05.SPA.pkg | 1 | 4503552 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-lni.17.09.04a.SPA.pkg | 1 | 4838400 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-rpbase.17.06.05.SPA.pkg | 1 | 549323776 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-rpbase.17.09.04a.SPA.pkg | 1 | 590106624 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-rpboot.17.06.05.SPA.pkg | 1 | 47350936 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-rpboot.17.09.04a.SPA.pkg | 1 | 50866518 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-sipbase.17.06.05.SPA.pkg | 1 | 30212096 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-sipbase.17.09.04a.SPA.pkg | 1 | 32455680 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-sipspa.17.06.05.SPA.pkg | 1 | 43396096 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-sipspa.17.09.04a.SPA.pkg | 1 | 46617600 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-srdriver.17.06.05.SPA.pkg | 1 | 33508352 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-srdriver.17.09.04a.SPA.pkg | 1 | 35995648 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-webui.17.06.05.SPA.pkg | 1 | 18126848 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-webui.17.09.04a.SPA.pkg | 1 | 19473408 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-wlc.17.06.05.SPA.pkg | 1 | 268069888 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k-wlc.17.09.04a.SPA.pkg | 1 | 287971328 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k\_iosxe.17.06.05.SPA.conf | 1 | 7663 | 2023-05-17 00:05 | Previous release | Keep | The release that ran before this one, unpacked. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | cat9k\_iosxe.17.09.04a.SPA.conf | 1 | 7461 | 2024-02-21 23:18 | Running release | Keep | Running from these packages. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | dc\_profile\_dir/ | 2 | 126921 | 2024-02-28 13:08 | System folder | Keep | Made and used by the device. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | Empty system folders: iox, core, pnp-info, .rollback\_timer, gs\_script, tech\_support, pnp-tech, .prst\_sync, core/modules, gs\_script/sss | 10 | 0 | 2024-02-28 15:38 | System folder | Keep | Made and used by the device. Nothing in them. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | memleak.tcl | 1 | 35037 | 2025-09-20 12:30 | Device file | Keep | Ships with the software. Not ours. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | nvram\_config | 1 | 2097152 | 2026-03-06 11:53 | Device file | Keep | Saved configuration store. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | nvram\_config\_bkup | 1 | 2097152 | 2026-03-06 11:53 | Device file | Keep | Saved configuration store. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | packages.conf | 1 | 7591 | 2024-02-21 23:48 | Running release | Keep | The boot file. | 1.1 |   |   |
| Columbia | COL-ACC-01 | flash-1 | packages.conf.00- | 1 | 7546 | 2023-05-16 23:01 | Device file | Keep | The installer's own backup of packages.conf. | 1.3 |   |   |
| Columbia | COL-ACC-01 | flash-1 | snoopdb.txt | 1 | 6318 | 2026-06-14 21:40 | In use by config | Keep | DHCP snooping database. ARP inspection and source guard on the office VLAN read it; without it office users lose the network after a reload. | 1.3 | /configs/prechange/CHG-2606-014/ | Yes |
| Columbia | COL-ACC-01 | flash-1 | vlan.dat | 1 | 2212 | 2025-11-07 12:41 | Device file | Keep | VLAN database. | 1.3 | /configs/prechange/CHG-2606-014/ |   |
| Columbia | COL-ACC-01 | flash-2 | cpu\_20240611.txt | 1 | 39631 | 2024-06-11 19:47 | Engineer file | Copy off first, then delete | Over 90 days old. The copy on COL-NMS-01 is a different size (21,051 bytes), so it is not a match. The full file replaces it. | 2.2 | /devicefiles/COL-ACC-01/ |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-cc\_srdriver.16.12.08.SPA.pkg | 1 | 12206080 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-espbase.16.12.08.SPA.pkg | 1 | 70907904 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-guestshell.16.12.08.SPA.pkg | 1 | 1974272 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-lni.16.12.08.SPA.pkg | 1 | 3679232 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-rpbase.16.12.08.SPA.pkg | 1 | 448790528 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-rpboot.16.12.08.SPA.pkg | 1 | 38685779 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-sipbase.16.12.08.SPA.pkg | 1 | 24682496 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-sipspa.16.12.08.SPA.pkg | 1 | 35453952 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-srdriver.16.12.08.SPA.pkg | 1 | 27375616 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-webui.16.12.08.SPA.pkg | 1 | 14809088 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k-wlc.16.12.08.SPA.pkg | 1 | 219009024 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | cat9k\_iosxe.16.12.08.SPA.conf | 1 | 7504 | 2022-09-13 23:55 | Old release | Delete | Older than the previous release. | 2.1 |   |   |
| Columbia | COL-ACC-01 | flash-2 | mac\_table\_20240523.txt | 1 | 25804 | 2024-05-23 10:50 | Engineer file | Delete | Over 90 days old. COL-NMS-01 has it, same name and size. | 2.2 |   |   |
| Columbia | COL-ACC-01 | flash-2 | pre\_upgrade\_20240813.cfg | 1 | 29240 | 2024-08-13 23:35 | Engineer file | Delete | Over 90 days old. COL-NMS-01 has it, same name and size. | 2.2 |   |   |
| Columbia | COL-ACC-01 | flash-2 | sh\_tech\_20240627.txt | 1 | 3745665 | 2024-06-27 12:59 | Engineer file | Delete | Over 90 days old. COL-NMS-01 has it, same name and size. | 2.2 |   |   |
| Columbia | COL-ACC-01 | flash-2 | .installer/ | 4 | 6991 | 2024-02-28 21:26 | System folder | Keep | Made and used by the device. | 1.3 |   |   |

… (765 more rows in the original file)

**Sheet: Austin's list**

| What changed from Austin's draft list |   |   |   |   |   |
|---|---|---|---|---|---|
| 104 lines on the list. 80 go as he had them, 20 go after a copy is taken, 4 stay. 108 more files come off that were not on it, 63 of them on stack members 2 and 3. |   |   |   |   |   |
| Device | Flash | File | His reason | Now | Why |
| COL-ACC-01 | flash-1 | snoopdb.txt | stray txt | Stays | DHCP snooping database. ARP inspection and source guard on the office VLAN read it; without it office users lose the network after a reload. |
| COL-ACC-02 | flash-1 | cat9k\_iosxe.17.09.04a.SPA.bin | dupe, already unpacked | Stays | The stack is in bundle mode and runs from this file. It is the only thing it can boot. |
| FLO-WAN-01 | bootflash | scripts/lte-failover.tcl | old script, 2024 | Stays | Event manager policy lte-failover.tcl is registered in the config and runs from here. |
| ORB-DIST-01 | flash | static-leases.txt | old txt, 2024 | Stays | DHCP pool PACKLINE-STATIC loads its leases from this file. |
| CAY-ACC-01 | flash | cat9k\_lite\_iosxe.17.09.04a.SPA.bin | dupe, already unpacked | Copy first | Duplicate of the unpacked release. COL-NMS-01 has no master of 17.09.04a for the C9200L, so this copy goes up and is checked first. |
| CAY-ACC-01 | flash | sh\_tech\_20230510.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| CAY-DIST-01 | flash-1 | mac\_table\_20240412.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| CAY-FRZ-01 | flash | run\_20241022.cfg | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| CAY-WAN-01 | bootflash | cap\_20250817.pcap | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| CAY-WAN-01 | bootflash | acl\_old\_20250520.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-ACC-01 | flash-1 | cap\_20240819.pcap | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-ACC-02 | flash-1 | pre\_upgrade\_20250720.cfg | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-CORE-01 | flash | pre\_upgrade\_20250418.cfg | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-CORE-01 | flash | aburns\_20241227.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-CORE-02 | flash | aburns\_20250602.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-DOCK-01 | flash-1 | port\_audit\_20240503.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-DOCK-01 | flash-1 | pre\_upgrade\_20240503.cfg | ours, over 90 days | Copy first | Over 90 days old. The copy on COL-NMS-01 is a different size (25,883 bytes), so it is not a match. The full file replaces it. |
| COL-DOCK-02 | flash | run\_20241218.cfg | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| COL-FRZ-02 | flash | acl\_old\_20230719.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| FLO-ACC-01 | flash | cap\_20251008.pcap | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| FLO-ACC-01 | flash | mac\_table\_20250320.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| FLO-WAN-01 | bootflash | aburns\_20241119.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |
| ORB-ACC-01 | flash-3 | trace\_archive\_sw3\_20260528.tar.gz | TAC file, copied to NMS01 6/2 | Copy first | Open case SR 698412207. The copy on COL-NMS-01 is 187,695,104 bytes of 452,876,341, so it is cut short. Goes up again and is read back and checked before it is deleted. |
| ORB-WAN-01 | bootflash | mac\_table\_20230728.txt | ours, over 90 days | Copy first | Over 90 days old and not on COL-NMS-01. |

**Sheet: Exceptions**

| Where the plan goes outside NS-07 or the change request |   |   |   |   |
|---|---|---|---|---|
| NS-07 7.1: the architect decides which rule gives way and records it for the Director of IT. |   |   |   |   |
| Rule | Where | What we do instead | Why | What else I looked at |
| NS-07 1.1 | The 9 C9200L switches: CAY-ACC-01, CAY-FRZ-01, COL-DOCK-01, COL-FRZ-01, COL-FRZ-02, FLO-ACC-01, FLO-FRZ-01, ORB-ACC-01, ORB-FRZ-01 | The previous release (17.06.05) does not stay on flash. | A C9200L flash is 1,955 MB. Running release 472, new .bin 529, new release unpacked 529. Add 17.06.05 at 438 and install add runs out of room. | Keeping 17.06.05 and leaving the new release packed. That moves the slowest step, on five freezer switches, into the activation night. The other way is to delete the new .bin after unpacking and pull 17.06.05 back down. That is 438 MB per flash for nine days of use, because 17.09.04a becomes the … |
| NS-07 4.1 | CAY-FRZ-01 | The .bin is checked and unpacked, then deleted. Only the unpacked copy stays. | The 244 MB log folder has to stay. With both forms on flash it would sit at 6% free. With the unpacked copy alone it is at 33%. | Holding this switch back until the insurer has been. Not needed: activation uses the unpacked copy, and the .bin is on COL-NMS-01. |
| Change request, close-out 1 | CAY-DIST-01 | No write memory at close-out. | The contractor line (INC-20871) is in running config only, on purpose. Saving would keep it after the job ends. The one save this switch needs is made in step 2 with the line out. | Saving as written and trusting the line gets pulled on Friday. |
| Change request, last rollout | All devices | Images come by HTTP, not TFTP. Uploads go by SCP. | TFTP sends 512 bytes and waits for a reply. In Columbia that was 17 minutes an image. The same method takes about 3 hours to Cayce, 12.6 to Orangeburg and 21.7 to Florence. See Timing basis. | TFTP with large blocks. It works, but HTTP is checked by TCP on the way and needs no login. SCP keeps the configs encrypted in transit. |
| Change request, scope | ORB-WAN-01, CAY-DIST-01, FLO-WAN-01 | Three boot settings are changed and saved. | Each one decides what the device does after a power cut. See Before Thursday. | Leaving them and only reporting them. That fails the instruction that a dark site comes back as it was. |
| Change request, scope | All devices | Two settings are on while each device is worked: file prompt quiet and ip tcp window-size. | The first stops the copy questions. The second holds copies under the site cap. Close-out removes both before the save. |   |

**Sheet: Timing basis**

| Where the times come from |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Round trip and caps are from the circuit sheet. Window is the setting in each command file. One copy cannot go faster than window / round trip. |   |   |   |   |   |   |
| Site | Round trip (ms) | Cap (Mb/s) | Window set (bytes) | Most one copy can do (Mb/s) | Planned (Mb/s) | Under the cap? |
| Columbia | 0.45 | none | 65535 | 1165.07 | 40 | No cap |
| Cayce | 4 | 50 | 22000 | 44 | 37.4 | Yes |
| Orangeburg | 18 | 20 | 40000 | 17.7778 | 15.1 | Yes |
| Florence | 31 | 8 | 28000 | 7.2258 | 6.1 | Yes |
| Columbia is planned at 40 Mb/s because the switch itself is the limit there, not the LAN. That is an estimate. |   |   |   |   |   |   |
| Minutes to copy one image over HTTP, at the planned speed |   |   |   |   |   |   |
| Image | Size (bytes) | Columbia | Cayce | Orangeburg | Florence |   |
| C9300 / C9500 | 1287416832 | 4.2914 | 4.5897 | 11.3679 | 28.1403 |   |
| C9200L | 529268736 | 1.7642 | 1.8869 | 4.6735 | 11.5687 |   |
| ISR4331 | 761528320 | 2.5384 | 2.7149 | 6.7243 | 16.6454 |   |
| C2960X | 26296320 | 0.0877 | 0.0937 | 0.2322 | 0.5748 |   |
| Same C9300 image by TFTP at 512 bytes a round trip, in hours |   |   |   |   |   |   |
| Method | Size (bytes) | Columbia | Cayce | Orangeburg | Florence |   |
| TFTP as in February 2024 | 1287416832 | 0.3143 | 2.7939 | 12.5724 | 21.6525 |   |
| Check: the February image was 1,180,213,248 bytes. At 0.45 ms that works out to 17.3 minutes, against 17 recorded. |   |   |   |   |   |   |
| What each remote link carries on the night |   |   |   |   |   |   |
| Site | Images in (bytes) | Other big copies | Minutes the link is in use |   |   |   |
| Cayce | 3133778944 | 1193718400 | 37 |   |   |   |
| Orangeburg | 3107482624 | 905752682 | 60 |   |   |   |
| Florence | 3133778944 | 0 | 68 |   |   |   |
| Other times used |   |   |   |   |   |   |
| Step | Minutes |   |   |   |   |   |
| MD5 check, C9300 / C9200L / ISR / C2960X | 2 / 1.5 / 2 / 0.5 |   |   |   |   |   |
| Install add, C9300: 1, 2, 3 members | 7 / 9 / 11 |   |   |   |   |   |
| Install add, C9200L: 1, 2, 3 members | 9 / 12 / 14 |   |   |   |   |   |
| Large SCP copies: Cayce, Orangeburg | 5 / 4 Mb/s |   |   |   |   |   |
| One small copy with a password | 0.6 |   |   |   |   |   |
| Austin typing and checking, all devices | 263 |   |   |   |   |   |
| These are my estimates. None of them comes from a measurement on your equipment. |   |   |   |   |   |   |

**Sheet: For the 27th**

| Notes to carry into CHG-2606-015 |   |
|---|---|
| Device | Note |
| COL-ACC-02 | Bundle mode. "install activate" does not apply. Activation is a new boot line and a reload, or a move to install mode. |
| The four routers and three 2960X | Activation is a boot line change and a reload. FLO-WAN-01 now has a boot line too. It has to be replaced, not added to. |
| CAY-DIST-01 | The contractor line should be out by Friday 19 June. Check it is gone before any write memory. If the line is still there, saving keeps it. |
| CAY-FRZ-01 | The new release is there unpacked only. Activate without naming a .bin file. The log folder is still under hold. |
| COL-DOCK-01 | If show install summary still lists 17.12.04 as I, name 17.12.05 when you activate. |
| The nine C9200L | Fallback is 17.09.04a, unpacked, on the switch. Do not run install remove inactive until 17.12.05 is accepted. |
| Any install mode switch | install remove inactive before the 27th would delete what was staged on Thursday. |
