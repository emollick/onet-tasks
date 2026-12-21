# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2606-014\_change\_request.pdf

[Open the file](inputs/CHG-2606-014_change_request.pdf) · PDF, 3 KB

```
Congaree Valley Cold Storage   IT Change Request
Change no.
CHG-2606-014
Title
Q2 flash clean-up and image staging, all network devices
Raised by
Earl Medina, 10 June 2026
Category
Standard, no outage
Window
Thursday 18 June 2026 22:00 to Friday 19 June 04:00 (EDT)
At the keyboard
Austin Burns, remote from Shop Road. One person, up to six sessions open at once.
Followed by
CHG-2606-015, activation, Saturday 27 June 2026 22:00
Approvals
Heather Khoury, VP Operations, 12 June. Ingrid Phillips, Compliance, 12 June.
Scope
All 24 devices below. Back up, clear, stage the approved Q2 release. No reloads and no activation under this change.
Site
Devices
Columbia
COL-CORE-01, COL-CORE-02, COL-ACC-01 (stack of 3), COL-ACC-02 (stack of 2),
COL-FRZ-01, COL-FRZ-02, COL-DOCK-01 (stack of 2), COL-DOCK-02, COL-WAN-01
Cayce
CAY-DIST-01 (stack of 2), CAY-ACC-01, CAY-FRZ-01, CAY-DOCK-01 (stack of 2),
CAY-WAN-01
Orangeburg
ORB-DIST-01, ORB-ACC-01 (stack of 3), ORB-FRZ-01, ORB-WAN-01
Florence
FLO-DIST-01 (stack of 2), FLO-ACC-01, FLO-FRZ-01, FLO-DOCK-01, FLO-WAN-01
Operating limits
• Freezer switches (the five with FRZ in the name): one at a time across all sites, and not before 00:30, when the blast
cycle ends. Bradley Holmes will be on shift and wants a text before each one.
• Image copies to Cayce, Orangeburg and Florence stay under the overnight caps in the circuit sheet.
• UPS batteries at Cayce and Florence are overdue. Treat a power loss during the window, or any night before the
27th, as possible.
• Everything done and Austin logged off by 04:00. First trucks load at 04:30.
From the last rollout
17.09.04a rollout, February 2024, Columbia devices. Images pulled by TFTP from COL-NMS-01, 17 minutes per
9300 image. No faults. Use the same method.
Close-out on each device
1. write memory.   2. dir on every flash, saved to the session log.   3. Log off.
```

## NMS01\_srv\_netops\_listing\_20260615.csv

[Open the file](inputs/NMS01_srv_netops_listing_20260615.csv) · CSV table, 61 KB

| path | size\_bytes | modified | md5 |
|---|---|---|---|
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260419\_run.cfg | 12543 | 2026-04-19 01:13 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260426\_run.cfg | 12543 | 2026-04-26 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260503\_run.cfg | 12543 | 2026-05-03 01:14 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260510\_run.cfg | 12543 | 2026-05-10 01:14 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260517\_run.cfg | 12543 | 2026-05-17 01:13 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260524\_run.cfg | 12543 | 2026-05-24 01:12 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260531\_run.cfg | 12543 | 2026-05-31 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260602\_run.cfg | 12543 | 2026-06-02 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260603\_run.cfg | 12543 | 2026-06-03 01:12 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260604\_run.cfg | 12543 | 2026-06-04 01:13 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260605\_run.cfg | 12543 | 2026-06-05 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260606\_run.cfg | 12543 | 2026-06-06 01:12 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260607\_run.cfg | 12543 | 2026-06-07 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260608\_run.cfg | 12543 | 2026-06-08 01:13 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260609\_run.cfg | 12543 | 2026-06-09 01:11 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260610\_run.cfg | 12543 | 2026-06-10 01:13 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260611\_run.cfg | 12543 | 2026-06-11 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260612\_run.cfg | 12543 | 2026-06-12 01:11 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260613\_run.cfg | 12543 | 2026-06-13 01:14 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260614\_run.cfg | 12543 | 2026-06-14 01:11 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-ACC-01/CAY-ACC-01\_20260615\_run.cfg | 12543 | 2026-06-15 01:10 | bf053ce059f4f54bddb49b588c8872ac |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260419\_run.cfg | 24103 | 2026-04-19 01:10 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260426\_run.cfg | 24103 | 2026-04-26 01:14 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260503\_run.cfg | 24103 | 2026-05-03 01:11 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260510\_run.cfg | 24103 | 2026-05-10 01:12 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260517\_run.cfg | 24103 | 2026-05-17 01:11 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260524\_run.cfg | 24103 | 2026-05-24 01:10 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260531\_run.cfg | 24103 | 2026-05-31 01:13 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260602\_run.cfg | 24103 | 2026-06-02 01:11 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260603\_run.cfg | 24103 | 2026-06-03 01:14 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260604\_run.cfg | 24103 | 2026-06-04 01:12 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260605\_run.cfg | 24103 | 2026-06-05 01:11 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260606\_run.cfg | 24103 | 2026-06-06 01:10 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260607\_run.cfg | 24103 | 2026-06-07 01:12 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260608\_run.cfg | 24103 | 2026-06-08 01:13 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260609\_run.cfg | 24103 | 2026-06-09 01:13 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260610\_run.cfg | 24103 | 2026-06-10 01:11 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260611\_run.cfg | 24103 | 2026-06-11 01:12 | e3ab89e525690e5158602d1855cb9dd0 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260612\_run.cfg | 24155 | 2026-06-12 01:11 | 87df7df5f9c2ab7612ab841ea979a672 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260613\_run.cfg | 24155 | 2026-06-13 01:13 | 87df7df5f9c2ab7612ab841ea979a672 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260614\_run.cfg | 24155 | 2026-06-14 01:11 | 87df7df5f9c2ab7612ab841ea979a672 |
| /configs/nightly/CAY-DIST-01/CAY-DIST-01\_20260615\_run.cfg | 24155 | 2026-06-15 01:12 | 87df7df5f9c2ab7612ab841ea979a672 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260419\_run.cfg | 22412 | 2026-04-19 01:10 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260426\_run.cfg | 22412 | 2026-04-26 01:11 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260503\_run.cfg | 22412 | 2026-05-03 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260510\_run.cfg | 22412 | 2026-05-10 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260517\_run.cfg | 22412 | 2026-05-17 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260524\_run.cfg | 22412 | 2026-05-24 01:11 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260531\_run.cfg | 22412 | 2026-05-31 01:12 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260602\_run.cfg | 22412 | 2026-06-02 01:14 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260603\_run.cfg | 22412 | 2026-06-03 01:10 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260604\_run.cfg | 22412 | 2026-06-04 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260605\_run.cfg | 22412 | 2026-06-05 01:10 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260606\_run.cfg | 22412 | 2026-06-06 01:11 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260607\_run.cfg | 22412 | 2026-06-07 01:12 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260608\_run.cfg | 22412 | 2026-06-08 01:11 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260609\_run.cfg | 22412 | 2026-06-09 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260610\_run.cfg | 22412 | 2026-06-10 01:12 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |
| /configs/nightly/CAY-DOCK-01/CAY-DOCK-01\_20260611\_run.cfg | 22412 | 2026-06-11 01:13 | 8b8bdc8f78a06cf6c6e5ff4752e4b2f3 |

… (494 more rows in the original file)

## NS-07\_files\_on\_network\_devices\_rev4.docx

[Open the file](inputs/NS-07_files_on_network_devices_rev4.docx) · Word document, 38 KB

#### NS-07 Files on Network Devices

Rev 4, 9 February 2026. Owner: Earl Medina, Director of IT. Applies to all switches and routers.

##### 1. What stays

1.1 The running release and the release that ran before it, each in a form the device can boot or install from. Withdrawn releases do not count.

1.2 One form of each is enough. Where a device has both the .bin and the unpacked files for the same release, the form it is not using comes off.

1.3 Files the device needs or keeps for itself.

##### 2. What comes off

2.1 Any other release.

2.2 Files engineers have left behind (show tech output, saved configs, packet captures, notes) once they are more than 90 days old on the date of the change, going by the date on the device. If COL-NMS-01 does not already hold the file under /devicefiles/\<hostname\>/, copy it there first. A match is the same name and the same size.

2.3 Files held for an open vendor case stay until the case closes or a good copy is on COL-NMS-01.

##### 3. Space

3.1 After the work, every flash file system has at least 15% free. Each stack member counts as its own file system.

##### 4. Staging a release

4.1 Staged means the approved image is on the device, its MD5 matches the image catalogue and, on switches in install mode, it has been added, so that activation is the only step left.

4.2 Staging does not change what the device runs or what it would boot.

##### 5. Backups and masters

5.1 Before any file is removed, the device is backed up to /configs/prechange/\<change number\>/ with the hostname at the front of every file name.

5.2 COL-NMS-01 holds the master of every release running on the network, under /images/.

##### 6. COL-NMS-01 services

| Service | Access         | Address                                      | Notes                                                      |
|---------|----------------|----------------------------------------------|------------------------------------------------------------|
| HTTP    | Read only      | http://10.20.5.12/images/approved/\<file\>   | No login. /images only.                                    |
| SCP     | Read and write | scp://svcnet@10.20.5.12//srv/netops/\<path\> | Prompts for the svcnet password. Network staff have it.    |
| TFTP    | Read and write | tftp://10.20.5.12/\<path\>                   | No login. Root is /srv/netops. Large block sizes accepted. |

/srv/netops has 212 GB free as of February 2026. Paths in this standard and in the server listing are relative to /srv/netops.

##### 7. Exceptions

7.1 Where a device cannot meet every rule, the network architect decides which gives way and records it for the Director of IT.

## RE\_Cayce\_NH3\_alarm\_switch\_logs.eml

[Open the file](inputs/RE_Cayce_NH3_alarm_switch_logs.eml) · email, 1 KB

```
From: Anita Hughes <ahughes@congareevalleycold.com>
To: Austin Burns <aburns@congareevalleycold.com>
Cc: Earl Medina <emedina@congareevalleycold.com>, Ingrid Phillips <iphillips@congareevalleycold.com>
Date: Fri, 12 Jun 2026 15:47:10 -0400
Subject: RE: Cayce NH3 alarm 5/29 - switch logs

Austin,

Incident review for the 29 May ammonia alarm is still open. The question that keeps coming up is whether the compressor room panel ever lost its connection, and the log folder on the Cayce freezer switch is the only thing that shows it did not.

So two things please:

1. Everything in that folder stays on the switch, old files included, until I sign off in writing. The insurer's engineer wants to read it at the source. He is due the week of 6 July. You are welcome to take a copy as well.
2. Logging to the folder keeps running as it is. The contractor is still testing and I want that on record too.

Ingrid is copied since she is keeping the incident file.

Anita Hughes
Refrigeration & Plant Engineering Manager
Congaree Valley Cold Storage


On Fri, Jun 12, 2026 at 11:20 AM Austin Burns wrote:
> Anita - port stayed up the whole time on our side. Switch keeps its own
> log in flash, goes back to last September. Do you need any of it or can it
> go when we clean up next week?
```

## austin\_delete\_list\_draft.csv

[Open the file](inputs/austin_delete_list_draft.csv) · CSV table, 7 KB

