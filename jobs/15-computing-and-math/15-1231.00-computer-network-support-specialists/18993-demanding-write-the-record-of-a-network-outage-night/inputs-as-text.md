# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2026-0147.pdf

[Open the file](inputs/CHG-2026-0147.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
IT-F-07 rev 6   CHG-2026-0147   printed 8/12/2026 15:02
Page 1
Berryessa Circuit Works, Inc.
Change Record CHG-2026-0147
Title
Replace access switch SJ-IDF-B2, Building B
Category
Normal
Requested by
Dakota Munoz, Network Technician
Raised
7/29/2026
Approved by
Katherine Abernathy, IT Infrastructure Manager
Approved
7/31/2026 14:10
Window
Sat 8/8/2026 23:00 to Sun 8/9/2026 03:00 PDT
Risk
Low
On site
Dakota Munoz
On call
Gabriel Fuller, Systems and
Network Administrator
1. Reason
SJ-IDF-B2 (asset IT-2206, S/N FDO1621X1QD) has a failed fan 1 and fan 2 is over speed. The unit is out of support.
Replace it with the shelf spare before the weekend heat.
2. Equipment
Item
Asset
Serial
Origin
Spare 1 of 2, WS-C3560X-48P
IT-3381
FDO1734R0K2
Milpitas lab, closed December 2021. Boxed
since.
Spare 2 of 2, WS-C3560X-48P
IT-3382
FDO1734R0M9
Milpitas lab, closed December 2021. Stays in
A-STORE.
3. Services affected
Six test stations (ICT-1, ICT-2, FCT-1 to FCT-4), off the network from removal of the old switch until the new one is
connected. Estimated 90 minutes. Stations switch to local buffering before the cut. Each station client holds the latest
200 results and sends them on reconnect. ICT-2 is the fastest of the six at about 50 units an hour, so a full four-hour
window should still fit.
Test office desks and phones on the same switch: no one in overnight. SMT, shipping and Building A: no effect.
4. Approved steps
Step
Action
By
Done
1
Stage spare on the bench in MDF-A. Load the IDF-B2 port configuration from USB,
set management address, save.
DM
8/8 16:30
2
Confirm with Test that all six stations are set to buffer.
DM
8/8 23:17
3
Shut the IDF-B2 uplink port on SJ-CORE-1 (Te1/0/6).
DM
8/8 23:18
4
Remove IT-2206. Rack IT-3381, two power supplies, move patching port for port.
DM
8/9 01:40
5
Power on, check fans, power and console. Save.
DM
8/9 01:46
6
Bring up the uplink port on SJ-CORE-1. Ping the core from the new switch.
DM
8/9 01:52
7
Confirm all six test stations post to MES and the buffers empty.
DM
8/9 05:10
8
Label, photograph, return IT-2206 to A-STORE.
DM
open
5. Back-out
Shut Te1/0/6, re-rack IT-2206, move patching back, bring up Te1/0/6. Allow 45 minutes. Decision point 02:15.
6. Deviations and emergency work
None.
7. Closure
Closed 8/9/2026 05:31 by Dakota Munoz. Result: Completed successfully. All services confirmed.

--- page 2 of 2 ---
IT-F-07 rev 6   CHG-2026-0147   printed 8/12/2026 15:02
Page 2
8. Conditions of approval
Approval covers the steps in section 4 only. Any other change to a production network device is emergency work. It needs the
approval of the IT Infrastructure Manager before it is made, and an entry in section 6 by the end of the next business day. Form
IT-F-07 rev 6.
```

## NET-LT-03\_putty.log

[Open the file](inputs/NET-LT-03_putty.log) · log, 14 KB

```
=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.08.08 16:05:33 =~=~=~=~=~=~=~=~=~=~=~=

MIL-LAB-ACC7 con0 is now available

Press RETURN to get started.

MIL-LAB-ACC7>enable
Password: 
MIL-LAB-ACC7#show version
Cisco IOS Software, C3560E Software (C3560E-UNIVERSALK9-M), Version 15.2(4)E10, RELEASE SOFTWARE (fc2)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2020 by Cisco Systems, Inc.
Compiled Tue 31-Mar-20 21:44 by prod_rel_team

ROM: Bootstrap program is C3560E boot loader
BOOTLDR: C3560E Boot Loader (C3560X-HBOOT-M) Version 12.2(53r)SE2, RELEASE SOFTWARE (fc1)

MIL-LAB-ACC7 uptime is 4 minutes
System returned to ROM by power-on
System image file is "flash:/c3560e-universalk9-mz.152-4.E10.bin"

License Level: ipbase
License Type: Permanent
Next reload license Level: ipbase

cisco WS-C3560X-48P (PowerPC405) processor (revision W0) with 262144K bytes of memory.
Processor board ID FDO1734R0K2
Last reset from power-on
3 Virtual Ethernet interfaces
1 FastEthernet interface
52 Gigabit Ethernet interfaces
2 Ten Gigabit Ethernet interfaces
The password-recovery mechanism is enabled.

512K bytes of flash-simulated non-volatile configuration memory.
Base ethernet MAC Address       : 6c:20:56:1a:7e:00
Model number                    : WS-C3560X-48P-S
System serial number            : FDO1734R0K2

Configuration register is 0xF

MIL-LAB-ACC7#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : 6c20.561a.7e00
Configuration last modified by 10.40.99.1 at 11-19-21 22:14:07

Feature VLAN:
--------------
VTP Operating Mode                : Client
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 9
Configuration Revision            : 187
MD5 digest                        : 0x5E 0x1B 0xC4 0x90 0x7D 0x2F 0xA8 0x33
                                    0x0C 0x66 0xE1 0x4A 0xB7 0x09 0xD2 0x58

MIL-LAB-ACC7#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/1, Gi0/2, Gi0/3, Gi0/4
                                                Gi0/5, Gi0/6, Gi0/7, Gi0/8
                                                Gi0/9, Gi0/10, Gi0/11, Gi0/12
                                                Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18, Gi0/19, Gi0/20
                                                Gi0/21, Gi0/22, Gi0/23, Gi0/24
                                                Gi0/25, Gi0/26, Gi0/27, Gi0/28
                                                Gi0/29, Gi0/30, Gi0/31, Gi0/32
                                                Gi0/33, Gi0/34, Gi0/35, Gi0/36
                                                Gi0/37, Gi0/38, Gi0/39, Gi0/40
                                                Gi0/41, Gi0/42, Gi0/43, Gi0/44
                                                Gi0/45, Gi0/46, Gi0/47, Gi0/48
                                                Te0/2
10   OFFICE                           active
15   SERVERS                          active
20   VOICE                            active
99   MGMT                             active
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

MIL-LAB-ACC7#dir usbflash0:
Directory of usbflash0:/

    1  -rw-       11874   Aug 8 2026 15:41:10 +00:00  BCW-ACC-B2.cfg

8036286464 bytes total (8036270080 bytes free)
MIL-LAB-ACC7#copy usbflash0:BCW-ACC-B2.cfg running-config
Destination filename [running-config]? 
11874 bytes copied in 2.961 secs (4010 bytes/sec)

SJ-IDF-B2#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
SJ-IDF-B2(config)#username netadmin privilege 15 secret Guadalupe-87Creek
SJ-IDF-B2(config)#no username labadmin
SJ-IDF-B2(config)#interface Vlan99
SJ-IDF-B2(config-if)#ip address 10.20.99.12 255.255.255.0
SJ-IDF-B2(config-if)#no shutdown
SJ-IDF-B2(config-if)#exit
SJ-IDF-B2(config)#ip default-gateway 10.20.99.1
SJ-IDF-B2(config)#end
SJ-IDF-B2#show environment all
FAN 1 is OK
FAN 2 is OK
FAN PS-1 is OK
FAN PS-2 is NOT PRESENT
SYSTEM TEMPERATURE is OK
System Temperature Value: 31 Degree Celsius
SJ-IDF-B2#write memory
Building configuration...
[OK]
SJ-IDF-B2#

=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.08.09 01:42:20 =~=~=~=~=~=~=~=~=~=~=~=

SJ-IDF-B2 con0 is now available

Press RETURN to get started.

*Mar  1 00:00:47.389: %SYS-5-RESTART: System restarted --
Cisco IOS Software, C3560E Software (C3560E-UNIVERSALK9-M), Version 15.2(4)E10, RELEASE SOFTWARE (fc2)

User Access Verification

Username: netadmin
Password: 
SJ-IDF-B2#show environment all
FAN 1 is OK
FAN 2 is OK
FAN PS-1 is OK
FAN PS-2 is OK
SYSTEM TEMPERATURE is OK
SJ-IDF-B2#show inventory | include SN
PID: WS-C3560X-48P-S   , VID: V06  , SN: FDO1734R0K2
PID: C3KX-PWR-715WAC   , VID: V02L , SN: LIT17290PJ4
PID: C3KX-PWR-715WAC   , VID: V02L , SN: LIT17290PQ9
SJ-IDF-B2#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
SJ-IDF-B2(config)#interface TenGigabitEthernet0/1
SJ-IDF-B2(config-if)#description UPLINK SJ-CORE-1 Te1/0/6
SJ-IDF-B2(config-if)#end
SJ-IDF-B2#
*Mar  1 00:05:21.444: %SYS-5-CONFIG_I: Configured from console by netadmin on console
SJ-IDF-B2#write memory
Building configuration...
[OK]
SJ-IDF-B2#
*Mar  1 00:11:42.604: %LINK-3-UPDOWN: Interface TenGigabitEthernet0/1, changed state to up
*Mar  1 00:11:43.611: %LINEPROTO-5-UPDOWN: Line protocol on Interface TenGigabitEthernet0/1, changed state to up
SJ-IDF-B2#ping 10.20.99.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.20.99.1, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/3/8 ms
SJ-IDF-B2#exit

=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.08.09 03:22:47 =~=~=~=~=~=~=~=~=~=~=~=

SJ-IDF-B2 con0 is now available

Press RETURN to get started.

User Access Verification

Username: netadmin
Password: 
SJ-IDF-B2#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/31, Gi0/32, Gi0/33, Gi0/34
                                                Gi0/35, Gi0/36, Gi0/41, Gi0/42
                                                Gi0/43, Gi0/44, Gi0/45, Gi0/46
                                                Gi0/47, Gi0/48, Te0/2
10   OFFICE                           active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18, Gi0/19, Gi0/20
15   SERVERS                          active
20   VOICE                            active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18
99   MGMT                             active    Gi0/21, Gi0/22, Gi0/23, Gi0/24
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

SJ-IDF-B2#show interfaces status | include 35
SJ-IDF-B2#show cdp neighbors | include CORE
SJ-CORE-1.berryessacircuit.com
SJ-IDF-B2#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
SJ-IDF-B2(config)#vlan 30
VTP VLAN configuration not allowed when device is in CLIENT mode.
SJ-IDF-B2(config)#vtp mode transparent
Setting device to VTP Transparent mode for VLANS.
SJ-IDF-B2(config)#vlan 30
SJ-IDF-B2(config-vlan)#name SMT
SJ-IDF-B2(config-vlan)#vlan 35
SJ-IDF-B2(config-vlan)#name TEST
SJ-IDF-B2(config-vlan)#vlan 40
SJ-IDF-B2(config-vlan)#name WHSE-SHIP
SJ-IDF-B2(config-vlan)#vlan 60
SJ-IDF-B2(config-vlan)#name FLOOR-WIFI
SJ-IDF-B2(config-vlan)#end
SJ-IDF-B2#
*Mar  1 01:50:06.324: %SYS-5-CONFIG_I: Configured from console by netadmin on console
SJ-IDF-B2#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/31, Gi0/32, Gi0/33, Gi0/34
                                                Gi0/35, Gi0/36, Gi0/41, Gi0/42
                                                Gi0/43, Gi0/44, Gi0/45, Gi0/46
                                                Gi0/47, Gi0/48, Te0/2
10   OFFICE                           active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18, Gi0/19, Gi0/20
15   SERVERS                          active
20   VOICE                            active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18
30   SMT                              active
35   TEST                             active    Gi0/1, Gi0/2, Gi0/3, Gi0/4
                                                Gi0/5, Gi0/6, Gi0/7, Gi0/8
                                                Gi0/9, Gi0/10, Gi0/11, Gi0/12
40   WHSE-SHIP                        active    Gi0/29, Gi0/30
60   FLOOR-WIFI                       active    Gi0/25, Gi0/26, Gi0/27, Gi0/28
99   MGMT                             active    Gi0/21, Gi0/22, Gi0/23, Gi0/24
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

SJ-IDF-B2#ping 10.20.15.20
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.20.15.20, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/2/4 ms
SJ-IDF-B2#exit

=~=~=~=~=~=~=~=~=~=~=~= PuTTY log 2026.08.09 04:33:10 =~=~=~=~=~=~=~=~=~=~=~=

SJ-IDF-B2 con0 is now available

Press RETURN to get started.

User Access Verification

Username: netadmin
Password: 
SJ-IDF-B2#show interfaces counters errors | exclude 0           0           0
Port        Align-Err     FCS-Err    Xmit-Err     Rcv-Err  UnderSize  OutDiscards
SJ-IDF-B2#show mac address-table dynamic | include Te0/1
  10    b08b.cf2d.447f    DYNAMIC     Te0/1
  15    0050.56a1.2c14    DYNAMIC     Te0/1
  20    b08b.cf2d.447f    DYNAMIC     Te0/1
  99    b08b.cf2d.447f    DYNAMIC     Te0/1
SJ-IDF-B2#show interfaces trunk

Port        Mode             Encapsulation  Status        Native vlan
Te0/1       on               802.1q         trunking      1

Port        Vlans allowed on trunk
Te0/1       1,10,15,20,99

Port        Vlans allowed and active in management domain
Te0/1       1,10,15,20,99

Port        Vlans in spanning tree forwarding state and not pruned
Te0/1       1,10,15,20,99
SJ-IDF-B2#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
SJ-IDF-B2(config)#interface TenGigabitEthernet0/1
SJ-IDF-B2(config-if)#switchport trunk allowed vlan add 30,35,40,60,70
SJ-IDF-B2(config-if)#end
SJ-IDF-B2#
*Mar  1 03:05:56.986: %SYS-5-CONFIG_I: Configured from console by netadmin on console
SJ-IDF-B2#ping 10.20.35.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.20.35.1, timeout is 2 seconds:
!!!!!
Success rate is 100 percent (5/5), round-trip min/avg/max = 1/2/5 ms
SJ-IDF-B2#show mac address-table dynamic | include   35
  35    b08b.cf2d.447f    DYNAMIC     Te0/1
  35    00d0.c9b2.4410    DYNAMIC     Gi0/1
  35    00d0.c9b2.4417    DYNAMIC     Gi0/2
  35    0030.641c.09a2    DYNAMIC     Gi0/5
  35    0030.641c.09a8    DYNAMIC     Gi0/6
SJ-IDF-B2#show clock
*03:31:05.318 UTC Mon Mar 1 1993
SJ-IDF-B2#show logging
Syslog logging: enabled (0 messages dropped, 0 messages rate-limited, 0 flushes, 0 overruns, xml disabled, filtering disabled)

    Console logging: level debugging, 16 messages logged, xml disabled, filtering disabled
    Monitor logging: level debugging, 0 messages logged, xml disabled, filtering disabled

… (the rest is in the original file)
```

## QA-VC-014\_RevD\_excerpt.docx

[Open the file](inputs/QA-VC-014_RevD_excerpt.docx) · Word document, 38 KB

#### Supplier Quality Agreement QA-VC-014, Rev D

Buyer: Vasona Cardiac, Inc., Pleasanton, California  
Supplier: Berryessa Circuit Works, Inc., San Jose, California  
Effective March 3, 2025

##### 1. Definitions

"Business day" means Monday to Friday, except federal holidays.

"Buyer Station" means a station dedicated to Buyer's product. At the date of this revision: AOI-3, ICT-2, FCT-3, FCT-4 and PACK-2.

"MES" means Supplier's manufacturing execution system, which is the record of inspection, test and packing results for Buyer's product.

##### 6.3 Storage of consigned material

6.3.1 Supplier stores Buyer's moisture-sensitive components in the consigned stores cage and records temperature and relative humidity there, in the dry cabinet and in the open cage, at intervals of 15 minutes or less.

6.3.2 A gap of more than four hours in either record is reported to Buyer in writing within five Business Days of the start of the gap, with the control used in the meantime.

##### 7.4 Interruption of data collection

7.4.1 An interruption at a Buyer Station runs from the last result received by MES before the break to the first result received by MES after it. Receipt time at the MES gateway governs. The time stamped by the station does not.

7.4.2 Time inside a planned maintenance window is not counted if Supplier gave Buyer written notice at least five full Business Days before the window opened, and only for the areas named in the notice.

7.4.3 If the counted time at any Buyer Station is more than 60 minutes, Supplier sends Buyer a record within five Business Days after the interruption ends. The record gives:

> \(a\) the actions taken, in order, with local time and the name of the person who took each one;
>
> \(b\) for each Buyer Station, the start and end of the interruption, the total time and the counted time;
>
> \(c\) any result not held in MES, by station, lot and sequence number;
>
> \(d\) the cause; and
>
> \(e\) the condition of the system when work ended, including any function not restored and any temporary measure still in place.

7.4.4 A unit whose result is not held in MES is treated as untested. Supplier does not ship it until the result is recovered or the unit is retested.

##### 9. Records

9.1 Records sent to Buyer under this agreement are controlled documents. Buyer may present them to its auditors and to regulators. Corrections after issue are made by reissue with a revision letter.

## RJN\_case\_RJ-558231.pdf

[Open the file](inputs/RJN_case_RJ-558231.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Redwood Junction Networks   Case RJ-558231   exported 8/12/2026
Page 1
Redwood Junction Networks
Support case RJ-558231
San Antonio support center. All case times are US Central (CDT).
Customer
Berryessa Circuit Works, San Jose CA
Severity
2, production affected
Contact
Dakota Munoz
Engineer
Astrid McDonald
Opened
8/9/2026 04:31:18
Closed
8/10/2026 10:22:40
Product
Catalyst 9500-16X, IOS XE 17.9.4a
Contract
RJN-NBD-24, remote only
Case log
Time (CDT)
From
Entry
8/9 04:31:18
Phone
Customer reports several areas of the plant off the network since shortly before 04:00 CDT.
Core reachable. Access switch replacement in progress tonight in a different closet.
Customer isolated the new switch for 15 minutes with no change and has ruled it out.
8/9 04:35:50
A. McDonald
Symptoms fit a Layer 2 loop. There are redundant uplinks to two closets. Asked customer to
shut one leg of each pair.
8/9 04:40:27
D. Munoz
Done. No change in symptoms.
8/9 04:47:12
D. Munoz
Uploaded core output (attached).
8/9 04:56:33
A. McDonald
CPU and links look normal in the capture. Loop may have left stale forwarding state on the
core. Recommend a reload of the core at the customer's discretion. Expect 8 to 10 minutes
down for the whole site.
8/9 05:20:05
D. Munoz
Core reloaded. Offices fine, plant areas still down. Continuing on site, will call back.
8/9 07:09:51
D. Munoz
Plant areas restored. No further help needed tonight.
8/10 10:22:40
A. McDonald
Closing. Root cause: probable transient Layer 2 loop, stale state on core cleared by reload
and follow-up work. Recommend storm control on access ports.

--- page 2 of 2 ---
Redwood Junction Networks   Case RJ-558231   exported 8/12/2026
Page 2
Attachment 1
=== uploaded 04:47:12 CDT by d.munoz   file: core1_0247.txt (source device SJ-CORE-1) ===
SJ-CORE-1#show vlan brief
VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Te1/0/10, Te1/0/12, Te1/0/13, Te1/0/14
                                                Te1/0/15, Te1/0/16
10   OFFICE                           active
15   SERVERS                          active
20   VOICE                            active
99   MGMT                             active
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup
SJ-CORE-1#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : b08b.cf2d.4400
Configuration last modified by 10.40.99.1 at 11-19-21 22:14:07
Local updater ID is 10.20.99.1 on interface Vl99 (lowest numbered VLAN interface found)
Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 9
Configuration Revision            : 187
MD5 digest                        : 0x5E 0x1B 0xC4 0x90 0x7D 0x2F 0xA8 0x33
                                    0x0C 0x66 0xE1 0x4A 0xB7 0x09 0xD2 0x58
SJ-CORE-1#show processes cpu sorted | exclude 0.00
CPU utilization for five seconds: 4%/0%; one minute: 5%; five minutes: 5%
 PID Runtime(ms)     Invoked      uSecs   5Sec   1Min   5Min TTY Process
 412   918823441  1877204518        489  1.19%  1.22%  1.21%   0 IOSXE-RP Punt Se
 121   144092210   731188204        197  0.31%  0.28%  0.29%   0 ARP Input
 266    88102237   501290117        175  0.23%  0.24%  0.23%   0 Spanning Tree
SJ-CORE-1#show spanning-tree summary
Switch is in rapid-pvst mode
Root bridge for: VLAN0001, VLAN0010, VLAN0015, VLAN0020, VLAN0099
Extended system ID                      is enabled
Portfast Default                        is disabled
Loopguard Default                       is disabled
Pathcost method used                    is short
Name                   Blocking Listening Learning Forwarding STP Active
---------------------- -------- --------- -------- ---------- ----------
VLAN0001                     0         0        0          8          8
VLAN0010                     0         0        0          8          8
VLAN0015                     0         0        0          8          8
VLAN0020                     0         0        0          8          8
VLAN0099                     0         0        0          8          8
---------------------- -------- --------- -------- ---------- ----------
5 vlans                      0         0        0         40         40
```

## SJ-CORE-1\_backups.txt

[Open the file](inputs/SJ-CORE-1_backups.txt) · text, 15 KB

```
# ------------------------------------------------------------
# device SJ-CORE-1 (10.20.99.1)   pulled 2026-08-08T02:00:07-07:00   job: wed+sat 0200
# ------------------------------------------------------------
# >>> show version | include uptime|Version|reason
Cisco IOS XE Software, Version 17.09.04a
SJ-CORE-1 uptime is 41 weeks, 3 days, 6 hours, 12 minutes
Last reload reason: PowerOn
# >>> show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : b08b.cf2d.4400
Configuration last modified by 10.20.99.1 at 2-11-25 10:41:56
Local updater ID is 10.20.99.1 on interface Vl99 (lowest numbered VLAN interface found)

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 14
Configuration Revision            : 63
MD5 digest                        : 0xA3 0x47 0x19 0xEE 0x52 0x8C 0x01 0x7B
                                    0xF4 0x3D 0x96 0x20 0xCB 0x6A 0x15 0x8E

# >>> show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Te1/0/10, Te1/0/12, Te1/0/13, Te1/0/14
                                                Te1/0/15, Te1/0/16
10   OFFICE                           active
15   SERVERS                          active
20   VOICE                            active
30   SMT                              active
35   TEST                             active
40   WHSE-SHIP                        active
60   FLOOR-WIFI                       active
70   ENV-MON                          active
99   MGMT                             active
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

# >>> show interfaces status
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/0/1      TO SJ-FW-1         connected    trunk        full    10G SFP-10GBase-SR
Te1/0/2      TO SJ-WLC-1        connected    trunk        full    10G SFP-10GBase-SR
Te1/0/3      UPLINK SJ-IDF-B1 A connected    trunk        full    10G SFP-10GBase-SR
Te1/0/4      UPLINK SJ-IDF-B1 B connected    trunk        full    10G SFP-10GBase-SR
Te1/0/5      UPLINK SJ-IDF-A1   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/6      UPLINK SJ-IDF-B2 ( connected    trunk        full    10G SFP-10GBase-SR
Te1/0/7      UPLINK SJ-IDF-A2   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/8      UPLINK SJ-IDF-B3 A connected    trunk        full    10G SFP-10GBase-SR
Te1/0/9      UPLINK SJ-IDF-B3 B connected    trunk        full    10G SFP-10GBase-SR
Te1/0/10     UNUSED             disabled     1            full    10G unknown
Te1/0/11     TO SJ-SRV-SW1      connected    trunk        full    10G SFP-10GBase-SR
Te1/0/12     UNUSED             disabled     1            full    10G unknown
Te1/0/13     UNUSED             disabled     1            full    10G unknown
Te1/0/14     UNUSED             disabled     1            full    10G unknown
Te1/0/15     UNUSED             disabled     1            full    10G unknown
Te1/0/16     UNUSED             disabled     1            full    10G unknown
# >>> show running-config
Building configuration...

Current configuration : 9862 bytes
!
! Last configuration change at 15:37:02 PDT Thu Jul 16 2026 by gfuller
! NVRAM config last updated at 15:38:41 PDT Thu Jul 16 2026 by gfuller
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
service sequence-numbers
!
hostname SJ-CORE-1
!
enable secret 9 $9$Rcc0GiZCCwfCB7$9pdF3md0YNuasF6N024z3mLE9Ak1dQtpvR7SkAduRog
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default stop-only group tacacs+
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip routing
ip domain name berryessacircuit.com
login on-success log
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
username netadmin privilege 15 secret 9 $9$yL7dTy6L6tFEvg$7e/1fzLv43d915xQJJDU0os.de1GGLV.aCZCMfn5XNY
!
interface TenGigabitEthernet1/0/1
 description TO SJ-FW-1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/2
 description TO SJ-WLC-1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/3
 description UPLINK SJ-IDF-B1 A
 switchport mode trunk
!
interface TenGigabitEthernet1/0/4
 description UPLINK SJ-IDF-B1 B
 switchport mode trunk
!
interface TenGigabitEthernet1/0/5
 description UPLINK SJ-IDF-A1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/6
 description UPLINK SJ-IDF-B2 (IT-2206)
 switchport mode trunk
!
interface TenGigabitEthernet1/0/7
 description UPLINK SJ-IDF-A2
 switchport mode trunk
!
interface TenGigabitEthernet1/0/8
 description UPLINK SJ-IDF-B3 A
 switchport mode trunk
!
interface TenGigabitEthernet1/0/9
 description UPLINK SJ-IDF-B3 B
 switchport mode trunk
!
interface TenGigabitEthernet1/0/10
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/11
 description TO SJ-SRV-SW1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/12
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/13
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/14
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/15
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/16
 description UNUSED
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OFFICE
 ip address 10.20.10.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan15
 description SERVERS
 ip address 10.20.15.1 255.255.255.0
!
interface Vlan20
 description VOICE
 ip address 10.20.20.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan30
 description SMT
 ip address 10.20.30.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan35
 description TEST
 ip address 10.20.35.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan40
 description WHSE-SHIP
 ip address 10.20.40.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan60
 description FLOOR-WIFI
 ip address 10.20.60.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan70
 description ENV-MON
 ip address 10.20.70.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan99
 description MGMT
 ip address 10.20.99.1 255.255.255.0
!
ip route 0.0.0.0 0.0.0.0 10.20.99.2
!
ip access-list standard MGMT-IN
 10 permit 10.20.15.0 0.0.0.255
 20 permit 10.20.99.0 0.0.0.255
!
logging host 10.20.15.10
logging source-interface Vlan99
!
snmp-server community bcw-n3tmon-ro RO MGMT-IN
snmp-server location MDF-A Bldg A
snmp-server contact netops@berryessacircuit.com
!
tacacs server SJ-TAC-1
 address ipv4 10.20.15.11
 key 7 0822455D0A1648141D051F0B262E
!
line con 0
 logging synchronous
line vty 0 15
 access-class MGMT-IN in
 transport input ssh
!
ntp server 10.20.15.5 prefer
ntp server 10.20.15.6
!
end

# ------------------------------------------------------------
# device SJ-CORE-1 (10.20.99.1)   pulled 2026-08-12T02:00:08-07:00   job: wed+sat 0200
# ------------------------------------------------------------
# >>> show version | include uptime|Version|reason
Cisco IOS XE Software, Version 17.09.04a
SJ-CORE-1 uptime is 2 days, 22 hours, 50 minutes
Last reload reason: Reload Command
# >>> show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : b08b.cf2d.4400
Configuration last modified by 10.20.99.1 at 8-9-26 04:09:44
Local updater ID is 10.20.99.1 on interface Vl99 (lowest numbered VLAN interface found)

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 14
Configuration Revision            : 192
MD5 digest                        : 0x21 0xD8 0x6F 0x04 0xB9 0x3E 0x77 0xC5
                                    0x8A 0x12 0x5D 0xF0 0x49 0xE6 0x0B 0x9C

# >>> show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Te1/0/10, Te1/0/12, Te1/0/13, Te1/0/14
                                                Te1/0/15, Te1/0/16
10   OFFICE                           active
15   SERVERS                          active
20   VOICE                            active
30   SMT                              active
35   TEST                             active
40   WHSE-SHIP                        active
60   FLOOR-WIFI                       active
70   ENV-MON                          active
99   MGMT                             active
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

# >>> show interfaces status
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/0/1      TO SJ-FW-1         connected    trunk        full    10G SFP-10GBase-SR
Te1/0/2      TO SJ-WLC-1        connected    trunk        full    10G SFP-10GBase-SR
Te1/0/3      UPLINK SJ-IDF-B1 A connected    trunk        full    10G SFP-10GBase-SR
Te1/0/4      UPLINK SJ-IDF-B1 B connected    trunk        full    10G SFP-10GBase-SR
Te1/0/5      UPLINK SJ-IDF-A1   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/6      UPLINK SJ-IDF-B2 ( connected    trunk        full    10G SFP-10GBase-SR
Te1/0/7      UPLINK SJ-IDF-A2   connected    trunk        full    10G SFP-10GBase-SR
Te1/0/8      UPLINK SJ-IDF-B3 A connected    trunk        full    10G SFP-10GBase-SR
Te1/0/9      UPLINK SJ-IDF-B3 B disabled     trunk        full    10G SFP-10GBase-SR
Te1/0/10     UNUSED             disabled     1            full    10G unknown
Te1/0/11     TO SJ-SRV-SW1      connected    trunk        full    10G SFP-10GBase-SR
Te1/0/12     UNUSED             disabled     1            full    10G unknown
Te1/0/13     UNUSED             disabled     1            full    10G unknown
Te1/0/14     UNUSED             disabled     1            full    10G unknown
Te1/0/15     UNUSED             disabled     1            full    10G unknown
Te1/0/16     UNUSED             disabled     1            full    10G unknown
# >>> show running-config
Building configuration...

Current configuration : 9874 bytes
!
! Last configuration change at 04:58:20 PDT Sun Aug 9 2026 by gfuller
! NVRAM config last updated at 04:59:10 PDT Sun Aug 9 2026 by gfuller
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
service sequence-numbers
!
hostname SJ-CORE-1
!
enable secret 9 $9$Rcc0GiZCCwfCB7$9pdF3md0YNuasF6N024z3mLE9Ak1dQtpvR7SkAduRog
!
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default stop-only group tacacs+
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip routing
ip domain name berryessacircuit.com
login on-success log
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
username netadmin privilege 15 secret 9 $9$yL7dTy6L6tFEvg$7e/1fzLv43d915xQJJDU0os.de1GGLV.aCZCMfn5XNY
!
interface TenGigabitEthernet1/0/1
 description TO SJ-FW-1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/2
 description TO SJ-WLC-1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/3
 description UPLINK SJ-IDF-B1 A
 switchport mode trunk
!
interface TenGigabitEthernet1/0/4
 description UPLINK SJ-IDF-B1 B
 switchport mode trunk
!
interface TenGigabitEthernet1/0/5
 description UPLINK SJ-IDF-A1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/6
 description UPLINK SJ-IDF-B2 (IT-3381)
 switchport mode trunk
!
interface TenGigabitEthernet1/0/7
 description UPLINK SJ-IDF-A2
 switchport mode trunk
!
interface TenGigabitEthernet1/0/8
 description UPLINK SJ-IDF-B3 A
 switchport mode trunk
!
interface TenGigabitEthernet1/0/9
 description UPLINK SJ-IDF-B3 B
 switchport mode trunk
 shutdown
!
interface TenGigabitEthernet1/0/10
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/11
 description TO SJ-SRV-SW1
 switchport mode trunk
!
interface TenGigabitEthernet1/0/12
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/13
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/14
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/15
 description UNUSED
 shutdown
!
interface TenGigabitEthernet1/0/16
 description UNUSED
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OFFICE
 ip address 10.20.10.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan15
 description SERVERS
 ip address 10.20.15.1 255.255.255.0
!
interface Vlan20
 description VOICE
 ip address 10.20.20.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan30
 description SMT
 ip address 10.20.30.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan35
 description TEST
 ip address 10.20.35.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan40
 description WHSE-SHIP
 ip address 10.20.40.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan60
 description FLOOR-WIFI
 ip address 10.20.60.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan70
 description ENV-MON
 ip address 10.20.70.1 255.255.255.0
 ip helper-address 10.20.15.6
!
interface Vlan99
 description MGMT
 ip address 10.20.99.1 255.255.255.0
!
ip route 0.0.0.0 0.0.0.0 10.20.99.2
!
ip access-list standard MGMT-IN
 10 permit 10.20.15.0 0.0.0.255
 20 permit 10.20.99.0 0.0.0.255
!
logging host 10.20.15.10
logging source-interface Vlan99
!
snmp-server community bcw-n3tmon-ro RO MGMT-IN
snmp-server location MDF-A Bldg A
snmp-server contact netops@berryessacircuit.com
!
tacacs server SJ-TAC-1
 address ipv4 10.20.15.11
 key 7 0822455D0A1648141D051F0B262E
!
line con 0
 logging synchronous
line vty 0 15
 access-class MGMT-IN in
 transport input ssh
!
ntp server 10.20.15.5 prefer
ntp server 10.20.15.6
!
end
```

## SJ-IDF-B2\_backups.txt

[Open the file](inputs/SJ-IDF-B2_backups.txt) · text, 23 KB

```
# ------------------------------------------------------------
# device SJ-IDF-B2 (10.20.99.12)   pulled 2026-08-08T02:01:12-07:00   job: wed+sat 0200
# ------------------------------------------------------------
# >>> show version | include uptime|Version|System serial
Cisco IOS Software, C3560E Software (C3560E-UNIVERSALK9-M), Version 15.2(4)E10, RELEASE SOFTWARE (fc2)
SJ-IDF-B2 uptime is 1 year, 12 weeks, 2 days, 4 hours, 51 minutes
System serial number            : FDO1621X1QD
# >>> show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : e8ba.7092.1c80
Configuration last modified by 10.20.99.1 at 2-11-25 10:41:56

Feature VLAN:
--------------
VTP Operating Mode                : Client
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 14
Configuration Revision            : 63
MD5 digest                        : 0xA3 0x47 0x19 0xEE 0x52 0x8C 0x01 0x7B
                                    0xF4 0x3D 0x96 0x20 0xCB 0x6A 0x15 0x8E

# >>> show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/31, Gi0/32, Gi0/33, Gi0/34
                                                Gi0/35, Gi0/36, Gi0/41, Gi0/42
                                                Gi0/43, Gi0/44, Gi0/45, Gi0/46
                                                Gi0/47, Gi0/48, Te0/2
10   OFFICE                           active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18, Gi0/19, Gi0/20
15   SERVERS                          active
20   VOICE                            active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18
30   SMT                              active
35   TEST                             active    Gi0/1, Gi0/2, Gi0/3, Gi0/4
                                                Gi0/5, Gi0/6, Gi0/7, Gi0/8
                                                Gi0/9, Gi0/10, Gi0/11, Gi0/12
40   WHSE-SHIP                        active    Gi0/29, Gi0/30
60   FLOOR-WIFI                       active    Gi0/25, Gi0/26, Gi0/27, Gi0/28
70   ENV-MON                          active    Gi0/37, Gi0/38, Gi0/39, Gi0/40
99   MGMT                             active    Gi0/21, Gi0/22, Gi0/23, Gi0/24
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

# >>> show running-config
Building configuration...

Current configuration : 12118 bytes
!
! Last configuration change at 09:14:27 PDT Tue May 5 2026 by dmunoz
! NVRAM config last updated at 09:15:02 PDT Tue May 5 2026 by dmunoz
!
version 15.2
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname SJ-IDF-B2
!
enable secret 9 $9$Rcc0GiZCCwfCB7$9pdF3md0YNuasF6N024z3mLE9Ak1dQtpvR7SkAduRog
!
username netadmin privilege 15 secret 9 $9$yL7dTy6L6tFEvg$7e/1fzLv43d915xQJJDU0os.de1GGLV.aCZCMfn5XNY
aaa new-model
!
aaa authentication login default group tacacs+ local
aaa authentication enable default group tacacs+ enable
aaa authorization exec default group tacacs+ local
aaa accounting exec default start-stop group tacacs+
aaa accounting commands 15 default stop-only group tacacs+
!
clock timezone PST -8 0
clock summer-time PDT recurring
system mtu routing 1500
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
!
interface GigabitEthernet0/1
 description ICT-1
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/2
 description ICT-2
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/3
 description FCT-1
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/4
 description FCT-2
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/5
 description FCT-3
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/6
 description FCT-4
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/7
 description TBENCH-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/8
 description TBENCH-02
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/9
 description TBENCH-03
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/10
 description BSCAN-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/11
 description PROG-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/12
 description PROG-02
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/13
 description B-TEST-OFC-1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/14
 description B-TEST-OFC-2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/15
 description B-TEST-OFC-3
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/16
 description B-TEST-OFC-4
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/17
 description B-LEAD-DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/18
 description B-QC-DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/19
 description B-TIMECLK-2
 switchport access vlan 10
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/20
 description B-MFP-03
 switchport access vlan 10
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/21
 description AP-B-07
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/22
 description AP-B-08
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/23
 description AP-B-09
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/24
 description AP-B-10
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/25
 description CRADLE-01
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/26
 description CRADLE-02
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/27
 description CRADLE-03
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/28
 description CRADLE-04
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/29
 description LBL-T-01
 switchport access vlan 40
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/30
 description LBL-T-02
 switchport access vlan 40
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/31
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/32
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/33
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/34
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/35
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/36
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/37
 description ENV-B-07
 switchport access vlan 70
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/38
 description ENV-B-08
 switchport access vlan 70
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/39
 description ENV-B-09
 switchport access vlan 70
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/40
 description ENV-B-10
 switchport access vlan 70
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/41
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/42
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/43
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/44
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/45
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/46
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/47
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface GigabitEthernet0/48
 description UNUSED
 switchport mode access
 no logging event link-status
 shutdown
!
interface TenGigabitEthernet0/1
 description UPLINK SJ-CORE-1 Te1/0/6
 switchport trunk encapsulation dot1q
 switchport mode trunk
!
interface TenGigabitEthernet0/2
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.20.99.12 255.255.255.0
!
ip default-gateway 10.20.99.1
ip domain-name berryessacircuit.com
!
logging host 10.20.15.10
!
snmp-server community bcw-n3tmon-ro RO
snmp-server location IDF-B2 Bldg B
!
tacacs server SJ-TAC-1
 address ipv4 10.20.15.11
 key 7 0822455D0A1648141D051F0B262E
!
line con 0
 logging synchronous
line vty 0 15
 transport input ssh
!
ntp server 10.20.15.5
!
end

# ------------------------------------------------------------
# device SJ-IDF-B2 (10.20.99.12)   pulled 2026-08-12T02:01:20-07:00   job: wed+sat 0200
# ------------------------------------------------------------
# >>> show version | include uptime|Version|System serial
Cisco IOS Software, C3560E Software (C3560E-UNIVERSALK9-M), Version 15.2(4)E10, RELEASE SOFTWARE (fc2)
SJ-IDF-B2 uptime is 3 days, 20 minutes
System serial number            : FDO1734R0K2
# >>> show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 2
VTP Domain Name                 : BCW-SJ
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : 6c20.561a.7e00
Configuration last modified by 10.20.99.12 at 3-1-93 01:49:58

Feature VLAN:
--------------
VTP Operating Mode                : Transparent
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 13
Configuration Revision            : 0
MD5 digest                        : 0x6C 0x92 0x3B 0xD7 0x18 0xFA 0x45 0x0E
                                    0xB1 0x5F 0x83 0x2A 0xEC 0x74 0x39 0xC0

# >>> show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/31, Gi0/32, Gi0/33, Gi0/34
                                                Gi0/35, Gi0/36, Gi0/41, Gi0/42
                                                Gi0/43, Gi0/44, Gi0/45, Gi0/46
                                                Gi0/47, Gi0/48, Te0/2
10   OFFICE                           active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18, Gi0/19, Gi0/20
15   SERVERS                          active
20   VOICE                            active    Gi0/13, Gi0/14, Gi0/15, Gi0/16
                                                Gi0/17, Gi0/18
30   SMT                              active
35   TEST                             active    Gi0/1, Gi0/2, Gi0/3, Gi0/4
                                                Gi0/5, Gi0/6, Gi0/7, Gi0/8
                                                Gi0/9, Gi0/10, Gi0/11, Gi0/12
40   WHSE-SHIP                        active    Gi0/29, Gi0/30
60   FLOOR-WIFI                       active    Gi0/25, Gi0/26, Gi0/27, Gi0/28
99   MGMT                             active    Gi0/21, Gi0/22, Gi0/23, Gi0/24
1002 fddi-default                     act/unsup
1003 trcrf-default                    act/unsup
1004 fddinet-default                  act/unsup
1005 trbrf-default                    act/unsup

# >>> show running-config
Building configuration...

Current configuration : 12306 bytes
!
! Last configuration change at 03:05:56 UTC Mon Mar 1 1993 by netadmin
! NVRAM config last updated at 00:05:33 UTC Mon Mar 1 1993 by netadmin
!
version 15.2
no service pad
service timestamps debug datetime msec
service timestamps log datetime msec
service password-encryption
!
hostname SJ-IDF-B2
!
enable secret 9 $9$Rcc0GiZCCwfCB7$9pdF3md0YNuasF6N024z3mLE9Ak1dQtpvR7SkAduRog
!
username netadmin privilege 15 secret 9 $9$yL7dTy6L6tFEvg$7e/1fzLv43d915xQJJDU0os.de1GGLV.aCZCMfn5XNY
no aaa new-model
system mtu routing 1500
vtp domain BCW-SJ
vtp mode transparent
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
!
vlan 10
 name OFFICE
!
vlan 15
 name SERVERS
!
vlan 20
 name VOICE
!
vlan 30
 name SMT
!
vlan 35
 name TEST
!
vlan 40
 name WHSE-SHIP
!
vlan 60
 name FLOOR-WIFI
!
vlan 99
 name MGMT
!
interface GigabitEthernet0/1
 description ICT-1
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/2
 description ICT-2
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/3
 description FCT-1
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/4
 description FCT-2
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/5
 description FCT-3
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/6
 description FCT-4
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/7
 description TBENCH-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/8
 description TBENCH-02
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/9
 description TBENCH-03
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/10
 description BSCAN-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/11
 description PROG-01
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/12
 description PROG-02
 switchport access vlan 35
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/13
 description B-TEST-OFC-1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/14
 description B-TEST-OFC-2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/15
 description B-TEST-OFC-3
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/16
 description B-TEST-OFC-4
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/17
 description B-LEAD-DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/18
 description B-QC-DESK
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/19
 description B-TIMECLK-2
 switchport access vlan 10
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/20
 description B-MFP-03
 switchport access vlan 10
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/21
 description AP-B-07
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/22
 description AP-B-08
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/23
 description AP-B-09
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/24
 description AP-B-10
 switchport access vlan 99
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/25
 description CRADLE-01
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/26
 description CRADLE-02
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/27
 description CRADLE-03
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/28
 description CRADLE-04
 switchport access vlan 60
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!
interface GigabitEthernet0/29
 description LBL-T-01
 switchport access vlan 40
 switchport mode access
 no logging event link-status
 spanning-tree portfast
!

… (the rest is in the original file)
```

## loghost\_2026-08-08\_09.log

[Open the file](inputs/loghost_2026-08-08_09.log) · log, 508 KB

```
2026-08-08T19:00:38.401Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.168 from 35:d3:29:09:30:5b via 10.20.20.1
2026-08-08T19:00:38.404Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.168 to 35:d3:29:09:30:5b via 10.20.20.1
2026-08-08T19:01:09.802Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41418626 for outside:91.202.48.100/123 to inside:10.20.15.5/123 duration 0:02:06 bytes 96
2026-08-08T19:02:01.285Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.152 from f0:7a:46:88:3d:9e via 10.20.20.1
2026-08-08T19:02:01.288Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.152 to f0:7a:46:88:3d:9e via 10.20.20.1
2026-08-08T19:03:17.690Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41404375 for outside:205.229.130.114/123 to inside:10.20.15.5/123 duration 0:02:05 bytes 96
2026-08-08T19:04:27.245Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:62.4.187.72/27150 dst inside:198.51.100.19/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:04:45.700Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_2: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:04:51.557Z 10.20.15.11 CRON[10201]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:05:29.196Z 10.20.15.31 apcupsd[902]: UPS SJ-MDF-A status ONLINE load 40.9% runtime 34 min
2026-08-08T19:06:29.752Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.58.112.23/42873 dst inside:198.51.100.19/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:06:50.726Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:193.58.145.112/46804 dst inside:198.51.100.20/22 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:07:08.484Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:193.91.122.141/47755 dst inside:198.51.100.19/8080 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:08:06.322Z 10.20.15.11 CRON[3765]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:08:17.466Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.95 from d9:58:5e:26:dd:83 via 10.20.20.1
2026-08-08T19:08:17.469Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.95 to d9:58:5e:26:dd:83 via 10.20.20.1
2026-08-08T19:09:20.052Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:91.54.209.248/22717 dst inside:198.51.100.19/8080 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:09:50.619Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:193.168.153.31/62826 dst inside:198.51.100.19/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:09:58.653Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:103.152.47.22/49043 dst inside:198.51.100.18/8080 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:10:19.389Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41998068 for outside:167.119.146.15/123 to inside:10.20.15.5/123 duration 0:02:07 bytes 96
2026-08-08T19:11:17.675Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.109 from e9:a5:7e:ad:95:22 via 10.20.20.1
2026-08-08T19:11:17.678Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.109 to e9:a5:7e:ad:95:22 via 10.20.20.1
2026-08-08T19:11:40.878Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.16.109.194/4928 dst inside:198.51.100.19/3389 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:12:13.940Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_1: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:13:15.965Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41652801 for outside:62.206.246.82/123 to inside:10.20.15.5/123 duration 0:02:05 bytes 96
2026-08-08T19:13:25.937Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.10.214 from ec:68:87:c3:d0:db via 10.20.10.1
2026-08-08T19:13:25.940Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.10.214 to ec:68:87:c3:d0:db via 10.20.10.1
2026-08-08T19:14:01.388Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:205.95.46.51/3087 dst inside:198.51.100.19/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:14:13.535Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:103.112.22.32/32525 dst inside:198.51.100.20/23 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:14:16.371Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.191 from bb:7b:e9:35:63:e2 via 10.20.20.1
2026-08-08T19:14:16.374Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.191 to bb:7b:e9:35:63:e2 via 10.20.20.1
2026-08-08T19:14:32.659Z 10.20.15.11 CRON[21998]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:14:43.840Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41140763 for outside:141.114.36.154/123 to inside:10.20.15.5/123 duration 0:02:06 bytes 96
2026-08-08T19:15:01.344Z 10.20.15.12 CRON[18473]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:16:12.160Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:185.230.96.213/51578 dst inside:198.51.100.18/3389 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:16:19.670Z 10.20.15.12 CRON[5441]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:16:25.252Z 10.20.15.11 CRON[24059]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:16:51.774Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.54.64.44/42281 dst inside:198.51.100.20/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:16:54.737Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.178.9.187/24587 dst inside:198.51.100.18/3389 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:17:55.659Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:193.164.140.129/62895 dst inside:198.51.100.20/8080 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:18:04.515Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:80.3.133.86/51905 dst inside:198.51.100.19/81 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:20:08.711Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:62.145.36.86/49999 dst inside:198.51.100.19/8080 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:20:26.468Z 10.20.15.12 CRON[23513]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:21:41.791Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_2: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:23:17.591Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:103.78.196.97/28026 dst inside:198.51.100.20/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:23:43.976Z 10.20.15.11 CRON[14928]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:23:56.226Z 10.20.15.11 CRON[14069]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:23:59.047Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41813814 for outside:146.79.187.224/123 to inside:10.20.15.5/123 duration 0:02:01 bytes 96
2026-08-08T19:24:38.062Z 10.20.15.31 apcupsd[902]: UPS SJ-MDF-A status ONLINE load 43.4% runtime 31 min
2026-08-08T19:26:27.580Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:141.107.200.14/35798 dst inside:198.51.100.20/22 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:27:07.871Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:185.117.209.107/16463 dst inside:198.51.100.18/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:27:23.779Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:193.50.90.241/35798 dst inside:198.51.100.20/22 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:27:32.084Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_4: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:27:35.734Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.136 from 27:d8:65:0e:b0:9f via 10.20.20.1
2026-08-08T19:27:35.737Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.136 to 27:d8:65:0e:b0:9f via 10.20.20.1
2026-08-08T19:28:05.452Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.240.198.4/25552 dst inside:198.51.100.19/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:28:09.699Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.192 from 7a:d9:9b:5a:8d:26 via 10.20.20.1
2026-08-08T19:28:09.702Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.192 to 7a:d9:9b:5a:8d:26 via 10.20.20.1
2026-08-08T19:28:28.256Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:91.64.26.75/17989 dst inside:198.51.100.20/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:28:35.221Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.10.102 from 19:a0:1e:23:a6:b5 via 10.20.10.1
2026-08-08T19:28:35.224Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.10.102 to 19:a0:1e:23:a6:b5 via 10.20.10.1
2026-08-08T19:28:41.775Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_5: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:29:05.642Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:62.245.178.67/29230 dst inside:198.51.100.19/22 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:29:39.475Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:91.134.190.229/40897 dst inside:198.51.100.20/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:29:56.054Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.22.119.71/62358 dst inside:198.51.100.20/22 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:30:44.322Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:167.239.198.93/20700 dst inside:198.51.100.19/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:31:21.179Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:80.49.16.40/36755 dst inside:198.51.100.20/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:31:21.621Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:167.197.57.230/14450 dst inside:198.51.100.20/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:31:46.509Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:91.27.109.218/17038 dst inside:198.51.100.18/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:31:48.863Z 10.20.15.11 CRON[29974]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:32:03.901Z 10.20.15.31 apcupsd[902]: UPS SJ-MDF-A status ONLINE load 41.2% runtime 32 min
2026-08-08T19:32:48.020Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.61.100.222/54466 dst inside:198.51.100.20/5060 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:33:25.122Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:146.41.220.11/30866 dst inside:198.51.100.19/445 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:33:35.273Z 10.20.99.2 SJ-FW-1 : %ASA-6-302016: Teardown UDP connection 41374345 for outside:146.116.121.49/123 to inside:10.20.15.5/123 duration 0:02:06 bytes 96
2026-08-08T19:33:40.714Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.163 from b5:2a:bb:08:aa:48 via 10.20.20.1
2026-08-08T19:33:40.717Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.163 to b5:2a:bb:08:aa:48 via 10.20.20.1
2026-08-08T19:34:56.262Z 10.20.99.5 SJ-WLC-1: *apfMsConnTask_0: %APF-6-RADIUS_OVERRIDE_DISABLED: Radius overrides disabled, ignoring source 4
2026-08-08T19:34:59.820Z 10.20.15.11 CRON[17513]: pam_unix(cron:session): session opened for user root(uid=0) by (uid=0)
2026-08-08T19:35:34.318Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.10.98 from 6e:b2:52:73:e1:3a via 10.20.10.1
2026-08-08T19:35:34.321Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.10.98 to 6e:b2:52:73:e1:3a via 10.20.10.1
2026-08-08T19:35:47.945Z 10.20.99.2 SJ-FW-1 : %ASA-4-106023: Deny tcp src outside:80.35.13.3/43463 dst inside:198.51.100.19/81 by access-group "outside_in" [0x0, 0x0]
2026-08-08T19:36:25.362Z 10.20.15.6 dhcpd[1182]: DHCPREQUEST for 10.20.20.62 from e6:d7:c9:5f:a2:07 via 10.20.20.1
2026-08-08T19:36:25.365Z 10.20.15.6 dhcpd[1182]: DHCPACK on 10.20.20.62 to e6:d7:c9:5f:a2:07 via 10.20.20.1

… (the rest is in the original file)
```

## mail\_CHG-0147.pdf

[Open the file](inputs/mail_CHG-0147.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
BCW mail print
Page 1
Mail folder: CHG-2026-0147
Printed for Katherine Abernathy, 8/12/2026 15:10. 7 messages, oldest first.
From:
Debra Ford <dford@berryessacircuit.com>
To:
Maria Day <mday@vasonacardiac.com>
Cc:
Katherine Abernathy <kabernathy@berryessacircuit.com>
Date:
Fri, Jul 31, 2026 4:42 PM
Subject:
Notice of planned maintenance under QA-VC-014, 7.4.2
Hi Maria,
This is written notice of planned network maintenance at Berryessa Circuit Works, San Jose.
Window: Saturday, August 8, 2026, 23:00 to Sunday, August 9, 2026, 03:00 Pacific.
Area: Test, Building B (in-circuit and functional test stations).
Effect: results will be held at the stations and sent to MES when the work is finished.
No other area is affected. Our reference is CHG-2026-0147.
Debra Ford
Quality Manager
From:
Donna Sanchez <dsanchez@berryessacircuit.com>
To:
IT; Production Leads; Security
Date:
Thu, Aug 6, 2026 8:26 AM
Subject:
UPS batteries, Building B closets, Sat 8/15
All,
PowerCell West replaces the UPS battery strings in closets IDF-B1 and IDF-B2 on Saturday, August 15, 06:30 to
08:30. B1 first, then B2. These units have no bypass, so everything in each closet will be dark for about 20 minutes
while they swap. It all powers back up on its own.
Building B is not running Saturday until second shift starts at 14:00, so production should not notice. IDF-B3 was done
in May.
Donna Sanchez
Facilities
From:
Mei Mejia <mmejia@berryessacircuit.com>
To:
Oscar Russell <orussell@berryessacircuit.com>
Cc:
Katherine Abernathy <kabernathy@berryessacircuit.com>, Dakota Munoz <dmunoz@berryessacircuit.com>
Date:
Sun, Aug 9, 2026 5:52 AM
Subject:
Test queues
Oscar, for the shift log: all six test stations show queue depth zero as of 05:10. Everything that was held has gone up
to MES. No results lost.
Mei

--- page 2 of 3 ---
BCW mail print
Page 2
From:
Dakota Munoz <dmunoz@berryessacircuit.com>
To:
Katherine Abernathy <kabernathy@berryessacircuit.com>
Cc:
Gabriel Fuller <gfuller@berryessacircuit.com>
Date:
Sun, Aug 9, 2026 2:21 PM
Subject:
Write-up of last night
Katherine, here is what happened while it is fresh. Times are from memory.
Swapped B2 as planned. The rail kit was wrong, which cost us about an hour. New switch was up a bit before 2 and
the uplink came up fine.
Around 2 Oscar said SMT and shipping had stopped. Different closets, so I did not think it was the swap. I pulled the
new switch off for 15 minutes to be sure and nothing changed, so it was not the new switch.
Called Redwood Junction about 2:30. Astrid thought it was a loop and had me drop one uplink each to B1 and B3.
Then she wanted the core reloaded. You approved it and Gabriel reloaded it a little after 3.
When the core came back the floor VLANs were gone from it. Our best guess is the reload lost them, or the core was
already going bad and the reload finished it off. Gabriel rebuilt them around 4 and SMT and shipping came right back.
We had added them on B2 while we were over there, and later I found the B2 uplink was not set to carry them, so I
fixed that about quarter to 5 and test came back.
We put the uplinks back, checked that all the VLANs were there, and cleared the alerts. Everything was back to
normal before 5:30. I think we should open a hardware case on the core.
Dakota
From:
Maria Day <mday@vasonacardiac.com>
To:
Debra Ford <dford@berryessacircuit.com>
Date:
Mon, Aug 10, 2026 9:37 AM
Subject:
RE: Notice of planned maintenance under QA-VC-014, 7.4.2
Debra,
Our incoming data feed shows nothing from AOI-3 or PACK-2 for a good part of Sunday morning, and neither of those
was in your notice. Please send the 7.4.3 record. I will be presenting it to our supplier review board, so I need to be
able to follow it without a network engineer in the room.
I also need a plain answer on whether any result for our boards is missing.
Maria Day
Supplier Quality, Vasona Cardiac, Inc.
From:
Debra Ford <dford@berryessacircuit.com>
To:
Katherine Abernathy <kabernathy@berryessacircuit.com>
Date:
Tue, Aug 11, 2026 11:15 AM
Subject:
FW: RE: Notice of planned maintenance under QA-VC-014, 7.4.2
Katherine, see below. This is due Friday. I will forward your record to Maria exactly as you sign it. I cannot check or
edit the network content, so please make sure it is fit to leave the building.
Lot VC26-3309 shipped Monday. VC26-3315, 3317 and 3321 are still in the plant, and 3317 is booked on Friday's
15:00 truck.
Debra

--- page 3 of 3 ---
BCW mail print
Page 3
From:
Oscar Russell <orussell@berryessacircuit.com>
To:
Katherine Abernathy <kabernathy@berryessacircuit.com>
Date:
Tue, Aug 11, 2026 2:40 PM
Subject:
Saturday night
Katherine, for your write-up: lines never stopped. We ran on buffer the whole time. Scanners in stores and shipping
were out from about 1:50 until just after 4, and every phone and PC on site dropped for about ten minutes a little after
3. I had a line lead who could not reach the emergency number from a desk phone, so I would like that noted
somewhere.
Oscar Russell
Production Manager, nights
```

## mes\_gateway\_receipts.csv

[Open the file](inputs/mes_gateway_receipts.csv) · CSV table, 344 KB

| msg\_id | received\_utc | station | customer | lot | seq | unit\_serial | station\_time\_local | result | from\_buffer |
|---|---|---|---|---|---|---|---|---|---|
| 8841208 | 2026-08-09T04:00:08.393Z | AOI-2 | Baywell Optical | BW26-0440 | 55817 | BWX429801 | 2026-08-08 21:00:07 | PASS | 0 |
| 8841209 | 2026-08-09T04:00:12.487Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38804 | VC449204 | 2026-08-08 21:00:11 | PASS | 0 |
| 8841210 | 2026-08-09T04:00:17.167Z | ICT-1 | Norvane Robotics | NR26-0809 | 22410 | NR8432028 | 2026-08-08 21:00:15 | PASS | 0 |
| 8841211 | 2026-08-09T04:00:23.835Z | AOI-1 | Norvane Robotics | NR26-0812 | 71250 | NR8423955 | 2026-08-08 21:00:23 | FAIL | 0 |
| 8841212 | 2026-08-09T04:00:28.432Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48102 | VC433726 | 2026-08-08 21:00:28 | PASS | 0 |
| 8841213 | 2026-08-09T04:00:41.591Z | FCT-1 | Norvane Robotics | NR26-0809 | 9127 | NR8437320 | 2026-08-08 21:00:40 | PASS | 0 |
| 8841214 | 2026-08-09T04:01:01.187Z | FCT-4 | Vasona Cardiac | VC26-3315 | 11731 | VC448534 | 2026-08-08 21:01:00 | PASS | 0 |
| 8841215 | 2026-08-09T04:01:04.421Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38805 | VC449205 | 2026-08-08 21:01:03 | PASS | 0 |
| 8841216 | 2026-08-09T04:01:18.329Z | AOI-2 | Baywell Optical | BW26-0440 | 55818 | BWX429804 | 2026-08-08 21:01:17 | PASS | 0 |
| 8841217 | 2026-08-09T04:01:18.696Z | AOI-1 | Norvane Robotics | NR26-0812 | 71251 | NR8423957 | 2026-08-08 21:01:17 | PASS | 0 |
| 8841218 | 2026-08-09T04:01:35.293Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48103 | VC433727 | 2026-08-08 21:01:34 | PASS | 0 |
| 8841219 | 2026-08-09T04:01:44.925Z | PACK-2 | Vasona Cardiac | VC26-3309 | 28419 | VC423274 | 2026-08-08 21:01:43 | PASS | 0 |
| 8841220 | 2026-08-09T04:01:54.543Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38806 | VC449206 | 2026-08-08 21:01:54 | PASS | 0 |
| 8841221 | 2026-08-09T04:02:16.643Z | AOI-1 | Norvane Robotics | NR26-0812 | 71252 | NR8423958 | 2026-08-08 21:02:15 | PASS | 0 |
| 8841222 | 2026-08-09T04:02:21.079Z | AOI-2 | Baywell Optical | BW26-0440 | 55819 | BWX429805 | 2026-08-08 21:02:20 | PASS | 0 |
| 8841223 | 2026-08-09T04:02:25.141Z | ICT-1 | Norvane Robotics | NR26-0809 | 22411 | NR8432029 | 2026-08-08 21:02:23 | PASS | 0 |
| 8841224 | 2026-08-09T04:02:36.655Z | PACK-1 | Norvane Robotics | NR26-0798 | 30551 | NR8454992 | 2026-08-08 21:02:35 | PASS | 0 |
| 8841225 | 2026-08-09T04:02:46.930Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38807 | VC449207 | 2026-08-08 21:02:46 | PASS | 0 |
| 8841226 | 2026-08-09T04:02:50.131Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48104 | VC433728 | 2026-08-08 21:02:48 | PASS | 0 |
| 8841227 | 2026-08-09T04:03:14.147Z | FCT-2 | Baywell Optical | BW26-0436 | 8840 | BWX458713 | 2026-08-08 21:03:12 | PASS | 0 |
| 8841228 | 2026-08-09T04:03:20.188Z | AOI-1 | Norvane Robotics | NR26-0812 | 71253 | NR8423959 | 2026-08-08 21:03:18 | PASS | 0 |
| 8841229 | 2026-08-09T04:03:20.226Z | FCT-3 | Vasona Cardiac | VC26-3315 | 12066 | VC447261 | 2026-08-08 21:03:19 | PASS | 0 |
| 8841230 | 2026-08-09T04:03:22.688Z | AOI-2 | Baywell Optical | BW26-0440 | 55820 | BWX429806 | 2026-08-08 21:03:20 | FAIL | 0 |
| 8841231 | 2026-08-09T04:03:47.308Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38808 | VC449210 | 2026-08-08 21:03:45 | PASS | 0 |
| 8841232 | 2026-08-09T04:04:00.538Z | PACK-2 | Vasona Cardiac | VC26-3309 | 28420 | VC423276 | 2026-08-08 21:03:59 | PASS | 0 |
| 8841233 | 2026-08-09T04:04:02.252Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48105 | VC433731 | 2026-08-08 21:04:00 | PASS | 0 |
| 8841234 | 2026-08-09T04:04:21.373Z | AOI-1 | Norvane Robotics | NR26-0812 | 71254 | NR8423961 | 2026-08-08 21:04:20 | PASS | 0 |
| 8841235 | 2026-08-09T04:04:25.654Z | ICT-1 | Norvane Robotics | NR26-0809 | 22412 | NR8432030 | 2026-08-08 21:04:25 | PASS | 0 |
| 8841236 | 2026-08-09T04:04:36.916Z | AOI-2 | Baywell Optical | BW26-0440 | 55821 | BWX429807 | 2026-08-08 21:04:35 | PASS | 0 |
| 8841237 | 2026-08-09T04:04:37.909Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38809 | VC449211 | 2026-08-08 21:04:36 | PASS | 0 |
| 8841238 | 2026-08-09T04:04:45.945Z | FCT-4 | Vasona Cardiac | VC26-3315 | 11732 | VC448535 | 2026-08-08 21:04:44 | PASS | 0 |
| 8841239 | 2026-08-09T04:04:51.422Z | FCT-1 | Norvane Robotics | NR26-0809 | 9128 | NR8437321 | 2026-08-08 21:04:51 | PASS | 0 |
| 8841240 | 2026-08-09T04:05:13.609Z | PACK-1 | Norvane Robotics | NR26-0798 | 30552 | NR8454995 | 2026-08-08 21:05:12 | PASS | 0 |
| 8841241 | 2026-08-09T04:05:19.431Z | AOI-1 | Norvane Robotics | NR26-0812 | 71255 | NR8423962 | 2026-08-08 21:05:19 | PASS | 0 |
| 8841242 | 2026-08-09T04:05:22.483Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48106 | VC433732 | 2026-08-08 21:05:21 | PASS | 0 |
| 8841243 | 2026-08-09T04:05:30.524Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38810 | VC449214 | 2026-08-08 21:05:28 | PASS | 0 |
| 8841244 | 2026-08-09T04:05:40.647Z | AOI-2 | Baywell Optical | BW26-0440 | 55822 | BWX429809 | 2026-08-08 21:05:40 | PASS | 0 |
| 8841245 | 2026-08-09T04:06:10.010Z | ICT-1 | Norvane Robotics | NR26-0809 | 22413 | NR8432031 | 2026-08-08 21:06:08 | PASS | 0 |
| 8841246 | 2026-08-09T04:06:19.361Z | AOI-1 | Norvane Robotics | NR26-0812 | 71256 | NR8423963 | 2026-08-08 21:06:18 | PASS | 0 |
| 8841247 | 2026-08-09T04:06:29.732Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48107 | VC433733 | 2026-08-08 21:06:28 | PASS | 0 |
| 8841248 | 2026-08-09T04:06:32.356Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38811 | VC449217 | 2026-08-08 21:06:31 | PASS | 0 |
| 8841249 | 2026-08-09T04:06:41.393Z | AOI-2 | Baywell Optical | BW26-0440 | 55823 | BWX429810 | 2026-08-08 21:06:40 | PASS | 0 |
| 8841250 | 2026-08-09T04:06:49.350Z | PACK-2 | Vasona Cardiac | VC26-3309 | 28421 | VC423277 | 2026-08-08 21:06:47 | PASS | 0 |
| 8841251 | 2026-08-09T04:06:53.498Z | FCT-3 | Vasona Cardiac | VC26-3315 | 12067 | VC447262 | 2026-08-08 21:06:52 | PASS | 0 |
| 8841252 | 2026-08-09T04:07:04.352Z | FCT-2 | Baywell Optical | BW26-0436 | 8841 | BWX458715 | 2026-08-08 21:07:02 | PASS | 0 |
| 8841253 | 2026-08-09T04:07:23.751Z | AOI-1 | Norvane Robotics | NR26-0812 | 71257 | NR8423964 | 2026-08-08 21:07:22 | PASS | 0 |
| 8841254 | 2026-08-09T04:07:29.962Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38812 | VC449219 | 2026-08-08 21:07:29 | PASS | 0 |
| 8841255 | 2026-08-09T04:07:46.424Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48108 | VC433736 | 2026-08-08 21:07:44 | PASS | 0 |
| 8841256 | 2026-08-09T04:07:47.678Z | PACK-1 | Norvane Robotics | NR26-0798 | 30553 | NR8454996 | 2026-08-08 21:07:46 | PASS | 0 |
| 8841257 | 2026-08-09T04:07:49.027Z | AOI-2 | Baywell Optical | BW26-0440 | 55824 | BWX429811 | 2026-08-08 21:07:47 | PASS | 0 |
| 8841258 | 2026-08-09T04:08:02.780Z | ICT-1 | Norvane Robotics | NR26-0809 | 22414 | NR8432032 | 2026-08-08 21:08:01 | PASS | 0 |
| 8841259 | 2026-08-09T04:08:23.294Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38813 | VC449220 | 2026-08-08 21:08:22 | PASS | 0 |
| 8841260 | 2026-08-09T04:08:24.360Z | AOI-1 | Norvane Robotics | NR26-0812 | 71258 | NR8423965 | 2026-08-08 21:08:23 | PASS | 0 |
| 8841261 | 2026-08-09T04:08:54.730Z | ICT-2 | Vasona Cardiac | VC26-3317 | 48109 | VC433738 | 2026-08-08 21:08:54 | PASS | 0 |
| 8841262 | 2026-08-09T04:09:00.487Z | AOI-2 | Baywell Optical | BW26-0440 | 55825 | BWX429812 | 2026-08-08 21:08:58 | PASS | 0 |
| 8841263 | 2026-08-09T04:09:11.926Z | AOI-3 | Vasona Cardiac | VC26-3321 | 38814 | VC449221 | 2026-08-08 21:09:10 | PASS | 0 |
| 8841264 | 2026-08-09T04:09:12.295Z | FCT-4 | Vasona Cardiac | VC26-3315 | 11733 | VC448538 | 2026-08-08 21:09:11 | PASS | 0 |
| 8841265 | 2026-08-09T04:09:15.963Z | FCT-1 | Norvane Robotics | NR26-0809 | 9129 | NR8437322 | 2026-08-08 21:09:15 | PASS | 0 |
| 8841266 | 2026-08-09T04:09:27.318Z | AOI-1 | Norvane Robotics | NR26-0812 | 71259 | NR8423966 | 2026-08-08 21:09:26 | PASS | 0 |

… (3,187 more rows in the original file)

## net-ops\_channel\_export.json

[Open the file](inputs/net-ops_channel_export.json) · JSON data, 7 KB

```
{
 "channel": "net-ops",
 "channel_id": "C01NETOPS",
 "exported_by": "U02KA",
 "users": [
  {
   "id": "U02KA",
   "real_name": "Katherine Abernathy"
  },
  {
   "id": "U03DM",
   "real_name": "Dakota Munoz"
  },
  {
   "id": "U03GF",
   "real_name": "Gabriel Fuller"
  },
  {
   "id": "U05OR",
   "real_name": "Oscar Russell"
  },
  {
   "id": "U06MM",
   "real_name": "Mei Mejia"
  },
  {
   "id": "U07DS",
   "real_name": "Donna Sanchez"
  }
 ],
 "messages": [
  {
   "type": "message",
   "user": "U07DS",
   "ts": "1786209140.087731",
   "text": "Morning. HVAC guys are in the Bldg B electrical room until 1 today, they know not to touch IDF-B2."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786209341.410421",
   "text": "thanks Donna"
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786225742.302518",
   "text": "Fan 1 on the old B2 is at zero rpm now and it is cooking. Good thing it goes tonight."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786225957.137120",
   "text": "Tonight only. Follow the change record."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786231995.157081",
   "text": "Spare is staged and saved. Boxed up with the rail kit for tonight."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786254450.621400",
   "text": "At Bldg B, going in."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786256180.462804",
   "text": "Mei, cutting test over to local buffering now, ok?"
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786256218.522502",
   "text": "Go. All six are set to buffer."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786256345.403262",
   "text": "Old B2 is off the network. Pulling it."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786260851.474228",
   "text": "Old one is out. Rail kit is for a 4-post, not ours. Robbing rails from the storeroom rack."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786260962.180004",
   "text": "How long?"
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786261000.167934",
   "text": "hour maybe. Still inside the window."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786264988.529036",
   "text": "New one is racked and booted."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786265610.245123",
   "text": "B2 uplink is up, I can ping the core. Checking test."
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786265864.913058",
   "text": "SMT 1, 2 and 3 all just stopped posting to MES. Shipping too. Is this the switch job?"
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786265900.521372",
   "text": "should not be, different closet. Looking at B1."
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786266190.532106",
   "text": "Scanners are dead as well. Line leads are asking me if they should stop."
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786266242.650536",
   "text": "Lines can keep running, AOI buffers same as test."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786266625.405593",
   "text": "Took the new switch back off the network to rule it out."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786267491.065868",
   "text": "15 minutes with it off and nothing changed. Not the new switch. Plugged it back in."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786267565.117101",
   "text": "Gabriel can you go in please."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786267638.603132",
   "text": "On my way, 25 min."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786268020.179307",
   "text": "Case open with Redwood Junction, Astrid has it."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786268412.734335",
   "text": "Dropped one leg each to B1 and B3 like Astrid asked. No change."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786269456.916746",
   "text": "In the MDF."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786269555.407938",
   "text": "<@U02KA> Astrid wants the core reloaded. OK to do it?"
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786269902.199782",
   "text": "Now the desk phones and the office network are gone too??"
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786269949.103791",
   "text": "Core is rebooting. 8 to 10 min."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786270231.954665",
   "text": "I was on the phone with the SMT lead. Just seeing Dakota's question. Yes, approved, reload the core."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786270424.601794",
   "text": "Core is back. Office side is fine. SMT still not posting?"
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786270460.704438",
   "text": "Nothing on SMT. Phones are back."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786270792.694625",
   "text": "Gabriel and I are both in B2 with the crash cart."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786271530.517969",
   "text": "Floor vlans are on B2 now. Test still not posting."
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786272446.351329",
   "text": "No change here."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786273120.080453",
   "text": "B1 has none of the floor vlans either. I think the core lost them. Walking back to the MDF."
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786273713.009093",
   "text": "SMT is posting!!"
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786273830.167798",
   "text": "30 35 40 60 70 all back on the core. Checked show vlan, all there."
  },
  {
   "type": "message",
   "user": "U05OR",
   "ts": "1786273872.826245",
   "text": "Shipping is back, scanners are back."
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786274049.341028",
   "text": "ICT and FCT are still queueing."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786275120.910017",
   "text": "Back in B2, looking."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786276041.082291",
   "text": "B2 uplink was not carrying the floor vlans. Added them. Mei?"
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786276083.942051",
   "text": "ICT-2 and FCT-3 are flushing. The rest are coming."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786276815.805071",
   "text": "Uplinks back on, core saved."
  },
  {
   "type": "message",
   "user": "U06MM",
   "ts": "1786277462.401410",
   "text": "All queues at zero."
  },
  {
   "type": "message",
   "user": "U03GF",
   "ts": "1786278210.202018",
   "text": "Cleared out the monitoring alerts from tonight."
  },
  {
   "type": "message",
   "user": "U03DM",
   "ts": "1786278726.032488",
   "text": "Change closed. Going home."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786288555.743864",
   "text": "Thank you both. I want it written up."
  },
  {
   "type": "message",
   "user": "U07DS",
   "ts": "1786377912.289630",
   "text": "Reminder about Saturday's battery work, see my email from last week."
  },
  {
   "type": "message",
   "user": "U02KA",
   "ts": "1786378308.551725",
   "text": "Seen."
  }
 ]
}
```

## site\_exports\_2026-08-12.xlsx

[Open the file](inputs/site_exports_2026-08-12.xlsx) · Excel workbook, 14 KB

**Sheet: Port schedule**

| Building B port schedule, rev 14, 7/30/2026. Sheets for Building A not included. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Closet switch | Port | VLAN | Connected device | Location | Dedicated customer | Remarks |
| SJ-IDF-B1 | Gi1/0/3 | 30 | AOI-1 | SMT line 1 | Norvane Robotics |   |
| SJ-IDF-B1 | Gi1/0/7 | 30 | AOI-2 | SMT line 2 | Baywell Optical |   |
| SJ-IDF-B1 | Gi1/0/11 | 30 | AOI-3 | SMT line 3 | Vasona Cardiac |   |
| SJ-IDF-B1 | Gi1/0/21 | 99 | AP-B-01 | SMT floor N |   |   |
| SJ-IDF-B1 | Gi1/0/22 | 99 | AP-B-02 | SMT floor S |   |   |
| SJ-IDF-B1 | Gi1/0/23 | 99 | AP-B-03 | SMT floor E |   |   |
| SJ-IDF-B1 | Gi1/0/31 | 30 | PRN-SMT-1 | SMT line office |   |   |
| SJ-IDF-B1 | Gi1/0/41 | 70 | ENV-B-01 | SMT line 1 ambient |   | HT-200 PoE temp/RH |
| SJ-IDF-B1 | Gi1/0/42 | 70 | ENV-B-02 | SMT line 3 ambient |   | HT-200 PoE temp/RH |
| SJ-IDF-B1 | Gi1/0/43 | 70 | ENV-B-03 | Paste refrigerator |   | HT-200 PoE temp/RH |
| SJ-IDF-B2 | Gi0/1 | 35 | ICT-1 | Test bay 1 | Norvane Robotics |   |
| SJ-IDF-B2 | Gi0/2 | 35 | ICT-2 | Test bay 2 | Vasona Cardiac |   |
| SJ-IDF-B2 | Gi0/3 | 35 | FCT-1 | Test bay 3 | Norvane Robotics |   |
| SJ-IDF-B2 | Gi0/4 | 35 | FCT-2 | Test bay 3 | Baywell Optical |   |
| SJ-IDF-B2 | Gi0/5 | 35 | FCT-3 | Test bay 4 | Vasona Cardiac |   |
| SJ-IDF-B2 | Gi0/6 | 35 | FCT-4 | Test bay 4 | Vasona Cardiac |   |
| SJ-IDF-B2 | Gi0/7 | 35 | TBENCH-01 | Debug bench |   |   |
| SJ-IDF-B2 | Gi0/8 | 35 | TBENCH-02 | Debug bench |   |   |
| SJ-IDF-B2 | Gi0/9 | 35 | TBENCH-03 | Debug bench |   |   |
| SJ-IDF-B2 | Gi0/10 | 35 | BSCAN-01 | Boundary scan cart |   |   |
| SJ-IDF-B2 | Gi0/11 | 35 | PROG-01 | Device programmer |   |   |
| SJ-IDF-B2 | Gi0/12 | 35 | PROG-02 | Device programmer |   |   |
| SJ-IDF-B2 | Gi0/13 | 10 | B-TEST-OFC-1 | Test eng. office |   |   |
| SJ-IDF-B2 | Gi0/14 | 10 | B-TEST-OFC-2 | Test eng. office |   |   |
| SJ-IDF-B2 | Gi0/15 | 10 | B-TEST-OFC-3 | Test eng. office |   |   |
| SJ-IDF-B2 | Gi0/16 | 10 | B-TEST-OFC-4 | Test eng. office |   |   |
| SJ-IDF-B2 | Gi0/17 | 10 | B-LEAD-DESK | Test lead desk |   |   |
| SJ-IDF-B2 | Gi0/18 | 10 | B-QC-DESK | Final QC desk |   |   |
| SJ-IDF-B2 | Gi0/19 | 10 | B-TIMECLK-2 | Time clock |   |   |
| SJ-IDF-B2 | Gi0/20 | 10 | B-MFP-03 | Copier, test office |   |   |
| SJ-IDF-B2 | Gi0/21 | 99 | AP-B-07 | Test bay ceiling N |   |   |
| SJ-IDF-B2 | Gi0/22 | 99 | AP-B-08 | Test bay ceiling S |   |   |
| SJ-IDF-B2 | Gi0/23 | 99 | AP-B-09 | Burn-in corridor |   |   |
| SJ-IDF-B2 | Gi0/24 | 99 | AP-B-10 | Stores cage |   |   |
| SJ-IDF-B2 | Gi0/25 | 60 | CRADLE-01 | Scanner charging shelf |   |   |
| SJ-IDF-B2 | Gi0/26 | 60 | CRADLE-02 | Scanner charging shelf |   |   |
| SJ-IDF-B2 | Gi0/27 | 60 | CRADLE-03 | Scanner charging shelf |   |   |
| SJ-IDF-B2 | Gi0/28 | 60 | CRADLE-04 | Scanner charging shelf |   |   |
| SJ-IDF-B2 | Gi0/29 | 40 | LBL-T-01 | Test label station |   |   |
| SJ-IDF-B2 | Gi0/30 | 40 | LBL-T-02 | Test label station |   |   |
| SJ-IDF-B2 | Gi0/31 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/32 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/33 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/34 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/35 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/36 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/37 | 70 | ENV-B-07 | Consigned stores cage, dry cabinet DC-4 |   | Vasona consigned parts; HT-200 PoE temp/RH |
| SJ-IDF-B2 | Gi0/38 | 70 | ENV-B-08 | Consigned stores cage, ambient |   | Vasona consigned parts; HT-200 PoE temp/RH |
| SJ-IDF-B2 | Gi0/39 | 70 | ENV-B-09 | Test bay ambient |   | HT-200 PoE temp/RH |
| SJ-IDF-B2 | Gi0/40 | 70 | ENV-B-10 | ICT fixture store ambient |   | HT-200 PoE temp/RH |
| SJ-IDF-B2 | Gi0/41 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/42 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/43 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/44 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/45 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/46 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/47 |   |   |   |   | spare |
| SJ-IDF-B2 | Gi0/48 |   |   |   |   | spare |

… (11 more rows in the original file)

**Sheet: Door badge**

| Access controller AC-02 export, IT and utility doors. Read-in only, exits are not recorded. |   |   |
|---|---|---|
| Controller clock: UTC-08:00 fixed, daylight saving OFF |   |   |
| Event time | Cardholder | Door |
| 2026-08-08 05:02:11 | Munoz, Dakota | A-LOBBY |
| 2026-08-08 07:55:40 | Sanchez, Donna | A-LOBBY |
| 2026-08-08 08:21:07 | Sanchez, Donna | B-ELEC |
| 2026-08-08 08:22:30 | Contractor 14 (HVAC) | B-ELEC |
| 2026-08-08 11:58:12 | Sanchez, Donna | B-ELEC |
| 2026-08-08 12:18:33 | Fuller, Gabriel | MDF-A |
| 2026-08-08 13:38:02 | Munoz, Dakota | IDF-B2 |
| 2026-08-08 14:40:19 | Munoz, Dakota | MDF-A |
| 2026-08-08 20:54:10 | Mejia, Mei | B-WEST |
| 2026-08-08 20:57:44 | Russell, Oscar | B-WEST |
| 2026-08-08 21:49:06 | Munoz, Dakota | B-WEST |
| 2026-08-08 21:53:21 | Munoz, Dakota | IDF-B2 |
| 2026-08-08 23:38:47 | Munoz, Dakota | A-STORE |
| 2026-08-08 23:57:15 | Munoz, Dakota | B-WEST |
| 2026-08-08 23:59:02 | Munoz, Dakota | IDF-B2 |
| 2026-08-09 00:58:51 | Munoz, Dakota | IDF-B1 |
| 2026-08-09 01:08:20 | Munoz, Dakota | IDF-B2 |
| 2026-08-09 01:52:30 | Fuller, Gabriel | A-LOBBY |
| 2026-08-09 01:55:58 | Fuller, Gabriel | MDF-A |
| 2026-08-09 02:16:40 | Fuller, Gabriel | B-WEST |
| 2026-08-09 02:18:05 | Fuller, Gabriel | IDF-B2 |
| 2026-08-09 02:18:49 | Munoz, Dakota | IDF-B2 |
| 2026-08-09 02:55:12 | Fuller, Gabriel | IDF-B1 |
| 2026-08-09 03:03:16 | Fuller, Gabriel | A-LOBBY |
| 2026-08-09 03:04:31 | Fuller, Gabriel | MDF-A |
| 2026-08-09 03:30:54 | Munoz, Dakota | IDF-B2 |
| 2026-08-09 04:42:10 | Night cleaning 2 | A-LOBBY |
| 2026-08-09 09:51:26 | Fuller, Gabriel | A-LOBBY |
| 2026-08-09 09:55:03 | Fuller, Gabriel | MDF-A |

**Sheet: NMS alerts**

| Monitoring server export 2026-08-12 08:00:14 PDT, all ping alerts raised 7/30 to 8/12. Poll every 5 min, alert after 3 missed polls. Acknowledged alerts are hidden on the dashboard. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Alert ID | Raised (PDT) | Device | On switch | IP | Cleared (PDT) | Ack by | Ack time (PDT) | Ack note |
| 60418 | 2026-07-30 15:25:09 | LBL-S-03 | SJ-IDF-B3 | 10.20.40.47 |   | dmunoz | 2026-07-30 15:31:20 | retired |
| 60419 | 2026-07-31 02:40:11 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-07-31 03:35:17 |   |   |   |
| 60420 | 2026-07-31 11:25:07 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-07-31 12:15:14 | gfuller | 2026-07-31 12:12:00 |   |
| 60421 | 2026-07-31 18:00:19 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-07-31 20:55:09 |   |   |   |
| 60422 | 2026-07-31 20:50:13 | AP-A-03 | SJ-IDF-A1 | 10.20.99.63 | 2026-08-01 00:05:18 |   |   |   |
| 60423 | 2026-08-01 04:25:05 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-01 04:35:18 | gfuller | 2026-08-01 04:30:00 |   |
| 60424 | 2026-08-01 07:30:11 | PRN-ENG-1 | SJ-IDF-A1 | 10.20.10.72 | 2026-08-01 09:45:06 | gfuller | 2026-08-01 09:44:00 |   |
| 60425 | 2026-08-01 12:55:03 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-01 15:15:14 |   |   |   |
| 60426 | 2026-08-01 18:55:10 | AP-A-03 | SJ-IDF-A1 | 10.20.99.63 | 2026-08-01 20:10:14 |   |   |   |
| 60427 | 2026-08-02 02:05:04 | PRN-ENG-1 | SJ-IDF-A1 | 10.20.10.72 | 2026-08-02 05:10:19 | gfuller | 2026-08-02 05:07:00 |   |
| 60428 | 2026-08-02 04:15:16 | PRN-ACCT-2 | SJ-IDF-A1 | 10.20.10.71 | 2026-08-02 05:00:17 |   |   |   |
| 60429 | 2026-08-02 23:50:15 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-03 01:25:04 | gfuller | 2026-08-03 01:24:00 |   |
| 60430 | 2026-08-03 08:00:03 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-03 09:50:04 | gfuller | 2026-08-03 09:48:00 |   |
| 60431 | 2026-08-03 16:25:20 | AP-A-03 | SJ-IDF-A1 | 10.20.99.63 | 2026-08-03 18:20:11 |   |   |   |
| 60432 | 2026-08-03 22:45:04 | PRN-ACCT-2 | SJ-IDF-A1 | 10.20.10.71 | 2026-08-03 23:10:13 |   |   |   |
| 60433 | 2026-08-04 14:10:15 | PRN-ENG-1 | SJ-IDF-A1 | 10.20.10.72 | 2026-08-04 16:00:14 | gfuller | 2026-08-04 15:56:00 |   |
| 60434 | 2026-08-04 20:50:17 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-05 00:10:19 |   |   |   |
| 60435 | 2026-08-04 21:55:03 | PRN-ACCT-2 | SJ-IDF-A1 | 10.20.10.71 | 2026-08-04 22:00:05 |   |   |   |
| 60436 | 2026-08-04 23:45:19 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-05 01:45:15 |   |   |   |
| 60437 | 2026-08-05 02:45:13 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-05 03:35:09 |   |   |   |
| 60438 | 2026-08-05 06:05:08 | PRN-ACCT-2 | SJ-IDF-A1 | 10.20.10.71 | 2026-08-05 08:10:10 |   |   |   |
| 60439 | 2026-08-05 17:20:09 | AP-A-03 | SJ-IDF-A1 | 10.20.99.63 | 2026-08-05 19:50:07 |   |   |   |
| 60440 | 2026-08-06 03:05:16 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-06 06:20:20 | gfuller | 2026-08-06 06:17:00 |   |
| 60441 | 2026-08-06 15:20:20 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-06 17:20:02 |   |   |   |
| 60442 | 2026-08-06 19:30:12 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-06 22:05:20 | gfuller | 2026-08-06 22:04:00 |   |
| 60443 | 2026-08-06 22:35:03 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-06 23:45:02 | gfuller | 2026-08-06 23:43:00 |   |
| 60444 | 2026-08-07 00:00:03 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-07 01:05:08 |   |   |   |
| 60445 | 2026-08-07 00:15:04 | AP-A-03 | SJ-IDF-A1 | 10.20.99.63 | 2026-08-07 02:45:04 |   |   |   |
| 60446 | 2026-08-07 01:10:08 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-07 02:50:17 | gfuller | 2026-08-07 02:49:00 |   |
| 60447 | 2026-08-07 02:30:11 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-07 02:55:18 |   |   |   |
| 60448 | 2026-08-07 06:05:08 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-07 08:30:18 |   |   |   |
| 60449 | 2026-08-07 09:00:06 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-07 09:05:20 |   |   |   |
| 60450 | 2026-08-07 15:50:02 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-07 17:50:16 | gfuller | 2026-08-07 17:47:00 |   |
| 60451 | 2026-08-07 17:40:12 | PRN-ENG-1 | SJ-IDF-A1 | 10.20.10.72 | 2026-08-07 17:45:19 |   |   |   |
| 60452 | 2026-08-08 01:50:05 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-08 02:25:15 |   |   |   |
| 60453 | 2026-08-08 02:50:18 | CONF-A-DISPLAY | SJ-IDF-A2 | 10.20.10.90 | 2026-08-08 04:10:09 | gfuller | 2026-08-08 04:07:00 |   |
| 60454 | 2026-08-08 04:40:07 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-08 07:50:10 |   |   |   |
| 60455 | 2026-08-08 17:20:20 | AP-A-05 | SJ-IDF-A2 | 10.20.99.65 | 2026-08-08 18:25:07 | gfuller | 2026-08-08 18:21:00 |   |
| 60456 | 2026-08-08 19:55:08 | PRN-HR-1 | SJ-IDF-A2 | 10.20.10.74 | 2026-08-08 22:20:09 |   |   |   |
| 60457 | 2026-08-08 23:30:02 | AP-B-09 | SJ-IDF-B2 | 10.20.99.46 | 2026-08-09 01:55:11 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60458 | 2026-08-08 23:30:03 | LBL-T-02 | SJ-IDF-B2 | 10.20.40.42 | 2026-08-09 04:50:16 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60459 | 2026-08-08 23:30:05 | FCT-2 | SJ-IDF-B2 | 10.20.35.44 | 2026-08-09 04:50:17 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60460 | 2026-08-08 23:30:06 | ICT-2 | SJ-IDF-B2 | 10.20.35.42 | 2026-08-09 04:50:05 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60461 | 2026-08-08 23:30:08 | FCT-4 | SJ-IDF-B2 | 10.20.35.46 | 2026-08-09 04:50:16 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60462 | 2026-08-08 23:30:10 | FCT-3 | SJ-IDF-B2 | 10.20.35.45 | 2026-08-09 04:50:12 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60463 | 2026-08-08 23:30:10 | AP-B-08 | SJ-IDF-B2 | 10.20.99.45 | 2026-08-09 01:55:15 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60464 | 2026-08-08 23:30:10 | ENV-B-08 | SJ-IDF-B2 | 10.20.70.45 |   | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60465 | 2026-08-08 23:30:11 | ICT-1 | SJ-IDF-B2 | 10.20.35.41 | 2026-08-09 04:50:13 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60466 | 2026-08-08 23:30:13 | ENV-B-10 | SJ-IDF-B2 | 10.20.70.47 |   | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60467 | 2026-08-08 23:30:16 | FCT-1 | SJ-IDF-B2 | 10.20.35.43 | 2026-08-09 04:50:07 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60468 | 2026-08-08 23:30:16 | ENV-B-07 | SJ-IDF-B2 | 10.20.70.44 |   | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60469 | 2026-08-08 23:30:17 | LBL-T-01 | SJ-IDF-B2 | 10.20.40.41 | 2026-08-09 04:50:20 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60470 | 2026-08-08 23:30:17 | SJ-IDF-B2 |   | 10.20.99.12 | 2026-08-09 01:55:07 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60471 | 2026-08-08 23:30:19 | AP-B-07 | SJ-IDF-B2 | 10.20.99.44 | 2026-08-09 01:55:16 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60472 | 2026-08-08 23:30:20 | AP-B-10 | SJ-IDF-B2 | 10.20.99.47 | 2026-08-09 01:55:02 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60473 | 2026-08-08 23:30:21 | ENV-B-09 | SJ-IDF-B2 | 10.20.70.46 |   | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60474 | 2026-08-09 02:05:02 | LBL-S-02 | SJ-IDF-B3 | 10.20.40.46 | 2026-08-09 04:10:14 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |
| 60475 | 2026-08-09 02:05:04 | AOI-3 | SJ-IDF-B1 | 10.20.30.43 | 2026-08-09 04:10:21 | gfuller | 2026-08-09 05:22:40 | Aug 9 B2 swap |

… (18 more rows in the original file)

## tacacs\_acct.log

[Open the file](inputs/tacacs_acct.log) · log, 12 KB

```
Aug  8 13:28:58	10.20.99.21	gfuller	tty1	10.20.15.61	start	task_id=3258	timezone=PDT	service=shell
Aug  8 13:29:18	10.20.99.21	gfuller	tty1	10.20.15.61	stop	task_id=3259	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  8 13:29:53	10.20.99.21	gfuller	tty1	10.20.15.61	stop	task_id=3260	timezone=PDT	service=shell	priv-lvl=15	cmd=show power inline <cr>
Aug  8 13:30:58	10.20.99.21	gfuller	tty1	10.20.15.61	stop	task_id=3261	timezone=PDT	service=shell	disc-cause=1
Aug  8 14:47:39	10.20.99.12	dmunoz	tty1	10.20.15.62	start	task_id=3262	timezone=PDT	service=shell
Aug  8 14:47:59	10.20.99.12	dmunoz	tty1	10.20.15.62	stop	task_id=3263	timezone=PDT	service=shell	priv-lvl=15	cmd=show environment all <cr>
Aug  8 14:48:34	10.20.99.12	dmunoz	tty1	10.20.15.62	stop	task_id=3264	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  8 14:49:09	10.20.99.12	dmunoz	tty1	10.20.15.62	stop	task_id=3265	timezone=PDT	service=shell	priv-lvl=15	cmd=show cdp neighbors <cr>
Aug  8 14:50:19	10.20.99.12	dmunoz	tty1	10.20.15.62	stop	task_id=3266	timezone=PDT	service=shell	disc-cause=1
Aug  8 15:18:52	10.20.99.1	dmunoz	tty1	10.20.15.62	start	task_id=3267	timezone=PDT	service=shell
Aug  8 15:19:12	10.20.99.1	dmunoz	tty1	10.20.15.62	stop	task_id=3268	timezone=PDT	service=shell	priv-lvl=15	cmd=show cdp neighbors <cr>
Aug  8 15:19:47	10.20.99.1	dmunoz	tty1	10.20.15.62	stop	task_id=3269	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces TenGigabitEthernet 1/0/6 <cr>
Aug  8 15:20:52	10.20.99.1	dmunoz	tty1	10.20.15.62	stop	task_id=3270	timezone=PDT	service=shell	disc-cause=1
Aug  8 23:20:56	10.20.99.1	dmunoz	tty1	10.20.99.51	start	task_id=3178	timezone=PDT	service=shell
Aug  8 23:21:18	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3179	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  8 23:22:00	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3180	timezone=PDT	service=shell	priv-lvl=15	cmd=show cdp neighbors <cr>
Aug  8 23:24:19	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3181	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  8 23:24:28	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3182	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/6 <cr>
Aug  8 23:24:40	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3183	timezone=PDT	service=shell	priv-lvl=15	cmd=shutdown <cr>
Aug  8 23:27:58	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3184	timezone=PDT	service=shell	disc-cause=1
Aug  9 01:57:10	10.20.99.1	dmunoz	tty1	10.20.99.51	start	task_id=3185	timezone=PDT	service=shell
Aug  9 01:57:39	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3186	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces TenGigabitEthernet 1/0/6 status <cr>
Aug  9 01:58:08	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3187	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  9 01:58:19	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3188	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/6 <cr>
Aug  9 01:58:26	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3189	timezone=PDT	service=shell	priv-lvl=15	cmd=description UPLINK SJ-IDF-B2 (IT-3381) <cr>
Aug  9 01:58:32	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3190	timezone=PDT	service=shell	priv-lvl=15	cmd=no shutdown <cr>
Aug  9 01:59:32	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3191	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces TenGigabitEthernet 1/0/6 status <cr>
Aug  9 01:59:50	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3192	timezone=PDT	service=shell	priv-lvl=15	cmd=show cdp neighbors <cr>
Aug  9 02:05:28	10.20.99.11	dmunoz	tty1	10.20.99.51	start	task_id=3250	timezone=PDT	service=shell
Aug  9 02:05:50	10.20.99.11	dmunoz	tty1	10.20.99.51	stop	task_id=3251	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  9 02:07:19	10.20.99.11	dmunoz	tty1	10.20.99.51	stop	task_id=3252	timezone=PDT	service=shell	priv-lvl=15	cmd=show vlan brief <cr>
Aug  9 02:08:03	10.20.99.11	dmunoz	tty1	10.20.99.51	stop	task_id=3253	timezone=PDT	service=shell	priv-lvl=15	cmd=show logging <cr>
Aug  9 02:09:08	10.20.99.11	dmunoz	tty1	10.20.99.51	stop	task_id=3254	timezone=PDT	service=shell	disc-cause=1
Aug  9 02:11:28	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3193	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  9 02:13:03	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3194	timezone=PDT	service=shell	priv-lvl=15	cmd=show ip interface brief <cr>
Aug  9 02:16:10	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3195	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  9 02:16:19	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3196	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/6 <cr>
Aug  9 02:16:28	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3197	timezone=PDT	service=shell	priv-lvl=15	cmd=shutdown <cr>
Aug  9 02:18:50	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3198	timezone=PDT	service=shell	priv-lvl=15	cmd=show ip interface brief <cr>
Aug  9 02:25:21	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3199	timezone=PDT	service=shell	priv-lvl=15	cmd=show spanning-tree summary <cr>
Aug  9 02:30:46	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3200	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/6 <cr>
Aug  9 02:30:53	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3201	timezone=PDT	service=shell	priv-lvl=15	cmd=no shutdown <cr>
Aug  9 02:43:38	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3202	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces trunk <cr>
Aug  9 02:44:43	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3203	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  9 02:44:52	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3204	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/4 <cr>
Aug  9 02:45:00	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3205	timezone=PDT	service=shell	priv-lvl=15	cmd=shutdown <cr>
Aug  9 02:45:32	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3206	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/9 <cr>
Aug  9 02:45:39	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3207	timezone=PDT	service=shell	priv-lvl=15	cmd=shutdown <cr>
Aug  9 02:49:56	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3208	timezone=PDT	service=shell	priv-lvl=15	cmd=terminal length 0 <cr>
Aug  9 02:50:03	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3209	timezone=PDT	service=shell	priv-lvl=15	cmd=show vlan brief <cr>
Aug  9 02:50:12	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3210	timezone=PDT	service=shell	priv-lvl=15	cmd=show vtp status <cr>
Aug  9 02:50:24	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3211	timezone=PDT	service=shell	priv-lvl=15	cmd=show processes cpu sorted <cr>
Aug  9 02:50:37	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3212	timezone=PDT	service=shell	priv-lvl=15	cmd=show spanning-tree summary <cr>
Aug  9 03:02:18	10.20.99.1	dmunoz	tty1	10.20.99.51	stop	task_id=3213	timezone=PDT	service=shell	disc-cause=1
Aug  9 03:05:50	10.20.99.1	gfuller	tty1	10.20.15.61	start	task_id=3214	timezone=PDT	service=shell
Aug  9 03:06:28	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3215	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  9 03:08:00	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3216	timezone=PDT	service=shell	priv-lvl=15	cmd=show logging <cr>
Aug  9 03:10:36	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3217	timezone=PDT	service=shell	priv-lvl=15	cmd=write memory <cr>
Aug  9 03:11:05	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3218	timezone=PDT	service=shell	priv-lvl=15	cmd=reload <cr>
Aug  9 03:20:50	10.20.99.1	gfuller	tty1	10.20.15.61	start	task_id=3219	timezone=PDT	service=shell
Aug  9 03:21:08	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3220	timezone=PDT	service=shell	priv-lvl=15	cmd=show ip interface brief <cr>
Aug  9 03:21:46	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3221	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  9 03:22:19	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3222	timezone=PDT	service=shell	disc-cause=1
Aug  9 04:03:18	10.20.99.11	gfuller	tty1	10.20.99.52	start	task_id=3255	timezone=PDT	service=shell
Aug  9 04:03:36	10.20.99.11	gfuller	tty1	10.20.99.52	stop	task_id=3256	timezone=PDT	service=shell	priv-lvl=15	cmd=show vlan brief <cr>
Aug  9 04:04:38	10.20.99.11	gfuller	tty1	10.20.99.52	stop	task_id=3257	timezone=PDT	service=shell	disc-cause=1
Aug  9 04:12:08	10.20.99.1	gfuller	tty1	10.20.15.61	start	task_id=3223	timezone=PDT	service=shell
Aug  9 04:12:36	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3224	timezone=PDT	service=shell	priv-lvl=15	cmd=show vlan brief <cr>
Aug  9 04:13:50	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3225	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  9 04:14:07	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3226	timezone=PDT	service=shell	priv-lvl=15	cmd=vlan 30 <cr>
Aug  9 04:14:13	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3227	timezone=PDT	service=shell	priv-lvl=15	cmd=name SMT <cr>
Aug  9 04:14:20	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3228	timezone=PDT	service=shell	priv-lvl=15	cmd=exit <cr>
Aug  9 04:14:39	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3229	timezone=PDT	service=shell	priv-lvl=15	cmd=vlan 35 <cr>
Aug  9 04:14:45	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3230	timezone=PDT	service=shell	priv-lvl=15	cmd=name TEST <cr>
Aug  9 04:14:53	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3231	timezone=PDT	service=shell	priv-lvl=15	cmd=exit <cr>
Aug  9 04:15:16	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3232	timezone=PDT	service=shell	priv-lvl=15	cmd=vlan 40 <cr>
Aug  9 04:15:22	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3233	timezone=PDT	service=shell	priv-lvl=15	cmd=name WHSE-SHIP <cr>
Aug  9 04:15:29	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3234	timezone=PDT	service=shell	priv-lvl=15	cmd=exit <cr>
Aug  9 04:15:46	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3235	timezone=PDT	service=shell	priv-lvl=15	cmd=vlan 60 <cr>
Aug  9 04:15:52	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3236	timezone=PDT	service=shell	priv-lvl=15	cmd=name FLOOR-WIFI <cr>
Aug  9 04:15:58	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3237	timezone=PDT	service=shell	priv-lvl=15	cmd=exit <cr>
Aug  9 04:16:19	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3238	timezone=PDT	service=shell	priv-lvl=15	cmd=vlan 70 <cr>
Aug  9 04:16:25	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3239	timezone=PDT	service=shell	priv-lvl=15	cmd=name ENV-MON <cr>
Aug  9 04:16:32	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3240	timezone=PDT	service=shell	priv-lvl=15	cmd=exit <cr>
Aug  9 04:17:00	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3241	timezone=PDT	service=shell	priv-lvl=15	cmd=show vlan brief <cr>
Aug  9 04:17:28	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3242	timezone=PDT	service=shell	priv-lvl=15	cmd=show ip interface brief <cr>
Aug  9 04:51:13	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3243	timezone=PDT	service=shell	priv-lvl=15	cmd=show interfaces status <cr>
Aug  9 04:54:58	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3244	timezone=PDT	service=shell	priv-lvl=15	cmd=show mac address-table interface TenGigabitEthernet 1/0/6 <cr>
Aug  9 05:04:28	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3245	timezone=PDT	service=shell	priv-lvl=15	cmd=configure terminal <cr>
Aug  9 05:04:40	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3246	timezone=PDT	service=shell	priv-lvl=15	cmd=interface TenGigabitEthernet 1/0/4 <cr>
Aug  9 05:04:53	10.20.99.1	gfuller	tty1	10.20.15.61	stop	task_id=3247	timezone=PDT	service=shell	priv-lvl=15	cmd=no shutdown <cr>

… (the rest is in the original file)
```
