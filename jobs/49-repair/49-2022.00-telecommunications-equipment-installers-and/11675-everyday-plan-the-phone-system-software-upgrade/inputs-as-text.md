# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## COM-107\_MOP\_form.docx

[Open the file](inputs/COM-107_MOP_form.docx) · Word document, 39 KB

| **MOP no.**       |     | **Date prepared**      |     |
|-------------------|-----|------------------------|-----|
| **Title**         |     | **Prepared by**        |     |
| **System / site** |     | **Change review date** |     |
| **Window start**  |     | **Window end**         |     |

#### 1. Purpose and scope

*What is being changed, from what to what, and why.*

#### 2. Service impact

*What goes down, where, for how long, and what covers it.*

| **Service** | **Sites** | **Expected outage** | **When** | **Cover** |
|-------------|-----------|---------------------|----------|-----------|
|             |           |                     |          |           |
|             |           |                     |          |           |
|             |           |                     |          |           |

#### 3. People

*Who is where, and how to reach them during the window.*

| **Name** | **Role in this work** | **Location** | **Phone** |
|----------|-----------------------|--------------|-----------|
|          |                       |              |           |
|          |                       |              |           |
|          |                       |              |           |

#### 4. Software and files

*Exact file names. Checksum for each.*

| **File** | **Goes on** | **Size** | **SHA-256** | **Verified** |
|----------|-------------|----------|-------------|--------------|
|          |             |          |             |              |
|          |             |          |             |              |
|          |             |          |             |              |

#### 5. Work before the window

*Anything that must be finished before window start, with date done.*

| **\#** | **Work** | **When** | **By** | **Done** |
|--------|----------|----------|--------|----------|
|        |          |          |        |          |
|        |          |          |        |          |
|        |          |          |        |          |

#### 6. Go / no-go at window start

*Conditions that must be true to begin.*

#### 7. Procedure

*One action per line. Commands exactly as typed. Mark decision points and the last time to back out.*

| **Step** | **Start** | **Min** | **Node / by** | **Action and command** | **Expected result** | **Init** |
|----------|-----------|---------|---------------|------------------------|---------------------|----------|
|          |           |         |               |                        |                     |          |
|          |           |         |               |                        |                     |          |
|          |           |         |               |                        |                     |          |
|          |           |         |               |                        |                     |          |
|          |           |         |               |                        |                     |          |

#### 8. Tests

*Each test with the expected result. Write in what you got.*

| **\#** | **Test** | **Expected** | **Actual** | **Pass** |
|--------|----------|--------------|------------|----------|
|        |          |              |            |          |
|        |          |              |            |          |
|        |          |              |            |          |
|        |          |              |            |          |

#### 9. Back-out

*When to back out, who decides, how long it takes, and the steps.*

| **Step** | **Min** | **Node / by** | **Action and command** | **Expected result** |
|----------|---------|---------------|------------------------|---------------------|
|          |         |               |                        |                     |
|          |         |               |                        |                     |
|          |         |               |                        |                     |

#### 10. Notifications

*Before, during, after.*

| **Who** | **Number** | **When** | **What to say** |
|---------|------------|----------|-----------------|
|         |            |          |                 |
|         |            |          |                 |
|         |            |          |                 |

#### 11. After the window

*Follow-up work, records to update, open items.*

#### 12. Sign-off

|                           | **Name** | **Signature** | **Date** |
|---------------------------|----------|---------------|----------|
| Prepared by               |          |               |          |
| Communications Supervisor |          |               |          |
| System Operations         |          |               |          |
| Work completed            |          |               |          |

## NX-400\_Upgrade\_Guide\_Ch5.pdf