| Device | File | Size MB | Why |
|---|---|---|---|
| COL-CORE-01 | flash:cat9k\_iosxe.17.09.04a.SPA.bin | 1180.21 | dupe, already unpacked |
| COL-CORE-01 | flash:cat9k\_iosxe.17.06.05.SPA.bin | 1098.65 | dupe, already unpacked |
| COL-CORE-01 | flash:cat9k\_iosxe.16.12.08.SPA.bin | 897.58 | old code |
| COL-CORE-01 | flash:aburns\_20241227.txt | 0.02 | ours, over 90 days |
| COL-CORE-01 | flash:pre\_upgrade\_20250418.cfg | 0.02 | ours, over 90 days |
| COL-CORE-02 | flash:cat9k\_iosxe.17.09.04a.SPA.bin | 1180.21 | dupe, already unpacked |
| COL-CORE-02 | flash:cat9k-rpbase.16.12.08.SPA.pkg | 448.79 | old code |
| COL-CORE-02 | flash:cat9k-wlc.16.12.08.SPA.pkg | 219.01 | old code |
| COL-CORE-02 | flash:cat9k-espbase.16.12.08.SPA.pkg | 70.91 | old code |
| COL-CORE-02 | flash:cat9k-rpboot.16.12.08.SPA.pkg | 38.69 | old code |
| COL-CORE-02 | flash:cat9k-sipspa.16.12.08.SPA.pkg | 35.45 | old code |
| COL-CORE-02 | flash:cat9k-srdriver.16.12.08.SPA.pkg | 27.38 | old code |
| COL-CORE-02 | flash:cat9k-sipbase.16.12.08.SPA.pkg | 24.68 | old code |
| COL-CORE-02 | flash:cat9k-webui.16.12.08.SPA.pkg | 14.81 | old code |
| COL-CORE-02 | flash:cat9k-cc\_srdriver.16.12.08.SPA.pkg | 12.21 | old code |
| COL-CORE-02 | flash:cat9k-lni.16.12.08.SPA.pkg | 3.68 | old code |
| COL-CORE-02 | flash:cat9k-guestshell.16.12.08.SPA.pkg | 1.97 | old code |
| COL-CORE-02 | flash:aburns\_20250602.txt | 0.04 | ours, over 90 days |
| COL-CORE-02 | flash:cat9k\_iosxe.16.12.08.SPA.conf | 0.01 | old code |
| COL-ACC-01 | flash:cat9k\_iosxe.17.09.04a.SPA.bin | 1180.21 | dupe, already unpacked |
| COL-ACC-01 | flash:cat9k\_iosxe.16.12.08.SPA.bin | 897.58 | old code |
| COL-ACC-01 | flash:cap\_20240819.pcap | 6.11 | ours, over 90 days |
| COL-ACC-01 | flash:run\_20251121.cfg | 0.03 | ours, over 90 days |
| COL-ACC-01 | flash:snoopdb.txt | 0.01 | stray txt |
| COL-ACC-02 | flash:cat9k\_iosxe.17.09.04a.SPA.bin | 1180.21 | dupe, already unpacked |
| COL-ACC-02 | flash:cat9k\_iosxe.16.12.08.SPA.bin | 897.58 | old code |
| COL-ACC-02 | flash:intf\_before\_20240105.txt | 0.05 | ours, over 90 days |
| COL-ACC-02 | flash:pre\_upgrade\_20250720.cfg | 0.03 | ours, over 90 days |
| COL-FRZ-01 | flash:cat9k\_lite\_iosxe.17.09.04a.SPA.bin | 471.86 | dupe, already unpacked |
| COL-FRZ-01 | flash:port\_audit\_20251214.txt | 0.04 | ours, over 90 days |
| COL-FRZ-01 | flash:run\_20251205.cfg | 0.03 | ours, over 90 days |
| COL-FRZ-02 | flash:cat9k\_lite\_iosxe.17.06.05.SPA.bin | 438.3 | dupe, already unpacked |
| COL-FRZ-02 | flash:acl\_old\_20230719.txt | 0.01 | ours, over 90 days |
| COL-DOCK-01 | flash:cat9k\_lite\_iosxe.17.12.04.SPA.bin | 526.39 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:cat9k\_lite-rpbase.17.12.04.SPA.pkg | 456.9 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:cat9k\_lite-rpboot.17.12.04.SPA.pkg | 47.8 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:cat9k\_lite-webui.17.12.04.SPA.pkg | 16.05 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:cat9k\_lite-srdriver.17.12.04.SPA.pkg | 5.53 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:pre\_upgrade\_20240503.cfg | 0.04 | ours, over 90 days |
| COL-DOCK-01 | flash:cat9k\_lite\_iosxe.17.12.04.SPA.conf | 0.0 | 17.12.04 pilot, withdrawn |
| COL-DOCK-01 | flash:port\_audit\_20240503.txt | 0.0 | ours, over 90 days |
| COL-DOCK-02 | flash:c2960x-universalk9-mz.152-2.E9.bin | 21.97 | old code |
| COL-DOCK-02 | flash:run\_20241218.cfg | 0.02 | ours, over 90 days |
| COL-WAN-01 | bootflash:aburns\_20240911.txt | 0.01 | ours, over 90 days |
| CAY-DIST-01 | flash:cat9k\_iosxe.17.09.04a.SPA.bin | 1180.21 | dupe, already unpacked |
| CAY-DIST-01 | flash:cat9k\_iosxe.17.06.05.SPA.bin | 1098.65 | dupe, already unpacked |
| CAY-DIST-01 | flash:mac\_table\_20240412.txt | 0.01 | ours, over 90 days |
| CAY-DIST-01 | flash:port\_audit\_20250419.txt | 0.0 | ours, over 90 days |
| CAY-ACC-01 | flash:cat9k\_lite\_iosxe.17.09.04a.SPA.bin | 471.86 | dupe, already unpacked |
| CAY-ACC-01 | flash:sh\_tech\_20230510.txt | 4.02 | ours, over 90 days |
| CAY-ACC-01 | flash:aburns\_20240202.txt | 0.02 | ours, over 90 days |
| CAY-FRZ-01 | flash:cat9k\_lite\_iosxe.17.09.04a.SPA.bin | 471.86 | dupe, already unpacked |
| CAY-FRZ-01 | flash:sh\_tech\_20250713.txt | 1.3 | ours, over 90 days |
| CAY-FRZ-01 | flash:run\_20241022.cfg | 0.02 | ours, over 90 days |
| CAY-FRZ-01 | flash:cpu\_20250118.txt | 0.01 | ours, over 90 days |
| CAY-DOCK-01 | flash:c2960x-universalk9-mz.152-2.E9.bin | 21.97 | old code |
| CAY-DOCK-01 | flash:intf\_before\_20240827.txt | 0.0 | ours, over 90 days |
| CAY-WAN-01 | bootflash:isr4300-universalk9.16.12.04.SPA.bin | 520.09 | old code |
| CAY-WAN-01 | bootflash:cap\_20250817.pcap | 1.74 | ours, over 90 days |

… (45 more rows in the original file)

## capture\_CAY\_20260615.txt

[Open the file](inputs/capture_CAY_20260615.txt) · text, 110 KB

