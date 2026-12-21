# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CBTS-IT-STD-07\_RevC\_Network\_Build\_Standard.docx

[Open the file](inputs/CBTS-IT-STD-07_RevC_Network_Build_Standard.docx) · Word document, 40 KB

CBTS-IT-STD-07, Revision C. Effective 12 January 2026. Owner: Joyce Roberts, Director of IT and Plant Systems.

#### 1. Scope

**1.1** Applies to every switch installed or replaced at the Sheldon Road site from the effective date. It is written for Cisco IOS XE 17.12 on Catalyst 9000.

**1.2** A build that cannot meet a clause is issued with a numbered departure (section 10). A departure nobody wrote down is a defect.

#### 2. Names and management addresses

| **Device**                 | **Hostname** | **Management address, VLAN 90** |
|----------------------------|--------------|---------------------------------|
| Core 1, Admin MDF          | HOU-ADM-CR1  | 10.20.90.2                      |
| Core 2, Shop 2 data room   | HOU-TS2-CR2  | 10.20.90.3                      |
| Admin access, stack of two | HOU-ADM-AS1  | 10.20.90.21                     |
| Threading Shop 1           | HOU-TS1-AS1  | 10.20.90.22                     |
| Threading Shop 2           | HOU-TS2-AS1  | 10.20.90.23                     |
| Inspection                 | HOU-INS-AS1  | 10.20.90.24                     |
| QA Lab                     | HOU-QAL-AS1  | 10.20.90.25                     |
| Maintenance                | HOU-MNT-AS1  | 10.20.90.26                     |
| Gatehouse                  | HOU-GTH-AS1  | 10.20.90.27                     |
| North Rail Yard            | HOU-YRD-AS1  | 10.20.90.28                     |

**2.1** Access switches are layer 2 only. Their default gateway is 10.20.90.1.

#### 3. Uplinks and fiber

**3.1** Every access switch has two uplinks, one to each core, at 10 Gb/s each.

**3.2** The two uplinks of a closet use different cables. An access switch does not uplink through another access switch.

**3.3** The inter-core link is two 10 Gb/s members in one LACP port-channel. The two members do not share a duct bank, manhole or pole line at any point.

**3.4** An optic is used only within its published reach for the grade of fiber it is on. On single-mode, at least 1.5 dB of the optic's power budget is left after the measured end-to-end loss.

**3.5** Passive patching through an intermediate building is allowed. The schedule shows every panel and strand on the way.

**3.6** Strands carrying fire alarm, process or badge circuits are not network strands and are not moved.

**3.7** A closet in the same room as a core connects to it by direct attach cable.

#### 4. Switching

**4.1** Spanning tree is MST. Region name CBTS, revision 1. CR1 is root for the IST and instance 1 and secondary for instance 2. CR2 is the reverse.

| **Instance** | **VLANs**                              |
|--------------|----------------------------------------|
| 0 (IST)      | everything else, including 998 and 999 |
| 1            | 5, 10, 20, 30, 90                      |
| 2            | 40, 45, 50, 60, 62, 64, 70             |

**4.2** VLAN 999 is the native VLAN on switch-to-switch trunks and carries nothing. VLAN 998 is the parking VLAN. VLAN 1 is not used.

**4.3** VTP is off. DTP is off on every port. Trunks carry the VLANs that are needed across them and no others. A VLAN with no port in the January census is not carried forward.

**4.4** VLAN numbers, names, subnets and gateway addresses do not change in this project.

#### 5. Access ports

**5.1** Closet patching stays where it is, port for port. Old port 17 is new port 17. At Admin, slot 3 of the old chassis becomes stack member 1 and slot 4 becomes member 2. The port description carries over.

**5.2** Every access port has: static access mode, speed and duplex auto, portfast, BPDU guard, and port security with a maximum of 3 addresses, violation restrict.

**5.3** Wireless access point ports are trunks, native VLAN 60, with portfast trunk. Port security does not apply to them.

**5.4** A port with no input for more than 90 days is shut down and put in VLAN 998.

#### 6. Address protection

**6.1** DHCP snooping and dynamic ARP inspection are enabled on VLANs 10, 20, 30, 40, 45, 50 and 70 on every access switch where the VLAN is present. Uplinks are trusted.

#### 7. Gateways

**7.1** Both cores carry every routed VLAN with HSRP version 2. The group number is the VLAN number. The core that is spanning-tree root for a VLAN is its active gateway. Preemption is on, with a delay of at least 120 seconds after reload.

**7.2** The virtual address is .1, CR1 is .2 and CR2 is .3 in each subnet.

**7.3** Every SVI has no ip proxy-arp, no ip redirects and no ip unreachables.

**7.4** Access lists in use on the old gateways are carried over unchanged. Static routes that still lead somewhere are carried over.

#### 8. Management plane

**8.1** SSH version 2 only, from the hosts in access list MGMT-HOSTS. HTTP and HTTPS servers off. Syslog to 10.20.10.44. NTP from 10.20.10.21 and 10.20.10.22. SNMP version 3, authPriv. Time zone CST6CDT.

**8.2** No password, key or community string is written in an issued file. Use a token in double angle brackets, for example \<\<ENABLE_SECRET\>\>.

#### 9. Issued drawings

**9.1** Sheets are ANSI B (11 x 17 in) landscape, PDF, with a title block showing company, sheet title, drawing number, revision, date and author. Numbers for this project are NET-26-001-01 onward.

**9.2** The set has at least: physical and fiber, layer 2, layer 3. Device names, port numbers, strand numbers and addresses on the sheets match the configuration files and the build schedule exactly.

**9.3** Line type or color has one meaning across the set and there is a legend on each sheet.

#### 10. Departures

**10.1** Each departure gives the clause, where it applies, why it cannot be met, what was done instead, the risk left over, and when it can be removed.

##### Revision history

| **Rev** | **Date**        | **Change**                                                                                        |
|---------|-----------------|---------------------------------------------------------------------------------------------------|
| A       | 3 May 2019      | First issue                                                                                       |
| B       | 18 August 2022  | Wireless port rules                                                                               |
| C       | 12 January 2026 | Rewritten for Catalyst 9000. MST replaces rapid PVST+. Section 6 added after the insurer's review |

## CP-104\_Fiber\_Route\_Plan\_Rev2.pdf

[Open the file](inputs/CP-104_Fiber_Route_Plan_Rev2.pdf) · PDF, 51 KB

```
1.1 mi along spur,
not to scale
SHELDON ROAD
PIPE RACKS 1-14
PIPE RACKS 15-38
TRUCK STAGING
RAIL SPUR
N
ADM
Admin / MDF
GTH
Gatehouse
QAL
QA Lab
MNT
Maintenance
TS2
Threading Shop 2
(data room)
INS
Inspection
TS1
Threading Shop 1
YRD
North Rail Yard
office
MH-3
MH-4
MH-5
MH-7
MH-1
MH-2
HH-6
HH-8
SM-01 (24)  SM-02 (12)  MM-04 (12)
SM-01 (24)
MM-04 (12)
SM-02 (12)
SM-03 (12)
SM-03 (12)
SM-04 (12)
SM-05 (12)
SM-06 (6)
SM-07 (6), on poles
MM-01 (12)
MM-02 (6)
MM-03 (12)
ROUTES
Duct bank A, 1998, 4 x 4 in. MH-3, MH-4, MH-5
Duct bank B, 2013. MH-1, MH-2
Duct C to TS1. Pole line (dashed) to YRD
Duct D, 2011/2014. Starts at MH-4. MH-7
Duct E, 1998. HH-8
Duct F, 1998/2017. HH-6
NOTES
1. Number in brackets is strand count. Cable to panel ends and
    test results are in BP-2611.
2. Duct A is full MH-3 to MH-4. SM-01 re-racked in MH-4 after
    the September 2023 dig-in.
3. Patch panels: ADM MDF rack 1, TS2 data room rack 1, one wall
    cabinet in every other building.
4. Routes walked 14 January 2026.
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049
FIBER ROUTE PLAN, AS FOUND
Dwg CP-104   Rev 2   16 Jan 2026   Scale: none
Brazos Point Cabling, job BP-2611. Drawn R. Salas, checked D. Park
```

## Core\_PO\_money\_left\_and\_quote.eml

[Open the file](inputs/Core_PO_money_left_and_quote.eml) · email, 2 KB

```
From: Mary Guerrero <mguerrero@carpentersbayoutubular.com>
To: Joyce Roberts <jroberts@carpentersbayoutubular.com>
Cc: Vikram Rose <vrose@carpentersbayoutubular.com>, Shirley Lynch <slynch@carpentersbayoutubular.com>
Date: Fri, 06 Feb 2026 10:14:37 -0600
Subject: Core PO - money left and quote

Joyce,

Everything on PO 26-0117 is in the cage, count attached to the receiving
report. Shirley says there is $2,500.00 left on the project and that is the
number. Anything over it goes back to the March capital meeting, which is
after your date.

If Vikram needs odds and ends this is what Gulfline Data Supply quoted today,
good through 27 February. Price each, freight included.

  Part                    Each       Availability
  ----------------------  ---------  ---------------------------
  GLC-LH-SMD              $189.00    stock, 3 days
  GLC-SX-MMD              $142.00    stock, 3 days
  SFP-10G-SR-S            $335.00    stock, 3 days
  SFP-10G-LR-S            $640.00    10 weeks
  SFP-10G-LRM             $410.00    stock, 3 days
  SFP-10G-BX10D-I         $585.00    12 weeks
  SFP-10G-BX10U-I         $585.00    12 weeks
  Mode-conditioning cord,
   62.5 SC to LC, 3 m     $74.00     stock, 5 days
  Mode-conditioning cord,
   50 SC to LC, 3 m       $74.00     stock, 5 days
  PWR-C1-715WAC-P         $905.00    stock, 4 days
  SFP-H10GB-CU3M          $62.00     stock, 3 days

Nothing already received can go back, the boxes are open.

Mary Guerrero
Purchasing
```