[Open the file](inputs/NX-400_Upgrade_Guide_Ch5.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
NX-400 Installation and Upgrade Guide   Doc 70-0400-08   Chapter 5
Page 1
NORVANE
Chapter 5
Upgrading a Redundant Pair
This chapter covers moving a redundant NX-400 pair, with its gateways and telephones, to a new major release.
The standby server is upgraded first while the active server carries calls. Calls are interrupted only at switchover.
5.1 Before you begin
1
Software support shows ACTIVE in show license.
2
The pair shows IN-SYNC and the database shows 0 errors.
3
Each server has at least 8 GB free on /var. Inactive packages can be removed with pkg remove
<package>; removal can be done any time and does not affect calls.
4
All files are on a staging server both nodes can reach, and their checksums match the release notes. pkg
verify <file> repeats the check on the node.
5
You have the full image of the release you are leaving. It is needed for back-out (5.8).
6
NTP shows synced on both nodes.
5.2 Order of work
1
Gateways, to a release supported by both the old and the new server.
2
Telephones, conference phones and adapters that are below the minimum for the new server, to a release
supported by both.
3
Server pair.
4
Feature modules (before switchover, so that they can be tested off line).
5
Telephones to their current release, once the new server release is accepted.
Anything below its minimum when the pair switches over will not register.
5.3 Back up
Lock configuration and back up both nodes. Copy the files off the servers.
NX-A> config lock
NX-A> backup full --to sftp://<host>/<path>/NX-A.nbk
NX-B> backup full --to sftp://<host>/<path>/NX-B.nbk
NX-A> backup verify <file>
Configuration changes, voicemail and call records made after the backup are lost if the pair is later restored from
it.

--- page 2 of 4 ---
NX-400 Installation and Upgrade Guide   Doc 70-0400-08   Chapter 5
Page 2
NORVANE
5.4 Split the pair and upgrade the standby
NX-A> pair split
NX-B> show pair                      (State: SPLIT, NX-B OFFLINE)
NX-B> pkg load <step release file>  (only if the path needs one)
NX-B> reload
NX-B> show version
NX-B> pkg load <target release file>
NX-B> reload
NX-B> show db convert                (wait for COMPLETE, 0 errors)
NX-B> show version
Splitting turns off automatic failover. NX-A carries all calls with no standby until the pair is rejoined. Re-enter any
settings listed in the release notes before going on.
5.5 Switchover
NX-B> pair takeover
NX-B> show endpoints summary
NX-B> show gateways
NX-B> show trunk 1
NX-B takes over registrations and trunks. Calls in progress are dropped. Telephones and gateways
re-register in groups over about 10 minutes, and until a telephone is back it cannot make or take calls, including
911. NX-A is left quiesced on the old release and is your fastest way back.
To place a test call as if from any registered telephone, and hear the result at your own:
NX-B> call test --from <ext> --to <number> --monitor <your ext>
5.6 Upgrade the second node
Do this only when the new release is accepted. The second node is loaded clean: its database is erased and
copied from the active node when it rejoins, so there is no step release and no conversion.
NX-A> pkg load <target release file> --clean
NX-A> reload
NX-A> show version
5.7 Rejoin
NX-B> pair join NX-A
NX-B> show pair                      (wait for IN-SYNC, Auto-failover: enabled)
NX-B> config unlock
Configuration, modules, licenses and time zone are copied to the joining node. Either node may remain active.
To hand the active role back, run pair takeover on the other node; registrations move as in 5.5.
5.8 Backing out
5.8.1 Before the second node is loaded. NX-A still holds the old release and database.
NX-A> pair takeover --force
NX-A> show endpoints summary
Service is back on the old release in about 15 minutes, including re-registration. Reload NX-B with the old full
image and rejoin it later.

--- page 3 of 4 ---
NX-400 Installation and Upgrade Guide   Doc 70-0400-08   Chapter 5
Page 3
NORVANE
5.8.2 After loading of the second node has begun. The old release must be put back on NX-A from the full
image and the backup.
NX-A> pkg load <old full image> --clean
NX-A> reload
NX-A> restore full --from sftp://<host>/<path>/NX-A.nbk
NX-A> pair takeover --force
Telephones already loaded with 6.x will not return to a 7.4 server.
5.9 Schedule Routing module
NX-B> pkg load mod-schedroute-2.1.0.npk
NX-B> license add <file>.lic
NX-B> module enable schedroute
NX-B> schedule import <file>.csv --check
NX-B> schedule import <file>.csv
NX-B> schedule enable all
NX-B> nightservice disable
Test without placing calls:
NX-B> route test <DID> "YYYY-MM-DD HH:MM"
The result is the schedule name, the priority of the row that matched, and the destination.
How rows are read. H rows list holidays. For each number, R rows are tried from the lowest Priority up and the
first match is used. Start is included and End is not: a row 07:30 to 17:00 matches 16:59 but not 17:00. Days use
M T W R F S U; ALL is every day, holidays included; HOL is any date on the holiday list. MTWRF rows also
match on a holiday unless a HOL row with a lower priority number comes first. StartDate and EndDate (MM-DD)
repeat every year and include both dates; blank means all year.
5.10 Gateways
NX-A> gateway load <site> <file>
NX-A> show gateways
The file is copied and flashed while the gateway is in service, then the gateway restarts. Calls through it are
dropped and it is out of service for about 5 minutes. Gateways that need two loads restart twice. Load no more
than one gateway at a time.
5.11 Telephones, conference phones and adapters
NX-A> endpoint load --list <file>.csv --at "YYYY-MM-DD HH:MM"
NX-A> show endpoint load
NX-A> endpoint restart <ext>
The list has one MAC and one firmware file per line. A server runs one list at a time, with no more than 25
devices in a list. Each device downloads its own copy. Find the time for a list from:
minutes = (total MB in list x 8) / (firmware allowance in Mbps x 60)  +  8
The 8 minutes covers flashing, restart and registration. Keep each list to one site. A device that is not registered
cannot be loaded this way. Plug it in on the bench or at the jack and load it by MAC once it registers. A device
that is below the minimum for the running server can only be loaded from the bench port: endpoint
bench-load <MAC> <file>, about 10 minutes each per load.

--- page 4 of 4 ---
NX-400 Installation and Upgrade Guide   Doc 70-0400-08   Chapter 5
Page 4
NORVANE
5.12 Time allowances
Work
Allow
Back up both nodes and copy off
20 min
Split pair
5 min
Load a step release (install and restart)
25 min
Load a major release on the first node (install and restart)
35 min, plus database conversion at 10 min per
GB
Schedule Routing: module, license, import, enable
15 min
Switchover and re-registration
10 min
Clean load of the second node
35 min
Rejoin and sync
8 min per GB of database
Gateway, each load
15 min, out of service 5 min
Back-out before second node is loaded (5.8.1)
15 min
Back-out after second node is loaded (5.8.2)
40 min reload, plus restore at 6 min per GB, plus
10 min re-registration
Test calls after either back-out
20 min
```

## Norvane\_NX\_R8.2.1\_Release\_Notes.pdf

[Open the file](inputs/Norvane_NX_R8.2.1_Release_Notes.pdf) · PDF, 9 KB

```
--- page 1 of 3 ---
Doc 70-0821-01 Rev C   July 2026
Page 1
NORVANE
NX-400 Release 8.2.1
Release Notes
For NX-400 communications servers, BG-series branch gateways, N-series telephones and A4 analog
adapters. Read with the NX-400 Installation and Upgrade Guide, Chapter 5.
1. About this release
Release 8.2.1 is the recommended release for all NX-400 hardware revisions B and C. Release 7.4 goes out of
software maintenance on 31 December 2026. 8.2.1 includes every correction in 8.2.0 and 8.1.x.
2. What is new
Feature
Description
Schedule Routing (optional
module)
Routes each incoming number by date, day and time of day, with holidays and seasonal
date ranges. Replaces Night Service. Separately licensed. Module mod-schedroute 2.1.0
is the version for 8.2.1.
Route test
Command line test that shows where a number would ring at any date and time, without
placing a call.
Signed telephone firmware
N4-series firmware 6.x is signed. Telephones need the 5.12 boot loader before they will
accept it.
TLS 1.3
For telephones on 6.x and gateways on 4.6.x.
Queue wallboard
Browser wallboard for up to 8 queues.
3. Upgrade paths
Running release
Path to 8.2.1
8.0.x, 8.1.x, 8.2.0
Direct
7.4.5, 7.4.6
Direct
7.4.0 to 7.4.4
Load 7.4.6, then 8.2.1
7.3.x and earlier
Load 7.4.6 by way of 7.4.0. See Upgrade Guide appendix B
The second server of a redundant pair may be loaded clean with 8.2.1 from any release. See Upgrade Guide
5.6.
4. Compatibility
"Minimum" is the oldest software that registers with an 8.2.1 server. "Current" is the software tested and
recommended with 8.2.1.
Equipment
Minimum
Current
Runs with 7.4 server?
Load path
BG-20, BG-60
4.6.0
4.6.2
Yes, 4.6.2 runs with 7.4.2 and
later
From 4.4.0 or later: direct. Below
4.4.0: 4.4.2, then 4.6.2
N410 HW rev B and
later
5.12.0
6.2.3
5.12.4: yes. 6.x: no
Below 5.12.0: 5.12.4, then 6.2.3
N410 HW rev A
5.12.0
5.12.4
Yes
5.12.4 is the last release for rev A.
See 4.1

--- page 2 of 3 ---
Doc 70-0821-01 Rev C   July 2026
Page 2
NORVANE
Equipment
Minimum
Current
Runs with 7.4 server?
Load path
N420, N450 (all revs)
5.12.0
6.2.3
5.12.4: yes. 6.x: no
Below 5.12.0: 5.12.4, then 6.2.3
N60C
3.2.0
3.4.1
Yes
Direct
A4
2.6.0
2.8.0
Yes
Direct
4.1 N410 hardware revision A. Revision A has 64 MB of flash and cannot hold 6.x. It registers with 8.2.1 on
5.12.4 and keeps all basic call functions. TLS 1.3 is not available. Norvane supports revision A on 5.12.4
through 31 March 2027.
4.2 Telephones on 6.x do not register with a 7.4 server. Do not load 6.x until the server pair is on 8.x and you
no longer expect to back out.
5. Known issues and workarounds
Number
Issue
What to do
NX-2291
Night Service stays enabled after an upgrade from
7.4.x and overrides Schedule Routing.
After the schedule is imported and enabled, run
nightservice disable. The Night Service table is
kept and can be re-enabled.
NX-2304
Trunk OPTIONS keepalive returns to the default of
60 s during database conversion.
Record the value before the upgrade. Re-enter it with
trunk <n> set keepalive <s> before
switchover.
NX-2317
N450 side-panel labels are blank after first start on
6.2.3.
Restart the telephone a second time. Allow 4 minutes.
NX-2326
Server time zone is set to UTC during database
conversion. Clock is correct but Schedule Routing
evaluates in UTC.
set timezone America/Chicago (or local zone)
before enabling schedules. Confirm with show clock.
NX-2333
Wallboard shows queue names longer than 24
characters cut off.
Cosmetic. Corrected in 8.2.2.
NX-2340
LDAP directory import stops at 5,000 entries.
Split the import by organizational unit.
NX-2352
Call detail export writes the header row twice when
scheduled hourly.
Use a daily export.
6. Corrected in 8.2.1
Number
Correction
NX-2188
One-way audio after transfer from a queue to a BG-20 station.
NX-2207
Schedule Routing: date ranges that end on the 31st now include the last day.
NX-2219
Standby server could report IN-SYNC before voicemail files finished copying.
NX-2244
A4 port 2 ring voltage low on long loops (A4 firmware 2.8.0).
NX-2260
BG-60 memory growth with more than 40 trunk channels (gateway 4.6.2).

--- page 3 of 3 ---
Doc 70-0821-01 Rev C   July 2026
Page 3
NORVANE
7. Files and checksums (SHA-256)
File
Size
SHA-256
nx400-7.4.6-u.npk
1.42 GB
7a113d08092730a7a19f83c557755ca81b8673707cc4431c1e7c03df7f2294cf
nx400-8.2.1-u.npk
2.06 GB
51bde48bbe27dc46f35894f660bad070cbd56b4d7a5929d7efcbf719bf037c0c
nx400-7.4.2-full.npk
1.38 GB
69f0ebac3698713f1de3a631cbf809fe3b2cb115e7916aa907be348d15381a47
mod-schedroute-2.1.0.npk
38 MB
d5f4c9e197ad482edaa14ec037f950477e8440662e0cc83e43ab0b9d4f74811b
bg-4.4.2.bin
71 MB
f260d9642db3f24b10e3f3d4994c0ca4973ccd03f1af05440a745ecd24fd5c81
bg-4.6.2.bin
84 MB
3d8fcf112eab15cbf119a729d1fc4b135115b07e0815eded4006952d03dd9c14
n4-5.12.4.fw
48 MB
40dc4285a951185b429da0b57d8f9066d7b6b6f260ebe5c0d1bd26441ce038bb
n4-6.2.3.fw
62 MB
a69ba1478b6776d51d98e3c8405d2bea298b9f0566d239e44da8c9bbd8e54135
n60c-3.4.1.fw
55 MB
f53be80df6113e833167a6f02809120d95dc32844d44fcdabdc6fa0a52a8bbff
a4-2.8.0.fw
22 MB
92038fb94b0e73601a036b50ca62d2b3594ffb11d42b9a7063f2b3393636de33
```

## comm\_site\_info.xlsx

[Open the file](inputs/comm_site_info.xlsx) · Excel workbook, 11 KB

**Sheet: Sites**

| Communications site sheet - KP - rev 8/7/2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Site | Location | Address | Office hours | Link back to HQ | Firmware allowance (Mbps) | Comm equipment | Notes for after-hours work |
| GI-HQ | Grand Island headquarters | 2140 N Webb Frontage Rd, Grand Island | M-F 07:30-17:00 | LAN | 100 | NX-A, BG-60, 2 ATAs. Telecom Room 118, rack 2 | Cleaners out by 19:00. Nothing booked in Board Room weeks of 8/17 or 8/24. |
| GI-OPS | Grand Island Operations Center | 5075 W Stolley Park Spur, Grand Island | Crews M-F 07:00-16:30; Control Center 24x7 | District fiber, 1 Gbps | 100 | NX-B, 3 ATAs. Comm Room B12, rack 1 | Control Center: never more than one console (Pos 1-4) down at a time, and leave them alone 17:45-18:30 and 05:45-06:30 for shift change. Call the shift operator first. Load Mgmt Desk staffed until 22:00 through 9/15 - clear it with the shift operator too. |
| CC | Central City area office | 1612 16th Ave, Central City | M-F 08:00-16:30 | Leased fiber | 10 | BG-20, 1 ATA | Co-hosted irrigator meeting Thu 8/20, community room in use until 21:30. No phone work there that night. |
| DON | Doniphan area office | 310 W Plum St, Doniphan | M-F 08:00-12:00, 13:00-16:30 | Leased fiber | 10 | BG-20, 1 ATA |   |
| STP | St. Paul area office | 820 Howard Ave, St. Paul | M-F 08:00-12:00, 13:00-16:30 | District microwave | 6 | BG-20, 1 ATA | BG-20 replaced May 2026 after lightning. |
| RAV | Ravenna area office | 415 Grand Ave, Ravenna | M-F 08:00-12:00, 13:00-16:30 | District microwave | 4 | BG-20, 1 ATA | RAV Crew Room 2 jack damaged 7/21, phone is in the comm closet. |
| LC | Loup City area office | 245 S 8th St, Loup City | M/W/F 08:00-12:00, 13:00-16:30 | Leased wireless | 3 | BG-20, 1 ATA | Load control crews working out of the office until 20:00 every weeknight through 8/31. Start after 20:00. |

**Sheet: Critical lines**

| Line | Number / ext | Rides on | Who to tell before it goes down | Notes |
|---|---|---|---|---|
| Outage line | 308-555-0111 | BG-60 trunk 1 | Control Center shift operator 308-555-0177 | Carrier (Middle Platte) can forward 0111 to the Control Center copper line 308-555-0177. Ask for it 30 min ahead; they take it off the same way. |
| All outside trunks | Trunk 1, 46 ch | BG-60 GI-HQ | Control Center, Middle Platte NOC | BG-60 gets touched only in the Saturday window, not on a weeknight. Per R Guerrero 8/6. |
| Control Center copper line | 308-555-0177 | Direct from carrier, not on NX | - | Stays up no matter what we do to the NX. |
| Elevator phone, HQ | ATA HQ-1 port 1 | GI-HQ A4 | O Khoury (Safety) | Elevator out of service sign while the ATA is down. Test call to the elevator monitoring desk after. |
| Fire panel dialer, OPS | ATA OPS-1 port 1 | GI-OPS A4 | Cornhusker Alarm Central 308-555-0186, acct 40-2217 | Put account on test before, take off test after. Signal test from panel. |
| SCADA dial backup | ATA OPS-1 port 2 | GI-OPS A4 | Control Center shift operator | Backup only, primary is fiber. |
| Gate phones, OPS | ATA OPS-2 ports 1-2 | GI-OPS A4 | Control Center shift operator | Main gate stays on badge reader. |
| Overhead page / fax, OPS | ATA OPS-3 | GI-OPS A4 | - | Already on current load. |
| Fire panel dialer, CC | ATA CC-1 port 1 | CC A4 | Cornhusker Alarm Central 308-555-0186, acct 40-2231 | Same as OPS. |
| 911 | all sites | BG-60 trunk 1 | County non-emergency number, see Contacts | 933 from any phone reads back the number and address the carrier has on file. Live 911 test: one call from HQ, arranged with Hall County first. |

**Sheet: Contacts**

| Name | Role | Phone | Saturday window | Notes |
|---|---|---|---|---|
| Kenneth Payne | Communications Supervisor | 308-555-0121 | On call | Approves MOPs. Back-out call after midnight: you make it, then call him. |
| Billy Hudson | Communications Technician | 308-555-0122 | On site, OPS comm room (NX-B) | Second set of hands |
| Russell Guerrero | System Operations Manager | 308-555-0115 | On call | Owns the Control Center; approved the window |
| Control Center shift operator | 24x7 | 308-555-0177 | On shift | Copper line, works when NX is down |
| Lauren Novak | IT Network Administrator | 308-555-0124 | On call | stage01, network, NTP |
| Kayla Hanson | Customer Service Manager | 308-555-0103 | Sunday 08:00 by phone | Owns the routing schedule |
| Laura Rivera | Customer Service Lead | 308-555-0104 | - | Monday morning check calls 8/24 07:15 |
| Olga Khoury | Safety Coordinator | 308-555-0128 | - | Elevator, fire panels |
| Roger Jordan | Line Superintendent | 308-555-0118 | - | Storm callout: can scrub the window up to 21:00 that day |
| Scott Hunter | Doniphan Area Manager | 308-555-0320 | - | Has keys for CC, DON, STP |
| Norvane Technical Support | 24x7 | 800-555-0142 | Case opened ahead | Contract NSC-40771. Pre-open a case 3 business days ahead for weekend work. |
| Middle Platte Telephone NOC | Carrier | 308-555-0190 | 24x7 | Trunk MPT-SIP-1 |
| Hall County 911 (non-emergency) | GI-HQ, GI-OPS, DON | 308-555-0161 | 24x7 |   |
| Merrick County 911 (non-emergency) | CC | 308-555-0162 | 24x7 |   |
| Howard County 911 (non-emergency) | STP | 308-555-0163 | 24x7 |   |
| Buffalo County 911 (non-emergency) | RAV | 308-555-0164 | 24x7 |   |
| Sherman County 911 (non-emergency) | LC | 308-555-0165 | 24x7 |   |

**Sheet: Destinations**

| Ext | What it is | Where it rings |
|---|---|---|
| 6100 | Customer Service queue | CSR 1-9, L Rivera |
| 6110 | Outage queue | CSR 1-9 |
| 6130 | Engineering new service | Engineering 1-3 |
| 6200 | Control Center | Pos 1-4, all ring |
| 6250 | Load Mgmt desk | Load Mgmt Desk |
| 6310 | Central City counter | 3101, 3102 |
| 6320 | Doniphan counter | 3201 |
| 6330 | St. Paul counter | 3301 |
| 6340 | Ravenna counter | 3401 |
| 6350 | Loup City counter | 3501 |
| 6900 | After-hours menu | Auto attendant |
| 6990 | Irrigation voicemail | Mailbox |
| 6991 | New service voicemail | Mailbox |

## endpoint\_inventory\_2026-08-10.csv

[Open the file](inputs/endpoint_inventory_2026-08-10.csv) · CSV table, 17 KB

| Extension | DisplayName | Site | Location | Model | HWRev | MAC | IPAddress | Firmware | Status | LastRegistered |
|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | Reception | GI-HQ | Lobby | N450 | B | 7C:4E:56:1A:EC:06 | 10.20.10.21 | 5.12.4 | Registered | 2026-08-10 05:30 |
| 1002 | CSR 1 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:1B:A1:7D | 10.20.10.22 | 5.10.2 | Registered | 2026-08-10 06:46 |
| 1003 | CSR 2 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:1A:0A:59 | 10.20.10.23 | 5.8.1 | Registered | 2026-08-10 06:09 |
| 1004 | CSR 3 | GI-HQ | Customer Service | N420 | C | 7C:4E:56:1B:02:21 | 10.20.10.24 | 5.10.2 | Registered | 2026-08-10 06:22 |
| 1005 | CSR 4 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:23:00:17 | 10.20.10.25 | 5.8.1 | Registered | 2026-08-10 06:01 |
| 1006 | CSR 5 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:1B:86:57 | 10.20.10.26 | 5.8.1 | Registered | 2026-08-10 06:47 |
| 1007 | CSR 6 | GI-HQ | Customer Service | N420 | C | 7C:4E:56:23:8F:BF | 10.20.10.27 | 5.10.2 | Registered | 2026-08-10 05:38 |
| 1008 | CSR 7 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:31:A2:C6 | 10.20.10.28 | 5.8.1 | Registered | 2026-08-10 06:58 |
| 1009 | CSR 8 | GI-HQ | Customer Service | N420 | B | 7C:4E:56:1A:8C:79 | 10.20.10.29 | 5.8.1 | Registered | 2026-08-10 05:19 |
| 1010 | CSR 9 | GI-HQ | Customer Service | N420 | C | 7C:4E:56:2C:82:E8 | 10.20.10.30 | 5.10.2 | Registered | 2026-08-10 06:48 |
| 1011 | K Hanson | GI-HQ | Customer Service | N450 | B | 7C:4E:56:31:0B:20 | 10.20.10.31 | 5.10.2 | Registered | 2026-08-10 05:47 |
| 1012 | L Rivera | GI-HQ | Customer Service | N420 | C | 7C:4E:56:1A:74:78 | 10.20.10.32 | 5.8.1 | Registered | 2026-08-10 06:04 |
| 1013 | Drive-up Window | GI-HQ | Customer Service | N410 | A | 7C:4E:56:31:C6:AD | 10.20.10.33 | 5.10.2 | Registered | 2026-08-10 06:03 |
| 1014 | Billing 1 | GI-HQ | Billing | N420 | B | 7C:4E:56:31:2D:A6 | 10.20.10.34 | 5.12.4 | Registered | 2026-08-10 05:13 |
| 1015 | Billing 2 | GI-HQ | Billing | N420 | C | 7C:4E:56:31:45:C2 | 10.20.10.35 | 5.12.4 | Registered | 2026-08-10 05:00 |
| 1016 | Billing 3 | GI-HQ | Billing | N420 | B | 7C:4E:56:23:02:F2 | 10.20.10.36 | 5.8.1 | Registered | 2026-08-10 05:23 |
| 1017 | Billing 4 | GI-HQ | Billing | N420 | C | 7C:4E:56:23:05:6D | 10.20.10.37 | 5.8.1 | Registered | 2026-08-10 05:50 |
| 1018 | Billing 5 | GI-HQ | Billing | N420 | B | 7C:4E:56:1A:06:AF | 10.20.10.38 | 5.12.4 | Registered | 2026-08-10 05:35 |
| 1019 | Accounting 1 | GI-HQ | Accounting | N420 | B | 7C:4E:56:1B:24:81 | 10.20.10.39 | 5.10.2 | Registered | 2026-08-10 05:04 |
| 1020 | Accounting 2 | GI-HQ | Accounting | N420 | B | 7C:4E:56:1B:C2:2D | 10.20.10.40 | 5.10.2 | Registered | 2026-08-10 05:37 |
| 1021 | Accounting 3 | GI-HQ | Accounting | N420 | B | 7C:4E:56:23:E2:0C | 10.20.10.41 | 5.8.1 | Registered | 2026-08-10 05:43 |
| 1022 | Accounting 4 | GI-HQ | Accounting | N420 | B | 7C:4E:56:2C:6C:BD | 10.20.10.42 | 5.12.4 | Registered | 2026-08-10 06:59 |
| 1023 | Accounting 5 | GI-HQ | Accounting | N420 | B | 7C:4E:56:23:8E:61 | 10.20.10.43 | 5.12.4 | Registered | 2026-08-10 06:09 |
| 1024 | Engineering 1 | GI-HQ | Engineering 2nd Fl | N420 | C | 7C:4E:56:1A:60:2B | 10.20.10.44 | 5.12.4 | Registered | 2026-08-10 06:54 |
| 1025 | Engineering 2 | GI-HQ | Engineering 2nd Fl | N420 | B | 7C:4E:56:31:F7:0B | 10.20.10.45 | 5.8.1 | Registered | 2026-08-10 05:52 |
| 1026 | Engineering 3 | GI-HQ | Engineering 2nd Fl | N420 | C | 7C:4E:56:1A:4D:AB | 10.20.10.46 | 5.8.1 | Registered | 2026-08-10 06:52 |
| 1027 | Engineering 4 | GI-HQ | Engineering 2nd Fl | N420 | B | 7C:4E:56:23:8D:C2 | 10.20.10.47 | 5.10.2 | Registered | 2026-08-10 05:36 |
| 1028 | Engineering 5 | GI-HQ | Engineering 2nd Fl | N420 | C | 7C:4E:56:31:2F:0A | 10.20.10.48 | 5.12.4 | Registered | 2026-08-10 05:00 |
| 1029 | Engineering 6 | GI-HQ | Engineering 2nd Fl | N420 | B | 7C:4E:56:31:E6:C5 | 10.20.10.49 | 5.10.2 | Registered | 2026-08-10 06:41 |
| 1030 | Engineering 7 | GI-HQ | Engineering 2nd Fl | N420 | C | 7C:4E:56:31:76:6D | 10.20.10.50 | 5.8.1 | Registered | 2026-08-10 06:56 |
| 1031 | Mapping/GIS | GI-HQ | Engineering 2nd Fl | N420 | B | 7C:4E:56:23:8F:87 | 10.20.10.51 | 5.10.2 | Registered | 2026-08-10 05:55 |
| 1032 | Staking Desk 1 | GI-HQ | Engineering 2nd Fl | N410 | B | 7C:4E:56:2C:3E:B8 | 10.20.10.52 | 5.10.2 | Registered | 2026-08-10 06:09 |
| 1033 | Staking Desk 2 | GI-HQ | Engineering 2nd Fl | N410 | A | 7C:4E:56:2C:D0:DA | 10.20.10.53 | 5.10.2 | Registered | 2026-08-10 05:07 |
| 1034 | General Manager | GI-HQ | Admin | N450 | B | 7C:4E:56:2C:11:8E | 10.20.10.54 | 5.12.4 | Registered | 2026-08-10 06:44 |
| 1035 | Admin Asst | GI-HQ | Admin | N450 | C | 7C:4E:56:1A:37:00 | 10.20.10.55 | 5.8.1 | Registered | 2026-08-10 06:12 |
| 1036 | HR | GI-HQ | Admin | N420 | C | 7C:4E:56:31:D4:7E | 10.20.10.56 | 5.8.1 | Registered | 2026-08-10 05:02 |
| 1037 | Board Room Wall | GI-HQ | Board Room | N410 | A | 7C:4E:56:1A:82:11 | 10.20.10.57 | 5.12.4 | Registered | 2026-08-10 05:16 |
| 1038 | L Novak | GI-HQ | IT | N450 | C | 7C:4E:56:1B:E5:4A | 10.20.10.58 | 5.8.1 | Registered | 2026-08-10 06:55 |
| 1039 | IT Bench | GI-HQ | IT | N410 | C | 7C:4E:56:1B:25:09 | 10.20.10.59 | 5.10.2 | Registered | 2026-08-10 05:58 |
| 1040 | Server Room Wall | GI-HQ | Server Room | N410 | B | 7C:4E:56:1B:4D:4B | 10.20.10.60 | 5.10.2 | Registered | 2026-08-10 05:57 |
| 1041 | Telecom Rm Wall | GI-HQ | Telecom Room | N410 | A | 7C:4E:56:2C:05:A0 | 10.20.10.61 | 5.8.1 | Registered | 2026-08-10 06:19 |
| 1042 | Mail Room | GI-HQ | 1st Fl | N410 | B | 7C:4E:56:31:0E:56 | 10.20.10.62 | 5.8.1 | Registered | 2026-08-10 05:26 |
| 1043 | Break Room 1 | GI-HQ | 1st Fl | N410 | B | 7C:4E:56:1A:DB:B0 | 10.20.10.63 | 5.12.4 | Registered | 2026-08-10 05:49 |
| 1044 | Break Room 2 | GI-HQ | 2nd Fl | N410 | C | 7C:4E:56:31:00:9B | 10.20.10.64 | 5.8.1 | Registered | 2026-08-10 05:49 |
| 1045 | Copy Room | GI-HQ | 2nd Fl | N410 | B | 7C:4E:56:31:D5:0B | 10.20.10.65 | 5.10.2 | Registered | 2026-08-10 06:27 |
| 1046 | Hall Phone E | GI-HQ | 1st Fl | N410 | A | 7C:4E:56:1B:97:D4 | 10.20.10.66 | 5.12.4 | Registered | 2026-08-10 06:54 |
| 1047 | Hall Phone W | GI-HQ | 1st Fl | N410 | B | 7C:4E:56:2C:E3:3D | 10.20.10.67 | 5.10.2 | Registered | 2026-08-10 05:31 |
| 1048 | Interview Rm | GI-HQ | 1st Fl | N410 | C | 7C:4E:56:1B:8B:E6 | 10.20.10.68 | 5.8.1 | Registered | 2026-08-10 06:40 |
| 1049 | Safety Office | GI-HQ | 1st Fl | N420 | C | 7C:4E:56:23:58:62 | 10.20.10.69 | 5.10.2 | Registered | 2026-08-10 06:18 |
| 1050 | O Khoury | GI-HQ | Safety | N420 | B | 7C:4E:56:1A:9E:BE | 10.20.10.70 | 5.12.4 | Registered | 2026-08-10 06:17 |
| 1051 | Energy Services 1 | GI-HQ | 1st Fl | N410 | C | 7C:4E:56:31:CE:4D | 10.20.10.71 | 5.8.1 | Registered | 2026-08-10 05:31 |
| 1052 | Energy Services 2 | GI-HQ | 1st Fl | N410 | C | 7C:4E:56:1B:26:BD | 10.20.10.72 | 5.8.1 | Registered | 2026-08-10 06:01 |
| 1053 | Energy Services 3 | GI-HQ | 1st Fl | N410 | B | 7C:4E:56:23:E8:AE | 10.20.10.73 | 5.8.1 | Registered | 2026-08-10 05:45 |
| 1054 | Records | GI-HQ | Basement | N410 | B | 7C:4E:56:1B:E8:C9 | 10.20.10.74 | 5.8.1 | Registered | 2026-08-10 05:02 |
| 1055 | Basement Mech | GI-HQ | Basement | N410 | B | 7C:4E:56:1A:8B:21 | 10.20.10.75 | 5.8.1 | Registered | 2026-08-10 05:05 |
| 1056 | Hotel Desk 1 | GI-HQ | 2nd Fl | N410 | C | 7C:4E:56:31:B6:64 | 10.20.10.76 | 5.8.1 | Registered | 2026-08-10 06:45 |
| 1057 | Hotel Desk 2 | GI-HQ | 2nd Fl | N410 | C | 7C:4E:56:1B:23:53 | 10.20.10.77 | 5.12.4 | Registered | 2026-08-10 06:47 |
| 1058 | Temp Desk | GI-HQ | 2nd Fl | N410 | B | 7C:4E:56:23:21:6B | 10.20.10.78 | 5.8.1 | Unregistered | 2026-03-17 08:22 |
| 1059 | Board Room Conf | GI-HQ | Board Room | N60C | A | 7C:4E:56:31:B8:C6 | 10.20.10.79 | 3.0.5 | Registered | 2026-08-10 06:09 |

… (102 more rows in the original file)

## nx\_status\_2026-08-10.txt

[Open the file](inputs/nx_status_2026-08-10.txt) · text, 5 KB

```
session log  comm-ws2  Mon 2026-08-10  14:02 CDT
==================================================================

NX-A> show clock
  Mon Aug 10 2026 14:02:18 CDT   timezone America/Chicago   ntp 10.20.1.5 synced

NX-A> show version
  Node        Role      Model    HW   Serial        Release   Uptime
  NX-A        ACTIVE    NX-400   C    NX4C-118207   7.4.2     183d 04h
  NX-B        STANDBY   NX-400   C    NX4C-118214   7.4.2     183d 03h

NX-A> show pair
  State: IN-SYNC     Last full sync: 2026-08-10 02:00     Link: 10.20.1.11 <-> 10.20.2.11
  Auto-failover: enabled

NX-A> show db
  Config + CDR database   2.0 GB     Last check 2026-08-09 03:15   0 errors

NX-A> show disk
  Mount      Size      Used      Free
  /          20.0 GB    8.8 GB   11.2 GB
  /var       32.0 GB   25.9 GB    6.1 GB

NX-A> show pkg
  Package                State      Size     Installed
  nx400-7.4.2            ACTIVE     2.0 GB   2025-02-08
  nx400-7.3.1            inactive   1.9 GB   2024-01-20
  nx400-7.2.0            inactive   1.8 GB   2022-10-15

NX-B> show disk
  Mount      Size      Used      Free
  /          20.0 GB    8.7 GB   11.3 GB
  /var       32.0 GB   25.6 GB    6.4 GB

NX-B> show pkg
  Package                State      Size     Installed
  nx400-7.4.2            ACTIVE     2.0 GB   2025-02-08
  nx400-7.3.1            inactive   1.9 GB   2024-01-20
  nx400-7.2.0            inactive   1.8 GB   2022-10-15

NX-A> show license
  Customer          Prairie Bend Public Power District      Contract NSC-40771
  Software support  ACTIVE through 2027-02-28  (major releases included)
  Endpoints         200 licensed / 155 assigned
  Queues            YES
  Schedule Routing  NOT INSTALLED

NX-A> show trunk 1
  Name              MPT-SIP-1  (Middle Platte Telephone)     via BG-60 GI-HQ
  State             UP      Channels 46      In use 5
  Codec             G.711u
  OPTIONS keepalive 30 s        (carrier drops trunk after 45 s without one)
  Caller ID out     3085550100
  911 caller ID     per site table

NX-A> show nightservice
  Night Service: ENABLED    Mode AUTO    Mon-Fri 17:00-07:30, Sat-Sun all day
  DID          Day    Description            Night destination (all): 6900 after-hours menu
  3085550111   6110   Outage
  3085550100   6100   Main
  3085550125   6250   Irrigation / load mgmt
  3085550130   6130   New service
  3085550310   6310   Central City
  3085550320   6320   Doniphan
  3085550330   6330   St. Paul
  3085550340   6340   Ravenna
  3085550350   6350   Loup City

NX-A> show gateways
  Site     Model   Serial         Software   State   Last restart
  GI-HQ    BG-60   BG6-004418     4.5.1      UP      2026-02-08
  CC       BG-20   BG2-020933     4.5.1      UP      2026-02-08
  DON      BG-20   BG2-020935     4.5.1      UP      2026-02-08
  STP      BG-20   BG2-031276     4.6.2      UP      2026-05-19
  RAV      BG-20   BG2-020938     4.5.1      UP      2026-04-27
  LC       BG-20   BG2-017702     4.3.0      UP      2026-06-30

NX-A> show endpoints summary
  Model  Firmware  Registered  Unregistered
  A4     2.4.1             7             0
  A4     2.8.0             3             0
  N410   5.8.1            21             3
  N410   5.10.2           29             1
  N410   5.12.4           12             0
  N420   5.8.1            27             0
  N420   5.10.2           21             0
  N420   5.12.4           13             0
  N450   5.8.1             3             0
  N450   5.10.2            5             0
  N450   5.12.4            3             0
  N60C   3.0.5             4             0
  N60C   3.2.2             2             0
  N60C   3.4.1             1             0
  TOTAL                  151             4

------------------------------------------------------------------
stage01:/srv/norvane  (LN copied these over Fri 8/7, reachable from both nodes)

$ ls -lh ; sha256sum *
   1.42 GB  nx400-7.4.6-u.npk
   2.06 GB  nx400-8.2.1-u.npk
   1.38 GB  nx400-7.4.2-full.npk
     38 MB  mod-schedroute-2.1.0.npk
     71 MB  bg-4.4.2.bin
     84 MB  bg-4.6.2.bin
     48 MB  n4-5.12.4.fw
     62 MB  n4-6.2.3.fw
     55 MB  n60c-3.4.1.fw
     22 MB  a4-2.8.0.fw
     2 KB  PBPPD-SR-40771.lic      (Schedule Routing, host IDs NX4C-118207 + NX4C-118214)

7a113d08092730a7a19f83c557755ca81b8673707cc4431c1e7c03df7f2294cf  nx400-7.4.6-u.npk
51bde48bbe27dc46f35894f660bad070cbd56b4d7a5929d7efcbf719bf037c0c  nx400-8.2.1-u.npk
69f0ebac3698713f1de3a631cbf809fe3b2cb115e7916aa907be348d15381a47  nx400-7.4.2-full.npk
d5f4c9e197ad482edaa14ec037f950477e8440662e0cc83e43ab0b9d4f74811b  mod-schedroute-2.1.0.npk
f260d9642db3f24b10e3f3d4994c0ca4973ccd03f1af05440a745ecd24fd5c81  bg-4.4.2.bin
3d8fcf112eab15cbf119a729d1fc4b135115b07e0815eded4006952d03dd9c14  bg-4.6.2.bin
40dc4285a951185b429da0b57d8f9066d7b6b6f260ebe5c0d1bd26441ce038bb  n4-5.12.4.fw
a69ba1478b6776d51d98e3c8405d2bea298b9f0566d239e44da8c9bbd8e54135  n4-6.2.3.fw
f53be80df6113e833167a6f02809120d95dc32844d44fcdabdc6fa0a52a8bbff  n60c-3.4.1.fw
92038fb94b0e73601a036b50ca62d2b3594ffb11d42b9a7063f2b3393636de33  a4-2.8.0.fw
```

## schedule\_routes.csv

[Open the file](inputs/schedule_routes.csv) · CSV table, 3 KB

| Type | Schedule | DID | Priority | StartDate | EndDate | Days | Start | End | Destination | Description |
|---|---|---|---|---|---|---|---|---|---|---|
| H | DISTRICT |   |   | 2026-09-07 | 2026-09-07 |   |   |   |   | Labor Day |
| H | DISTRICT |   |   | 2026-11-11 | 2026-11-11 |   |   |   |   | Veterans Day |
| H | DISTRICT |   |   | 2026-11-26 | 2026-11-26 |   |   |   |   | Thanksgiving |
| H | DISTRICT |   |   | 2026-11-27 | 2026-11-27 |   |   |   |   | Day after Thanksgiving |
| H | DISTRICT |   |   | 2026-12-24 | 2026-12-24 |   |   |   |   | Christmas Eve |
| H | DISTRICT |   |   | 2026-12-25 | 2026-12-25 |   |   |   |   | Christmas |
| H | DISTRICT |   |   | 2027-01-01 | 2027-01-01 |   |   |   |   | New Year |
| R | OUTAGE | 3085550111 | 10 |   |   | HOL | 00:00 | 24:00 | 6200 | Holiday - Control Center direct |
| R | OUTAGE | 3085550111 | 20 |   |   | MTWRF | 07:30 | 17:00 | 6110 | Outage queue (Customer Service) |
| R | OUTAGE | 3085550111 | 90 |   |   | ALL | 00:00 | 24:00 | 6200 | After hours - Control Center direct |
| R | MAIN | 3085550100 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | MAIN | 3085550100 | 20 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Customer Service queue |
| R | MAIN | 3085550100 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
| R | IRRIG | 3085550125 | 20 | 06-01 | 09-15 | ALL | 06:00 | 22:00 | 6250 | Load Mgmt desk - irrigation season |
| R | IRRIG | 3085550125 | 90 |   |   | ALL | 00:00 | 24:00 | 6990 | Irrigation voicemail |
| R | NEWSVC | 3085550130 | 10 |   |   | HOL | 00:00 | 24:00 | 6991 | New service voicemail |
| R | NEWSVC | 3085550130 | 20 |   |   | MTWRF | 08:00 | 16:30 | 6130 | Engineering new service |
| R | NEWSVC | 3085550130 | 90 |   |   | ALL | 00:00 | 24:00 | 6991 | New service voicemail |
| R | CC | 3085550310 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | CC | 3085550310 | 20 |   |   | MTWRF | 08:00 | 16:30 | 6310 | Central City counter (open thru lunch) |
| R | CC | 3085550310 | 30 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Counter closed - HQ Customer Service |
| R | CC | 3085550310 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
| R | DON | 3085550320 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | DON | 3085550320 | 20 |   |   | MTWRF | 08:00 | 12:00 | 6320 | Doniphan counter AM |
| R | DON | 3085550320 | 21 |   |   | MTWRF | 13:00 | 16:30 | 6320 | Doniphan counter PM |
| R | DON | 3085550320 | 30 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Counter closed - HQ Customer Service |
| R | DON | 3085550320 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
| R | STP | 3085550330 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | STP | 3085550330 | 20 |   |   | MTWRF | 08:00 | 12:00 | 6330 | St. Paul counter AM |
| R | STP | 3085550330 | 21 |   |   | MTWRF | 13:00 | 16:30 | 6330 | St. Paul counter PM |
| R | STP | 3085550330 | 30 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Counter closed - HQ Customer Service |
| R | STP | 3085550330 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
| R | RAV | 3085550340 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | RAV | 3085550340 | 20 |   |   | MTWRF | 08:00 | 12:00 | 6340 | Ravenna counter AM |
| R | RAV | 3085550340 | 21 |   |   | MTWRF | 13:00 | 16:30 | 6340 | Ravenna counter PM |
| R | RAV | 3085550340 | 30 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Counter closed - HQ Customer Service |
| R | RAV | 3085550340 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
| R | LC | 3085550350 | 10 |   |   | HOL | 00:00 | 24:00 | 6900 | Holiday - after-hours menu |
| R | LC | 3085550350 | 20 |   |   | MWF | 08:00 | 12:00 | 6350 | Loup City counter AM |
| R | LC | 3085550350 | 21 |   |   | MWF | 13:00 | 16:30 | 6350 | Loup City counter PM |
| R | LC | 3085550350 | 30 |   |   | MTWRF | 07:30 | 17:00 | 6100 | Counter closed - HQ Customer Service |
| R | LC | 3085550350 | 90 |   |   | ALL | 00:00 | 24:00 | 6900 | After-hours menu |