```
=~=~=~=~=~=~=~=~=~=~=~= session log 2026.06.15 13:33:04 =~=~=~=~=~=~=~=~=~=~=~=

CAY-DIST-01#terminal length 0
CAY-DIST-01#show clock
13:35:39.667 EDT Mon Jun 15 2026
CAY-DIST-01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.12.1r, RELEASE SOFTWARE (P)

CAY-DIST-01 uptime is 34 weeks, 5 days, 14 hours, 33 minutes
Uptime for this control processor is 34 weeks, 5 days, 14 hours, 33 minutes
System returned to ROM by Reload Command at 22:31:30 EDT Tue Oct 14 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-advantage       	Smart License                 	 network-advantage
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9300-48P (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FOC2651MC4T
7 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo-1:.
11264000K bytes of Flash at flash-1:.
1638400K bytes of Crash Files at crashinfo-2:.
11264000K bytes of Flash at flash-2:.

Base Ethernet MAC Address          : ce:f7:5e:78:bb:34
Model Number                       : C9300-48P
System Serial Number               : FOC2535J7G0


Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 65    C9300-48P          17.09.04a         CAT9K_IOSXE           INSTALL
     2 65    C9300-48P          17.09.04a         CAT9K_IOSXE           INSTALL


Switch 02
---------
Switch uptime                      : 12 weeks, 5 days, 20 hours, 24 minutes
Base Ethernet MAC Address          : 98:5e:15:8e:84:e9
Model Number                       : C9300-48P
System Serial Number               : FJC21184M35
Last reload reason                 : PowerOn

Configuration register is 0x102

CAY-DIST-01#show switch
Switch/Stack Mac Address : 5d18.bfff.466a - Local Mac Address
Mac persistency wait time: Indefinite
                                             H/W   Current
Switch#   Role    Mac Address     Priority Version  State 
-------------------------------------------------------------------------------------
*1       Active   f488.d27d.6c0e     15     V02     Ready                
 2       Standby  53b2.8850.84c7     14     V02     Ready                

CAY-DIST-01#show boot
---------------------------
Switch 1
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0
---------------------------
Switch 2
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:cat9k_iosxe.16.12.08.SPA.bin;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0

CAY-DIST-01#dir /recursive flash-1:
Directory of flash-1:/*

  1334  -rw-         47351292  May 17 2023 23:20:20 -04:00  cat9k-rpboot.17.06.05.SPA.pkg
  2998  drwx             4096  Feb 21 2024 11:24:55 -05:00  pnp-info
  4786  -rw-             7742  May 17 2023 23:29:26 -04:00  packages.conf.00-
  5916  -rw-         19473408  Feb 22 2024 22:51:56 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  6981  -rw-               76  Aug 16 2025 20:00:43 -04:00  boothelper.log
  8030  drwx             4096  Feb 21 2024 23:06:53 -05:00  iox
 10067  -rw-        287971328  Feb 22 2024 22:51:41 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
 10205  -rw-            14564  Apr 12 2024 13:14:06 -04:00  mac_table_20240412.txt
 11696  -rw-        268069888  May 17 2023 23:20:23 -04:00  cat9k-wlc.17.06.05.SPA.pkg
 12304  -rw-         30212096  May 17 2023 23:20:25 -04:00  cat9k-sipbase.17.06.05.SPA.pkg
 12878  -rw-         35995648  Feb 22 2024 22:51:58 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
 14798  -rw-         46617600  Feb 22 2024 22:51:40 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
 15865  -rw-            46671  Jun 26 2025 17:04:18 -04:00  bootloader_evt_handle.log
 17784  -rw-         50866387  Feb 22 2024 22:51:54 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 18425  -rw-          2416640  May 17 2023 23:20:19 -04:00  cat9k-guestshell.17.06.05.SPA.pkg
 18962  -rw-         16050176  Feb 22 2024 22:51:46 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
 19654  drwx             4096  Feb 22 2024 11:35:48 -05:00  gs_script
 20273  -rw-       1180213248  Feb 22 2024 22:33:59 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
 21599  -rw-          2097152  Mar 17 2026 17:03:59 -04:00  nvram_config
 22848  drwx             4096  Feb 28 2024 18:14:57 -05:00  .prst_sync
 24143  -rw-          2097152  Mar 17 2026 17:03:58 -04:00  nvram_config_bkup
 25478  -rw-         86792192  May 17 2023 23:20:09 -04:00  cat9k-espbase.17.06.05.SPA.pkg
 26706  -rw-         14941184  May 17 2023 23:20:10 -04:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
 28483  drwx             4096  Feb 28 2024 23:53:17 -05:00  .installer
 29628  -rw-         43396096  May 17 2023 23:20:25 -04:00  cat9k-sipspa.17.06.05.SPA.pkg
 29634  drwx             4096  Feb 21 2024 13:44:02 -05:00  pnp-tech
 29839  -rw-          4838400  Feb 22 2024 22:51:46 -05:00  cat9k-lni.17.09.04a.SPA.pkg
 30313  drwx             4096  Feb 23 2024 15:13:19 -05:00  .rollback_timer
 31564  -rw-             7759  Feb 22 2024 23:47:22 -05:00  packages.conf
 31819  -rw-        590106624  Feb 22 2024 22:51:41 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 33268  drwx             4096  Feb 27 2024 21:09:35 -05:00  tech_support
 33793  -rw-        549323776  May 17 2023 23:20:24 -04:00  cat9k-rpbase.17.06.05.SPA.pkg
 34399  -rw-            35037  Jun 16 2025 18:45:23 -04:00  memleak.tcl
 35155  -rw-             2265  Apr 19 2025 14:52:27 -04:00  port_audit_20250419.txt
 36779  -rw-       1098647552  May 17 2023 22:11:04 -04:00  cat9k_iosxe.17.06.05.SPA.bin
 38750  -rw-         33508352  May 17 2023 23:20:14 -04:00  cat9k-srdriver.17.06.05.SPA.pkg
 38818  -rw-         93236224  Feb 22 2024 22:51:44 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
 40771  -rw-             7503  Feb 22 2024 22:51:43 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 42739  -rw-             7885  May 17 2023 23:20:27 -04:00  cat9k_iosxe.17.06.05.SPA.conf
 44036  -rw-          4503552  May 17 2023 23:20:26 -04:00  cat9k-lni.17.06.05.SPA.pkg
 44468  -rw-         18126848  May 17 2023 23:20:12 -04:00  cat9k-webui.17.06.05.SPA.pkg
 45712  drwx             4096  Feb 28 2024 15:26:23 -05:00  core
 46572  -rw-          2595840  Feb 22 2024 22:51:54 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
 46638  -rw-         32455680  Feb 22 2024 22:51:46 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
 48256  drwx             4096  Feb 26 2024 15:39:26 -05:00  dc_profile_dir
 49970  -rw-             2212  Aug 21 2025 14:38:32 -04:00  vlan.dat

Directory of flash-1:/pnp-info

No files in directory

Directory of flash-1:/iox

No files in directory

Directory of flash-1:/gs_script

 52021  drwx             4096  Feb 28 2024 18:11:25 -05:00  sss

Directory of flash-1:/gs_script/sss

No files in directory

Directory of flash-1:/.prst_sync

No files in directory

Directory of flash-1:/.installer

 52328  -rw-             8297  Feb 28 2024 14:42:50 -05:00  installer_active_log
 53630  -rw-               92  Feb 28 2024 16:51:28 -05:00  watchlist
 53750  -rw-              384  Feb 28 2024 23:14:31 -05:00  install_add_pkg_list.prev.txt

Directory of flash-1:/pnp-tech

No files in directory

Directory of flash-1:/.rollback_timer

No files in directory

Directory of flash-1:/tech_support

No files in directory

Directory of flash-1:/core

 54464  drwx             4096  Feb 22 2024 13:42:40 -05:00  modules

Directory of flash-1:/core/modules

No files in directory

Directory of flash-1:/dc_profile_dir

 55741  -rw-           127050  Feb 28 2024 14:02:18 -05:00  dc_default_profiles.txt

11353194496 bytes total (6735724544 bytes free)

CAY-DIST-01#dir /recursive flash-2:
Directory of flash-2:/*

   694  -rw-          2097152  Mar 17 2026 17:04:00 -04:00  nvram_config
  1661  -rw-            48780  Mar 17 2026 13:00:14 -04:00  bootloader_evt_handle.log
  3704  -rw-          2097152  Mar 17 2026 17:03:58 -04:00  nvram_config_bkup
  5280  -rw-         32455680  Mar 17 2026 15:42:39 -04:00  cat9k-sipbase.17.09.04a.SPA.pkg
  7224  -rw-             3736  Mar 17 2026 15:04:17 -04:00  vlan.dat
  8798  -rw-          2595840  Mar 17 2026 15:52:22 -04:00  cat9k-guestshell.17.09.04a.SPA.pkg
 10005  drwx             4096  Mar 17 2026 16:19:10 -04:00  tech_support
 10751  -rw-          4838400  Mar 17 2026 13:19:08 -04:00  cat9k-lni.17.09.04a.SPA.pkg
 12945  -rw-         19473408  Mar 17 2026 14:36:49 -04:00  cat9k-webui.17.09.04a.SPA.pkg
 14140  drwx             4096  Mar 17 2026 16:22:11 -04:00  .installer
 16066  drwx             4096  Mar 17 2026 14:20:58 -04:00  gs_script
 16975  -rw-        897581056  Oct  2 2025 10:37:30 -04:00  cat9k_iosxe.16.12.08.SPA.bin
 18158  -rw-             7808  Mar 17 2026 16:27:20 -04:00  cat9k_iosxe.17.09.04a.SPA.conf
 19787  drwx             4096  Mar 17 2026 14:16:15 -04:00  .rollback_timer
 19996  -rw-         46617600  Mar 17 2026 16:26:06 -04:00  cat9k-sipspa.17.09.04a.SPA.pkg
 22006  -rw-             3235  Apr 11 2026 09:45:14 -04:00  port_audit_20260411.txt
 22775  -rw-         35995648  Mar 17 2026 13:23:58 -04:00  cat9k-srdriver.17.09.04a.SPA.pkg
 23233  -rw-         93236224  Mar 17 2026 15:25:58 -04:00  cat9k-espbase.17.09.04a.SPA.pkg
 25061  drwx             4096  Mar 17 2026 15:09:03 -04:00  pnp-info
 26866  drwx             4096  Mar 17 2026 14:27:57 -04:00  dc_profile_dir
 28822  -rw-            35037  Mar 17 2026 14:30:36 -04:00  memleak.tcl
 30835  -rw-         50866813  Mar 17 2026 15:40:15 -04:00  cat9k-rpboot.17.09.04a.SPA.pkg
 32380  -rw-       1098647552  Mar 17 2026 14:22:21 -04:00  cat9k_iosxe.17.06.05.SPA.bin
 33920  -rw-            13114  Apr 24 2026 11:36:51 -04:00  cpu_20260424.txt
 34917  drwx             4096  Mar 17 2026 14:30:23 -04:00  core
 36897  -rw-               84  Mar 17 2026 14:06:18 -04:00  boothelper.log
 38948  drwx             4096  Mar 17 2026 13:08:02 -04:00  iox
 39138  -rw-             7810  Mar 17 2026 14:36:09 -04:00  packages.conf
 40755  -rw-        590106624  Mar 17 2026 15:17:11 -04:00  cat9k-rpbase.17.09.04a.SPA.pkg
 42364  -rw-         16050176  Mar 17 2026 14:57:06 -04:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
 44336  -rw-             7684  Mar 17 2026 14:20:34 -04:00  packages.conf.00-
 44676  drwx             4096  Mar 17 2026 13:17:37 -04:00  pnp-tech
 44882  -rw-        287971328  Mar 17 2026 16:26:17 -04:00  cat9k-wlc.17.09.04a.SPA.pkg
 46829  drwx             4096  Mar 17 2026 15:57:55 -04:00  .prst_sync
 48244  -rw-          4190030  May 23 2026 14:07:08 -04:00  sh_tech_20260523.txt

Directory of flash-2:/tech_support

No files in directory

Directory of flash-2:/.installer

 49648  -rw-              311  Mar 17 2026 13:21:36 -04:00  install_add_pkg_list.prev.txt
 49664  -rw-             7022  Mar 17 2026 15:04:20 -04:00  installer_active_log
 51068  -rw-               92  Mar 17 2026 13:42:20 -04:00  watchlist

Directory of flash-2:/gs_script

 52818  drwx             4096  Mar 17 2026 13:27:16 -04:00  sss

Directory of flash-2:/gs_script/sss

No files in directory

Directory of flash-2:/.rollback_timer

No files in directory

Directory of flash-2:/pnp-info

No files in directory

Directory of flash-2:/dc_profile_dir

 53375  -rw-           126457  Mar 17 2026 16:18:10 -04:00  dc_default_profiles.txt

Directory of flash-2:/core

 54654  drwx             4096  Mar 17 2026 14:23:40 -04:00  modules

Directory of flash-2:/core/modules

No files in directory

Directory of flash-2:/iox

No files in directory

Directory of flash-2:/pnp-tech

No files in directory

Directory of flash-2:/.prst_sync

No files in directory

11353194496 bytes total (8121008128 bytes free)

CAY-DIST-01#more flash:packages.conf | include rp 0
boot  rp 0 0   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 0   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 0   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 0   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 0   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg
boot  rp 0 1   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 1   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 1   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 1   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 1   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg

CAY-DIST-01#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : CV-CAY
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 12
Configuration Revision            : 17

CAY-DIST-01#show running-config
Building configuration...

Current configuration : 24155 bytes
!
! Last configuration change at 10:42:32 EDT Thu Jun 11 2026 by aburns
! NVRAM config last updated at 17:03:57 EDT Tue Mar 17 2026 by aburns
!
version 17.9
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname CAY-DIST-01
!
boot-start-marker
boot system switch 1 flash:packages.conf
boot system switch 2 flash:cat9k_iosxe.16.12.08.SPA.bin
boot-end-marker
!
vrf definition Mgmt-intf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 131072 informational
enable secret 9 <removed>
!
aaa new-model
aaa group server radius CV-NPS
 server name COL-NPS-01
 server name COL-NPS-02
aaa authentication login default local group CV-NPS
aaa authentication dot1x default group CV-NPS
aaa authorization exec default local group CV-NPS if-authenticated
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-48p
switch 2 provision c9300-48p
!
ip routing
ip domain name congareevalleycold.com
ip name-server 10.20.5.10 10.20.5.11
login on-success log
ip dhcp excluded-address 10.30.10.1 10.30.10.30
ip dhcp excluded-address 10.30.30.1 10.30.30.30
!
ip dhcp pool DATA
 network 10.30.10.0 255.255.255.0
 default-router 10.30.10.1
 dns-server 10.20.5.10 10.20.5.11
 lease 3
!
ip dhcp pool WMS-SCAN
 network 10.30.30.0 255.255.255.0
 default-router 10.30.30.1
 dns-server 10.20.5.10 10.20.5.11
!
!
username cvadmin privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 4096
!
interface Port-channel1
 description Uplink
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/1
 description USER 02
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PRINTER 64
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description USER 10
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description USER 40
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description CAM 33
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description USER+PHONE 06
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description USER 15
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description USER+PHONE 52
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description USER 26
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description PRINTER 24
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description USER 31
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description CAM 59
 switchport access vlan 50
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description USER+PHONE 61
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description USER+PHONE 46
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description CAM 54
 switchport access vlan 50
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description PRINTER 69
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description USER+PHONE 51
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description USER 59
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description CAM 90
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00

… (the rest is in the original file)
```

## capture\_COL\_20260615.txt

[Open the file](inputs/capture_COL_20260615.txt) · text, 207 KB

