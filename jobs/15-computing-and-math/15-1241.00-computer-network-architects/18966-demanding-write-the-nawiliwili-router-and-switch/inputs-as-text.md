# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_Nawiliwili\_router\_and\_switch\_2026-11-10.eml

[Open the file](inputs/FW_Nawiliwili_router_and_switch_2026-11-10.eml) · email, 2 KB

```
From: Janet Hart <jhart@mamalaradio.com>
To: Donna Rivera <drivera@mamalaradio.com>, Vincent Friedman <vfriedman@mamalaradio.com>
Cc: Selam Hall <shall@mamalaradio.com>
Date: Tue, 10 Nov 2026 07:52:16 -1000
Subject: FW: Nawiliwili router and switch

For the job file.

Janet

----- Forwarded -----
From: William Willis <wwillis@huleiatowing.com>
Sent: Mon, 9 Nov 2026 16:38 -1000
To: Janet Hart
Cc: Lori Pena
Subject: Re: Nawiliwili router and switch

Janet,

Lori can sit the console for you. Thursday, Friday or Saturday night, any hours. Not Sunday, she is on the 0400 boat Monday and I won't have her up. Diane is in Portland with her mother until December.

After that week I have nobody. We are short for the whole of Thanksgiving.

Use our dock office phone if you need it, that's fine. I'll have Lori leave the door unlocked.

I have had our fuel barges move up a day twice this month, so ring me on the day.

William Willis
Port Captain, Huleia Towing Co.

----- Original -----
From: Janet Hart
Sent: Mon, 9 Nov 2026 14:20 -1000
To: William Willis
Cc: Selam Hall
Subject: Nawiliwili router and switch

William,

We are replacing the router and main switch at Nawiliwili and moving to the new Kaiwi line. Selam is over there for it and for the Port Allen antenna. In Thursday the 19th at 0955, out Monday the 23rd at 1240. That is the only trip. Selam has the Kona job from the 24th and then leave to 7 December.

I will need one of your two on the local console for a night that week. Which nights can you do? Proper written notice will come from Donna once we have the night.

Janet

----- Original -----
From: Selam Hall
Sent: Mon, 9 Nov 2026 11:05 -1000
To: Janet Hart
Cc: Vincent Friedman
Subject: Kauai trip

Booked. Port Allen antenna is Thursday afternoon and most of Friday morning. After that I'm all yours. Days or nights, either is fine.

I can follow anything that's written down. I do radios and cabling, not routers, so give me what to type and what I should see.

The new gear goes over with me as checked baggage unless somebody ships it.

Selam
```

## HNL-R1\_hub\_capture\_2026-11-06.txt

[Open the file](inputs/HNL-R1_hub_capture_2026-11-06.txt) · text, 5 KB

```
==============================================================================
HNL-R1   hub router, Honolulu shop   captured Fri 06 Nov 2026 14:33 HST, V. Friedman
==============================================================================
HNL-R1#terminal length 0
HNL-R1#show version | include Version|uptime
Cisco IOS XE Software, Version 17.09.05a
HNL-R1 uptime is 31 weeks, 2 days, 5 hours, 12 minutes

HNL-R1#show running-config | section crypto|interface|router|pim|ip route|username
crypto ikev2 proposal MRD-PROP
 encryption aes-gcm-256
 prf sha384
 group 19
!
crypto ikev2 policy MRD-POL
 proposal MRD-PROP
!
crypto ikev2 keyring MRD-KR
 peer ANY
  address 0.0.0.0 0.0.0.0
  pre-shared-key <removed>
 !
!
crypto ikev2 profile MRD-IKE
 match identity remote address 0.0.0.0
 authentication remote pre-share
 authentication local pre-share
 keyring local MRD-KR
 dpd 30 5 on-demand
!
crypto ipsec transform-set MRD-TS esp-gcm 256
 mode transport
!
crypto ipsec profile MRD-IPSEC
 set transform-set MRD-TS
 set ikev2-profile MRD-IKE
interface Loopback0
 description Router ID / multicast RP
 ip address 10.255.255.1 255.255.255.255
 ip pim sparse-mode
 ip ospf 1 area 0
interface Tunnel0
 description DMVPN hub, all outer sites
 bandwidth 300000
 ip address 10.250.0.1 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip pim nbma-mode
 ip pim sparse-mode
 ip nhrp authentication <removed>
 ip nhrp map multicast dynamic
 ip nhrp network-id 250
 ip nhrp holdtime 7200
 ip tcp adjust-mss 1360
 ip ospf network point-to-multipoint
 ip ospf 1 area 0
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 250
 tunnel protection ipsec profile MRD-IPSEC
interface GigabitEthernet0/0/0
 description KIF hub port KIF-ED-40002, 500M
 ip address 172.20.0.2 255.255.255.252
 negotiation auto
interface GigabitEthernet0/0/1
 description Shop LAN trunk, HNL-SW1
 no ip address
 negotiation auto
interface GigabitEthernet0/0/1.10
 description SERVERS-MGMT
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ip ospf 1 area 0
interface GigabitEthernet0/0/1.20
 description VOICE, PBX 10.10.20.10
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ip ospf 1 area 0
interface GigabitEthernet0/0/1.30
 description DISPATCH radio consoles
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ip pim sparse-mode
 ip ospf 1 area 0
router ospf 1
 router-id 10.255.255.1
 passive-interface default
 no passive-interface Tunnel0
ip pim rp-address 10.255.255.1
ip route 172.20.0.0 255.255.0.0 172.20.0.1

HNL-R1#show ip ospf neighbor

Neighbor ID     Pri   State           Dead Time   Address         Interface
10.255.255.12    0   FULL/  -        00:01:41    10.250.0.12     Tunnel0
10.255.255.13    0   FULL/  -        00:01:38    10.250.0.13     Tunnel0
10.255.255.14    0   FULL/  -        00:01:39    10.250.0.14     Tunnel0
10.255.255.15    0   FULL/  -        00:01:04    10.250.0.15     Tunnel0
10.255.255.16    0   FULL/  -        00:01:51    10.250.0.16     Tunnel0
10.255.255.17    0   FULL/  -        00:01:15    10.250.0.17     Tunnel0

HNL-R1#show ip nhrp
10.250.0.12/32 via 10.250.0.12
   Tunnel0 created 31w2d, expire 01:44:19
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.12.2
10.250.0.13/32 via 10.250.0.13
   Tunnel0 created 5w1d, expire 01:22:51
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.13.2
10.250.0.14/32 via 10.250.0.14
   Tunnel0 created 9w1d, expire 01:54:12
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.14.2
10.250.0.15/32 via 10.250.0.15
   Tunnel0 created 20w6d, expire 01:59:02
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.15.2
10.250.0.16/32 via 10.250.0.16
   Tunnel0 created 31w2d, expire 01:30:37
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.16.2
10.250.0.17/32 via 10.250.0.17
   Tunnel0 created 3w0d, expire 01:51:40
   Type: dynamic, Flags: unique registered used nhop
   NBMA address: 172.20.17.2

HNL-R1#show dmvpn | begin Interface
Interface: Tunnel0, IPv4 NHRP Details
Type:Hub, NHRP Peers:6,

 # Ent  Peer NBMA Addr Peer Tunnel Add State  UpDn Tm Attrb
 ----- --------------- --------------- ----- -------- -----
     1 172.20.12.2         10.250.0.12    UP    31w2d     D
     1 172.20.13.2         10.250.0.13    UP     5w1d     D
     1 172.20.14.2         10.250.0.14    UP     9w1d     D
     1 172.20.15.2         10.250.0.15    UP    20w6d     D
     1 172.20.16.2         10.250.0.16    UP    31w2d     D
     1 172.20.17.2         10.250.0.17    UP     3w0d     D

HNL-R1#show ip route ospf | include 10.14|10.255.255.14
O        10.14.10.0/24 [110/334] via 10.250.0.14, 9w1d, Tunnel0
O        10.14.20.0/24 [110/334] via 10.250.0.14, 9w1d, Tunnel0
O        10.14.30.0/24 [110/334] via 10.250.0.14, 9w1d, Tunnel0
O        10.14.40.0/24 [110/334] via 10.250.0.14, 9w1d, Tunnel0
O        10.14.50.0/24 [110/334] via 10.250.0.14, 9w1d, Tunnel0
O        10.255.255.14/32 [110/334] via 10.250.0.14, 9w1d, Tunnel0

HNL-R1#show ip mroute 239.192.14.1 | begin \(
(*, 239.192.14.1), 31w2d/00:03:24, RP 10.255.255.1, flags: S
  Incoming interface: Null, RPF nbr 0.0.0.0
  Outgoing interface list:
    GigabitEthernet0/0/1.30, Forward/Sparse, 31w2d/00:02:40, flags:
    Tunnel0, 10.250.0.14, Forward/Sparse, 9w1d/00:03:24, flags:
HNL-R1#exit

[end of log]
```

## KIF\_new\_port\_pack\_KIF-ED-41183.pdf