## Fiber\_Test\_Results\_2026-01-16.xlsx

[Open the file](inputs/Fiber_Test_Results_2026-01-16.xlsx) · Excel workbook, 11 KB

**Sheet: Cables**

| Carpenters Bayou Tubular Services - Fiber plant test |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Brazos Point Cabling, job BP-2611. Tested 12 to 16 January 2026. Tech: R. Salas. OTDR: EXFO MaxTester 730C. OLTS: Fluke CertiFiber Pro |   |   |   |   |   |   |   |
| Routes are on drawing CP-104. Lengths are sheath lengths, panel to panel, slack included. |   |   |   |   |   |   |   |
| Cable | From panel | To panel | Fiber | Strands | Length, m | Installed | Panel connector |
| SM-01 | ADM (Admin MDF) | TS2 (Shop 2 data room) | SM OS2 | 24 | 640 | 2009 | LC/UPC |
| SM-02 | ADM (Admin MDF) | INS | SM OS2 | 12 | 525 | 2011 | LC/UPC |
| SM-03 | INS | TS2 (Shop 2 data room) | SM OS2 | 12 | 355 | 2014 | LC/UPC |
| SM-04 | ADM (Admin MDF) | MNT | SM OS2 | 12 | 470 | 2013 | LC/UPC |
| SM-05 | MNT | TS2 (Shop 2 data room) | SM OS2 | 12 | 420 | 2013 | LC/UPC |
| SM-06 | TS2 (Shop 2 data room) | TS1 | SM OS2 | 6 | 290 | 2009 | LC/UPC |
| SM-07 | TS2 (Shop 2 data room) | YRD (North Rail Yard) | SM OS2 | 6 | 1880 | 2012 | LC/UPC |
| MM-01 | ADM (Admin MDF) | GTH | MM 62.5/125 OM1 | 12 | 312 | 1998 | SC |
| MM-02 | ADM (Admin MDF) | QAL | MM 62.5/125 OM1 | 6 | 238 | 1998 | SC |
| MM-03 | TS2 (Shop 2 data room) | QAL | MM 50/125 OM3 | 12 | 262 | 2017 | LC |
| MM-04 | ADM (Admin MDF) | TS2 (Shop 2 data room) | MM 62.5/125 OM1 | 12 | 655 | 1998 | SC |

**Sheet: Strands**

| Strand results |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Loss is end to end, one-jumper reference, so both panel connections are in the number. Worst of two directions. |   |   |   |   |   |   |
| Single-mode tested at 1310 / 1550 nm. Multimode tested at 850 / 1300 nm. |   |   |   |   |   |   |
| Cable | Strand | Short wavelength loss, dB | Long wavelength loss, dB | Result | In use by | Remark |
| SM-01 | 1 | 0.96 | 0.74 | PASS | LIVE - HOU-CORE1 Gi2/1 to HOU-TS2-SW01 |   |
| SM-01 | 2 | 1.08 | 0.71 | PASS | LIVE - HOU-CORE1 Gi2/1 to HOU-TS2-SW01 |   |
| SM-01 | 3 | 1.04 | 0.8 | PASS | LIVE - HOU-CORE1 Gi2/2 to HOU-TS1-SW01 (patched at TS2 to SM-06 1/2) |   |
| SM-01 | 4 | 0.86 | 0.84 | PASS | LIVE - HOU-CORE1 Gi2/2 to HOU-TS1-SW01 (patched at TS2 to SM-06 1/2) |   |
| SM-01 | 5 | 0.86 | 0.82 | PASS | LIVE - HOU-CORE1 Gi2/6 to HOU-YRD-SW01 (patched at TS2 to SM-07 1/2) |   |
| SM-01 | 6 | 0.87 | 0.72 | PASS | LIVE - HOU-CORE1 Gi2/6 to HOU-YRD-SW01 (patched at TS2 to SM-07 1/2) |   |
| SM-01 | 7 | 1 | 0.94 | PASS | Fire alarm, FACP-1 to FACP-3 |   |
| SM-01 | 8 | 0.89 | 0.76 | PASS | Fire alarm, FACP-1 to FACP-3 |   |
| SM-01 | 9 | 1.07 | 0.98 | PASS |   |   |
| SM-01 | 10 | 1.05 | 0.81 | PASS |   |   |
| SM-01 | 11 | 1.2 | 0.7 | PASS |   |   |
| SM-01 | 12 | 1.15 | 0.78 | PASS |   |   |
| SM-01 | 13 | 0.9 | 0.73 | PASS |   |   |
| SM-01 | 14 | 0.96 | 0.94 | PASS |   |   |
| SM-01 | 15 | 7.5 | 8.83 | FAIL |   | High loss, re-splice needed |
| SM-01 | 16 | 7.6 | 8.18 | FAIL |   | High loss, re-splice needed |
| SM-01 | 17 | 7.7 | 9.08 | FAIL |   | High loss, re-splice needed |
| SM-01 | 18 | 7.8 | 9.06 | FAIL |   | High loss, re-splice needed |
| SM-01 | 19 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 20 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 21 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 22 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 23 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 24 |   |   | FAIL |   | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-02 | 1 | 0.95 | 0.89 | PASS | LIVE - HOU-CORE1 Gi2/3 to HOU-INS-SW01 |   |
| SM-02 | 2 | 0.86 | 0.81 | PASS | LIVE - HOU-CORE1 Gi2/3 to HOU-INS-SW01 |   |
| SM-02 | 3 | 0.82 | 0.87 | PASS |   |   |
| SM-02 | 4 | 1.08 | 0.84 | PASS |   |   |
| SM-02 | 5 | 1.12 | 0.76 | PASS |   |   |
| SM-02 | 6 | 1.05 | 0.84 | PASS |   |   |
| SM-02 | 7 | 1.01 | 0.8 | PASS | Hydrotest Modbus converter pair |   |
| SM-02 | 8 | 1.11 | 0.95 | PASS | Hydrotest Modbus converter pair |   |
| SM-02 | 9 | 0.97 | 0.86 | PASS | Badge system panel loop |   |
| SM-02 | 10 | 0.83 | 0.88 | PASS | Badge system panel loop |   |
| SM-02 | 11 | 8.1 | 9.67 | FAIL |   | High loss, re-splice needed |
| SM-02 | 12 | 8.2 | 9.57 | FAIL |   | High loss, re-splice needed |
| SM-03 | 1 | 0.75 | 0.77 | PASS | Hydrotest Modbus converter pair |   |
| SM-03 | 2 | 0.8 | 0.66 | PASS | Hydrotest Modbus converter pair |   |
| SM-03 | 3 | 0.77 | 0.86 | PASS |   |   |
| SM-03 | 4 | 0.79 | 0.7 | PASS |   |   |
| SM-03 | 5 | 0.88 | 0.89 | PASS |   |   |
| SM-03 | 6 | 0.77 | 0.76 | PASS |   |   |
| SM-03 | 7 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-03 | 8 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-03 | 9 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-03 | 10 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-03 | 11 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-03 | 12 |   |   | NOT TERM |   | Not terminated, coiled in tray |
| SM-04 | 1 | 0.87 | 0.8 | PASS | LIVE - HOU-CORE1 Gi2/5 to HOU-MNT-SW01 |   |
| SM-04 | 2 | 1 | 0.73 | PASS | LIVE - HOU-CORE1 Gi2/5 to HOU-MNT-SW01 |   |
| SM-04 | 3 | 0.79 | 0.78 | PASS |   |   |
| SM-04 | 4 | 0.92 | 0.82 | PASS |   |   |
| SM-04 | 5 | 1.13 | 0.86 | PASS |   |   |
| SM-04 | 6 | 0.97 | 0.84 | PASS |   |   |
| SM-04 | 7 | 1.03 | 0.67 | PASS | Fire alarm, FACP-1 to FACP-2 |   |
| SM-04 | 8 | 1.11 | 0.89 | PASS | Fire alarm, FACP-1 to FACP-2 |   |

… (70 more rows in the original file)

## HOU-CORE1\_running-config\_2026-01-28.txt

[Open the file](inputs/HOU-CORE1_running-config_2026-01-28.txt) · text, 24 KB