```
=~=~=~=~=~=~=~=~=~=~=~= session log 2026.06.15 13:05:00 =~=~=~=~=~=~=~=~=~=~=~=

COL-CORE-01#terminal length 0
COL-CORE-01#show clock
13:07:10.168 EDT Mon Jun 15 2026
COL-CORE-01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.12.1r, RELEASE SOFTWARE (P)

COL-CORE-01 uptime is 24 weeks, 3 days, 0 hours, 3 minutes
Uptime for this control processor is 24 weeks, 3 days, 0 hours, 3 minutes
System returned to ROM by Reload Command at 13:02:00 EST Fri Dec 26 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-advantage       	Smart License                 	 network-advantage
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9500-40X (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FOC27248027
5 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo:.
11264000K bytes of Flash at flash:.

Base Ethernet MAC Address          : 89:34:f1:d4:97:8d
Model Number                       : C9500-40X
System Serial Number               : FOC2339NB7E


Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 50    C9500-40X          17.09.04a         CAT9K_IOSXE           INSTALL

Configuration register is 0x102

COL-CORE-01#show boot
---------------------------
Switch 1
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0

COL-CORE-01#dir /recursive flash:
Directory of flash:/*

   158  -rw-            17840  Apr 18 2025 23:35:46 -04:00  pre_upgrade_20250418.cfg
   236  -rw-        268069888  May 16 2023 23:53:09 -04:00  cat9k-wlc.17.06.05.SPA.pkg
   815  -rw-               62  Jul 18 2025 16:31:29 -04:00  boothelper.log
   852  -rw-             7645  May 16 2023 22:41:20 -04:00  packages.conf.00-
  1221  drwx             4096  Feb 25 2024 08:05:45 -05:00  gs_script
  1669  -rw-         86792192  May 16 2023 23:53:22 -04:00  cat9k-espbase.17.06.05.SPA.pkg
  3760  -rw-            20298  Apr 10 2026 19:34:36 -04:00  run_20260410.cfg
  4596  -rw-         43396096  May 16 2023 23:53:13 -04:00  cat9k-sipspa.17.06.05.SPA.pkg
  4937  -rw-         33508352  May 16 2023 23:53:22 -04:00  cat9k-srdriver.17.06.05.SPA.pkg
  6679  -rw-          2097152  Apr 12 2026 20:06:31 -04:00  nvram_config
  7357  -rw-             7648  Feb 21 2024 23:52:54 -05:00  packages.conf
  7802  -rw-            41652  May 15 2026 22:54:14 -04:00  cpu_20260515.txt
  9377  -rw-          2595840  Feb 21 2024 22:50:20 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
 10540  -rw-            20201  Dec 27 2024 10:05:23 -05:00  aburns_20241227.txt
 12426  -rw-         14941184  May 16 2023 23:53:09 -04:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
 14427  -rw-        897581056  Sep 13 2022 23:50:43 -04:00  cat9k_iosxe.16.12.08.SPA.bin
 16609  -rw-          4838400  Feb 21 2024 22:50:04 -05:00  cat9k-lni.17.09.04a.SPA.pkg
 18257  drwx             4096  Feb 25 2024 21:33:11 -05:00  dc_profile_dir
 19052  drwx             4096  Feb 21 2024 19:29:28 -05:00  pnp-tech
 20806  -rw-          2097152  Apr 12 2026 20:06:31 -04:00  nvram_config_bkup
 21835  -rw-       1180213248  Feb 21 2024 22:31:34 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
 22997  drwx             4096  Feb 28 2024 15:40:15 -05:00  pnp-info
 23350  -rw-             7503  May 16 2023 23:53:13 -04:00  cat9k_iosxe.17.06.05.SPA.conf
 25495  -rw-        287971328  Feb 21 2024 22:50:21 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
 26820  -rw-         18126848  May 16 2023 23:53:15 -04:00  cat9k-webui.17.06.05.SPA.pkg
 28111  drwx             4096  Feb 21 2024 11:07:08 -05:00  .rollback_timer
 28905  -rw-         93236224  Feb 21 2024 22:50:20 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
 30057  drwx             4096  Feb 26 2024 17:17:17 -05:00  tech_support
 31566  -rw-            35037  Jun  8 2025 10:25:11 -04:00  memleak.tcl
 33525  -rw-        590106624  Feb 21 2024 22:50:16 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 35674  drwx             4096  Feb 28 2024 17:11:31 -05:00  .installer
 37288  -rw-         16050176  Feb 21 2024 22:50:07 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
 39354  -rw-          2416640  May 16 2023 23:53:10 -04:00  cat9k-guestshell.17.06.05.SPA.pkg
 41544  -rw-         19473408  Feb 21 2024 22:50:04 -05:00  cat9k-webui.17.09.04a.SPA.pkg
 43185  -rw-             7672  Feb 21 2024 22:50:23 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 44230  -rw-          4503552  May 16 2023 23:53:13 -04:00  cat9k-lni.17.06.05.SPA.pkg
 45781  -rw-         46617600  Feb 21 2024 22:50:17 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
 47048  -rw-            24605  Dec  9 2025 17:05:40 -05:00  bootloader_evt_handle.log
 47372  -rw-         32455680  Feb 21 2024 22:50:10 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
 48496  drwx             4096  Feb 25 2024 19:58:29 -05:00  .prst_sync
 48919  -rw-         30212096  May 16 2023 23:53:21 -04:00  cat9k-sipbase.17.06.05.SPA.pkg
 49514  -rw-         47351097  May 16 2023 23:53:13 -04:00  cat9k-rpboot.17.06.05.SPA.pkg
 50078  -rw-       1098647552  May 16 2023 22:56:49 -04:00  cat9k_iosxe.17.06.05.SPA.bin
 51551  -rw-         50866293  Feb 21 2024 22:50:13 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 51752  drwx             4096  Feb 24 2024 22:30:17 -05:00  core
 52621  -rw-         35995648  Feb 21 2024 22:50:06 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
 52855  drwx             4096  Feb 24 2024 21:49:25 -05:00  iox
 55017  -rw-        549323776  May 16 2023 23:53:12 -04:00  cat9k-rpbase.17.06.05.SPA.pkg
 55108  -rw-             2212  Sep 26 2025 20:29:10 -04:00  vlan.dat

Directory of flash:/gs_script

 55600  drwx             4096  Feb 28 2024 20:57:05 -05:00  sss

Directory of flash:/gs_script/sss

No files in directory

Directory of flash:/dc_profile_dir

 56124  -rw-           129008  Feb 28 2024 14:28:48 -05:00  dc_default_profiles.txt

Directory of flash:/pnp-tech

No files in directory

Directory of flash:/pnp-info

No files in directory

Directory of flash:/.rollback_timer

No files in directory

Directory of flash:/tech_support

No files in directory

Directory of flash:/.installer

 57234  -rw-               92  Feb 28 2024 16:44:17 -05:00  watchlist
 57894  -rw-              262  Feb 28 2024 13:55:09 -05:00  install_add_pkg_list.prev.txt
 59300  -rw-             7546  Feb 28 2024 19:50:37 -05:00  installer_active_log

Directory of flash:/.prst_sync

No files in directory

Directory of flash:/core

 59548  drwx             4096  Feb 22 2024 15:38:01 -05:00  modules

Directory of flash:/core/modules

No files in directory

Directory of flash:/iox

No files in directory

11353194496 bytes total (5851971584 bytes free)

COL-CORE-01#more flash:packages.conf | include rp 0
boot  rp 0 0   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 0   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 0   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 0   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 0   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg
boot  rp 0 1   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 1   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 1   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 1   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 1   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg

COL-CORE-01#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : CV-COL
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 12
Configuration Revision            : 41

COL-CORE-01#show running-config
Building configuration...

Current configuration : 5711 bytes
!
! Last configuration change at 20:04:30 EDT Sun Apr 12 2026 by mgarcia
! NVRAM config last updated at 20:06:30 EDT Sun Apr 12 2026 by mgarcia
!
version 17.9
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname COL-CORE-01
!
boot-start-marker
boot system flash:packages.conf
boot-end-marker
!
logging buffered 131072 informational
enable secret 9 <removed>
!
aaa new-model
aaa group server radius CV-NPS
 server name COL-NPS-01
 server name COL-NPS-02
aaa authentication login default local group CV-NPS
aaa authentication dot1x default group CV-NPS
aaa authorization exec default local group CV-NPS if-authenticated
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9500-40x
!
ip routing
ip domain name congareevalleycold.com
ip name-server 10.20.5.10 10.20.5.11
login on-success log
!
username cvadmin privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 4096
!
interface Port-channel1
 description Uplink
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface TenGigabitEthernet1/0/1
 description TO-SAN-A
 switchport mode trunk
!
interface TenGigabitEthernet1/0/2
 description TO-WLC-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/3
 description TO-WLC-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/4
 description TO-ESX-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/5
 description TO-COL-ACC-02
 switchport mode trunk
!
interface TenGigabitEthernet1/0/6
 description TO-COL-FRZ-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/7
 description TO-COL-ACC-02
 switchport mode trunk
!
interface TenGigabitEthernet1/0/8
 description TO-COL-FRZ-02
 switchport mode trunk
!
interface TenGigabitEthernet1/0/9
 description TO-ESX-02
 switchport mode trunk
!
interface TenGigabitEthernet1/0/10
 description TO-WLC-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/11
 description TO-COL-ACC-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/12
 description TO-COL-ACC-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/13
 description TO-ESX-02
 switchport mode trunk
!
interface TenGigabitEthernet1/0/14
 description TO-COL-DOCK-01
 switchport mode trunk
!
interface TenGigabitEthernet1/0/15
 shutdown
!
interface TenGigabitEthernet1/0/16
 shutdown
!
interface TenGigabitEthernet1/0/17
 shutdown
!
interface TenGigabitEthernet1/0/18
 shutdown
!
interface TenGigabitEthernet1/0/19
 shutdown
!
interface TenGigabitEthernet1/0/20
 shutdown
!
interface TenGigabitEthernet1/0/21
 shutdown
!
interface TenGigabitEthernet1/0/22
 shutdown
!
interface TenGigabitEthernet1/0/23
 shutdown
!
interface TenGigabitEthernet1/0/24
 shutdown
!
interface TenGigabitEthernet1/0/25
 shutdown
!
interface TenGigabitEthernet1/0/26
 shutdown
!
interface TenGigabitEthernet1/0/27
 shutdown
!
interface TenGigabitEthernet1/0/28
 shutdown
!
interface TenGigabitEthernet1/0/29
 shutdown
!
interface TenGigabitEthernet1/0/30
 shutdown
!
interface TenGigabitEthernet1/0/31
 shutdown
!
interface TenGigabitEthernet1/0/32
 shutdown
!
interface TenGigabitEthernet1/0/33
 shutdown
!
interface TenGigabitEthernet1/0/34
 shutdown
!
interface TenGigabitEthernet1/0/35
 shutdown
!
interface TenGigabitEthernet1/0/36
 shutdown
!
interface TenGigabitEthernet1/0/37
 shutdown
!
interface TenGigabitEthernet1/0/38
 shutdown
!
interface TenGigabitEthernet1/0/39
 shutdown
!
interface TenGigabitEthernet1/0/40
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 description MGMT
 ip address 10.20.1.1 255.255.255.0
!
interface Vlan10
 description DATA
 ip address 10.20.10.1 255.255.255.0
!
interface Vlan20
 description VOICE
 ip address 10.20.20.1 255.255.255.0
!
interface Vlan30
 description WMS-SCAN
 ip address 10.20.30.1 255.255.255.0
!
interface Vlan40
 description REFRIG-CTL
 ip address 10.20.40.1 255.255.255.0
 ip access-group ACL-REFRIG-IN out
!
interface Vlan50
 description CAMERAS
 ip address 10.20.50.1 255.255.255.0
!
interface Vlan60
 description PRINT
 ip address 10.20.60.1 255.255.255.0
!
interface Vlan5
 description SERVERS
 ip address 10.20.5.1 255.255.255.0
!
router ospf 10
 router-id 10.20.1.1
 passive-interface default
 no passive-interface Vlan99
 network 10.20.0.0 0.0.255.255 area 0
!
ip access-list extended ACL-REFRIG-IN
 10 permit ip host 10.20.5.40 10.20.40.0 0.0.0.255
 20 permit tcp host 10.20.5.41 10.20.40.0 0.0.0.255 eq 502
 30 permit udp host 10.20.5.10 eq domain 10.20.40.0 0.0.0.255
 40 permit icmp 10.20.5.0 0.0.0.255 10.20.40.0 0.0.0.255
 90 deny   ip any any log
!
no ip http server
no ip http secure-server
ip ssh version 2
ip ssh source-interface Vlan99
ip tftp source-interface Vlan99
!
ip access-list standard SNMP-RO
 10 permit 10.20.5.12
 20 permit 10.20.5.13
ip access-list standard VTY-IN
 10 permit 10.20.5.0 0.0.0.255
 20 permit 10.20.99.0 0.0.0.255
!
logging trap informational
logging host 10.20.5.13
!
snmp-server community <removed> RO SNMP-RO
snmp-server location MDF Rack A2
snmp-server contact netops@congareevalleycold.com
!
radius server COL-NPS-01
 address ipv4 10.20.5.21 auth-port 1812 acct-port 1813
 key 7 <removed>
!
radius server COL-NPS-02
 address ipv4 10.20.5.22 auth-port 1812 acct-port 1813
 key 7 <removed>
!
banner login ^C
Congaree Valley Cold Storage - authorized users only
^C
!
line con 0
 exec-timeout 15 0
 stopbits 1
line vty 0 4
 access-class VTY-IN in
 transport input ssh
line vty 5 15
 access-class VTY-IN in
 transport input ssh
!
ntp server 10.20.5.10
ntp server 10.20.5.11
!
end

COL-CORE-01#exit


COL-CORE-02#terminal length 0
COL-CORE-02#show clock
13:10:35.807 EDT Mon Jun 15 2026
COL-CORE-02#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.12.1r, RELEASE SOFTWARE (P)

COL-CORE-02 uptime is 52 weeks, 3 days, 2 hours, 27 minutes
Uptime for this control processor is 52 weeks, 3 days, 2 hours, 27 minutes
System returned to ROM by Reload Command at 10:38:00 EDT Fri Jun 13 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-advantage       	Smart License                 	 network-advantage
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9500-40X (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FOC2117C0JC
5 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo:.
11264000K bytes of Flash at flash:.

Base Ethernet MAC Address          : 85:82:59:2c:23:17
Model Number                       : C9500-40X
System Serial Number               : FOC25348EM6


Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 50    C9500-40X          17.09.04a         CAT9K_IOSXE           INSTALL

Configuration register is 0x102

COL-CORE-02#show boot
---------------------------
Switch 1
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0

COL-CORE-02#dir /recursive flash:
Directory of flash:/*

   847  -rw-             7636  May 16 2023 23:38:45 -04:00  packages.conf.00-
  2168  -rw-         19473408  Feb 21 2024 23:54:33 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  3498  -rw-         93236224  Feb 21 2024 23:54:15 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
  5419  drwx             4096  Feb 24 2024 19:54:27 -05:00  gs_script
  6360  -rw-        287971328  Feb 21 2024 23:54:33 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
  7138  -rw-         16050176  Feb 21 2024 23:54:16 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  9129  -rw-       1180213248  Feb 21 2024 22:04:28 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
 10916  -rw-            42024  Jun  2 2025 20:38:11 -04:00  aburns_20250602.txt
 12500  drwx             4096  Feb 23 2024 18:53:41 -05:00  .rollback_timer
 13302  drwx             4096  Feb 22 2024 19:32:03 -05:00  iox
 14949  -rw-          3679232  Sep 13 2022 22:29:42 -04:00  cat9k-lni.16.12.08.SPA.pkg
 15344  -rw-       1098647552  May 16 2023 22:56:57 -04:00  cat9k_iosxe.17.06.05.SPA.bin
 16212  drwx             4096  Feb 21 2024 09:52:46 -05:00  dc_profile_dir
 17469  -rw-             7767  Feb 21 2024 23:54:31 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 18824  -rw-        590106624  Feb 21 2024 23:54:25 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 20215  drwx             4096  Feb 22 2024 12:27:01 -05:00  .installer
 21974  -rw-         38685972  Sep 13 2022 22:29:42 -04:00  cat9k-rpboot.16.12.08.SPA.pkg
 22758  -rw-         50866781  Feb 21 2024 23:54:23 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 24819  -rw-            25096  Apr  8 2026 21:55:26 -04:00  port_audit_20260408.txt
 26870  -rw-        448790528  Sep 13 2022 22:29:56 -04:00  cat9k-rpbase.16.12.08.SPA.pkg
 28318  -rw-             3736  Nov 12 2025 17:04:36 -05:00  vlan.dat
 29192  -rw-        219009024  Sep 13 2022 22:29:44 -04:00  cat9k-wlc.16.12.08.SPA.pkg
 30234  -rw-            35037  Jul 20 2025 21:46:16 -04:00  memleak.tcl
 31687  -rw-            27539  Nov  9 2025 18:03:48 -05:00  bootloader_evt_handle.log
 32612  -rw-          1361269  Apr 13 2026 18:14:23 -04:00  sh_tech_20260413.txt
 33260  -rw-          1974272  Sep 13 2022 22:29:53 -04:00  cat9k-guestshell.16.12.08.SPA.pkg
 34673  -rw-         46617600  Feb 21 2024 23:54:19 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
 35270  -rw-         27375616  Sep 13 2022 22:29:53 -04:00  cat9k-srdriver.16.12.08.SPA.pkg
 36356  drwx             4096  Feb 21 2024 18:20:22 -05:00  pnp-info
 38514  drwx             4096  Feb 26 2024 21:57:52 -05:00  core

… (the rest is in the original file)
```