[Open the file](inputs/KIF_new_port_pack_KIF-ED-41183.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Kaiwi Interisland Fiber  MIG-2026-0447
Page 1
Kaiwi Interisland Fiber
Service Delivery, Honolulu
27 October 2026, reissued 30 October 2026 with test report
Our ref: MIG-2026-0447 / Order KIF-ED-41183
Donna Rivera
Mamala Radio & Data LLC, Honolulu
Nawiliwili: move from the legacy metro platform to the new edge platform
Dear Donna,
Your new port at Nawiliwili is built and handed over. It sits in the same private VPN as your other sites and your
Honolulu hub port, so every address you reach today on the legacy port can be reached from the new one. The two
ports may be used at the same time until the legacy port is disconnected.
The legacy port KIF-ME-20714 will be disconnected at 2026-11-30 10:00Z. The shelf it sits on is being removed
that day, so this date cannot be extended. Your other outer sites stay on the legacy platform until their own orders
are raised in 2027.
Our network is frozen for the holiday from 2026-11-25 02:00Z to 2026-12-01 18:00Z. Faults are handled as normal
during the freeze. No changes are made to customer ports.
The hand-off details, test report and NOC request guide are attached. All times in this pack are UTC.
Charlotte Woods
Service Delivery Manager
cwoods@kaiwifiber.com, 808-555-0140

--- page 2 of 3 ---
Kaiwi Interisland Fiber  MIG-2026-0447
Page 2
1. Hand-off details
Item
Legacy port
New port
Circuit ID
KIF-ME-20714
KIF-ED-41183
Platform
Metro, 2013
Edge Ethernet, 2026
Committed rate
50 Mbps
100 Mbps
Demarcation
Grey NID on backboard, port 1
White NID on backboard, port UNI-1
Interface
1000BASE-T RJ45, auto
1000BASE-T RJ45, auto
VLAN tag
None
None
Customer address
172.20.14.2/30
172.20.114.6/30
Carrier address
172.20.14.1
172.20.114.5
Routing
Static to customer /30
Static to customer /30
Largest IP packet
1500 bytes
1500 bytes
Source MAC addresses
16, aged at 300 s
1, held. See 1.1
Multicast, broadcast
Passed within /30 only
Passed within /30 only
1.1 Source address control on the new edge platform
The UNI accepts one source MAC address. The first address learned is held against the port. Frames from any
other source address are discarded at ingress; the port stays up and no alarm is raised to the customer. The held
address does not age and is kept through loss of link and loss of NID power. It is removed only by a Port Security
Clear (request type B4, section 3), after which the next address seen is held.
1.2 Class of service
DSCP EF up to 10 Mbps is placed in the real-time queue. Other markings are carried unchanged and treated as
best effort. EF above 10 Mbps is dropped.
2. Turn-up test report
Field
Result
Date
2026-10-29, 19:40Z to 21:05Z
Site
Nawiliwili marine building, equipment room
KIF technician
Remote, desk 4
Customer on site
S. Hall, Mamala Radio & Data
Customer equipment
Cisco ISR1111-8P, loan unit, asset MRD-0093
Address on port UNI-1
7c21.0e4a.19b0 (learned 19:52Z, 1 of 1)
Link
1000 Mbps full duplex
Ping 172.20.114.5
500 sent, 500 received, 0.9 ms average
Ping hub 172.20.0.2
500 sent, 500 received, 4.3 ms average, 5.1 ms max
Ping hub, 1500 byte, DF set
100 sent, 100 received
Throughput, 15 min
98.7 Mbps up, 98.9 Mbps down
Result
PASS. Accepted by S. Hall 21:05Z
Notes
Loan unit removed by customer at end of test and returned to Honolulu. UNI-1 left with
no cable.

--- page 3 of 3 ---
Kaiwi Interisland Fiber  MIG-2026-0447
Page 3
3. NOC request guide (extract)
NOC: 808-555-0144 or noc@kaiwifiber.com. Faults are answered at all hours. Requests in groups A to C are
worked only during the request desk hours below.
Group
Examples
Request desk hours
Notice needed
A
Contact change, report copy, invoice query
Mon to Fri, 16:00Z to 02:00Z next day
None
B1
Rate change within port speed
Mon to Fri, 16:00Z to 02:00Z next day
3 full business days
B2
Static route add or remove
Mon to Fri, 16:00Z to 02:00Z next day
2 full business days
B3
Duplex or speed setting
Mon to Fri, 16:00Z to 02:00Z next day
1 full business day
B4
Port Security Clear
Mon to Fri, 16:00Z to 02:00Z next day
1 full business day
C
Physical move, new NID
By project
20 business days
F
Fault: loss of link, loss, latency
All hours
None. 4 h response
A request that is not a fault will be passed to the desk for its next open hours, whatever time it is phoned in. Group B
requests are accepted only from an authorised contact on the account. For account 20-1187 these are: Janet Hart,
Donna Rivera.
Please quote the circuit ID and give the earliest time the work may be done. The desk will reply by email when it is
complete.
```

## NWW\_bench\_runs\_Nov2026.xlsx

[Open the file](inputs/NWW_bench_runs_Nov2026.xlsx) · Excel workbook, 8 KB

**Sheet: Runs**

| Step | What | Run 1 (3 Nov) | Run 2 (4 Nov) | Run 3 (5 Nov) |
|---|---|---|---|---|
| 1 | Power off old router and switch | 1:10 | 0:55 | 1:00 |
| 2 | Pull and tag-check 19 leads | 9:20 | 8:25 | 8:40 |
| 3 | Take out old units, fit new units | 16:50 | 15:30 | 14:45 |
| 4 | Power on new router and switch together, wait for both to finish starting | 7:12 | 7:05 | 7:08 |
| 5 | Plug in 19 leads to port sheet | 12:05 | 10:55 | 11:20 |
| 6 | Tunnel, OSPF and multicast up (counted from last lead in) | 1:50 | 1:35 | 1:40 |
| 7 | Phones and cameras back | 2:25 | 2:10 | 2:15 |
| 8 | Check list, 14 items | 14:00 | 13:10 | 12:40 |
|   | Total, min:sec | 64:52 | 59:45 | 59:28 |
|   | Putting the old units back, all steps in reverse | 54:25 | not run | 51:50 |

**Sheet: Timings**

| What | Slowest of runs, min:sec | Note |
|---|---|---|
| Old router ISR4321, power on to passing traffic | 6:05 | Stand-in unit, same model |
| New router C8200L, power on to login prompt | 6:40 | Seven starts |
| New router, start-up to tunnel, OSPF and PIM all up | 1:50 | From the spare Kaiwi port in the shop, to the real hub |
| Old switch 3560X, power on to passing traffic | 4:20 | Stand-in unit |
| New switch C9200L, power on to login prompt | 7:12 | Includes PoE check |
| One copper lead, out of one port and into another | 0:35 | Reading the tag and checking the port |
| Port set for an end device, link up to passing traffic | 0:03 |   |
| Trunk port, link up to passing traffic | 0:32 |   |
| Fibre jumper, out of one SFP and into another | 1:05 | Caps on, look at the ends |
| Phone, power to dial tone | 2:15 |   |
| Camera, power to picture | 1:20 |   |
| Paste 40 lines by console | 0:25 | 9600 baud |
| Full check list | 14:00 | 14 items |
| Short radio check, both channels, both consoles | 3:00 |   |

**Sheet: Notes**

| Date | Note (V. Friedman) |
|---|---|
| 2026-11-02 | New switch: wrote erase, copied my config file to startup-config, reloaded. Came up clean with the right name and ports. |
| 2026-11-03 | Rack mock-up with the stand-in 4321 and 3560X, 19 leads to dummy loads. Ran it as a straight swap, old out, new in. Went fine. |
| 2026-11-04 | New router on our spare Kaiwi port in the shop (same private VPN) with Tunnel0 and Loopback0 on .240, crypto against the live HNL-R1. Hub took it first time and every time after. Same tunnel settings as the old one, so nothing new for the hub to learn. |
| 2026-11-05 | Third run. Put router back on its Nawiliwili addresses (.14, new carrier /30) and saved. Both units saved, captured, bagged. |
| 2026-11-05 | Checked PoE: two phones and four cameras is about 41 W. New switch has 370 W. |
| 2026-11-05 | Radio gateways and consoles were not on the bench. No spare gateways. Multicast checked with a test sender and receiver on one switch, router up. |
| 2026-11-06 | Both console ports at 9600 8N1. Local login fieldtech works on both. Password goes in the envelope with the site key. |

## NWW\_live\_capture\_2026-11-06.txt

[Open the file](inputs/NWW_live_capture_2026-11-06.txt) · text, 21 KB

```
Nawiliwili (NWW) live devices - session log
Taken from HNL over the tunnel by V. Friedman, Fri 06 Nov 2026, 14:05 to 14:31 HST
Secrets removed. Order: NWW-R1 router, NWW-SW1 main switch, NWW-SW2 RF hut switch.

==============================================================================
NWW-R1   (in service)
==============================================================================
NWW-R1#terminal length 0
NWW-R1#show version | include Software|uptime|processor|Processor|register
Cisco IOS XE Software, Version 17.06.05
Cisco IOS Software [Bengaluru], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.6.5, RELEASE SOFTWARE (fc2)
NWW-R1 uptime is 9 weeks, 1 day, 15 hours, 44 minutes
cisco ISR4321/K9 (1RU) processor with 1647778K/3071K bytes of memory.
Processor board ID FLM2214W0QJ
Configuration register is 0x2102

NWW-R1#show running-config
Building configuration...

Current configuration : 6743 bytes
!
! Last configuration change at 23:08:51 HST Wed Sep 2 2026 by vfriedman
!
version 17.6
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform qfp utilization monitor load 80
!
hostname NWW-R1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization exec default group tacacs+ local if-authenticated
aaa authorization console
!
clock timezone HST -10 0
!
no ip domain lookup
ip domain name net.mamalaradio.com
!
ip multicast-routing distributed
!
username fieldtech privilege 15 secret 9 <removed>
!
crypto ikev2 proposal MRD-PROP
 encryption aes-gcm-256
 prf sha384
 group 19
!
crypto ikev2 policy MRD-POL
 proposal MRD-PROP
!
crypto ikev2 keyring MRD-KR
 peer ANY
  address 0.0.0.0 0.0.0.0
  pre-shared-key <removed>
 !
!
crypto ikev2 profile MRD-IKE
 match identity remote address 0.0.0.0
 authentication remote pre-share
 authentication local pre-share
 keyring local MRD-KR
 dpd 30 5 on-demand
!
crypto ipsec transform-set MRD-TS esp-gcm 256
 mode transport
!
crypto ipsec profile MRD-IPSEC
 set transform-set MRD-TS
 set ikev2-profile MRD-IKE
!
interface Loopback0
 description Router ID / management
 ip address 10.255.255.14 255.255.255.255
 ip ospf 1 area 0
!
interface Tunnel0
 description DMVPN to HNL-R1
 bandwidth 50000
 ip address 10.250.0.14 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip pim sparse-mode
 ip nhrp authentication <removed>
 ip nhrp network-id 250
 ip nhrp holdtime 7200
 ip nhrp nhs 10.250.0.1 nbma 172.20.0.2 multicast
 ip tcp adjust-mss 1360
 ip ospf network point-to-multipoint
 ip ospf 1 area 0
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 250
 tunnel protection ipsec profile MRD-IPSEC
!
interface GigabitEthernet0/0/0
 description KIF legacy port KIF-ME-20714, 50M
 ip address 172.20.14.2 255.255.255.252
 no ip redirects
 no ip proxy-arp
 negotiation auto
 no cdp enable
 no shutdown
!
interface GigabitEthernet0/0/1
 description LAN trunk to NWW-SW1 port 1
 no ip address
 negotiation auto
 no shutdown
!
interface GigabitEthernet0/0/1.10
 description MGMT
 encapsulation dot1Q 10
 ip address 10.14.10.1 255.255.255.0
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.20
 description OFFICE-VOICE
 encapsulation dot1Q 20
 ip address 10.14.20.1 255.255.255.0
 ip helper-address 10.10.10.15
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.30
 description RADIO
 encapsulation dot1Q 30
 ip address 10.14.30.1 255.255.255.0
 ip pim sparse-mode
 ip igmp version 2
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.40
 description AIS
 encapsulation dot1Q 40
 ip address 10.14.40.1 255.255.255.0
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.50
 description CCTV
 encapsulation dot1Q 50
 ip address 10.14.50.1 255.255.255.0
 ip ospf 1 area 0
!
router ospf 1
 router-id 10.255.255.14
 passive-interface default
 no passive-interface Tunnel0
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip pim rp-address 10.255.255.1
ip route 172.20.0.0 255.255.0.0 172.20.14.1
!
ip access-list standard ACL-MGMT
 10 permit 10.10.10.0 0.0.0.255
 20 permit 10.14.10.0 0.0.0.255
 30 permit 10.250.0.0 0.0.0.255
 40 permit 10.255.255.0 0.0.0.255
!
snmp-server community <removed> RO ACL-MGMT
snmp-server location Nawiliwili, Kauai
snmp-server contact noc@mamalaradio.com
!
tacacs server HNL-TAC
 address ipv4 10.10.10.12
 key 7 <removed>
!
line con 0
 logging synchronous
 stopbits 1
line aux 0
line vty 0 4
 access-class ACL-MGMT in
 transport input ssh
!
ntp source Loopback0
ntp server 10.10.10.11
!
end

NWW-R1#show ip interface brief | exclude unassigned
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   172.20.14.2     YES NVRAM  up                    up
Gi0/0/1.10             10.14.10.1      YES NVRAM  up                    up
Gi0/0/1.20             10.14.20.1      YES NVRAM  up                    up
Gi0/0/1.30             10.14.30.1      YES NVRAM  up                    up
Gi0/0/1.40             10.14.40.1      YES NVRAM  up                    up
Gi0/0/1.50             10.14.50.1      YES NVRAM  up                    up
Loopback0              10.255.255.14   YES NVRAM  up                    up
Tunnel0                10.250.0.14     YES NVRAM  up                    up

NWW-R1#show interfaces GigabitEthernet0/0/1 | include address|duplex
  Hardware is ISR4321-2x1GE, address is 00a7.42c1.8e81 (bia 00a7.42c1.8e81)
  Full Duplex, 1000Mbps, link type is auto, media type is RJ45

NWW-R1#show ip ospf neighbor

Neighbor ID     Pri   State           Dead Time   Address         Interface
10.255.255.1      0   FULL/  -        00:01:44    10.250.0.1      Tunnel0

NWW-R1#show ip nhrp nhs detail
Legend: E=Expecting replies, R=Responding, W=Waiting, D=Dynamic
Tunnel0:
10.250.0.1  RE NBMA Address: 172.20.0.2 priority = 0 cluster = 0  req-sent 2297  req-failed 0  repl-recv 2297 (00:21:06 ago)

NWW-R1#show ip igmp interface GigabitEthernet0/0/1.30
GigabitEthernet0/0/1.30 is up, line protocol is up
  Internet address is 10.14.30.1/24
  IGMP is enabled on interface
  Current IGMP host version is 2
  Current IGMP router version is 2
  IGMP query interval is 60 seconds
  IGMP configured query interval is 60 seconds
  IGMP querier timeout is 120 seconds
  IGMP configured querier timeout is 120 seconds
  IGMP max query response time is 10 seconds
  Last member query count is 2
  Last member query response interval is 1000 ms
  Inbound IGMP access group is not set
  IGMP activity: 311 joins, 307 leaves
  Multicast routing is enabled on interface
  Multicast TTL threshold is 0
  Multicast designated router (DR) is 10.14.30.1 (this system)
  IGMP querying router is 10.14.30.1 (this system)
  No multicast groups joined by this system

NWW-R1#show ip igmp groups
IGMP Connected Group Membership
Group Address    Interface                Uptime    Expires   Last Reporter   Group Accounted
239.192.14.1     Gi0/0/1.30               9w1d      00:02:21  10.14.30.31
239.192.14.2     Gi0/0/1.30               9w1d      00:02:24  10.14.30.22

NWW-R1#show ip mroute 239.192.14.1 | begin \(
(*, 239.192.14.1), 9w1d/00:03:11, RP 10.255.255.1, flags: SJCF
  Incoming interface: Tunnel0, RPF nbr 10.250.0.1
  Outgoing interface list:
    GigabitEthernet0/0/1.30, Forward/Sparse, 9w1d/00:02:21, flags:

(10.14.30.21, 239.192.14.1), 00:06:40/00:02:55, flags: FT
  Incoming interface: GigabitEthernet0/0/1.30, RPF nbr 0.0.0.0
  Outgoing interface list:
    Tunnel0, Forward/Sparse, 00:06:40/00:02:49, flags:

NWW-R1#show ip dhcp binding | count 10.14
Number of lines which match regexp = 0
NWW-R1#exit

==============================================================================
NWW-SW1   (in service)
==============================================================================
NWW-SW1#terminal length 0
NWW-SW1#show version | include Version|uptime|Model number
Cisco IOS Software, C3560E Software (C3560E-UNIVERSALK9-M), Version 15.2(4)E10, RELEASE SOFTWARE (fc2)
NWW-SW1 uptime is 1 year, 11 weeks, 4 days, 2 hours, 9 minutes
Model number                    : WS-C3560X-24P-S

NWW-SW1#show running-config
Building configuration...

Current configuration : 7812 bytes
!
! Last configuration change at 10:41:07 HST Tue Feb 17 2026 by vfriedman
!
version 15.2
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NWW-SW1
!
logging buffered 64000
enable secret 9 <removed>
username fieldtech privilege 15 secret 9 <removed>
!
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization exec default group tacacs+ local if-authenticated
!
clock timezone HST -10 0
no ip domain-lookup
ip domain-name net.mamalaradio.com
!
spanning-tree mode pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 24576
!
interface GigabitEthernet0/1
 description NWW-R1 Gi0/0/1
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet0/2
 description CONSOLE-1 local radio console
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/3
 description CONSOLE-2 local radio console (spare)
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/4
 description RECORDER voice logger
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/5
 description AIS-HOST receiver server
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/6
 description AIS-DISP wall display
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/7
 description PHONE x4401 equipment rm
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/8
 description PHONE x4402 front office
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/9
 description OFFICE-PC1
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/10
 description OFFICE-PC2
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/11
 description PRINTER
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/12
 description CCTV-NVR
 switchport access vlan 50
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/13
 description CAM1 gate
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/14
 description CAM2 berth 1
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/15
 description CAM3 berth 2
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/16
 description CAM4 fuel manifold
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet0/17
 description UPS mgmt card
 switchport access vlan 10
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/18
 description SITE-ALARM controller
 switchport access vlan 10
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/19
 description WX station
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet0/20
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/21
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/22
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/23
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/24
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/25
 description NWW-SW2 RF hut, MM fibre
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet0/26
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/27
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet0/28
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.14.10.2 255.255.255.0
!
ip default-gateway 10.14.10.1
no ip http server
no ip http secure-server
!
snmp-server community <removed> RO
snmp-server location Nawiliwili, Kauai
!
tacacs server HNL-TAC
 address ipv4 10.10.10.12
 key 7 <removed>
!
line con 0
 logging synchronous
line vty 0 4
 transport input ssh
line vty 5 15
 transport input ssh
!
ntp server 10.10.10.11
!
end

NWW-SW1#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 1
VTP Domain Name                 : MRD
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : 0c27.24b5.e180
Configuration last modified by 10.14.10.2 at 2-17-26 20:39:44
Local updater ID is 10.14.10.2 on interface Vl10 (lowest numbered VLAN interface found)

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 1005
Number of existing VLANs          : 11
Configuration Revision            : 12
MD5 digest                        : 0x5E 0x1B 0x90 0xC4 0x37 0xA2 0x0D 0x68

NWW-SW1#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    
10   MGMT                             active    Gi0/17, Gi0/18
20   OFFICE-VOICE                     active    Gi0/7, Gi0/8, Gi0/9, Gi0/10
                                                Gi0/11
30   RADIO                            active    Gi0/2, Gi0/3, Gi0/4
40   AIS                              active    Gi0/5, Gi0/6, Gi0/19
50   CCTV                             active    Gi0/12, Gi0/13, Gi0/14, Gi0/15
                                                Gi0/16
999  UNUSED                           active    Gi0/20, Gi0/21, Gi0/22, Gi0/23
                                                Gi0/24, Gi0/26, Gi0/27, Gi0/28
1002 fddi-default                     act/unsup 
1003 token-ring-default               act/unsup 
1004 fddinet-default                  act/unsup 
1005 trnet-default                    act/unsup 

NWW-SW1#show interfaces status | include connected
Gi0/1     NWW-R1 Gi0/0/1     connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi0/2     CONSOLE-1 local ra connected    30         a-full a-1000 10/100/1000BaseTX
Gi0/3     CONSOLE-2 local ra connected    30         a-full a-1000 10/100/1000BaseTX
Gi0/4     RECORDER voice log connected    30         a-full  a-100 10/100/1000BaseTX
Gi0/5     AIS-HOST receiver  connected    40         a-full a-1000 10/100/1000BaseTX
Gi0/6     AIS-DISP wall disp connected    40         a-full a-1000 10/100/1000BaseTX
Gi0/7     PHONE x4401 equipm connected    20         a-full  a-100 10/100/1000BaseTX
Gi0/8     PHONE x4402 front  connected    20         a-full  a-100 10/100/1000BaseTX
Gi0/9     OFFICE-PC1         connected    20         a-full a-1000 10/100/1000BaseTX
Gi0/10    OFFICE-PC2         connected    20         a-full a-1000 10/100/1000BaseTX
Gi0/11    PRINTER            connected    20         a-full  a-100 10/100/1000BaseTX
Gi0/12    CCTV-NVR           connected    50         a-full a-1000 10/100/1000BaseTX
Gi0/13    CAM1 gate          connected    50         a-full  a-100 10/100/1000BaseTX
Gi0/14    CAM2 berth 1       connected    50         a-full  a-100 10/100/1000BaseTX
Gi0/15    CAM3 berth 2       connected    50         a-full  a-100 10/100/1000BaseTX
Gi0/16    CAM4 fuel manifold connected    50         a-full  a-100 10/100/1000BaseTX
Gi0/17    UPS mgmt card      connected    10         a-full  a-100 10/100/1000BaseTX
Gi0/18    SITE-ALARM control connected    10         a-full  a-100 10/100/1000BaseTX
Gi0/19    WX station         connected    40         a-full  a-100 10/100/1000BaseTX
Gi0/25    NWW-SW2 RF hut, MM connected    trunk      a-full a-1000 1000BaseSX SFP

NWW-SW1#show ip igmp snooping vlan 30 | begin Vlan 30
Vlan 30:
--------
IGMP snooping                       : Enabled
IGMPv2 immediate leave              : Disabled
Multicast router learning mode      : pim-dvmrp
CGMP interoperability mode          : IGMP_ONLY
Robustness variable                 : 2
Last member query count             : 2
Last member query interval          : 1000

NWW-SW1#show ip igmp snooping querier
Vlan      IP Address               IGMP Version   Port
-------------------------------------------------------------
30        10.14.30.1               v2            Gi0/1

NWW-SW1#show ip igmp snooping mrouter
Vlan    ports
----    -----
  30    Gi0/1(dynamic)

NWW-SW1#show ip igmp snooping groups vlan 30
Vlan      Group                    Type        Version     Port List
-----------------------------------------------------------------------
30        239.192.14.1             igmp        v2          Gi0/1, Gi0/2, Gi0/3, Gi0/4, Gi0/25
30        239.192.14.2             igmp        v2          Gi0/1, Gi0/2, Gi0/3, Gi0/4, Gi0/25

NWW-SW1#show cdp neighbors | begin Device
Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
NWW-SW2.net.mamalaradio.com
                 Gig 0/25          151             S I    WS-C2960C Gig 0/10
NWW-R1.net.mamalaradio.com
                 Gig 0/1           138            R S I   ISR4321/K Gig 0/0/1

NWW-SW1#show power inline | include Available|^Module|auto  *on
Module   Available     Used     Remaining
1           435.0      41.2       393.8
Gi0/7     auto   on         6.3     IP Phone 8841       2     30.0
Gi0/8     auto   on         6.3     IP Phone 8841       2     30.0
Gi0/13    auto   on         7.0     Ieee PD             3     30.0
Gi0/14    auto   on         7.2     Ieee PD             3     30.0
Gi0/15    auto   on         7.2     Ieee PD             3     30.0
Gi0/16    auto   on         7.2     Ieee PD             3     30.0
NWW-SW1#exit

==============================================================================
NWW-SW2   (RF hut, in service, NOT being replaced)
==============================================================================
NWW-SW2#terminal length 0
NWW-SW2#show version | include Version|uptime|Model number
Cisco IOS Software, C2960CX Software (C2960CX-UNIVERSALK9-M), Version 15.2(7)E8, RELEASE SOFTWARE (fc1)
NWW-SW2 uptime is 1 year, 11 weeks, 4 days, 2 hours, 20 minutes
Model number                    : WS-C2960CX-8PC-L

NWW-SW2#show running-config | section interface|igmp|spanning|vtp
spanning-tree mode pvst
spanning-tree extend system-id
interface GigabitEthernet0/1
 description RADIO-1 gateway, Ch 10
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
interface GigabitEthernet0/2
 description RADIO-2 gateway, Ch 14
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
interface GigabitEthernet0/3
 description AIS antenna unit
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast

… (the rest is in the original file)
```

## NWW\_ports\_addresses\_contacts.xlsx

[Open the file](inputs/NWW_ports_addresses_contacts.xlsx) · Excel workbook, 11 KB

**Sheet: Ports**

| Lead tag | Old port | New port | Connected to | VLAN | Address | PoE | Room | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | Gi0/1 | Gi1/0/1 | NWW-R1 Gi0/0/1 | trunk |   | N | Equipment |   |
| 2 | Gi0/2 | Gi1/0/2 | CONSOLE-1 local radio console | 30 | 10.14.30.31 | N | Radio | In use |
| 3 | Gi0/3 | Gi1/0/3 | CONSOLE-2 local radio console (spare) | 30 | 10.14.30.32 | N | Radio | Spare, left on |
| 4 | Gi0/4 | Gi1/0/4 | RECORDER voice logger | 30 | 10.14.30.41 | N | Equipment | Archives to Honolulu 10.10.10.30 every 15 min |
| 5 | Gi0/5 | Gi1/0/5 | AIS-HOST receiver server | 40 | 10.14.40.11 | N | Equipment | Feeds 10.10.10.35 |
| 6 | Gi0/6 | Gi1/0/6 | AIS-DISP wall display | 40 | 10.14.40.12 | N | Equipment |   |
| 7 | Gi0/7 | Gi1/0/7 | PHONE x4401 equipment rm | 20 | DHCP | Y | Equipment |   |
| 8 | Gi0/8 | Gi1/0/8 | PHONE x4402 front office | 20 | DHCP | Y | Front office |   |
| 9 | Gi0/9 | Gi1/0/9 | OFFICE-PC1 | 20 | DHCP | N | Front office |   |
| 10 | Gi0/10 | Gi1/0/10 | OFFICE-PC2 | 20 | DHCP | N | Front office |   |
| 11 | Gi0/11 | Gi1/0/11 | PRINTER | 20 | 10.14.20.40 | N | Front office |   |
| 12 | Gi0/12 | Gi1/0/12 | CCTV-NVR | 50 | 10.14.50.10 | N | Equipment | Records locally, viewed from Honolulu |
| 13 | Gi0/13 | Gi1/0/13 | CAM1 gate | 50 | 10.14.50.21 | Y | Outside |   |
| 14 | Gi0/14 | Gi1/0/14 | CAM2 berth 1 | 50 | 10.14.50.22 | Y | Outside |   |
| 15 | Gi0/15 | Gi1/0/15 | CAM3 berth 2 | 50 | 10.14.50.23 | Y | Outside |   |
| 16 | Gi0/16 | Gi1/0/16 | CAM4 fuel manifold | 50 | 10.14.50.24 | Y | Outside |   |
| 17 | Gi0/17 | Gi1/0/17 | UPS mgmt card | 10 | 10.14.10.21 | N | Equipment |   |
| 18 | Gi0/18 | Gi1/0/18 | SITE-ALARM controller | 10 | 10.14.10.22 | N | Equipment | Door, heat and mains fail. Dials Honolulu over the network |
| 19 | Gi0/19 | Gi1/0/19 | WX station | 40 | 10.14.40.13 | N | Roof |   |
| 25 | Gi0/25 | Gi1/1/1 | NWW-SW2 Gi0/10, RF hut | trunk |   | N | Equipment | Multimode fibre, SFP at each end |

**Sheet: Addresses**

| Range or address | Used for | Status | Note |
|---|---|---|---|
| 10.250.0.0/24 | Tunnel network, hub .1 | In use | Last octet = site number |
| 10.250.0.14 | NWW router Tunnel0 | In use | Monitoring, PBX rules and TACACS know NWW by its present addresses |
| 10.250.0.240 to .249 | Tunnel addresses for bench and test | Free | Use the same last octet for a test Loopback0 |
| 10.255.255.0/24 | Loopbacks and router IDs | In use | Last octet = site number |
| 10.255.255.14 | NWW router Loopback0 | In use |   |
| 10.255.255.240 to .249 | Loopbacks for bench and test | Free |   |
| 172.20.14.0/30 | KIF legacy port, NWW | In use | .1 carrier, .2 us |
| 172.20.114.4/30 | KIF new port, NWW | Allocated | .5 carrier, .6 us |
| 10.14.10.0/24 | NWW MGMT, VLAN 10 | In use |   |
| 10.14.10.1 | NWW router | In use |   |
| 10.14.10.2 | NWW-SW1 | In use |   |
| 10.14.10.3 |   | Free |   |
| 10.14.10.4 | NWW-SW2 | In use |   |
| 10.14.10.5 to .20 |   | Free |   |
| 10.14.20.0/24 | NWW OFFICE-VOICE, VLAN 20 | In use | DHCP from 10.10.10.15, 8 day leases |
| 10.14.30.0/24 | NWW RADIO, VLAN 30 | In use | .1 router |
| 10.14.30.2 to .9 | Network equipment | Free |   |
| 10.14.30.21 | RADIO-1 gateway, Ch 10 | In use | Group 239.192.14.1 |
| 10.14.30.22 | RADIO-2 gateway, Ch 14 | In use | Group 239.192.14.2 |
| 10.14.30.31 and .32 | Consoles | In use | Join both groups |
| 10.14.30.41 | Voice logger | In use | Joins both groups |
| 10.14.40.0/24 | NWW AIS, VLAN 40 | In use |   |
| 10.14.50.0/24 | NWW CCTV, VLAN 50 | In use |   |
| 10.10.10.0/24 | Honolulu servers | In use | .11 NTP, .12 TACACS, .15 DHCP, .30 recording archive, .35 AIS |
| 10.10.20.10 | Honolulu PBX | In use | All MRD desk phones, all sites |
| 10.10.30.0/24 | Honolulu dispatch consoles | In use | .31 to .34 |

**Sheet: Contacts**

| Name | Role | Number | Email | Note |
|---|---|---|---|---|
| Janet Hart | Owner, Māmala Radio &amp; Data | 808-555-0101 | jhart@mamalaradio.com |   |
| Vincent Friedman | Bench and hub, Honolulu | 808-555-0104 | vfriedman@mamalaradio.com | Will be at the hub on the night |
| Selam Hall | Field technician | 808-555-0106 mobile | shall@mamalaradio.com | At NWW on the night: site phone x4401 |
| Andrea Butler | Dispatch supervisor, Honolulu | 808-555-0100 | abutler@mamalaradio.com | Dispatch desk, all hours |
| Donna Rivera | Office and accounts | 808-555-0102 | drivera@mamalaradio.com | Sends subscriber notices |
| William Willis | Port captain, Huleia Towing Co., Nāwiliwili | 808-555-0161 | wwillis@huleiatowing.com |   |
| Lori Pena | Local console operator | 808-555-0165 | lpena@huleiatowing.com |   |
| Diane Santos | Local console operator | 808-555-0166 | dsantos@huleiatowing.com |   |
| Huleia dock office | Next door to the equipment room | 808-555-0163 |   |   |
| Charlotte Woods | Service delivery, Kaiwi Interisland Fiber | 808-555-0140 | cwoods@kaiwifiber.com |   |
| KIF NOC |   | 808-555-0144 | noc@kaiwifiber.com | Account 20-1187 |

**Sheet: Kit**

| Item | Qty | Where now | Note |
|---|---|---|---|
| C8200L-1N-4T router, rack ears fitted | 1 | Shop, bagged | FGL2716L0KD |
| C9200L-24P-4G switch, rack ears fitted | 1 | Shop, bagged | JAE26410XTB. Was lent to Hilo Mar to Jun 2026 |
| SFP, GLC-SX-MMD | 2 | Shop | One fitted in new switch Gi1/1/1, one spare |
| Power leads, C13 | 2 | Shop |   |
| Cat 6 patch leads, 3 ft | 6 | Shop | Blue |
| Cat 6 patch lead, 15 ft | 1 | Shop | Rack to new carrier box |
| Console lead, USB-C to RJ45 | 2 | Selam |   |
| Laptop with serial program | 1 | Selam | Takes USB sticks |
| USB stick | 2 | Shop |   |
| Label tape, velcro, torch | 1 | Selam |   |
| ISR1111 loan router | 1 | Shop, shelf 3 | MRD-0093. Promised to Kalaeloa from 16 Nov |

## NWW\_site\_survey\_rev2.pdf

[Open the file](inputs/NWW_site_survey_rev2.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Mamala Radio & Data LLC  NWW site survey rev 2, 29 Oct 2026
Page 1
Site survey: Nawiliwili marine building (NWW)
Surveyed by Selam Hall, 3 August 2026. Updated 29 October 2026 after the new carrier box went in.
Rack, front view
U12
Patch panel, 24 port
U11
NWW-SW1  WS-C3560X-24P
U10
Cable tidy
U9
NWW-R1  ISR4321
U8
EMPTY (blank plate)
U7
EMPTY (blank plate)
U6
CCTV recorder (NVR)
U5
Shelf: voice logger
U4
Shelf: AIS server
U3
EMPTY (blank plate)
U2
UPS 1500 VA
U1
UPS 1500 VA
Rack is a 12U wall cabinet, front and rear doors, key no.
2.
Depth. 24 in usable. Old switch is the deepest item.
Leads. All patch leads run through the U10 tidy and have
about 2 ft of slack. They will reach any U from U7 up.
Every lead has a number tag at the switch end that
matches the port it is in.
Hut fibre. Duplex LC jumper from the wall box to the
SFP in port 25. About 4 ft of slack in the loop.
Power. UPS has 8 outlets. 6 in use: switch, router, NVR,
logger, AIS server, NID strip. 2 free. Load 31 %. Both
NIDs are on the NID strip.
Earth. Rack bonded to building bar. Wrist strap point at
U1.
Heat. 27 C with door shut.
Other points
Wireless: none on site. Huleia Towing has its own broadband next door. We have no login for it.

--- page 2 of 2 ---
Mamala Radio & Data LLC  NWW site survey rev 2, 29 Oct 2026
Page 2
Floor sketch (not to scale)
EQUIPMENT ROOM
x4401, no mobile signal
RACK
12U
Backboard
both NIDs
RADIO ROOM
Console 1, Console 2
Cabinet B
FRONT OFFICE
x4402
1 bar at window
HULEIA TOWING
DOCK OFFICE (tenant)
Copper line
808-555-0163
Cordless handset
RF HUT (110 ft, fibre)
NWW-SW2, radio gateways
GATE
2 to 3 bars, both carriers
MM fibre
Phones and signal
Where
What works
Notes
Equipment room
Desk phone x4401
Wall set by the rack. No mobile signal on either carrier, door open or shut.
Front office
Desk phone x4402
One bar at the window. Calls dropped twice in three tries.
Huleia dock office
808-555-0163
Tenant copper line, their own number. Cordless handset, checked 29 Oct:
clear at our rack with both doors open. Ask William Willis before using it.
Gate
Mobile, 2 to 3 bars
300 ft from the rack. Site gate locks behind you after 1900, code on key
tag.
Radio room
Two console PCs. Console 1 is used, Console 2 is the spare. Both listen to Radio 1 (Ch 10) and Radio 2 (Ch 14).
The consoles talk straight to the radio gateways in the hut as well as to Honolulu. Cabinet B holds a 25 W base
radio with its own battery and antenna, not connected to the network. Last tested 3 August, worked on Ch 10.
Battery showed 12.9 V.
RF hut
Locked. NWW-SW2, two radio gateways, AIS antenna unit, rectifier and batteries. Transmitters are live at all times.
Nobody goes in without Vincent on the phone. No work is needed in the hut for the router and switch job.
Console leads
USB-C to RJ45 console lead works on the old router, old switch and the new switch. The new router has RJ45
console as well. There is room for a laptop on top of the NVR.
```

## NWW\_staged\_units\_capture\_2026-11-05.txt

[Open the file](inputs/NWW_staged_units_capture_2026-11-05.txt) · text, 14 KB

```
Nawiliwili (NWW) replacement units - bench session log
Honolulu shop, V. Friedman, Thu 05 Nov 2026, 16:12 to 16:40 HST
Secrets removed. As captured, powered off and bagged after this.

==============================================================================
NEW ROUTER   C8200L-1N-4T, s/n FGL2716L0KD   (replaces ISR4321)
==============================================================================
NWW-R1#terminal length 0
NWW-R1#show version | include Version|uptime|processor|register|License Level
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], c8000be Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.12.4, RELEASE SOFTWARE (fc3)
NWW-R1 uptime is 47 minutes
cisco C8200L-1N-4T (1RU) processor with 3746867K/6147K bytes of memory.
Configuration register is 0x2102

NWW-R1#show clock
16:13:20.114 HST Thu Nov 5 2026

NWW-R1#show running-config
Building configuration...

Current configuration : 6743 bytes
!
! Last configuration change at 15:20:34 HST Thu Nov 5 2026 by fieldtech
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform qfp utilization monitor load 80
!
hostname NWW-R1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization exec default group tacacs+ local if-authenticated
aaa authorization console
!
clock timezone HST -10 0
!
no ip domain lookup
ip domain name net.mamalaradio.com
!
ip multicast-routing distributed
!
license boot level network-advantage addon dna-advantage
platform hardware throughput crypto 100M
!
username fieldtech privilege 15 secret 9 <removed>
!
crypto ikev2 proposal MRD-PROP
 encryption aes-gcm-256
 prf sha384
 group 19
!
crypto ikev2 policy MRD-POL
 proposal MRD-PROP
!
crypto ikev2 keyring MRD-KR
 peer ANY
  address 0.0.0.0 0.0.0.0
  pre-shared-key <removed>
 !
!
crypto ikev2 profile MRD-IKE
 match identity remote address 0.0.0.0
 authentication remote pre-share
 authentication local pre-share
 keyring local MRD-KR
 dpd 30 5 on-demand
!
crypto ipsec transform-set MRD-TS esp-gcm 256
 mode transport
!
crypto ipsec profile MRD-IPSEC
 set transform-set MRD-TS
 set ikev2-profile MRD-IKE
!
interface Loopback0
 description Router ID / management
 ip address 10.255.255.14 255.255.255.255
 ip ospf 1 area 0
!
interface Tunnel0
 description DMVPN to HNL-R1
 bandwidth 50000
 ip address 10.250.0.14 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip pim sparse-mode
 ip nhrp authentication <removed>
 ip nhrp network-id 250
 ip nhrp holdtime 7200
 ip nhrp nhs 10.250.0.1 nbma 172.20.0.2 multicast
 ip tcp adjust-mss 1360
 ip ospf network point-to-multipoint
 ip ospf 1 area 0
 tunnel source GigabitEthernet0/0/0
 tunnel mode gre multipoint
 tunnel key 250
 tunnel protection ipsec profile MRD-IPSEC
!
interface GigabitEthernet0/0/0
 description KIF new port KIF-ED-41183, 100M
 ip address 172.20.114.6 255.255.255.252
 no ip redirects
 no ip proxy-arp
 negotiation auto
 no cdp enable
 no shutdown
!
interface GigabitEthernet0/0/1
 description LAN trunk to NWW-SW1 port 1
 no ip address
 negotiation auto
 no shutdown
!
interface GigabitEthernet0/0/1.10
 description MGMT
 encapsulation dot1Q 10
 ip address 10.14.10.1 255.255.255.0
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.20
 description OFFICE-VOICE
 encapsulation dot1Q 20
 ip address 10.14.20.1 255.255.255.0
 ip helper-address 10.10.10.15
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.30
 description RADIO
 encapsulation dot1Q 30
 ip address 10.14.30.1 255.255.255.0
 ip pim sparse-mode
 ip igmp version 2
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.40
 description AIS
 encapsulation dot1Q 40
 ip address 10.14.40.1 255.255.255.0
 ip ospf 1 area 0
!
interface GigabitEthernet0/0/1.50
 description CCTV
 encapsulation dot1Q 50
 ip address 10.14.50.1 255.255.255.0
 ip ospf 1 area 0
!
router ospf 1
 router-id 10.255.255.14
 passive-interface default
 no passive-interface Tunnel0
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip pim rp-address 10.255.255.1
ip route 172.20.0.0 255.255.0.0 172.20.114.5
!
ip access-list standard ACL-MGMT
 10 permit 10.10.10.0 0.0.0.255
 20 permit 10.14.10.0 0.0.0.255
 30 permit 10.250.0.0 0.0.0.255
 40 permit 10.255.255.0 0.0.0.255
!
snmp-server community <removed> RO ACL-MGMT
snmp-server location Nawiliwili, Kauai
snmp-server contact noc@mamalaradio.com
!
tacacs server HNL-TAC
 address ipv4 10.10.10.12
 key 7 <removed>
!
line con 0
 logging synchronous
 stopbits 1
line aux 0
line vty 0 4
 access-class ACL-MGMT in
 transport input ssh
!
ntp source Loopback0
ntp server 10.10.10.11
!
end

NWW-R1#show interfaces GigabitEthernet0/0/0 | include line protocol|address is
GigabitEthernet0/0/0 is down, line protocol is down
  Hardware is C8200L-1N-4T-2x1GE, address is 3c13.cc9a.5e10 (bia 3c13.cc9a.5e10)
NWW-R1#show interfaces GigabitEthernet0/0/1 | include line protocol|address is
GigabitEthernet0/0/1 is down, line protocol is down
  Hardware is C8200L-1N-4T-2x1GE, address is 3c13.cc9a.5e11 (bia 3c13.cc9a.5e11)

NWW-R1#show platform hardware throughput crypto
Current configured crypto throughput level: 100M
     Level is saved, reboot is not required
Current enforced crypto throughput level: 100M
Crypto Throughput is throttled at 100M/100M(200M)
Default Crypto throughput level: 10M
Current boot level is network-advantage

NWW-R1#show startup-config | include hostname|Last
! Last configuration change at 15:20:34 HST Thu Nov 5 2026 by fieldtech
hostname NWW-R1
NWW-R1#dir bootflash: | include cfg|free
   19  -rw-             6871   Nov 5 2026 15:22:10 -10:00  nww-r1-staged.cfg
3904421888 bytes total (2811932672 bytes free)
NWW-R1#exit

==============================================================================
NEW MAIN SWITCH   C9200L-24P-4G, s/n JAE26410XTB   (replaces WS-C3560X-24P)
==============================================================================
NWW-SW1#terminal length 0
NWW-SW1#show version | include Version|uptime|Model Number
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.12.4, RELEASE SOFTWARE (fc3)
NWW-SW1 uptime is 44 minutes
Model Number                       : C9200L-24P-4G

NWW-SW1#show running-config
Building configuration...

Current configuration : 7896 bytes
!
! Last configuration change at 15:34:02 HST Thu Nov 5 2026 by fieldtech
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname NWW-SW1
!
logging buffered 64000
enable secret 9 <removed>
username fieldtech privilege 15 secret 9 <removed>
!
aaa new-model
aaa authentication login default group tacacs+ local
aaa authorization exec default group tacacs+ local if-authenticated
!
clock timezone HST -10 0
no ip domain-lookup
ip domain-name net.mamalaradio.com
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 24576
!
interface GigabitEthernet1/0/1
 description NWW-R1 Gi0/0/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet1/0/2
 description CONSOLE-1 local radio console
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description CONSOLE-2 local radio console (spare)
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description RECORDER voice logger
 switchport access vlan 30
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description AIS-HOST receiver server
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description AIS-DISP wall display
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description PHONE x4401 equipment rm
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description PHONE x4402 front office
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description OFFICE-PC1
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description OFFICE-PC2
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description PRINTER
 switchport access vlan 20
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description CCTV-NVR
 switchport access vlan 50
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description CAM1 gate
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description CAM2 berth 1
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description CAM3 berth 2
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description CAM4 fuel manifold
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description UPS mgmt card
 switchport access vlan 10
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description SITE-ALARM controller
 switchport access vlan 10
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description WX station
 switchport access vlan 40
 switchport mode access
 power inline never
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/1
 description NWW-SW2 RF hut, MM fibre
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet1/1/2
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/3
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.14.10.2 255.255.255.0
!
ip default-gateway 10.14.10.1
no ip http server
no ip http secure-server
!
snmp-server community <removed> RO
snmp-server location Nawiliwili, Kauai
!
tacacs server HNL-TAC
 address ipv4 10.10.10.12
 key 7 <removed>
!
line con 0
 logging synchronous
line vty 0 4
 transport input ssh
line vty 5 15
 transport input ssh
!
ntp server 10.10.10.11
!
end

NWW-SW1#show interfaces status | include 1/0/1 |1/0/24|1/1/1
Gi1/0/1      NWW-R1 Gi0/0/1     notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/24     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/1/1      NWW-SW2 RF hut, MM notconnect   1            auto   auto 1000BaseSX SFP

NWW-SW1#show vtp status
VTP Version capable             : 1 to 3
VTP version running             : 1
VTP Domain Name                 : MRD
VTP Pruning Mode                : Disabled
VTP Traps Generation            : Disabled
Device ID                       : 8c94.61d2.7700
Configuration last modified by 10.15.10.2 at 5-28-26 19:02:11
Local updater ID is 10.14.10.2 on interface Vl10 (lowest numbered VLAN interface found)

Feature VLAN:
--------------
VTP Operating Mode                : Server
Maximum VLANs supported locally   : 512
Number of existing VLANs          : 9
Configuration Revision            : 31
MD5 digest                        : 0xB1 0x44 0x0F 0x7A 0xE6 0x52 0x93 0x2D

NWW-SW1#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi1/1/1
10   MGMT                             active    Gi1/0/17, Gi1/0/18
20   OFFICE-VOICE                     active    Gi1/0/7, Gi1/0/8, Gi1/0/9
                                                Gi1/0/10, Gi1/0/11
30   RADIO                            active    Gi1/0/2, Gi1/0/3, Gi1/0/4
999  UNUSED                           active    Gi1/0/20, Gi1/0/21, Gi1/0/22
                                                Gi1/0/23, Gi1/0/24, Gi1/1/2
                                                Gi1/1/3, Gi1/1/4
1002 fddi-default                     act/unsup 
1003 token-ring-default               act/unsup 
1004 fddinet-default                  act/unsup 
1005 trnet-default                    act/unsup 

NWW-SW1#show ip igmp snooping | begin Global
Global IGMP Snooping configuration:
-------------------------------------------
IGMP snooping                : Enabled
Global PIM Snooping          : Disabled
IGMPv3 snooping              : Enabled
Report suppression           : Enabled
TCN solicit query            : Disabled
TCN flood query count        : 2
Robustness variable          : 2
Last member query count      : 2
Last member query interval   : 1000

NWW-SW1#show power inline | include Available|1.0
Module   Available     Used     Remaining
1           370.0        0.0       370.0
NWW-SW1#dir flash: | include cfg|vlan
   12  -rw-            3052  May 28 2026 09:02:11 -10:00  vlan.dat
   31  -rw-            7896   Nov 5 2026 15:35:20 -10:00  nww-sw1-staged.cfg
NWW-SW1#exit

[end of log]
```

## NWW\_vessel\_movements\_15-30Nov.csv

[Open the file](inputs/NWW_vessel_movements_15-30Nov.csv) · CSV table, 7 KB

| Ref | Harbor | Date | Day | Time\_HST | Move | Vessel | Type | LOA\_ft | Pilot | Cargo\_status | Berth | Agent | Remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| K2611037 | Nawiliwili | 15-Nov-2026 | Sun | 0600 | ARR | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611040 | Nawiliwili | 15-Nov-2026 | Sun | 1830 | DEP | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611043 | Nawiliwili | 16-Nov-2026 | Mon | 0715 | ARR | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | General, boxes | Berth 2 north | Interisland Barge |   |
| K2611046 | Port Allen | 16-Nov-2026 | Mon | 0900 | ARR | S/V NA PALI MIST | Passenger excursion |   | N |   | Port Allen |   |   |
| K2611049 | Nawiliwili | 16-Nov-2026 | Mon | 1500 | DEP | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | Empty boxes | Berth 2 north | Interisland Barge |   |
| K2611052 | Nawiliwili | 16-Nov-2026 | Mon | 2200 | ARR | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611055 | Nawiliwili | 17-Nov-2026 | Tue | 0330 | SHIFT | F/V LADY MAKENA | Fishing vessel | 88 | N | Catch | Small boat hbr | Own |   |
| K2611058 | Nawiliwili | 17-Nov-2026 | Tue | 1100 | ARR | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611061 | Nawiliwili | 17-Nov-2026 | Tue | 2045 | DEP | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611064 | Port Allen | 17-Nov-2026 | Tue | 2100 | ARR | TB MANA 55 / tug HULEIA WIND | Tank barge and tug |   | N |   | Port Allen |   |   |
| K2611067 | Nawiliwili | 18-Nov-2026 | Wed | 0015 | DEP | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency | Shore excursions late return allowed |
| K2611070 | Nawiliwili | 18-Nov-2026 | Wed | 0640 | ARR | M/V ORIENT TERN | Bulk carrier | 590 | Y | Cement | Berth 1 | Aliomanu Agency |   |
| K2611073 | Port Allen | 18-Nov-2026 | Wed | 0800 | DEP | TB MANA 55 / tug HULEIA WIND | Tank barge and tug |   | N |   | Port Allen |   |   |
| K2611076 | Nawiliwili | 18-Nov-2026 | Wed | 2130 | ARR | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611079 | Nawiliwili | 19-Nov-2026 | Thu | 0430 | DEP | M/V ORIENT TERN | Bulk carrier | 590 | Y | Cement | Berth 1 | Aliomanu Agency |   |
| K2611082 | Port Allen | 19-Nov-2026 | Thu | 0630 | DEP | S/V NA PALI MIST | Passenger excursion |   | N |   | Port Allen |   |   |
| K2611085 | Nawiliwili | 19-Nov-2026 | Thu | 0815 | DEP | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611088 | Nawiliwili | 19-Nov-2026 | Thu | 1000 | ARR | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611091 | Nawiliwili | 19-Nov-2026 | Thu | 1420 | SHIFT | Tug LIHUE BOY | Tug, light | 105 | N | None | Tug pier | Huleia Towing |   |
| K2611094 | Nawiliwili | 19-Nov-2026 | Thu | 2315 | ARR | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing | Second half of month fuel |
| K2611097 | Nawiliwili | 20-Nov-2026 | Fri | 0300 | DEP | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611100 | Nawiliwili | 20-Nov-2026 | Fri | 1300 | ARR | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | General, boxes | Berth 2 north | Interisland Barge |   |
| K2611103 | Nawiliwili | 20-Nov-2026 | Fri | 2230 | ARR | M/V WAILELE | Ro-ro vehicle carrier | 579 | Y | Vehicles | Berth 2 south | Aliomanu Agency | Pilot brdg 1 nm off bkwtr |
| K2611106 | Nawiliwili | 21-Nov-2026 | Sat | 0145 | DEP | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611109 | Nawiliwili | 21-Nov-2026 | Sat | 0530 | ARR | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611112 | Nawiliwili | 21-Nov-2026 | Sat | 1115 | DEP | M/V WAILELE | Ro-ro vehicle carrier | 579 | Y | Vehicles | Berth 2 south | Aliomanu Agency |   |
| K2611115 | Nawiliwili | 21-Nov-2026 | Sat | 2030 | DEP | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency | All aboard 2000 |
| K2611118 | Nawiliwili | 21-Nov-2026 | Sat | 2230 | SHIFT | TB LAWAI 20 (spud move, tug LIHUE BOY) | Tank barge and tug | 190 | N | Gas free certificate held | Berth 3 to drydock slip | Huleia Towing | Going to yard |
| K2611121 | Port Allen | 21-Nov-2026 | Sat | 2245 | ARR | Tug ELEELE | Tug, light |   | N |   | Port Allen |   |   |
| K2611124 | Nawiliwili | 21-Nov-2026 | Sat | 2310 | DEP | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | Empty boxes | Berth 2 north | Interisland Barge |   |
| K2611127 | Nawiliwili | 22-Nov-2026 | Sun | 0245 | ARR | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611130 | Nawiliwili | 22-Nov-2026 | Sun | 0700 | ARR | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611133 | Nawiliwili | 22-Nov-2026 | Sun | 1330 | ARR | R/V KILO HOKU II | Research vessel | 186 | N | None | Small boat hbr | Own |   |
| K2611136 | Nawiliwili | 22-Nov-2026 | Sun | 2200 | DEP | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611139 | Nawiliwili | 23-Nov-2026 | Mon | 0630 | ARR | M/V ORIENT TERN | Bulk carrier | 590 | Y | Cement | Berth 1 | Aliomanu Agency |   |
| K2611142 | Nawiliwili | 23-Nov-2026 | Mon | 1500 | DEP | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611145 | Nawiliwili | 23-Nov-2026 | Mon | 2115 | ARR | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611148 | Nawiliwili | 24-Nov-2026 | Tue | 0200 | DEP | M/V ORIENT TERN | Bulk carrier | 590 | Y | Cement | Berth 1 | Aliomanu Agency |   |
| K2611151 | Nawiliwili | 24-Nov-2026 | Tue | 0900 | DEP | R/V KILO HOKU II | Research vessel | 186 | N | None | Small boat hbr | Own |   |
| K2611154 | Nawiliwili | 24-Nov-2026 | Tue | 1100 | ARR | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611157 | Nawiliwili | 24-Nov-2026 | Tue | 2359 | DEP | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611160 | Nawiliwili | 25-Nov-2026 | Wed | 0545 | ARR | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | General, boxes | Berth 2 north | Interisland Barge |   |
| K2611163 | Port Allen | 25-Nov-2026 | Wed | 0700 | ARR | S/V NA PALI MIST | Passenger excursion |   | N |   | Port Allen |   |   |
| K2611166 | Nawiliwili | 25-Nov-2026 | Wed | 1430 | DEP | DB KOOLAU 340 / tug POIPU CHIEF | Deck barge and tug | 340 | N | Empty boxes | Berth 2 north | Interisland Barge |   |
| K2611169 | Nawiliwili | 25-Nov-2026 | Wed | 2330 | DEP | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611172 | Nawiliwili | 26-Nov-2026 | Thu | 0600 | ARR | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency | Thanksgiving, gang starts 0700 Fri |
| K2611175 | Nawiliwili | 26-Nov-2026 | Thu | 1900 | SHIFT | F/V LADY MAKENA | Fishing vessel | 88 | N | Catch | Small boat hbr | Own |   |
| K2611178 | Port Allen | 27-Nov-2026 | Fri | 1000 | DEP | Tug ELEELE | Tug, light |   | N |   | Port Allen |   |   |
| K2611181 | Nawiliwili | 27-Nov-2026 | Fri | 2000 | DEP | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |
| K2611184 | Nawiliwili | 27-Nov-2026 | Fri | 2345 | ARR | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611187 | Nawiliwili | 28-Nov-2026 | Sat | 0530 | ARR | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611190 | Nawiliwili | 28-Nov-2026 | Sat | 1715 | DEP | TB MANA 55 / tug HULEIA WIND | Tank barge and tug | 310 | N | Ballast, not gas free | Berth 3 fuel | Huleia Towing |   |
| K2611193 | Nawiliwili | 28-Nov-2026 | Sat | 2030 | DEP | M/V PACIFIC LEHUA | Passenger cruise | 915 | Y | Passengers | Berth 1 | Aliomanu Agency |   |
| K2611196 | Nawiliwili | 29-Nov-2026 | Sun | 0100 | ARR | M/V WAILELE | Ro-ro vehicle carrier | 579 | Y | Vehicles | Berth 2 south | Aliomanu Agency |   |
| K2611199 | Nawiliwili | 29-Nov-2026 | Sun | 1200 | DEP | M/V WAILELE | Ro-ro vehicle carrier | 579 | Y | Vehicles | Berth 2 south | Aliomanu Agency |   |
| K2611202 | Nawiliwili | 29-Nov-2026 | Sun | 2245 | ARR | TB KEKAHA 80 / tug HULEIA STAR | Tank barge and tug | 385 | N | Petroleum, loaded | Berth 3 fuel | Huleia Towing |   |
| K2611205 | Nawiliwili | 30-Nov-2026 | Mon | 0615 | ARR | M/V KAHAKAI TRADER | Container ship | 712 | Y | Containers | Berth 2 south | Aliomanu Agency |   |

## Shared\_Radio\_Service\_Schedule\_2026.docx

[Open the file](inputs/Shared_Radio_Service_Schedule_2026.docx) · Word document, 38 KB

#### Shared Radio Service Schedule 2026

Māmala Radio & Data LLC, Honolulu. Document SRS-2026, issue 3, effective 1 January 2026. This schedule forms part of every subscriber agreement.

##### 1. The service

1.1 We provide shared VHF marine working channels, recording and AIS at the sites in Annex A. Each site can be worked in two ways. Remote operation means working the site radios from our dispatch room in Honolulu. Local operation means working the same radios from the console at the site.

1.2 Our dispatch room is staffed at all hours. Local consoles are staffed by the subscriber when the subscriber chooses or when section 4 needs it.

##### 2. Charges and credits

2.1 Charges are set out in each subscriber’s order form.

2.2 If we interrupt service outside the limits in section 4, each affected subscriber is credited one month’s charge for the site.

##### 3. Faults

3.1 Report faults to dispatch on 808-555-0100. We aim to start work within 30 minutes.

3.2 Section 4 does not apply to emergency repair.

##### 4. Planned work

4.1 Notice. Subscribers at the site will have written notice of planned work. There will be at least five full business days between the day the notice is sent and the day the work starts. Federal and State holidays are not business days.

4.2 Permitted hours. Planned work is done between 2000 and 0500 Hawaii time.

4.3 Class A movements. No planned work is in progress from two hours before until one hour after the scheduled time of a Class A movement in the same harbor. A Class A movement is an arrival, departure or shift of (a) any vessel with a pilot aboard, or (b) any tank barge, loaded or empty, unless it holds a gas free certificate.

4.4 Remote operation. Planned work may interrupt remote operation at a site for no more than 60 minutes in total in any one night.

4.5 Local operation. While remote operation is interrupted, local operation must be available and an operator listed in Annex B must be at the local console. Local operation itself may be interrupted for no more than 5 minutes at a time and 10 minutes in total in any one night.

4.6 In progress. For 4.2 to 4.5, work is in progress from the first time any equipment carrying the service is disconnected, restarted or reconfigured until service is proved again, including putting back the earlier arrangement if the work is not successful. Fitting or testing equipment that is not connected to anything in service is not restricted.

4.7 Movements check. On the day of the work we confirm the movement list with the harbor agents no earlier than two hours before starting.

4.8 Test calls. Test calls are made on the channel under test, Ch 10 or Ch 14, never on Ch 16. Give our call sign at the start and end of each series of tests.

4.9 Recording. A recording gap of more than 30 minutes is reported to subscribers the next business day.

##### Annex A. Sites

| Site             | Channels   | Call sign | Subscribers                                              |
|------------------|------------|-----------|----------------------------------------------------------|
| Kalaeloa (KHL)   | 10, 14, 77 | WRMR 812  | 6                                                        |
| Nāwiliwili (NWW) | 10, 14     | WRMR 814  | 3: Huleia Towing Co., Interisland Barge, Aliomanu Agency |
| Kahului (OGG)    | 10, 12     | WRMR 813  | 4                                                        |
| Hilo (ITO)       | 10, 12     | WRMR 815  | 3                                                        |
| Kawaihae (KWH)   | 10, 77     | WRMR 816  | 2                                                        |
| Kaunakakai (MKK) | 10         | WRMR 817  | 1                                                        |

##### Annex B. Local console operators, Nāwiliwili

| Operator     | Employer          | Checked out   |
|--------------|-------------------|---------------|
| Lori Pena    | Huleia Towing Co. | 14 March 2026 |
| Diane Santos | Huleia Towing Co. | 14 March 2026 |

## Trouble\_log\_2026.xlsx

[Open the file](inputs/Trouble_log_2026.xlsx) · Excel workbook, 7 KB

**Sheet: 2026**

| Ticket | Date | Time HST | Site | Reported by | What happened | What we did | Closed as | Minutes |
|---|---|---|---|---|---|---|---|---|
| T26-004 | 2026-01-09 | 07:40 | KWH | Dispatch | Ch 77 noisy | Water in antenna connector. Remade and taped | Antenna | 190 |
| T26-011 | 2026-01-27 | 22:15 | MKK | Dispatch | Site dark | Mains fail, UPS ran 2 h 10. Back with mains | Power | 95 |
| T26-019 | 2026-02-17 | 10:30 | NWW | Planned | Added VLAN 999 for unused ports on NWW-SW1 | Config saved | Planned | 0 |
| T26-023 | 2026-02-25 | 15:05 | OGG | Dispatch | Echo on Ch 12 | Two consoles open at once. Told shift | User | 10 |
| T26-031 | 2026-03-12 | 09:20 | ITO | V. Friedman | Main switch fan fail | Fitted our spare C9200L while theirs went for repair | Hardware | 55 |
| T26-038 | 2026-04-02 | 13:45 | KHL | Customer | Console froze | Windows update. Set active hours | PC | 35 |
| T26-047 | 2026-04-30 | 04:10 | KHL | Dispatch | AIS feed stopped | Restarted feed service on 10.10.10.35 | Software | 25 |
| T26-052 | 2026-05-21 | 11:00 | OGG | Dispatch | Phones no dial tone | DHCP service stopped in Honolulu. Restarted | Software | 40 |
| T26-058 | 2026-06-09 | 21:30 | ITO | Planned | Repaired switch back in, spare C9200L returned to shop | Straight swap, 41 min | Planned | 41 |
| T26-060 | 2026-06-13 | 20:40 | ITO | Planned | Router swapped under warranty, same carrier port, config copied over | Up in 26 min. All checks passed | Planned | 26 |
| T26-061 | 2026-06-14 | 06:15 | ITO | A. Butler | No recordings from Hilo since the router swap. Logger pings from its own VLAN only | Logger still held the old router's MAC address for its gateway. It does not act on the router's announcement. Pulled its power, archive caught up by 0700 | Logger | 575 |
| T26-069 | 2026-07-14 | 01:25 | NWW | Dispatch | Lost Nawiliwili, tunnel down | KIF cable fault at Port Allen. Lori Pena worked both channels from the local console the whole time, no trouble. KIF fixed 0430 | Carrier | 185 |
| T26-074 | 2026-07-30 | 16:50 | KWH | Dispatch | Radio 2 gateway not answering | Power cycled by harbor staff | Gateway | 45 |
| T26-080 | 2026-08-11 | 08:30 | NWW | S. Hall | Camera 3 no picture | Corroded RJ45 at the pole. Remade | Cabling | 120 |
| T26-088 | 2026-09-02 | 22:10 | NWW | Planned | IOS update on NWW-R1. Router went down 2210, sat in first boot longer than expected, passing traffic 2227 | Diane Santos on local console said both channels were fine at first, then dead from about 2213. Came back on their own about a minute after the router. Console PC restarted next day to be safe | Console PC | 17 |
| T26-093 | 2026-09-15 | 12:05 | MKK | Dispatch | Choppy audio Ch 10 | Microwave path fade in heavy rain | Weather | 30 |
| T26-097 | 2026-10-01 | 02:40 | OGG | Dispatch | Tunnel down 6 min | KIF maintenance, notice went to old address. Donna updated contacts | Carrier | 6 |
| T26-101 | 2026-10-16 | 09:00 | MKK | Dispatch | Router restarted on its own | Loose power lead | Power | 8 |
| T26-104 | 2026-10-29 | 11:10 | NWW | S. Hall | New carrier box test, loan router | Passed. See KIF report | Planned | 0 |