```
HOU-CORE1#terminal length 0
HOU-CORE1#show running-config
Building configuration...

Current configuration : 31874 bytes
!
! Last configuration change at 16:42:08 CST Thu Nov 13 2025 by tmorris
! NVRAM config last updated at 16:43:51 CST Thu Nov 13 2025 by tmorris
!
upgrade fpd auto
version 12.2
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
service counters max age 5
!
hostname HOU-CORE1
!
boot-start-marker
boot system flash sup-bootdisk:s72033-ipservicesk9_wan-mz.122-33.SXJ10.bin
boot-end-marker
!
security passwords min-length 8
logging buffered 65536 informational
enable secret 5 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
clock timezone CST -6
clock summer-time CDT recurring
ip subnet-zero
no ip source-route
!
ip multicast-routing
ip ssh time-out 60
ip ssh version 2
no ip domain-lookup
ip domain-name carpentersbayoutubular.com
vtp domain CBTS
vtp mode transparent
mls ip cef load-sharing full simple
no mls flow ip
mls qos
mls cef error action reset
!
username tmorris privilege 15 secret 5 <removed>
username vrose privilege 15 secret 5 <removed>
!
redundancy
 keepalive-enable
 mode sso
 main-cpu
  auto-sync running-config
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
diagnostic bootup level minimal
port-channel per-module load-balance
!
vlan internal allocation policy ascending
!
vlan 5
 name FW-TRANSIT
!
vlan 10
 name SERVERS
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 35
 name WELD-SHOP
!
vlan 40
 name SHOPFLOOR
!
vlan 45
 name EMI
!
vlan 50
 name CCTV
!
vlan 60
 name AP-MGMT
!
vlan 62
 name WIFI-CORP
!
vlan 64
 name WIFI-GUEST
!
vlan 70
 name SCALE-BADGE
!
vlan 77
 name BAYTOWN-EXT
!
vlan 90
 name NET-MGMT
!
interface Loopback0
 description NMS SOURCE
 ip address 10.20.255.1 255.255.255.255
!
interface GigabitEthernet2/1
 description UPLINK HOU-TS2-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/2
 description UPLINK HOU-TS1-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/3
 description UPLINK HOU-INS-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/4
 description UPLINK HOU-QAL-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/5
 description UPLINK HOU-MNT-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/6
 description UPLINK HOU-YRD-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/7
 description UPLINK HOU-GTH-SW01
 switchport
 switchport trunk encapsulation dot1q
 switchport mode trunk
 mls qos trust dscp
!
interface GigabitEthernet2/8
 no ip address
 shutdown
!
interface GigabitEthernet2/9
 no ip address
 shutdown
!
interface GigabitEthernet2/10
 no ip address
 shutdown
!
interface GigabitEthernet2/11
 no ip address
 shutdown
!
interface GigabitEthernet2/12
 no ip address
 shutdown
!
interface GigabitEthernet2/13
 no ip address
 shutdown
!
interface GigabitEthernet2/14
 no ip address
 shutdown
!
interface GigabitEthernet2/15
 no ip address
 shutdown
!
interface GigabitEthernet2/16
 no ip address
 shutdown
!
interface GigabitEthernet2/17
 no ip address
 shutdown
!
interface GigabitEthernet2/18
 no ip address
 shutdown
!
interface GigabitEthernet2/19
 no ip address
 shutdown
!
interface GigabitEthernet2/20
 no ip address
 shutdown
!
interface GigabitEthernet2/21
 no ip address
 shutdown
!
interface GigabitEthernet2/22
 no ip address
 shutdown
!
interface GigabitEthernet2/23
 no ip address
 shutdown
!
interface GigabitEthernet2/24
 no ip address
 shutdown
!
interface GigabitEthernet3/1
 description FRONT DESK X4101
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/2
 description AR X4102
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/3
 description AR X4103
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/4
 description AP X4104
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/5
 description PAYROLL X4105
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/6
 description HR X4106
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/7
 description HR X4107
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/8
 description CONTROLLER X4108
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/9
 description BUYER X4109
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/10
 description BUYER X4110
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/11
 description IT X4111
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/12
 description IT X4112
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/13
 description CONF A X4113
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/14
 description SALES X4114
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/15
 description SALES X4115
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/16
 description SALES X4116
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/17
 description INSIDE SALES X4117
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/18
 description INSIDE SALES X4118
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/19
 description TRAFFIC X4119
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/20
 description TRAFFIC X4120
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/21
 description VP OPS X4121
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/22
 description PRESIDENT X4122
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/23
 description EA X4123
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/24
 description SAFETY X4124
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet3/25
 description AP-ADMIN-01
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/26
 description AP-ADMIN-02
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/27
 description AP-ADMIN-03
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/28
 description AP-ADMIN-04
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/29
 description AP-ADMIN-05
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/30
 description AP-ADMIN-06
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet3/31
 description IT BENCH 1
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/32
 description IT BENCH 2
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/33
 description IT BENCH 3
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/34
 description IT BENCH 4
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/35
 description IT BENCH 5
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/36
 description OLD FAX ATA
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/37
 description HOUESX1-NIC1
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/38
 description HOUESX1-NIC2
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/39
 description HOUESX2-NIC1
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/40
 description HOUESX2-NIC2
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/41
 description HOUDC01
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/42
 description HOUDC02
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/43
 description HOUDNC01
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/44
 description NVR-01
 switchport
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/45
 description FW-A INSIDE
 switchport
 switchport access vlan 5
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/46
 description FW-B INSIDE
 switchport
 switchport access vlan 5
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/47
 description FW-A GUEST
 switchport
 switchport access vlan 64
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet3/48
 description FW-B GUEST
 switchport
 switchport access vlan 64
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/1
 description CUBE X4125
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/2
 description DESK X4126
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/3
 description SUPV X4127
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/4
 description OFFICE X4128
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/5
 description SUPV X4129
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/6
 description CUBE X4130
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/7
 description DESK X4131
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/8
 description SUPV X4132
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/9
 description OFFICE X4133
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/10
 description SUPV X4134
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/11
 description DESK X4135
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/12
 description OFFICE X4136
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/13
 description OFFICE X4137
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/14
 description DESK X4138
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/15
 description OFFICE X4139
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/16
 description DESK X4140
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/17
 description OFFICE X4141
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/18
 description CUBE X4142
 switchport
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 mls qos trust cos
 spanning-tree portfast edge
!
interface GigabitEthernet4/19
 description AP-ADMIN-01
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet4/20
 description AP-ADMIN-02
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet4/21
 description AP-ADMIN-03
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet4/22
 description AP-ADMIN-04
 switchport
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport mode trunk
 mls qos trust dscp
 spanning-tree portfast edge trunk
!
interface GigabitEthernet4/23
 description CAM-001
 switchport
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/24
 description CAM-002
 switchport
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/25
 description CAM-003
 switchport
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/26
 description CAM-004
 switchport
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/27
 description PRT FRONT OFFICE
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/28
 description PRT ACCOUNTING
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/29
 description PRT SALES
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/30
 description PLOTTER ENGR
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/31
 description WLC-01
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/32
 description ERP HOSTING RTR
 switchport
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/33
 description UPS NMC
 switchport
 switchport access vlan 90
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/34
 description RACK PDU
 switchport
 switchport access vlan 90
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/35
 description TRAINING RM 1
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/36
 description TRAINING RM 2
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/37
 description TRAINING RM 3
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/38
 description TRAINING RM 4
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/39
 description TRAINING RM 5
 switchport
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast edge
!
interface GigabitEthernet4/40

… (the rest is in the original file)
```

## HOU-CORE1\_show-capture\_2026-01-28.txt

[Open the file](inputs/HOU-CORE1_show-capture_2026-01-28.txt) · text, 36 KB