## capture\_FLO\_20260615.txt

[Open the file](inputs/capture_FLO_20260615.txt) · text, 88 KB

```
=~=~=~=~=~=~=~=~=~=~=~= session log 2026.06.15 14:00:05 =~=~=~=~=~=~=~=~=~=~=~=

FLO-DIST-01#terminal length 0
FLO-DIST-01#show clock
14:02:36.106 EDT Mon Jun 15 2026
FLO-DIST-01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.12.1r, RELEASE SOFTWARE (P)

FLO-DIST-01 uptime is 47 weeks, 0 days, 15 hours, 9 minutes
Uptime for this control processor is 47 weeks, 0 days, 15 hours, 9 minutes
System returned to ROM by Reload Command at 21:56:00 EDT Sun Jul 20 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-advantage       	Smart License                 	 network-advantage
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9300-24P (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FOC2646H6EY
7 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo-1:.
11264000K bytes of Flash at flash-1:.
1638400K bytes of Crash Files at crashinfo-2:.
11264000K bytes of Flash at flash-2:.

Base Ethernet MAC Address          : 6f:48:90:4b:a5:4b
Model Number                       : C9300-24P
System Serial Number               : FOC2639B7PH


Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 41    C9300-24P          17.09.04a         CAT9K_IOSXE           INSTALL
     2 41    C9300-24P          17.09.04a         CAT9K_IOSXE           INSTALL


Switch 02
---------
Switch uptime                      : 47 weeks, 0 days, 15 hours, 9 minutes
Base Ethernet MAC Address          : 56:a1:93:56:c4:bd
Model Number                       : C9300-24P
System Serial Number               : FOC2315GKGU
Last reload reason                 : Reload Command

Configuration register is 0x102

FLO-DIST-01#show switch
Switch/Stack Mac Address : 498e.c524.00a1 - Local Mac Address
Mac persistency wait time: Indefinite
                                             H/W   Current
Switch#   Role    Mac Address     Priority Version  State 
-------------------------------------------------------------------------------------
*1       Active   6b97.f202.4f61     15     V02     Ready                
 2       Standby  eef3.27e0.2b2e     14     V02     Ready                

FLO-DIST-01#show boot
---------------------------
Switch 1
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0
---------------------------
Switch 2
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0

FLO-DIST-01#dir /recursive flash-1:
Directory of flash-1:/*

    84  -rw-            47549  Feb 13 2025 20:15:45 -05:00  intf_before_20250213.txt
   410  -rw-            46328  May  3 2025 08:16:28 -04:00  mac_table_20250503.txt
  1827  -rw-        549323776  May 24 2023 22:43:49 -04:00  cat9k-rpbase.17.06.05.SPA.pkg
  3911  -rw-         46617600  Feb 29 2024 23:20:58 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
  6045  -rw-             7508  Feb 29 2024 22:01:18 -05:00  packages.conf
  8217  -rw-             7761  May 24 2023 23:46:56 -04:00  packages.conf.00-
 10131  -rw-         43396096  May 24 2023 22:43:57 -04:00  cat9k-sipspa.17.06.05.SPA.pkg
 10439  -rw-            28031  Mar 13 2025 19:54:05 -04:00  aburns_20250313.txt
 11257  drwx             4096  Feb 28 2024 12:32:30 -05:00  tech_support
 12246  drwx             4096  Feb 28 2024 16:45:26 -05:00  gs_script
 14000  -rw-          2097152  Feb  2 2026 15:46:23 -05:00  nvram_config_bkup
 14127  -rw-         16050176  Feb 29 2024 23:20:55 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
 15464  -rw-          2416640  May 24 2023 22:44:07 -04:00  cat9k-guestshell.17.06.05.SPA.pkg
 16673  -rw-         33508352  May 24 2023 22:43:51 -04:00  cat9k-srdriver.17.06.05.SPA.pkg
 17838  -rw-             7491  May 24 2023 22:44:00 -04:00  cat9k_iosxe.17.06.05.SPA.conf
 18872  -rw-            35037  Nov 10 2025 23:39:10 -05:00  memleak.tcl
 21030  drwx             4096  Feb 27 2024 16:18:49 -05:00  iox
 21251  -rw-       1180213248  Feb 29 2024 22:22:25 -05:00  cat9k_iosxe.17.09.04a.SPA.bin
 22792  drwx             4096  Feb 28 2024 21:19:25 -05:00  .rollback_timer
 24424  -rw-         47350852  May 24 2023 22:44:05 -04:00  cat9k-rpboot.17.06.05.SPA.pkg
 25602  -rw-             7895  Feb 29 2024 23:20:48 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 27643  -rw-             3736  May 27 2025 18:19:13 -04:00  vlan.dat
 29823  drwx             4096  Feb 22 2024 21:40:16 -05:00  pnp-info
 30673  drwx             4096  Feb 26 2024 13:48:05 -05:00  core
 31563  -rw-         18126848  May 24 2023 22:44:08 -04:00  cat9k-webui.17.06.05.SPA.pkg
 31969  -rw-         93236224  Feb 29 2024 23:20:56 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
 33871  -rw-          2097152  Feb  2 2026 15:46:23 -05:00  nvram_config
 35425  -rw-            20371  Sep 17 2025 13:54:03 -04:00  bootloader_evt_handle.log
 36513  drwx             4096  Feb 26 2024 14:52:13 -05:00  pnp-tech
 38654  -rw-         32455680  Feb 29 2024 23:20:51 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
 40495  -rw-          2595840  Feb 29 2024 23:21:00 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
 42215  -rw-          4503552  May 24 2023 22:44:01 -04:00  cat9k-lni.17.06.05.SPA.pkg
 43463  -rw-         19473408  Feb 29 2024 23:20:50 -05:00  cat9k-webui.17.09.04a.SPA.pkg
 45247  -rw-         50867071  Feb 29 2024 23:20:59 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 46944  -rw-               67  Jun  4 2025 14:32:41 -04:00  boothelper.log
 49065  -rw-       1284118528  Mar 19 2025 23:49:36 -04:00  cat9k_iosxe.17.12.04.SPA.bin
 49480  -rw-        590106624  Feb 29 2024 23:21:02 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 50233  drwx             4096  Feb 23 2024 14:34:47 -05:00  dc_profile_dir
 50353  -rw-        287971328  Feb 29 2024 23:20:46 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
 51571  drwx             4096  Feb 28 2024 19:38:21 -05:00  .installer
 53216  drwx             4096  Feb 23 2024 21:01:01 -05:00  .prst_sync
 54445  -rw-          4838400  Feb 29 2024 23:20:44 -05:00  cat9k-lni.17.09.04a.SPA.pkg
 56583  -rw-         30212096  May 24 2023 22:43:56 -04:00  cat9k-sipbase.17.06.05.SPA.pkg
 57069  -rw-        268069888  May 24 2023 22:44:01 -04:00  cat9k-wlc.17.06.05.SPA.pkg
 57515  -rw-            24686  May 19 2026 13:21:01 -04:00  run_20260519.cfg
 57671  -rw-         86792192  May 24 2023 22:44:08 -04:00  cat9k-espbase.17.06.05.SPA.pkg
 59855  -rw-         14941184  May 24 2023 22:44:07 -04:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
 61416  -rw-         35995648  Feb 29 2024 23:20:58 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg

Directory of flash-1:/tech_support

No files in directory

Directory of flash-1:/gs_script

 63246  drwx             4096  Feb 28 2024 19:35:53 -05:00  sss

Directory of flash-1:/gs_script/sss

No files in directory

Directory of flash-1:/iox

No files in directory

Directory of flash-1:/.rollback_timer

No files in directory

Directory of flash-1:/pnp-info

No files in directory

Directory of flash-1:/core

 64489  drwx             4096  Feb 22 2024 15:13:48 -05:00  modules

Directory of flash-1:/core/modules

No files in directory

Directory of flash-1:/pnp-tech

No files in directory

Directory of flash-1:/dc_profile_dir

 66355  -rw-           125237  Feb 28 2024 18:23:22 -05:00  dc_default_profiles.txt

Directory of flash-1:/.installer

 66523  -rw-             2269  Feb 28 2024 21:23:18 -05:00  installer_active_log
 68295  -rw-              372  Feb 28 2024 14:36:40 -05:00  install_add_pkg_list.prev.txt
 69717  -rw-               92  Feb 28 2024 22:27:55 -05:00  watchlist

Directory of flash-1:/.prst_sync

No files in directory

11353194496 bytes total (6549659648 bytes free)

FLO-DIST-01#dir /recursive flash-2:
Directory of flash-2:/*

   279  -rw-            35982  Oct  8 2025 15:53:29 -04:00  bootloader_evt_handle.log
   884  -rw-          4503552  May 24 2023 23:13:57 -04:00  cat9k-lni.17.06.05.SPA.pkg
  1873  -rw-         32455680  Feb 29 2024 23:33:40 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
  2612  -rw-            23918  Apr 10 2024 11:08:21 -04:00  intf_before_20240410.txt
  4334  drwx             4096  Feb 26 2024 21:03:46 -05:00  pnp-tech
  5237  -rw-            35037  Oct 17 2025 21:20:55 -04:00  memleak.tcl
  5403  drwx             4096  Feb 24 2024 19:03:13 -05:00  .rollback_timer
  7331  drwx             4096  Feb 23 2024 14:50:04 -05:00  iox
  8482  -rw-         19473408  Feb 29 2024 23:33:31 -05:00  cat9k-webui.17.09.04a.SPA.pkg
  8708  drwx             4096  Feb 28 2024 17:38:34 -05:00  .prst_sync
  8872  -rw-         50867006  Feb 29 2024 23:33:43 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 10215  -rw-         43396096  May 24 2023 23:14:00 -04:00  cat9k-sipspa.17.06.05.SPA.pkg
 12327  -rw-          2416640  May 24 2023 23:13:41 -04:00  cat9k-guestshell.17.06.05.SPA.pkg
 13990  -rw-             7574  Feb 29 2024 23:33:39 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 15284  drwx             4096  Feb 28 2024 16:15:36 -05:00  tech_support
 15433  -rw-             2212  Sep  4 2025 23:06:53 -04:00  vlan.dat
 16146  drwx             4096  Feb 22 2024 21:30:58 -05:00  dc_profile_dir
 18177  -rw-          4838400  Feb 29 2024 23:33:28 -05:00  cat9k-lni.17.09.04a.SPA.pkg
 18420  -rw-             7721  May 24 2023 23:08:40 -04:00  packages.conf.00-
 19115  -rw-             7613  May 24 2023 23:13:54 -04:00  cat9k_iosxe.17.06.05.SPA.conf
 19686  -rw-         18126848  May 24 2023 23:13:51 -04:00  cat9k-webui.17.06.05.SPA.pkg
 21112  -rw-         30212096  May 24 2023 23:13:59 -04:00  cat9k-sipbase.17.06.05.SPA.pkg
 22869  -rw-        268069888  May 24 2023 23:13:54 -04:00  cat9k-wlc.17.06.05.SPA.pkg
 23373  -rw-             7878  Feb 29 2024 23:33:34 -05:00  packages.conf
 25262  -rw-         86792192  May 24 2023 23:13:48 -04:00  cat9k-espbase.17.06.05.SPA.pkg
 25487  -rw-         35995648  Feb 29 2024 23:33:45 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
 27313  -rw-         47351489  May 24 2023 23:13:55 -04:00  cat9k-rpboot.17.06.05.SPA.pkg
 28388  -rw-         16050176  Feb 29 2024 23:33:27 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
 29817  drwx             4096  Feb 24 2024 13:08:22 -05:00  pnp-info
 30152  drwx             4096  Feb 26 2024 08:30:12 -05:00  core
 32130  -rw-        590106624  Feb 29 2024 23:33:44 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 32923  -rw-          2595840  Feb 29 2024 23:33:41 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
 34390  -rw-         14941184  May 24 2023 23:13:46 -04:00  cat9k-cc_srdriver.17.06.05.SPA.pkg
 35550  drwx             4096  Feb 21 2024 18:53:03 -05:00  .installer
 37036  -rw-             4549  May 19 2026 11:26:03 -04:00  mac_table_20260519.txt
 37562  -rw-          2097152  Feb  2 2026 15:46:24 -05:00  nvram_config
 39422  -rw-         93236224  Feb 29 2024 23:33:44 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
 39958  -rw-        549323776  May 24 2023 23:13:53 -04:00  cat9k-rpbase.17.06.05.SPA.pkg
 39982  -rw-         33508352  May 24 2023 23:13:56 -04:00  cat9k-srdriver.17.06.05.SPA.pkg
 41005  -rw-          2097152  Feb  2 2026 15:46:22 -05:00  nvram_config_bkup
 42440  -rw-        897581056  Sep 21 2022 23:32:19 -04:00  cat9k_iosxe.16.12.08.SPA.bin
 43648  -rw-         46617600  Feb 29 2024 23:33:37 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
 44677  -rw-              128  Oct 12 2025 12:34:15 -04:00  boothelper.log
 46480  -rw-        287971328  Feb 29 2024 23:33:28 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
 46899  drwx             4096  Feb 25 2024 12:00:22 -05:00  gs_script

Directory of flash-2:/pnp-tech

No files in directory

Directory of flash-2:/.rollback_timer

No files in directory

Directory of flash-2:/iox

No files in directory

Directory of flash-2:/.prst_sync

No files in directory

Directory of flash-2:/tech_support

No files in directory

Directory of flash-2:/dc_profile_dir

 48876  -rw-           125449  Feb 28 2024 21:39:56 -05:00  dc_default_profiles.txt

Directory of flash-2:/pnp-info

No files in directory

Directory of flash-2:/core

 48886  drwx             4096  Feb 22 2024 12:21:56 -05:00  modules

Directory of flash-2:/core/modules

No files in directory

Directory of flash-2:/.installer

 50357  -rw-               92  Feb 28 2024 11:06:31 -05:00  watchlist
 50533  -rw-              305  Feb 28 2024 15:42:14 -05:00  install_add_pkg_list.prev.txt
 51851  -rw-             8885  Feb 28 2024 09:45:41 -05:00  installer_active_log

Directory of flash-2:/gs_script

 53412  drwx             4096  Feb 28 2024 20:40:36 -05:00  sss

Directory of flash-2:/gs_script/sss

No files in directory

11353194496 bytes total (8129200128 bytes free)

FLO-DIST-01#more flash:packages.conf | include rp 0
boot  rp 0 0   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 0   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 0   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 0   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 0   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg
boot  rp 0 1   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 1   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 1   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 1   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 1   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg

FLO-DIST-01#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : CV-FLO
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 12
Configuration Revision            : 22

FLO-DIST-01#show running-config
Building configuration...

Current configuration : 13917 bytes
!
! Last configuration change at 15:42:21 EST Mon Feb 2 2026 by aburns
! NVRAM config last updated at 15:46:21 EST Mon Feb 2 2026 by aburns
!
version 17.9
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname FLO-DIST-01
!
boot-start-marker
boot system switch all flash:packages.conf
boot-end-marker
!
vrf definition Mgmt-intf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 131072 informational
enable secret 9 <removed>
!
aaa new-model
aaa group server radius CV-NPS
 server name COL-NPS-01
 server name COL-NPS-02
aaa authentication login default local group CV-NPS
aaa authentication dot1x default group CV-NPS
aaa authorization exec default local group CV-NPS if-authenticated
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-24p
switch 2 provision c9300-24p
!
ip routing
ip domain name congareevalleycold.com
ip name-server 10.20.5.10 10.20.5.11
login on-success log
ip dhcp excluded-address 10.50.10.1 10.50.10.30
ip dhcp excluded-address 10.50.30.1 10.50.30.30
!
ip dhcp pool DATA
 network 10.50.10.0 255.255.255.0
 default-router 10.50.10.1
 dns-server 10.20.5.10 10.20.5.11
 lease 3
!
ip dhcp pool WMS-SCAN
 network 10.50.30.0 255.255.255.0
 default-router 10.50.30.1
 dns-server 10.20.5.10 10.20.5.11
!
!
username cvadmin privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 4096
!
interface Port-channel1
 description Uplink
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/1
 description CAM 78
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description CAM 24
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description USER 84
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description USER 07
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description USER 07
 switchport access vlan 10
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description CAM 39
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description PRINTER 91
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description USER 18
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description USER 90
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description USER 24
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description USER 76
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description USER 65
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description CAM 10
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description USER+PHONE 48
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description USER 27
 switchport access vlan 10

… (the rest is in the original file)
```

## capture\_ORB\_20260615.txt

[Open the file](inputs/capture_ORB_20260615.txt) · text, 89 KB

```
=~=~=~=~=~=~=~=~=~=~=~= session log 2026.06.15 13:46:59 =~=~=~=~=~=~=~=~=~=~=~=

ORB-DIST-01#terminal length 0
ORB-DIST-01#show clock
13:50:06.708 EDT Mon Jun 15 2026
ORB-DIST-01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.12.1r, RELEASE SOFTWARE (P)

ORB-DIST-01 uptime is 44 weeks, 0 days, 10 hours, 29 minutes
Uptime for this control processor is 44 weeks, 0 days, 10 hours, 29 minutes
System returned to ROM by Reload Command at 02:36:00 EDT Mon Aug 11 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-advantage       	Smart License                 	 network-advantage
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9300-24P (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FOC2712KK7V
5 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo:.
11264000K bytes of Flash at flash:.

Base Ethernet MAC Address          : d5:43:e0:0f:4a:35
Model Number                       : C9300-24P
System Serial Number               : FOC2332AFWH


Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 41    C9300-24P          17.09.04a         CAT9K_IOSXE           INSTALL

Configuration register is 0x102

ORB-DIST-01#show boot
---------------------------
Switch 1
---------------------------
Current Boot Variables:
BOOT variable = flash:packages.conf;

Boot Variables on next reload:
BOOT variable = flash:packages.conf;
Manual Boot = no
Enable Break = no
Boot Mode = DEVICE
iPXE Timeout = 0

ORB-DIST-01#dir /recursive flash:
Directory of flash:/*

   935  drwx             4096  Feb 24 2024 17:20:37 -05:00  pnp-tech
  1376  -rw-         35995648  Feb 28 2024 22:42:39 -05:00  cat9k-srdriver.17.09.04a.SPA.pkg
  3093  -rw-         70907904  Sep 20 2022 23:02:22 -04:00  cat9k-espbase.16.12.08.SPA.pkg
  4704  drwx             4096  Feb 28 2024 14:58:05 -05:00  .rollback_timer
  5836  -rw-         16050176  Feb 28 2024 22:42:33 -05:00  cat9k-cc_srdriver.17.09.04a.SPA.pkg
  7885  -rw-            22136  Sep 19 2023 23:08:18 -04:00  run_20230919.cfg
  8403  -rw-             7428  Sep 20 2022 23:02:17 -04:00  cat9k_iosxe.16.12.08.SPA.conf
  9869  -rw-        590106624  Feb 28 2024 22:42:43 -05:00  cat9k-rpbase.17.09.04a.SPA.pkg
 11698  -rw-         24682496  Sep 20 2022 23:02:21 -04:00  cat9k-sipbase.16.12.08.SPA.pkg
 13886  drwx             4096  Feb 27 2024 20:00:35 -05:00  dc_profile_dir
 14687  -rw-          1974272  Sep 20 2022 23:02:18 -04:00  cat9k-guestshell.16.12.08.SPA.pkg
 16168  drwx             4096  Feb 22 2024 15:00:43 -05:00  iox
 16596  -rw-         46617600  Feb 28 2024 22:42:43 -05:00  cat9k-sipspa.17.09.04a.SPA.pkg
 16617  -rw-         19473408  Feb 28 2024 22:42:35 -05:00  cat9k-webui.17.09.04a.SPA.pkg
 18304  -rw-          3679232  Sep 20 2022 23:02:31 -04:00  cat9k-lni.16.12.08.SPA.pkg
 19621  -rw-         32455680  Feb 28 2024 22:42:52 -05:00  cat9k-sipbase.17.09.04a.SPA.pkg
 20153  -rw-         38686529  Sep 20 2022 23:02:15 -04:00  cat9k-rpboot.16.12.08.SPA.pkg
 21770  -rw-        448790528  Sep 20 2022 23:02:25 -04:00  cat9k-rpbase.16.12.08.SPA.pkg
 23487  -rw-          2595840  Feb 28 2024 22:42:36 -05:00  cat9k-guestshell.17.09.04a.SPA.pkg
 25359  drwx             4096  Feb 22 2024 08:26:02 -05:00  core
 26173  -rw-             7539  May 23 2023 23:40:54 -04:00  packages.conf.00-
 27714  -rw-         35453952  Sep 20 2022 23:02:22 -04:00  cat9k-sipspa.16.12.08.SPA.pkg
 29744  drwx             4096  Feb 22 2024 10:47:34 -05:00  tech_support
 31370  -rw-        287971328  Feb 28 2024 22:42:36 -05:00  cat9k-wlc.17.09.04a.SPA.pkg
 32306  -rw-          2097152  Feb 17 2026 22:52:55 -05:00  nvram_config
 32462  drwx             4096  Feb 28 2024 13:02:54 -05:00  .prst_sync
 32473  drwx             4096  Feb 27 2024 11:24:47 -05:00  .installer
 34096  -rw-        219009024  Sep 20 2022 23:02:22 -04:00  cat9k-wlc.16.12.08.SPA.pkg
 35913  drwx             4096  Feb 21 2024 20:19:29 -05:00  pnp-info
 36613  drwx             4096  Feb 27 2024 22:44:54 -05:00  gs_script
 36902  -rw-         14809088  Sep 20 2022 23:02:26 -04:00  cat9k-webui.16.12.08.SPA.pkg
 38557  -rw-         12206080  Sep 20 2022 23:02:31 -04:00  cat9k-cc_srdriver.16.12.08.SPA.pkg
 40554  -rw-          4838400  Feb 28 2024 22:42:52 -05:00  cat9k-lni.17.09.04a.SPA.pkg
 42210  -rw-        897581056  Sep 20 2022 22:10:07 -04:00  cat9k_iosxe.16.12.08.SPA.bin
 44130  -rw-             7569  Feb 28 2024 23:56:02 -05:00  packages.conf
 44201  -rw-            35037  Oct 11 2025 08:29:00 -04:00  memleak.tcl
 44268  -rw-             3736  Oct 26 2025 19:30:54 -04:00  vlan.dat
 46031  -rw-            41925  Aug  2 2025 21:01:05 -04:00  bootloader_evt_handle.log
 46789  -rw-              111  Nov 21 2025 17:05:27 -05:00  boothelper.log
 47051  -rw-         27375616  Sep 20 2022 23:02:25 -04:00  cat9k-srdriver.16.12.08.SPA.pkg
 47098  -rw-             9074  May 23 2026 09:27:26 -04:00  pre_upgrade_20260523.cfg
 47576  -rw-       1098647552  May 23 2023 22:08:04 -04:00  cat9k_iosxe.17.06.05.SPA.bin
 48026  -rw-             1874  Aug  6 2024 19:08:42 -04:00  static-leases.txt
 48511  -rw-         50866454  Feb 28 2024 22:42:47 -05:00  cat9k-rpboot.17.09.04a.SPA.pkg
 50393  -rw-             7781  Feb 28 2024 22:42:38 -05:00  cat9k_iosxe.17.09.04a.SPA.conf
 50477  -rw-         93236224  Feb 28 2024 22:42:45 -05:00  cat9k-espbase.17.09.04a.SPA.pkg
 52556  -rw-          2097152  Feb 17 2026 22:52:57 -05:00  nvram_config_bkup

Directory of flash:/pnp-tech

No files in directory

Directory of flash:/.rollback_timer

No files in directory

Directory of flash:/dc_profile_dir

 53929  -rw-           122563  Feb 28 2024 15:28:21 -05:00  dc_default_profiles.txt

Directory of flash:/iox

No files in directory

Directory of flash:/core

 54632  drwx             4096  Feb 22 2024 16:44:31 -05:00  modules

Directory of flash:/core/modules

No files in directory

Directory of flash:/tech_support

No files in directory

Directory of flash:/.prst_sync

No files in directory

Directory of flash:/.installer

 54778  -rw-             3513  Feb 28 2024 10:30:27 -05:00  installer_active_log
 54919  -rw-               92  Feb 28 2024 21:28:27 -05:00  watchlist
 55990  -rw-              335  Feb 28 2024 11:33:34 -05:00  install_add_pkg_list.prev.txt

Directory of flash:/pnp-info

No files in directory

Directory of flash:/gs_script

 57703  drwx             4096  Feb 28 2024 19:33:05 -05:00  sss

Directory of flash:/gs_script/sss

No files in directory

11353194496 bytes total (7230238720 bytes free)

ORB-DIST-01#more flash:packages.conf | include rp 0
boot  rp 0 0   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 0   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 0   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 0   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 0   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 0   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg
boot  rp 0 1   rp_boot       cat9k-rpboot.17.09.04a.SPA.pkg
iso   rp 0 1   rp_base       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_daemons    cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_iosd       cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_security   cat9k-rpbase.17.09.04a.SPA.pkg
iso   rp 0 1   rp_webui      cat9k-webui.17.09.04a.SPA.pkg
iso   rp 0 1   srdriver      cat9k-srdriver.17.09.04a.SPA.pkg
iso   rp 0 1   rp_wlc        cat9k-wlc.17.09.04a.SPA.pkg
iso   rp 0 1   guestshell    cat9k-guestshell.17.09.04a.SPA.pkg

ORB-DIST-01#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : CV-ORB
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled

Feature VLAN:
--------------
VTP Operating Mode                : Transparent
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 12
Configuration Revision            : 0

ORB-DIST-01#show running-config
Building configuration...

Current configuration : 9105 bytes
!
! Last configuration change at 22:46:54 EST Tue Feb 17 2026 by emedina
! NVRAM config last updated at 22:52:54 EST Tue Feb 17 2026 by emedina
!
version 17.9
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname ORB-DIST-01
!
boot-start-marker
boot system flash:packages.conf
boot-end-marker
!
vrf definition Mgmt-intf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 131072 informational
enable secret 9 <removed>
!
aaa new-model
aaa group server radius CV-NPS
 server name COL-NPS-01
 server name COL-NPS-02
aaa authentication login default local group CV-NPS
aaa authentication dot1x default group CV-NPS
aaa authorization exec default local group CV-NPS if-authenticated
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-24p
!
ip routing
ip domain name congareevalleycold.com
ip name-server 10.20.5.10 10.20.5.11
login on-success log
ip dhcp excluded-address 10.40.10.1 10.40.10.30
ip dhcp excluded-address 10.40.30.1 10.40.30.30
!
ip dhcp pool DATA
 network 10.40.10.0 255.255.255.0
 default-router 10.40.10.1
 dns-server 10.20.5.10 10.20.5.11
 lease 3
!
ip dhcp pool WMS-SCAN
 network 10.40.30.0 255.255.255.0
 default-router 10.40.30.1
 dns-server 10.20.5.10 10.20.5.11
!
ip dhcp pool PACKLINE-STATIC
 origin file flash:static-leases.txt
!
!
username cvadmin privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 4096
!
vlan 10
 name DATA
!
vlan 20
 name VOICE
!
vlan 30
 name WMS-SCAN
!
vlan 40
 name REFRIG-CTL
!
vlan 50
 name CAMERAS
!
vlan 60
 name PRINT
!
vlan 99
 name MGMT
!
interface Port-channel1
 description Uplink
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
!
interface GigabitEthernet1/0/1
 description PRINTER 36
 switchport access vlan 60
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PRINTER 26
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description CAM 42
 switchport access vlan 50
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description USER 77
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description CAM 42
 switchport access vlan 50
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PRINTER 50
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description USER+PHONE 39
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description CAM 35
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description USER+PHONE 49
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description USER 88
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description PRINTER 46
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description USER 47
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description USER 30
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description USER 26
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description USER+PHONE 67
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description USER 81
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description USER+PHONE 16
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description USER 81
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description USER 19
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description USER 67
 switchport access vlan 10
 switchport mode access
 shutdown
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/21
 description CAM 68
 switchport access vlan 50
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/22
 description USER 85
 switchport access vlan 10
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/23
 description PRINTER 26
 switchport access vlan 60
 switchport mode access
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description USER+PHONE 79
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 storm-control broadcast level 5.00
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface TenGigabitEthernet1/1/1
 description Uplink
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/2
 description Uplink
 switchport mode trunk
 channel-group 1 mode active
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 description MGMT
 ip address 10.40.1.1 255.255.255.0
!
interface Vlan10
 description DATA
 ip address 10.40.10.1 255.255.255.0
!
interface Vlan20
 description VOICE
 ip address 10.40.20.1 255.255.255.0
!
interface Vlan30
 description WMS-SCAN
 ip address 10.40.30.1 255.255.255.0
!
interface Vlan40
 description REFRIG-CTL
 ip address 10.40.40.1 255.255.255.0
 ip access-group ACL-REFRIG-IN out
!
interface Vlan50
 description CAMERAS
 ip address 10.40.50.1 255.255.255.0
!
interface Vlan60
 description PRINT
 ip address 10.40.60.1 255.255.255.0
!
router ospf 10
 router-id 10.40.1.1
 passive-interface default
 no passive-interface Vlan99
 network 10.40.0.0 0.0.255.255 area 40
!
ip access-list extended ACL-REFRIG-IN
 10 permit ip host 10.20.5.40 10.40.40.0 0.0.0.255
 20 permit tcp host 10.20.5.41 10.40.40.0 0.0.0.255 eq 502
 30 permit udp host 10.20.5.10 eq domain 10.40.40.0 0.0.0.255
 40 permit icmp 10.20.5.0 0.0.0.255 10.40.40.0 0.0.0.255
 90 deny   ip any any log
!
no ip http server
no ip http secure-server
ip ssh version 2
ip ssh source-interface Vlan99
ip tftp source-interface Vlan99
!
ip access-list standard SNMP-RO
 10 permit 10.20.5.12
 20 permit 10.20.5.13
ip access-list standard VTY-IN
 10 permit 10.20.5.0 0.0.0.255
 20 permit 10.20.99.0 0.0.0.255
!
logging trap informational
logging host 10.20.5.13
!
snmp-server community <removed> RO SNMP-RO
snmp-server location Orangeburg MDF
snmp-server contact netops@congareevalleycold.com
!
radius server COL-NPS-01
 address ipv4 10.20.5.21 auth-port 1812 acct-port 1813
 key 7 <removed>
!
radius server COL-NPS-02
 address ipv4 10.20.5.22 auth-port 1812 acct-port 1813
 key 7 <removed>
!
banner login ^C
Congaree Valley Cold Storage - authorized users only
^C
!
line con 0
 exec-timeout 15 0
 stopbits 1
line vty 0 4
 access-class VTY-IN in
 transport input ssh
line vty 5 15
 access-class VTY-IN in
 transport input ssh
!
ntp server 10.20.5.10
ntp server 10.20.5.11
!
end

ORB-DIST-01#exit


ORB-ACC-01#terminal length 0
ORB-ACC-01#show clock
13:53:44.123 EDT Mon Jun 15 2026
ORB-ACC-01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:44 by mcpre


ROM: IOS-XE ROMMON
BOOTLDR: System Bootstrap, Version 17.11.1r, RELEASE SOFTWARE (P)

ORB-ACC-01 uptime is 30 weeks, 5 days, 14 hours, 55 minutes
Uptime for this control processor is 30 weeks, 5 days, 14 hours, 55 minutes
System returned to ROM by Reload Command at 22:09:32 EST Tue Nov 11 2025
System image file is "flash:packages.conf"
Last reload reason: Reload Command

Technology Package License Information: 

------------------------------------------------------------------------------
Technology-package                                     Technology-package
Current                        Type                       Next reboot  
------------------------------------------------------------------------------
network-essentials       	Smart License                 	 network-essentials
AIR License Level: AIR DNA Essentials
Next reload AIR license Level: AIR DNA Essentials

Smart Licensing Status: Smart Licensing Using Policy

cisco C9200L-48P-4G (ARM64) processor with 519006K/3071K bytes of memory.
Processor board ID FOC2534US0Y
9 Virtual Ethernet interfaces
2048K bytes of non-volatile configuration memory.
2097152K bytes of physical memory.
819200K bytes of Crash Files at crashinfo-1:.
1941504K bytes of Flash at flash-1:.
819200K bytes of Crash Files at crashinfo-2:.

… (the rest is in the original file)
```