```
HOU-CORE1#terminal length 0
HOU-CORE1#show clock
.14:07:22.418 CST Wed Jan 28 2026
HOU-CORE1#show module
Mod Ports Card Type                              Model              Serial No.
--- ----- -------------------------------------- ------------------ -----------
  2   24  CEF720 24 port 1000mb SFP              WS-X6724-SFP       SAL1342K7QN
  3   48  48-port 10/100/1000 RJ45 EtherModule   WS-X6148E-GE-AT    SAL1510NB3V
  4   48  48-port 10/100/1000 RJ45 EtherModule   WS-X6148E-GE-AT    SAL1510NB8D
  5    2  Supervisor Engine 720 (Active)         WS-SUP720-3B       SAL1338HQ2C

HOU-CORE1#show interfaces status module 2

Port    Name               Status       Vlan       Duplex  Speed Type
Gi2/1    UPLINK HOU-TS2-SW0 connected    trunk        full   1000 1000BaseLH
Gi2/2    UPLINK HOU-TS1-SW0 connected    trunk        full   1000 1000BaseLH
Gi2/3    UPLINK HOU-INS-SW0 connected    trunk        full   1000 1000BaseLH
Gi2/4    UPLINK HOU-QAL-SW0 connected    trunk        full   1000 1000BaseSX
Gi2/5    UPLINK HOU-MNT-SW0 connected    trunk        full   1000 1000BaseLH
Gi2/6    UPLINK HOU-YRD-SW0 connected    trunk        full   1000 1000BaseLH
Gi2/7    UPLINK HOU-GTH-SW0 connected    trunk        full   1000 1000BaseSX
Gi2/8                       disabled     1            full   1000 No Transceiver
Gi2/9                       disabled     1            full   1000 No Transceiver
Gi2/10                      disabled     1            full   1000 No Transceiver
Gi2/11                      disabled     1            full   1000 No Transceiver
Gi2/12                      disabled     1            full   1000 No Transceiver
Gi2/13                      disabled     1            full   1000 No Transceiver
Gi2/14                      disabled     1            full   1000 No Transceiver
Gi2/15                      disabled     1            full   1000 No Transceiver
Gi2/16                      disabled     1            full   1000 No Transceiver
Gi2/17                      disabled     1            full   1000 No Transceiver
Gi2/18                      disabled     1            full   1000 No Transceiver
Gi2/19                      disabled     1            full   1000 No Transceiver
Gi2/20                      disabled     1            full   1000 No Transceiver
Gi2/21                      disabled     1            full   1000 No Transceiver
Gi2/22                      disabled     1            full   1000 No Transceiver
Gi2/23                      disabled     1            full   1000 No Transceiver
Gi2/24                      disabled     1            full   1000 No Transceiver

HOU-CORE1#show interfaces counters errors | include Port|Gi2/[1-7] 

Port        Align-Err     FCS-Err    Xmit-Err     Rcv-Err  UnderSize  OutDiscards
Gi2/1               0           0           0           0          0            0
Gi2/2               0           0           0           0          0           14
Gi2/3               0           0           0           0          0            0
Gi2/4               0           0           0           0          0            0
Gi2/5               0           0           0           0          0            0
Gi2/6               0           3           0           3          0            0
Gi2/7               0       81946           0       82011          0            0
HOU-CORE1#show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
HOU-TS2-SW01     Gig 2/1           137          S I      WS-C2960S Gig 1/0/49
HOU-TS1-SW01     Gig 2/2           159          S I      WS-C2960S Gig 1/0/49
HOU-INS-SW01     Gig 2/3           156          S I      WS-C2960S Gig 1/0/49
HOU-QAL-SW01     Gig 2/4           130          S I      WS-C2960S Gig 1/0/25
HOU-MNT-SW01     Gig 2/5           145          S I      WS-C2960S Gig 1/0/25
HOU-YRD-SW01     Gig 2/6           160          S I      WS-C2960S Gig 1/0/49
HOU-GTH-SW01     Gig 2/7           152          S I      WS-C2960S Gig 1/0/25
HOU-WLC-01       Gig 4/31          144           H        C9800-L-C Gig 0/0/0

HOU-CORE1#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    
5    FW-TRANSIT                       active    Gi3/45, Gi3/46
10   SERVERS                          active    Gi3/37, Gi3/38, Gi3/39, Gi3/40
                                                Gi3/41, Gi3/42, Gi3/43, Gi4/31
                                                Gi4/32
20   OFFICE                           active    Gi3/1, Gi3/2, Gi3/3, Gi3/4
                                                Gi3/5, Gi3/6, Gi3/7, Gi3/8
                                                Gi3/9, Gi3/10, Gi3/11, Gi3/12
                                                Gi3/13, Gi3/14, Gi3/15, Gi3/16
                                                Gi3/17, Gi3/18, Gi3/19, Gi3/20
                                                Gi3/21, Gi3/22, Gi3/23, Gi3/24
                                                Gi3/31, Gi3/32, Gi3/33, Gi3/34
                                                Gi3/35, Gi3/36, Gi4/1, Gi4/2
                                                Gi4/3, Gi4/4, Gi4/5, Gi4/6
                                                Gi4/7, Gi4/8, Gi4/9, Gi4/10
                                                Gi4/11, Gi4/12, Gi4/13, Gi4/14
                                                Gi4/15, Gi4/16, Gi4/17, Gi4/18
                                                Gi4/27, Gi4/28, Gi4/29, Gi4/30
                                                Gi4/35, Gi4/36, Gi4/37, Gi4/38
                                                Gi4/39, Gi4/40, Gi4/41, Gi4/42
                                                Gi4/43, Gi4/44, Gi4/45, Gi4/46
                                                Gi4/47, Gi4/48
30   VOICE                            active    
35   WELD-SHOP                        active    
40   SHOPFLOOR                        active    
45   EMI                              active    
50   CCTV                             active    Gi3/44, Gi4/23, Gi4/24, Gi4/25
                                                Gi4/26
60   AP-MGMT                          active    
62   WIFI-CORP                        active    
64   WIFI-GUEST                       active    Gi3/47, Gi3/48
70   SCALE-BADGE                      active    
77   BAYTOWN-EXT                      active    
90   NET-MGMT                         active    Gi4/33, Gi4/34
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup

HOU-CORE1#show ip interface brief | exclude unassigned
Interface              IP-Address      OK? Method Status                Protocol
Vlan5                  10.20.5.2       YES NVRAM  up                    up
Vlan10                 10.20.10.1      YES NVRAM  up                    up
Vlan20                 10.20.20.1      YES NVRAM  up                    up
Vlan30                 10.20.30.1      YES NVRAM  up                    up
Vlan35                 10.20.35.1      YES NVRAM  up                    up
Vlan40                 10.20.40.254    YES manual up                    up
Vlan45                 10.20.45.1      YES manual up                    up
Vlan50                 10.20.50.1      YES NVRAM  up                    up
Vlan60                 10.20.60.1      YES NVRAM  up                    up
Vlan62                 10.20.62.1      YES NVRAM  up                    up
Vlan70                 10.20.70.1      YES manual up                    up
Vlan90                 10.20.90.1      YES NVRAM  up                    up
Loopback0              10.20.255.1     YES NVRAM  up                    up

HOU-CORE1#show ip route static
     172.16.0.0/22 is subnetted, 1 subnets
S       172.16.8.0 [1/0] via 10.20.10.9
     10.0.0.0/8 is variably subnetted, 15 subnets, 6 masks
S       10.30.0.0/16 [1/0] via 10.20.90.250
S    192.168.77.0/24 [1/0] via 10.20.70.6
S*   0.0.0.0/0 [1/0] via 10.20.5.1

HOU-CORE1#show ip igmp interface | include Vlan|querier|version
Vlan20 is up, line protocol is up
  Current IGMP host version is 2
  IGMP querying router is 10.20.20.1 (this system)
Vlan45 is up, line protocol is up
  Current IGMP host version is 2
  IGMP querying router is 10.20.45.1 (this system)

HOU-CORE1#show ip igmp groups
IGMP Connected Group Membership
Group Address    Interface                Uptime    Expires   Last Reporter
239.192.45.2     Vlan20                   6w2d      00:02:41  10.20.21.44
239.192.45.2     Vlan45                   11w4d     00:02:37  10.20.45.11
239.192.45.3     Vlan20                   6w2d      00:02:44  10.20.21.44
239.192.45.3     Vlan45                   11w4d     00:02:39  10.20.45.13
239.192.45.4     Vlan20                   6w2d      00:02:38  10.20.21.44
239.192.45.4     Vlan45                   11w4d     00:02:42  10.20.45.15
239.255.255.250  Vlan20                   11w4d     00:02:40  10.20.20.63
224.0.1.40       Vlan20                   11w4d     00:02:45  10.20.20.1

HOU-CORE1#show ip mroute 239.192.45.2
IP Multicast Routing Table
Flags: D - Dense, S - Sparse, B - Bidir Group, s - SSM Group, C - Connected,
       L - Local, P - Pruned, R - RP-bit set, F - Register flag, T - SPT-bit set
 Timers: Uptime/Expires
 Interface state: Interface, Next-Hop or VCD, State/Mode

(*, 239.192.45.2), 11w4d/stopped, RP 0.0.0.0, flags: DC
  Incoming interface: Null, RPF nbr 0.0.0.0
  Outgoing interface list:
    Vlan20, Forward/Sparse-Dense, 6w2d/00:00:00
    Vlan45, Forward/Sparse-Dense, 11w4d/00:00:00

(10.20.45.2, 239.192.45.2), 4d06h/00:02:58, flags: CT
  Incoming interface: Vlan45, RPF nbr 0.0.0.0
  Outgoing interface list:
    Vlan20, Forward/Sparse-Dense, 4d06h/00:00:00

HOU-CORE1#show ip traffic | begin ARP statistics
ARP statistics:
  Rcvd: 4471902 requests, 1180344 replies, 61 reverse, 0 other
  Sent: 902816 requests, 2266071 replies (58113 proxy), 0 reverse
  Drop due to input queue full: 0

HOU-CORE1#show arp
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.20.5.1             126   001b.1700.0130  ARPA   Vlan5
Internet  10.20.5.2               -   0019.a9c4.3c00  ARPA   Vlan5
Internet  10.20.5.3               9   001b.17f0.4f1a  ARPA   Vlan5
Internet  10.20.5.4              34   001b.170a.3a24  ARPA   Vlan5
Internet  10.20.10.1              -   0019.a9c4.3c00  ARPA   Vlan10
Internet  10.20.10.9            162   e0d9.e34c.53b9  ARPA   Vlan10
Internet  10.20.10.11           182   f48e.38bc.a5a4  ARPA   Vlan10
Internet  10.20.10.12           201   f48e.3812.7d4b  ARPA   Vlan10
Internet  10.20.10.21            34   f48e.3839.ca6a  ARPA   Vlan10
Internet  10.20.10.22           224   f48e.388a.174c  ARPA   Vlan10
Internet  10.20.10.25           235   0050.569d.13d7  ARPA   Vlan10
Internet  10.20.10.28           109   0050.561d.4078  ARPA   Vlan10
Internet  10.20.10.30           101   0050.567d.b47c  ARPA   Vlan10
Internet  10.20.10.31           186   0050.56bb.2557  ARPA   Vlan10
Internet  10.20.10.35            93   f48e.38fc.dc6a  ARPA   Vlan10
Internet  10.20.10.36           205   0050.563f.6fa1  ARPA   Vlan10
Internet  10.20.10.44           147   0050.561d.59ac  ARPA   Vlan10
Internet  10.20.10.46           113   0050.5679.b641  ARPA   Vlan10
Internet  10.20.10.50            54   e0d9.e356.226b  ARPA   Vlan10
Internet  10.20.20.1              -   0019.a9c4.3c00  ARPA   Vlan20
Internet  10.20.20.41            16   e454.e856.53e0  ARPA   Vlan20
Internet  10.20.20.42             3   e454.e8e4.ddd8  ARPA   Vlan20
Internet  10.20.20.43           214   8c04.ba63.7632  ARPA   Vlan20
Internet  10.20.20.44            66   8c04.bab9.a3bc  ARPA   Vlan20
Internet  10.20.20.45            59   d4be.d92c.fab1  ARPA   Vlan20
Internet  10.20.20.46           183   8c04.ba00.8edd  ARPA   Vlan20
Internet  10.20.20.47           101   d4be.d9ce.07fc  ARPA   Vlan20
Internet  10.20.20.48           220   e454.e81c.90b7  ARPA   Vlan20
Internet  10.20.20.49            59   8c04.ba18.6a00  ARPA   Vlan20
Internet  10.20.20.50            38   d4be.d9ff.cb2f  ARPA   Vlan20
Internet  10.20.20.51            99   d4be.d900.e24d  ARPA   Vlan20
Internet  10.20.20.52             3   8c04.bad9.016a  ARPA   Vlan20
Internet  10.20.20.53           198   d4be.d9d2.554b  ARPA   Vlan20
Internet  10.20.20.54           151   e454.e88f.5131  ARPA   Vlan20
Internet  10.20.20.55            77   8c04.bae3.1383  ARPA   Vlan20
Internet  10.20.20.56           152   d4be.d93f.b21b  ARPA   Vlan20
Internet  10.20.20.57           184   d4be.d945.a01f  ARPA   Vlan20
Internet  10.20.20.58           235   d4be.d97e.6deb  ARPA   Vlan20
Internet  10.20.20.59           224   d4be.d90b.5580  ARPA   Vlan20
Internet  10.20.20.60            99   e454.e867.a818  ARPA   Vlan20
Internet  10.20.20.61           111   e454.e8c7.cf75  ARPA   Vlan20
Internet  10.20.20.62           160   8c04.ba32.bc49  ARPA   Vlan20
Internet  10.20.20.63            77   8c04.ba2f.422b  ARPA   Vlan20
Internet  10.20.20.64           213   d4be.d916.0238  ARPA   Vlan20
Internet  10.20.20.65           146   8c04.ba2e.cb9f  ARPA   Vlan20
Internet  10.20.20.66           149   e454.e8e4.4115  ARPA   Vlan20
Internet  10.20.20.67            59   e454.e8fa.fd96  ARPA   Vlan20
Internet  10.20.20.68           174   d4be.d9f3.29ef  ARPA   Vlan20
Internet  10.20.20.69           237   8c04.ba50.d79b  ARPA   Vlan20
Internet  10.20.20.70           219   8c04.ba42.9230  ARPA   Vlan20
Internet  10.20.20.71           171   e454.e889.b481  ARPA   Vlan20
Internet  10.20.20.72            68   d4be.d9f2.451e  ARPA   Vlan20
Internet  10.20.20.73            72   e454.e80b.56a0  ARPA   Vlan20
Internet  10.20.20.74            31   e454.e869.3612  ARPA   Vlan20
Internet  10.20.20.75            16   8c04.ba65.0cbc  ARPA   Vlan20
Internet  10.20.20.76           123   8c04.ba91.ade6  ARPA   Vlan20
Internet  10.20.20.77           218   8c04.ba6d.e1ad  ARPA   Vlan20
Internet  10.20.20.78           236   e454.e855.1432  ARPA   Vlan20
Internet  10.20.20.79             9   e454.e8be.89d0  ARPA   Vlan20
Internet  10.20.20.80            27   d4be.d96d.331c  ARPA   Vlan20
Internet  10.20.20.81           133   8c04.baf8.dbe8  ARPA   Vlan20
Internet  10.20.20.82           140   e454.e83e.d80d  ARPA   Vlan20
Internet  10.20.20.83             2   8c04.bae4.a565  ARPA   Vlan20
Internet  10.20.20.84           148   d4be.d9ad.2c36  ARPA   Vlan20
Internet  10.20.20.85             5   d4be.d9c2.3e3d  ARPA   Vlan20
Internet  10.20.20.86           157   8c04.baed.ca27  ARPA   Vlan20
Internet  10.20.20.87            81   d4be.d903.73cf  ARPA   Vlan20
Internet  10.20.20.88            93   d4be.d9d0.266e  ARPA   Vlan20
Internet  10.20.20.89           194   8c04.ba93.0c9b  ARPA   Vlan20
Internet  10.20.20.90           216   d4be.d991.16ea  ARPA   Vlan20
Internet  10.20.20.91            82   d4be.d96e.ea48  ARPA   Vlan20
Internet  10.20.20.92            85   e454.e8e5.f8b5  ARPA   Vlan20
Internet  10.20.20.93           172   d4be.d9e1.fd7c  ARPA   Vlan20
Internet  10.20.20.94            57   8c04.ba56.7876  ARPA   Vlan20
Internet  10.20.20.95           219   d4be.d94a.3bc2  ARPA   Vlan20
Internet  10.20.20.96            20   d4be.d9b1.032e  ARPA   Vlan20
Internet  10.20.20.97            57   e454.e82c.90a4  ARPA   Vlan20
Internet  10.20.20.98           135   8c04.badd.77bf  ARPA   Vlan20
Internet  10.20.20.99            80   d4be.d947.72ce  ARPA   Vlan20
Internet  10.20.20.100          111   d4be.d94b.81a5  ARPA   Vlan20
Internet  10.20.20.101           56   d4be.d948.e3bf  ARPA   Vlan20
Internet  10.20.20.102          190   8c04.ba99.fae1  ARPA   Vlan20
Internet  10.20.20.103          192   e454.e8c6.09b5  ARPA   Vlan20
Internet  10.20.20.104          191   d4be.d97d.f728  ARPA   Vlan20
Internet  10.20.20.105           73   8c04.baf6.f82f  ARPA   Vlan20
Internet  10.20.20.106          139   8c04.baca.d468  ARPA   Vlan20
Internet  10.20.20.107           87   8c04.bae8.314c  ARPA   Vlan20
Internet  10.20.20.200          145   3c52.8257.2abe  ARPA   Vlan20
Internet  10.20.20.201           26   9c93.4ee6.e760  ARPA   Vlan20
Internet  10.20.20.202          182   9c93.4ea9.084b  ARPA   Vlan20
Internet  10.20.20.203          167   3c52.82ed.2984  ARPA   Vlan20
Internet  10.20.20.204           35   3c52.826f.b18c  ARPA   Vlan20
Internet  10.20.20.205            5   9c93.4e56.faa1  ARPA   Vlan20
Internet  10.20.20.206          178   3c52.8206.4741  ARPA   Vlan20
Internet  10.20.20.207           46   9c93.4e1c.1888  ARPA   Vlan20
Internet  10.20.20.208          132   9c93.4e19.8267  ARPA   Vlan20
Internet  10.20.21.44            26   e454.e8a3.d6a3  ARPA   Vlan20
Internet  10.20.30.1              -   0019.a9c4.3c00  ARPA   Vlan30
Internet  10.20.30.21           160   001b.d4e7.7d92  ARPA   Vlan30
Internet  10.20.30.22           148   0c11.67ba.87a9  ARPA   Vlan30
Internet  10.20.30.23           155   0c11.67bb.09df  ARPA   Vlan30
Internet  10.20.30.24           232   2c01.b5d7.3201  ARPA   Vlan30
Internet  10.20.30.25           120   0c11.673c.0026  ARPA   Vlan30
Internet  10.20.30.26           141   2c01.b5dd.9062  ARPA   Vlan30
Internet  10.20.30.27            49   001b.d4a1.0f8d  ARPA   Vlan30
Internet  10.20.30.28           120   2c01.b5cf.3a6c  ARPA   Vlan30
Internet  10.20.30.29           138   001b.d4d6.9b0f  ARPA   Vlan30
Internet  10.20.30.30           214   2c01.b595.5205  ARPA   Vlan30
Internet  10.20.30.31           140   2c01.b5e7.5fc4  ARPA   Vlan30
Internet  10.20.30.32           121   2c01.b5f8.bb8a  ARPA   Vlan30
Internet  10.20.30.33           163   001b.d44e.24b2  ARPA   Vlan30
Internet  10.20.30.34            38   2c01.b536.2c1c  ARPA   Vlan30
Internet  10.20.30.35           162   0c11.67c6.2fa8  ARPA   Vlan30
Internet  10.20.30.36           222   2c01.b5df.8a31  ARPA   Vlan30
Internet  10.20.30.37           237   0c11.6742.feb5  ARPA   Vlan30
Internet  10.20.30.38           133   2c01.b5ae.cc68  ARPA   Vlan30
Internet  10.20.30.39           189   2c01.b55e.5796  ARPA   Vlan30
Internet  10.20.30.40           171   2c01.b5be.ba9c  ARPA   Vlan30
Internet  10.20.30.41            16   2c01.b5f4.13b2  ARPA   Vlan30
Internet  10.20.30.42            40   001b.d454.846a  ARPA   Vlan30
Internet  10.20.30.43           194   001b.d4e2.3a70  ARPA   Vlan30
Internet  10.20.30.44            10   001b.d4f4.2383  ARPA   Vlan30
Internet  10.20.30.45            55   0c11.6722.2464  ARPA   Vlan30
Internet  10.20.30.46            66   001b.d467.7cd3  ARPA   Vlan30
Internet  10.20.30.47           172   001b.d443.6548  ARPA   Vlan30
Internet  10.20.30.48           199   0c11.67a4.e4b4  ARPA   Vlan30
Internet  10.20.30.49           218   0c11.673b.67c3  ARPA   Vlan30
Internet  10.20.30.50           107   2c01.b54b.fe46  ARPA   Vlan30
Internet  10.20.30.51           129   2c01.b58c.ed37  ARPA   Vlan30
Internet  10.20.30.52            98   0c11.67a5.5780  ARPA   Vlan30
Internet  10.20.30.53            89   001b.d416.ad27  ARPA   Vlan30
Internet  10.20.30.54           136   001b.d454.67c2  ARPA   Vlan30
Internet  10.20.30.55           104   001b.d465.df92  ARPA   Vlan30
Internet  10.20.30.56           149   2c01.b5fc.efa0  ARPA   Vlan30
Internet  10.20.30.57           231   2c01.b529.1e72  ARPA   Vlan30
Internet  10.20.30.58            86   001b.d492.c732  ARPA   Vlan30
Internet  10.20.30.59           234   0c11.6715.b8ba  ARPA   Vlan30
Internet  10.20.30.60             7   001b.d47e.1d41  ARPA   Vlan30
Internet  10.20.30.61            71   2c01.b50e.db05  ARPA   Vlan30
Internet  10.20.30.62           155   2c01.b56e.05c7  ARPA   Vlan30
Internet  10.20.30.63           225   001b.d48d.299e  ARPA   Vlan30
Internet  10.20.30.64            71   2c01.b53d.38e7  ARPA   Vlan30
Internet  10.20.30.65           129   001b.d46e.b80b  ARPA   Vlan30

… (the rest is in the original file)
```