## image\_catalogue\_2026Q2.xlsx

[Open the file](inputs/image_catalogue_2026Q2.xlsx) · Excel workbook, 7 KB

**Sheet: Approved Q2-2026**

| Platform | Release | Image file | Size (bytes) | MD5 (cisco.com) | Approved | By | Server path |
|---|---|---|---|---|---|---|---|
| C9300, C9500 (all) | 17.12.05 | cat9k\_iosxe.17.12.05.SPA.bin | 1287416832 | 7eb6483943cb7aeca17b3009307a8db4 | 2026-05-22 | E. Medina | /images/approved/cat9k\_iosxe.17.12.05.SPA.bin |
| C9200L | 17.12.05 | cat9k\_lite\_iosxe.17.12.05.SPA.bin | 529268736 | c9b712bce7861f6718b205d9303caeba | 2026-05-22 | E. Medina | /images/approved/cat9k\_lite\_iosxe.17.12.05.SPA.bin |
| ISR4331 | 17.09.05a | isr4300-universalk9.17.09.05a.SPA.bin | 761528320 | 884c46f4f6473189e64a836a736f50ed | 2026-05-22 | E. Medina | /images/approved/isr4300-universalk9.17.09.05a.SPA.bin |
| WS-C2960X | 15.2(7)E10 | c2960x-universalk9-mz.152-7.E10.bin | 26296320 | a48598efe51e0edb6ba331791756707a | 2026-05-22 | E. Medina | /images/approved/c2960x-universalk9-mz.152-7.E10.bin |

**Sheet: Release history**

| Image file | Status | Notes | Size (bytes) | MD5 (cisco.com) |
|---|---|---|---|---|
| cat9k\_iosxe.17.12.05.SPA.bin | Approved | Activation CHG-2606-015 | 1287416832 | 7eb6483943cb7aeca17b3009307a8db4 |
| cat9k\_iosxe.17.12.04.SPA.bin | Withdrawn | Piloted Mar 2025, pulled after PoE fault on 9300 test stack. Not to be used. | 1284118528 | f588c91a5a0ee3afd13b45f718143b3f |
| cat9k\_iosxe.17.09.04a.SPA.bin | In service | Rolled out Feb 2024 | 1180213248 | cec8703236b3142ab6399012cb0f5359 |
| cat9k\_iosxe.17.06.05.SPA.bin | Superseded | May 2023 to Feb 2024 | 1098647552 | 4bd6066885e94ea5a0daf3c50e78b3ce |
| cat9k\_iosxe.16.12.08.SPA.bin | Superseded | Sep 2022 to May 2023 | 897581056 | c115f9ed61fda6c4a5365e269f28ad7b |
| cat9k\_lite\_iosxe.17.12.05.SPA.bin | Approved | Activation CHG-2606-015 | 529268736 | c9b712bce7861f6718b205d9303caeba |
| cat9k\_lite\_iosxe.17.12.04.SPA.bin | Withdrawn | Pulled with the cat9k build | 526385152 | a0afe0973f3716bde2dbcd066a330114 |
| cat9k\_lite\_iosxe.17.09.04a.SPA.bin | In service | Rolled out Feb 2024 | 471859200 | 04d8a89894212b81ceba280ead83c22c |
| cat9k\_lite\_iosxe.17.09.04.SPA.bin | Not deployed | Replaced by 17.09.04a before rollout | 471842816 | beb59cfbc81346b464614ddcf5cf6f9e |
| cat9k\_lite\_iosxe.17.06.05.SPA.bin | Superseded | May 2023 to Feb 2024 | 438304768 | e62872b4da15c0dd193fb0f696a5077e |
| isr4300-universalk9.17.09.05a.SPA.bin | Approved | Activation CHG-2606-015 | 761528320 | 884c46f4f6473189e64a836a736f50ed |
| isr4300-universalk9.17.06.05.SPA.bin | In service | Jun 2023 | 706215936 | 7773cea4fd95dbe83ad36bf306ebae26 |
| isr4300-universalk9.17.03.06.SPA.bin | Superseded | Nov 2022 to Jun 2023 | 668467200 | 601820c530fdeaf56412700c52e28073 |
| isr4300-universalk9.16.12.04.SPA.bin | Superseded | Feb 2021 to Nov 2022 | 520093696 | de91893f32312b5e4250511b60c64211 |
| c2960x-universalk9-mz.152-7.E10.bin | Approved | Activation CHG-2606-015 | 26296320 | a48598efe51e0edb6ba331791756707a |
| c2960x-universalk9-mz.152-7.E7.bin | In service | Mar 2024 | 25831424 | 58b626991938fecbaedebbcd4a02f3ca |
| c2960x-universalk9-mz.152-4.E10.bin | Superseded | Mar 2022 to Mar 2024 | 23881728 | 2b9e34b54f527a66901ee8778829e32a |
| c2960x-universalk9-mz.152-2.E9.bin | Superseded | Jul 2019 to Mar 2022 | 21968896 | ff984b8e4205ecdbb71c573e967e4477 |

## site\_circuits.xlsx

[Open the file](inputs/site_circuits.xlsx) · Excel workbook, 6 KB

**Sheet: Circuits**

| Site circuits and paths to COL-NMS-01 (10.20.5.12) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Round trip measured overnight from COL-NMS-01, week of 1 June 2026. MTU 1500 on LAN, 1400 over DMVPN. |   |   |   |   |   |   |   |   |
| Site | Address | Carrier / circuit ID | Service | Rate (Mb/s) | Round trip to NMS-01 (ms) | Loss | Overnight cap for bulk copies (Mb/s) | Why the cap |
| COL | Shop Rd, Columbia | LAN | 1/10 GbE campus | 1000 | 0.45 | 0% | none | NMS-01 is local |
| CAY | Frink St, Cayce | Spirit 41.L2XX.004417 | Metro Ethernet | 100 | 4 | 0% | 50 | WMS replication 23:00-03:00 |
| ORB | Magnolia St, Orangeburg | Segra 60.KEGS.118203 | Ethernet internet + DMVPN | 50 | 18 | &lt;0.1% | 20 | WMS replication, camera pull |
| FLO | W Lucas St, Florence | Segra 60.KEGS.120967 | Ethernet internet + DMVPN | 20 | 31 | &lt;0.1% | 8 | WMS replication, refrigeration telemetry |

## ticket\_export\_20260615.csv

[Open the file](inputs/ticket_export_20260615.csv) · CSV table, 3 KB

| Ticket | Opened | Status | Requester | Assigned | Device / area | Summary | Log |
|---|---|---|---|---|---|---|---|
| INC-20114 | 2025-09-09 | Closed | Austin Burns | Earl Medina | ORB-WAN-01 | Locked out after admin password change | Password recovery on console 9/9. Config copied back from startup, passwords reset, saved. Tunnel up. |
| INC-20377 | 2025-11-18 | Closed | Bradley Holmes | Austin Burns | COL-DOCK-01 | Label printers dropping at north dock | Bad patch cords, replaced 6. |
| INC-20402 | 2025-12-02 | Closed | Thuy Park | Austin Burns | COL-ACC-01 | Duplicate IPs in front office | Rogue mini-router under desk 14. Snooping, ARP inspection and source guard turned on for the office VLAN. |
| INC-20455 | 2026-01-08 | Closed | Winona Sanchez | Minh Garcia | Cameras | Camera 22 footage gap | NVR disk replaced. |
| INC-20519 | 2026-02-03 | Closed | Bradley Holmes | Minh Garcia | COL WMS | Handhelds slow on night shift | AP channel plan redone. |
| INC-20588 | 2026-03-16 | Closed | Austin Burns | Austin Burns | CAY-DIST-01 | Stack member 2 dead, power supply and fan fault | RMA unit racked 3/17. Came up on older code, stack upgraded it to match. Boot line for switch 2 put in from the RMA sheet. Saved. |
| INC-20603 | 2026-03-24 | Closed | Heather Khoury | Thuy Park | Conf room B | Display will not connect | Dongle replaced. |
| INC-20641 | 2026-04-07 | Closed | Bradley Holmes | Austin Burns | FLO-DOCK-01 | Port 31 err-disabled | BPDU guard tripped by a borrowed switch. Removed, port recovered. |
| REQ-20660 | 2026-04-14 | Closed | Ingrid Phillips | Minh Garcia | COL-NMS-01 | Confirm nightly config backup for insurance renewal | Nightly job pulls running-config from all 24 devices. Screenshots sent. |
| INC-20702 | 2026-05-04 | Closed | Anita Hughes | Austin Burns | ORB-FRZ-01 | Temp RTU 3 offline | Failed RTU, refrigeration replaced it. |
| INC-20788 | 2026-05-28 | Open | Thuy Park | Thuy Park | ORB-ACC-01 | Stack member 3 reloaded on its own 14:50 | Cisco SR 698412207. 5/28 trace archive taken to flash-3. 6/2 ABurns: copied up to NMS01, link sent to TAC. 6/9 TPark: no word back from TAC yet, chased. |
| INC-20795 | 2026-05-29 | Open | Anita Hughes | Austin Burns | CAY-FRZ-01 | NH3 panel comms alarm, compressor room | 5/29 ABurns: panel port stayed up, fault was on the panel side. Anita has asked about the switch logs, see her email. |
| INC-20823 | 2026-06-02 | Closed | Bradley Holmes | Austin Burns | COL-DOCK-02 | Dock PC 7 no network | Port was shut. Opened. |
| REQ-20840 | 2026-06-04 | Open | Earl Medina | Minh Garcia | UPS | Batteries overdue at Cayce and Florence | Quote in. Parts about 5 weeks. |
| REQ-20855 | 2026-06-09 | Open | Winona Sanchez | Minh Garcia | Cameras | Add two cameras at Orangeburg rail door | Waiting on mounts. |
| INC-20871 | 2026-06-11 | Open | Anita Hughes | Austin Burns | CAY-DIST-01 | Refrigeration contractor needs in to the Cayce PLCs | 6/11 ABurns: opened line 5 on ACL-REFRIG-IN for the contractor VPN pool. Left it in running only so it cannot outlive the job. Contractor finishes Fri 6/19, pull it then. |
| INC-20880 | 2026-06-12 | Open | Heather Khoury | Thuy Park | Email | Shared mailbox permissions | With Minh. |
| REQ-20884 | 2026-06-15 | Open | Earl Medina | Austin Burns | All network devices | Pull captures for CHG-2606-014 | Done 6/15, four files, one per site. |