## NET-26-001\_Concept\_Rev1\_APPROVED.pdf

[Open the file](inputs/NET-26-001_Concept_Rev1_APPROVED.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
NET-26-001 Concept, Rev 1. Approved 22 January 2026
Page 1
Core and Closet Switch Replacement
Concept NET-26-001, Rev 1. Sheldon Road site, Houston, TX 77049. Prepared by J. Roberts. Approved by S.
Collins and S. Lynch, 22 January 2026.
1. What we are doing
HOU-CORE1 is a single Catalyst 6506-E that went out of support years ago. Everything on the site routes
through it, and the Admin building is patched straight into it. It is replaced with two independent core switches in
two buildings and new access switches in all eight closets. This concept fixes the shape of the network. The
build specification gives the detail.
2. Shape
CR1
Admin MDF
CR2
Shop 2 data room
ADM
TS1
TS2
INS
QAL
MNT
GTH
YRD
2 x 10G
Every closet: 1 x 10G single-mode to each core
3. Fixed by this concept
• Two C9500-24Y4C cores, each running on its own. They are not joined with StackWise Virtual. CR1 goes in
the Admin MDF, CR2 in the Shop 2 data room.
• All routing is on the cores, with HSRP. Closets are layer 2 and reach both cores by 802.1Q trunk. Spanning
tree is MST.
• Cores carry Network Advantage. Access switches carry Network Essentials.
• No end device is re-addressed. No closet is re-patched on the copper side.
• Equipment is bought on PO 26-0117 from this concept. Optics were counted at two single-mode 10G uplinks
per closet, with a few others added for the older runs.
4. Outside the project
Firewalls. The pair belongs to the managed service and its configuration is frozen until their April review. Inside
address 10.20.5.1 (floats), units 10.20.5.3 and 10.20.5.4, mask 255.255.255.248. Their routes for 10.20.0.0/16
point to 10.20.5.2. The firewall is also the gateway and DHCP server for guest wireless, VLAN 64. Both units
stay on their present copper ports in the Admin closet.
Wireless. Controller and access points stay. Guest and corporate SSIDs are switched locally at the access
point.
Servers, phones, cameras, shop-floor controllers. Stay as they are.

--- page 2 of 2 ---
NET-26-001 Concept, Rev 1. Approved 22 January 2026
Page 2
New fiber. None in this project.
5. Closets
Code
Building
New switch
What is there
ADM
Admin
2 x C9300-48P, stacked
Offices, servers, firewall, training room
TS1
Threading Shop 1
C9300-48P
12 lathes, panel TB-3
TS2
Threading Shop 2
C9300-48P
10 lathes, panel TB-7
INS
Inspection
C9300-48P
3 EMI lines
QAL
QA Lab
C9300-24P
Lab, hydrotest
MNT
Maintenance and Stores
C9300-24P
Stores, balancing machine
GTH
Gatehouse
C9300-24P
Truck scales, gate badge control
YRD
North Rail Yard
C9300-48P
Rail gate, yard cameras
6. Dates
Build specification issued 23 February. Contractor racks and patches from 2 March. Files loaded 6 March.
Cutover 14 March.
```

## PO\_26-0117\_Receiving\_Report.xlsx

[Open the file](inputs/PO_26-0117_Receiving_Report.xlsx) · Excel workbook, 6 KB

**Sheet: PO 26-0117**

| Receiving report, PO 26-0117 |   |   |   |   |   |
|---|---|---|---|---|---|
| Vendor: Gulfline Data Supply, Houston. Received in IT cage 21 January to 4 February 2026. Counted by M. Guerrero 5 February. |   |   |   |   |   |
| Line | Part | Description | Ordered | Received | Serials |
| 1 | C9500-24Y4C-A | Catalyst 9500, 24 x 1/10/25G SFP28 + 4 x 40/100G QSFP28, Network Advantage, two AC supplies fitted | 2 | 2 | FDO2948GNZ1, FDO2948VF3A |
| 2 | C9300-48P-E | Catalyst 9300, 48 x 10/100/1000 PoE+, Network Essentials, one 715 W supply fitted, 437 W available for PoE | 6 | 6 | FOC29517PWF, FOC2951Q6F0, FOC2951DSHB, FOC2951QA48, FOC2951U880, FOC29510DDA |
| 3 | C9300-24P-E | Catalyst 9300, 24 x 10/100/1000 PoE+, Network Essentials, one 715 W supply fitted, 445 W available for PoE | 3 | 3 | FOC2951AJLC, FOC2951DBCQ, FOC2951K1PS |
| 4 | C9300-NM-8X | Uplink module, 8 x 1/10G SFP+ | 9 | 9 | FOC2950A9G4, FOC2950MK0M, FOC29504KNK, FOC2950WLBW, FOC2950WB3G, FOC29501NR1, FOC2950SPQ0, FOC2950U2BC, FOC29507FVN |
| 5 | PWR-C1-715WAC-P | Spare 715 W supply for C9300 | 1 | 1 | DCC2947YNZG |
| 6 | SFP-10G-LR-S | 10GBASE-LR, LC duplex | 20 | 20 | bag of 20 |
| 7 | SFP-10G-BX10D-I | 10GBASE-BX10-D, 1330 nm TX, LC simplex | 3 | 3 | OPM2945V6PJ, OPM29452T5D, OPM2945MYP9 |
| 8 | SFP-10G-BX10U-I | 10GBASE-BX10-U, 1270 nm TX, LC simplex | 3 | 3 | OPM2945MH5K, OPM2945LKB5, OPM29459KWA |
| 9 | SFP-10G-SR-S | 10GBASE-SR, LC duplex | 4 | 4 | bag of 4 |
| 10 | GLC-SX-MMD | 1000BASE-SX, LC duplex | 8 | 8 | bag of 8 |
| 11 | SFP-H10GB-CU3M | 10G direct attach cable, 3 m | 4 | 4 | - |
| 12 | STACK-T1-50CM | C9300 stack cable, 0.5 m | 2 | 2 | - |
| 13 | CAB-TA-NA | Power cord, NEMA 5-15 | 11 | 11 | - |

## RE\_Core\_replacement\_site\_constraints.eml

[Open the file](inputs/RE_Core_replacement_site_constraints.eml) · email, 3 KB

```
From: Stephanie Collins <scollins@carpentersbayoutubular.com>
To: Joyce Roberts <jroberts@carpentersbayoutubular.com>
Cc: Jorge Hill <jhill@carpentersbayoutubular.com>, Wayne Hanson <whanson@carpentersbayoutubular.com>, Vikram Rose <vrose@carpentersbayoutubular.com>, Timothy Morris <tmorris@carpentersbayoutubular.com>
Date: Thu, 05 Feb 2026 16:51:09 -0600
Subject: RE: Core replacement - site constraints

Joyce,

You get Saturday 14 March, 06:00 to 18:00, all buildings. Both threading
shops run Sunday first shift and I am not moving that.

The old core stays powered and stays connected on the fiber it is on today
until close of business Monday 13 April. If the new one goes bad in the
first month I want every building back on the old one inside an hour by
moving plugs, not by waiting on somebody to relight something.

The North Rail Yard has no second way in and we run switching crews there
at night on those cameras. Do not leave it hanging on one box if you can
help it. Same for the gate. When the scale tickets stop, trucks back up onto
Sheldon Road and I get the call.

Stephanie Collins
VP Operations


-----Original Message-----
From: Wayne Hanson <whanson@carpentersbayoutubular.com>
Sent: Thursday, February 5, 2026 11:20 AM
To: Joyce Roberts; Stephanie Collins; Jorge Hill
Subject: RE: Core replacement - site constraints

Customer witness on the EMI lines is Wednesday 18 March. They sit in the QA
lab and watch the live screen there, not on the line. It has to be up, and
it has to stay up for a four hour run.

Wayne Hanson
Quality Manager


-----Original Message-----
From: Jorge Hill <jhill@carpentersbayoutubular.com>
Sent: Wednesday, February 4, 2026 3:02 PM
To: Joyce Roberts
Cc: Timothy Morris
Subject: RE: Core replacement - site constraints

Nobody changes anything on a machine controller. Addresses, masks, NIC
settings, panel switches, all of it stays the way it is until the OEM has
been here, and that is June at the earliest. Tim has the full list from his
walk. If a lathe cannot pull its program from HOUDNC01 on Sunday morning it
does not cut pipe.

Jorge Hill
Maintenance and Controls


-----Original Message-----
From: Duane Park <dpark@brazospointcabling.com>
Sent: Tuesday, February 3, 2026 8:34 AM
To: Timothy Morris; Joyce Roberts
Subject: Carpenters Bayou - fiber, what we can do before March

Joyce / Tim,

Test results and route plan CP-104 went over on the 16th, no changes since.

Before your date we can patch and that is all. No pulls, no splicing, no new
terminations. The splice crew is on the Baytown job through May and the
trench permit for anything new is 2 June at the earliest. LC-LC and LC-SC
jumpers for patching we bring with us.

My guys rack the gear, plug optics and patch strand for strand from whatever
schedule you give us. They will not pick a strand or an optic themselves, so
please have every end filled in, pass-through panels included.

Duane Park
Project Manager, Brazos Point Cabling
```

## Static\_Device\_Survey\_2026-01.xlsx

[Open the file](inputs/Static_Device_Survey_2026-01.xlsx) · Excel workbook, 18 KB

**Sheet: Survey**

| Fixed-address and special-case devices, site walk |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T. Morris, walked 19 to 27 January 2026. Addresses read off the device or its panel. Port is the closet switch port it lands on (ADM ports are HOU-CORE1 slot 3 then slot 4). |   |   |   |   |   |   |   |   |   |   |   |
| Tag | Device | Building | Closet | Port | VLAN | Addressing | IP address | Mask | Gateway | MAC | Notes |
| SRV-ESX1 | VMware host ESX1 | Admin | ADM | Gi3/37 | 10 | Static | 10.20.10.11 | 255.255.255.0 | 10.20.10.1 | f48e.38bc.a5a4 |   |
| SRV-ESX2 | VMware host ESX2 | Admin | ADM | Gi3/39 | 10 | Static | 10.20.10.12 | 255.255.255.0 | 10.20.10.1 | f48e.3812.7d4b |   |
| HOUFS01 | File server VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.25 | 255.255.255.0 | 10.20.10.1 | 0050.569d.13d7 | VM, moves between hosts |
| HOUPRT01 | Print server VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.28 | 255.255.255.0 | 10.20.10.1 | 0050.561d.4078 | VM, moves between hosts |
| HOUERP01 | ERP application VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.30 | 255.255.255.0 | 10.20.10.1 | 0050.567d.b47c | VM, moves between hosts |
| HOUERPDB1 | ERP database VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.31 | 255.255.255.0 | 10.20.10.1 | 0050.56bb.2557 | VM, moves between hosts |
| HOUQAH01 | QA historian VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.36 | 255.255.255.0 | 10.20.10.1 | 0050.563f.6fa1 | VM, moves between hosts |
| HOUNMS01 | NMS / syslog VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.44 | 255.255.255.0 | 10.20.10.1 | 0050.561d.59ac | VM, moves between hosts |
| HOUBDG01 | Badge system VM | Admin | ADM | Gi3/37-40 | 10 | Static | 10.20.10.46 | 255.255.255.0 | 10.20.10.1 | 0050.5679.b641 | VM, moves between hosts |
| HOUDC01 | Domain controller 1 | Admin | ADM | Gi3/41 | 10 | Static | 10.20.10.21 | 255.255.255.0 | 10.20.10.1 | f48e.3839.ca6a | DNS, DHCP scopes 20/30/60/62 |
| HOUDC02 | Domain controller 2 | Admin | ADM | Gi3/42 | 10 | Static | 10.20.10.22 | 255.255.255.0 | 10.20.10.1 | f48e.388a.174c | DNS, DHCP failover partner |
| HOUDNC01 | DNC program server | Admin | ADM | Gi3/43 | 10 | Static | 10.20.10.35 | 255.255.255.0 | 10.20.10.1 | f48e.38fc.dc6a | Thread programs for all lathes. Listens TCP 8193 and UDP 6500 |
| NVR-01 | Video recorder | Admin | ADM | Gi3/44 | 50 | Static | 10.20.50.3 | 255.255.254.0 | 10.20.50.1 | f48e.3883.36f7 |   |
| CAM-001 | Fixed dome camera | Admin | ADM | Gi4/23 | 50 | Static | 10.20.50.11 | 255.255.254.0 | 10.20.50.1 | accc.8e25.de09 |   |
| CAM-002 | Fixed dome camera | Admin | ADM | Gi4/24 | 50 | Static | 10.20.50.12 | 255.255.254.0 | 10.20.50.1 | accc.8e12.5832 |   |
| CAM-003 | Fixed dome camera | Admin | ADM | Gi4/25 | 50 | Static | 10.20.50.13 | 255.255.254.0 | 10.20.50.1 | b8a4.4f83.c091 |   |
| CAM-004 | Fixed dome camera | Admin | ADM | Gi4/26 | 50 | Static | 10.20.50.14 | 255.255.254.0 | 10.20.50.1 | accc.8ea7.9c86 |   |
| PRN-200 | Printer, Prt Front Office | Admin | ADM | Gi4/27 | 20 | Static | 10.20.20.200 | 255.255.254.0 | 10.20.20.1 | 3c52.8257.2abe | Address set on the panel; print queues point at it |
| PRN-201 | Printer, Prt Accounting | Admin | ADM | Gi4/28 | 20 | Static | 10.20.20.201 | 255.255.254.0 | 10.20.20.1 | 9c93.4ee6.e760 | Address set on the panel; print queues point at it |
| PRN-202 | Printer, Prt Sales | Admin | ADM | Gi4/29 | 20 | Static | 10.20.20.202 | 255.255.254.0 | 10.20.20.1 | 9c93.4ea9.084b | Address set on the panel; print queues point at it |
| PRN-203 | Printer, Plotter Engr | Admin | ADM | Gi4/30 | 20 | Static | 10.20.20.203 | 255.255.254.0 | 10.20.20.1 | 3c52.82ed.2984 | Address set on the panel; print queues point at it |
| WLC-01 | Wireless controller | Admin | ADM | Gi4/31 | 10 | Static | 10.20.10.50 | 255.255.255.0 | 10.20.10.1 | e0d9.e356.226b |   |
| RTR-ERP | ERP replication router (carrier-owned) | Admin | ADM | Gi4/32 | 10 | Static | 10.20.10.9 | 255.255.255.0 | 10.20.10.1 | e0d9.e34c.53b9 | Path to 172.16.8.0/22 |
| UPS-ADM | UPS network card | Admin | ADM | Gi4/33 | 90 | Static | 10.20.90.31 | 255.255.255.0 | 10.20.90.1 | 00c0.b796.8e23 |   |
| PDU-ADM | Rack power strip, MDF rack 2 | Admin | ADM | Gi4/34 | 90 | Static | 10.20.90.39 | 255.255.255.0 | 10.20.90.1 | 00c0.b7f5.3d2a |   |
| T1-01 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/1 | 40 | Static | 10.20.40.2 | 255.255.0.0 | (no field) | 00e0.e4fe.3c9f | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June |
| T1-02 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/2 | 40 | Static | 10.20.40.3 | 255.255.0.0 | (no field) | 00e0.e439.4d87 | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June; NIC fixed 100/Full in boot PROM |
| T1-03 | Threading lathe, Okuma LOC650 / OSP-P300 | Threading Shop 1 | TS1 | Gi1/0/3 | 40 | Static | 10.20.40.4 | 255.255.255.0 | 10.20.40.254 | 00e0.e46c.fbbe |   |
| T1-04 | Threading lathe, Mazak SlantTurn 450 / Fanuc 31i | Threading Shop 1 | TS1 | Gi1/0/4 | 40 | Static | 10.20.40.5 | 255.255.255.0 | 10.20.40.254 | 00e0.e4dc.f49a |   |
| T1-05 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/5 | 40 | Static | 10.20.40.6 | 255.255.0.0 | (no field) | 00e0.e482.9bd6 | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June; NIC fixed 100/Full in boot PROM |
| T1-06 | Threading lathe, Mazak SlantTurn 450 / Fanuc 31i | Threading Shop 1 | TS1 | Gi1/0/6 | 40 | Static | 10.20.40.7 | 255.255.255.0 | 10.20.40.254 | 00e0.e412.da6e | NIC fixed 100/Full in boot PROM |
| T1-07 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/7 | 40 | Static | 10.20.40.8 | 255.255.0.0 | (no field) | 00e0.e49e.866d | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June |
| T1-08 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/8 | 40 | Static | 10.20.40.9 | 255.255.0.0 | (no field) | 00e0.e456.5902 | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June |
| T1-09 | Threading lathe, Okuma LOC650 / OSP-P300 | Threading Shop 1 | TS1 | Gi1/0/9 | 40 | Static | 10.20.40.10 | 255.255.255.0 | 10.20.40.254 | 00e0.e4e6.bca9 |   |
| T1-10 | Threading lathe, Mazak SlantTurn 450 / Fanuc 31i | Threading Shop 1 | TS1 | Gi1/0/10 | 40 | Static | 10.20.40.11 | 255.255.255.0 | 10.20.40.254 | 00e0.e47a.20cb |   |
| T1-11 | Threading lathe, Fanuc 0i-TD retrofit | Threading Shop 1 | TS1 | Gi1/0/11 | 40 | Static | 10.20.40.12 | 255.255.0.0 | (no field) | 00e0.e460.0067 | Retrofit board has IP and mask screens only. OEM-locked; OEM visit not before June; NIC fixed 100/Full in boot PROM |
| T1-12 | Threading lathe, Mazak SlantTurn 450 / Fanuc 31i | Threading Shop 1 | TS1 | Gi1/0/12 | 40 | Static | 10.20.40.13 | 255.255.255.0 | 10.20.40.254 | 00e0.e42c.e7a5 |   |
| PNL-TB3 | Pipe handling panel TB-3, Moxa EDS-510E switch | Threading Shop 1 | TS1 | Gi1/0/13 | 40 | Static | 10.20.40.60 | 255.255.255.0 | 10.20.40.254 | 0090.e814.c052 | Managed switch, RSTP on. Redundant ring inside the cell. OEM: do not change settings. Stays |
| TB3-01 | HMI panel | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.61 | 255.255.255.0 | 10.20.40.254 | 001b.1b21.cb99 |   |
| TB3-02 | Kick-out arm PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.62 | 255.255.255.0 | 10.20.40.254 | 001b.1b00.6de6 |   |
| TB3-03 | Remote I/O | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.63 | 255.255.255.0 | 10.20.40.254 | 001b.1b4a.c357 |   |
| TB3-04 | HMI panel | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.64 | 255.255.255.0 | 10.20.40.254 | 001b.1b08.9b0c |   |
| TB3-05 | Conveyor PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.65 | 255.255.255.0 | 10.20.40.254 | 001b.1bb7.1def |   |
| TB3-06 | Conveyor PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.66 | 255.255.255.0 | 10.20.40.254 | 001b.1bdb.304f |   |
| TB3-07 | Servo drive | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.67 | 255.255.255.0 | 10.20.40.254 | 001b.1b32.7a6d |   |
| TB3-08 | Kick-out arm PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.68 | 255.255.255.0 | 10.20.40.254 | 001b.1be4.6e27 |   |
| TB3-09 | Kick-out arm PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.69 | 255.255.255.0 | 10.20.40.254 | 001b.1bae.9594 |   |
| TB3-10 | Kick-out arm PLC | Threading Shop 1 | TS1 | Gi1/0/13 (behind TB-3) | 40 | Static | 10.20.40.70 | 255.255.255.0 | 10.20.40.254 | 001b.1b9c.a9e5 |   |
| DNCT-1 | DNC operator terminal | Threading Shop 1 | TS1 | Gi1/0/14 | 40 | Static | 10.20.40.41 | 255.255.255.0 | 10.20.40.254 | 000d.4b98.ee03 | No server address to set. Finds HOUDNC01 by broadcast, UDP 6500, at every power-up |
| DNCT-2 | DNC operator terminal | Threading Shop 1 | TS1 | Gi1/0/15 | 40 | Static | 10.20.40.42 | 255.255.255.0 | 10.20.40.254 | 000d.4bcd.a930 | No server address to set. Finds HOUDNC01 by broadcast, UDP 6500, at every power-up |
| DNCT-3 | DNC operator terminal | Threading Shop 1 | TS1 | Gi1/0/16 | 40 | Static | 10.20.40.43 | 255.255.255.0 | 10.20.40.254 | 000d.4ba5.efbb | No server address to set. Finds HOUDNC01 by broadcast, UDP 6500, at every power-up |
| CAM-005 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/29 | 50 | Static | 10.20.50.15 | 255.255.254.0 | 10.20.50.1 | b8a4.4f5b.eef7 |   |
| CAM-006 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/30 | 50 | Static | 10.20.50.16 | 255.255.254.0 | 10.20.50.1 | accc.8e11.23e4 |   |
| CAM-007 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/31 | 50 | Static | 10.20.50.17 | 255.255.254.0 | 10.20.50.1 | b8a4.4fcb.e735 |   |
| CAM-008 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/32 | 50 | Static | 10.20.50.18 | 255.255.254.0 | 10.20.50.1 | accc.8e17.bb4c |   |
| CAM-009 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/33 | 50 | Static | 10.20.50.19 | 255.255.254.0 | 10.20.50.1 | accc.8e56.4099 |   |
| CAM-010 | Fixed dome camera | Threading Shop 1 | TS1 | Gi1/0/34 | 50 | Static | 10.20.50.20 | 255.255.254.0 | 10.20.50.1 | b8a4.4fc8.1c2d |   |

… (108 more rows in the original file)

## closet\_port\_census\_2026-01-29.csv

[Open the file](inputs/closet_port_census_2026-01-29.csv) · CSV table, 38 KB

| closet | old\_switch | old\_port | description | link | mode | data\_vlan | voice\_vlan | trunk\_vlans | cfg\_speed | cfg\_duplex | oper\_speed | oper\_duplex | mac\_count | first\_mac | neighbor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADM | HOU-CORE1 | Gi3/1 | FRONT DESK X4101 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d4e7.7d92 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/2 | AR X4102 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 0c11.67ba.87a9 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/3 | AR X4103 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 0c11.67bb.09df | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/4 | AP X4104 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5d7.3201 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/5 | PAYROLL X4105 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 0c11.673c.0026 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/6 | HR X4106 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5dd.9062 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/7 | HR X4107 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d4a1.0f8d | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/8 | CONTROLLER X4108 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 2c01.b5cf.3a6c | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/9 | BUYER X4109 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d4d6.9b0f | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/10 | BUYER X4110 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 2c01.b595.5205 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/11 | IT X4111 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 2c01.b5e7.5fc4 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/12 | IT X4112 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5f8.bb8a | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/13 | CONF A X4113 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 001b.d44e.24b2 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/14 | SALES X4114 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b536.2c1c | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/15 | SALES X4115 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 0c11.67c6.2fa8 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/16 | SALES X4116 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5df.8a31 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/17 | INSIDE SALES X4117 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 0c11.6742.feb5 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/18 | INSIDE SALES X4118 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5ae.cc68 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/19 | TRAFFIC X4119 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b55e.5796 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/20 | TRAFFIC X4120 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5be.ba9c | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/21 | VP OPS X4121 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b5f4.13b2 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/22 | PRESIDENT X4122 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d454.846a | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/23 | EA X4123 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d4e2.3a70 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/24 | SAFETY X4124 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d4f4.2383 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi3/25 | AP-ADMIN-01 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 2 | 6c8d.77f7.ea99 | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/26 | AP-ADMIN-02 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 2 | 6c8d.7705.2254 | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/27 | AP-ADMIN-03 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 2 | 6c8d.7727.e3c8 | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/28 | AP-ADMIN-04 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 6 | 6c8d.77ae.6ece | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/29 | AP-ADMIN-05 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 5 | 6c8d.779e.f7cf | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/30 | AP-ADMIN-06 | connected | trunk | 60 |   | 60,62,64 | auto | auto | 1000 | full | 7 | 6c8d.774d.93c9 | Cisco C9130AXI-B |
| ADM | HOU-CORE1 | Gi3/31 | IT BENCH 1 | connected | access | 20 |   |   | auto | auto | 1000 | full | 1 | d4be.d93f.b21b |   |
| ADM | HOU-CORE1 | Gi3/32 | IT BENCH 2 | connected | access | 20 |   |   | auto | auto | 1000 | full | 1 | d4be.d945.a01f |   |
| ADM | HOU-CORE1 | Gi3/33 | IT BENCH 3 | connected | access | 20 |   |   | auto | auto | 1000 | full | 1 | d4be.d97e.6deb |   |
| ADM | HOU-CORE1 | Gi3/34 | IT BENCH 4 | connected | access | 20 |   |   | auto | auto | 1000 | full | 1 | d4be.d90b.5580 |   |
| ADM | HOU-CORE1 | Gi3/35 | IT BENCH 5 | connected | access | 20 |   |   | auto | auto | 1000 | full | 1 | e454.e867.a818 |   |
| ADM | HOU-CORE1 | Gi3/36 | OLD FAX ATA | notconnect | access | 20 |   |   | auto | auto |   |   | 0 |   |   |
| ADM | HOU-CORE1 | Gi3/37 | HOUESX1-NIC1 | connected | access | 10 |   |   | auto | auto | 1000 | full | 7 | f48e.38bc.a5a4 |   |
| ADM | HOU-CORE1 | Gi3/38 | HOUESX1-NIC2 | connected | access | 10 |   |   | auto | auto | 1000 | full | 6 | f48e.383d.c4a7 |   |
| ADM | HOU-CORE1 | Gi3/39 | HOUESX2-NIC1 | connected | access | 10 |   |   | auto | auto | 1000 | full | 7 | f48e.3812.7d4b |   |
| ADM | HOU-CORE1 | Gi3/40 | HOUESX2-NIC2 | connected | access | 10 |   |   | auto | auto | 1000 | full | 5 | f48e.3805.cb77 |   |
| ADM | HOU-CORE1 | Gi3/41 | HOUDC01 | connected | access | 10 |   |   | auto | auto | 1000 | full | 1 | f48e.3839.ca6a |   |
| ADM | HOU-CORE1 | Gi3/42 | HOUDC02 | connected | access | 10 |   |   | auto | auto | 1000 | full | 1 | f48e.388a.174c |   |
| ADM | HOU-CORE1 | Gi3/43 | HOUDNC01 | connected | access | 10 |   |   | auto | auto | 1000 | full | 1 | f48e.38fc.dc6a |   |
| ADM | HOU-CORE1 | Gi3/44 | NVR-01 | connected | access | 50 |   |   | auto | auto | 1000 | full | 1 | f48e.3883.36f7 |   |
| ADM | HOU-CORE1 | Gi3/45 | FW-A INSIDE | connected | access | 5 |   |   | auto | auto | 1000 | full | 1 | 001b.17f0.4f1a |   |
| ADM | HOU-CORE1 | Gi3/46 | FW-B INSIDE | connected | access | 5 |   |   | auto | auto | 1000 | full | 1 | 001b.170a.3a24 |   |
| ADM | HOU-CORE1 | Gi3/47 | FW-A GUEST | connected | access | 64 |   |   | auto | auto | 1000 | full | 1 | 001b.170a.d27e |   |
| ADM | HOU-CORE1 | Gi3/48 | FW-B GUEST | connected | access | 64 |   |   | auto | auto | 1000 | full | 1 | 001b.17ea.7eaf |   |
| ADM | HOU-CORE1 | Gi4/1 | CUBE X4125 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 0c11.6722.2464 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/2 | DESK X4126 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d467.7cd3 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/3 | SUPV X4127 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d443.6548 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/4 | OFFICE X4128 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 0c11.67a4.e4b4 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/5 | SUPV X4129 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 0c11.673b.67c3 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/6 | CUBE X4130 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 2c01.b54b.fe46 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/7 | DESK X4131 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 2c01.b58c.ed37 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/8 | SUPV X4132 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 0c11.67a5.5780 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/9 | OFFICE X4133 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 3 | 001b.d416.ad27 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/10 | SUPV X4134 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d454.67c2 | Cisco IP Phone 8841 |
| ADM | HOU-CORE1 | Gi4/11 | DESK X4135 | connected | access | 20 | 30 |   | auto | auto | 1000 | full | 2 | 001b.d465.df92 | Cisco IP Phone 8841 |

… (301 more rows and more columns in the original file)
