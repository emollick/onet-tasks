# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-STD-03\_access\_switch\_standard\_revD.docx

[Open the file](inputs/NET-STD-03_access_switch_standard_revD.docx) · Word document, 39 KB

#### Access Switch Standard

Promenade Findings & Chain, Inc. NET-STD-03, revision D, effective July 1, 2026  
Owner: Tamika Oliver

Covers every access switch in the building. The floor 1 switch was built to this in June. Floors 2 and 3 follow with the 2960S replacements.

##### 1. Names and management addresses

| **Switch** | **Closet**     | **Management IP (VLAN 10)** | **Gateway** |
|------------|----------------|-----------------------------|-------------|
| PVD-F1-SW1 | Floor 1 closet | 10.24.10.21 /24             | 10.24.10.1  |
| PVD-F2-SW1 | Floor 2 closet | 10.24.10.22 /24             | 10.24.10.1  |
| PVD-F3-SW1 | Floor 3 closet | 10.24.10.23 /24             | 10.24.10.1  |

New switches get new addresses so the old ones can stay reachable during a swap. Domain name is promenadefindings.com.

##### 2. VLANs

| **ID** | **Name**   | **Subnet**    | **Used for**                                    |
|--------|------------|---------------|-------------------------------------------------|
| 10     | MGMT       | 10.24.10.0/24 | Switches, APs, UPS cards, monitoring            |
| 20     | OFFICE     | 10.24.20.0/24 | PCs, shop terminals, printers, servers          |
| 30     | VOICE      | 10.24.30.0/24 | Phones                                          |
| 40     | PRODUCTION | 10.24.40.0/24 | Machines and process equipment                  |
| 50     | CAMERAS    | 10.24.50.0/24 | Cameras and recorder                            |
| 60     | GUEST      | 10.24.60.0/24 | Guest wireless                                  |
| 70     | FACILITIES | 10.24.70.0/24 | Doors, time clocks, building controls           |
| 999    | UNUSED     | none          | Native VLAN on switch uplinks, and parked ports |

Create only the VLANs the switch carries on its uplink, plus 999. VLAN 1 is not used for anything. Routing and DHCP relay are on the core.

##### 3. Global settings

| **Setting**         | **Value**                                                                                                                                                        |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| VTP                 | Off                                                                                                                                                              |
| Spanning tree       | Rapid PVST+. The core is root. Leave access switches at default priority.                                                                                        |
| DHCP snooping       | On for every VLAN the switch carries except 999. Uplink trusted, nothing else. Option 82 insertion off, the core relay drops it.                                 |
| LLDP / CDP          | LLDP on everywhere, the phones get their voice VLAN from it. CDP on uplinks only.                                                                                |
| BPDU guard recovery | Automatic after 5 minutes                                                                                                                                        |
| Time                | NTP from 10.24.10.1. Eastern time with daylight saving. Log timestamps in local time.                                                                            |
| Syslog              | 10.24.10.6, level informational, sourced from VLAN 10                                                                                                            |
| SNMP                | Version 3 only, group NETMON, authentication and encryption (SHA / AES-128), user nmsread. Location is the closet name from section 1. Contact is Tamika Oliver. |
| Login               | AAA with local accounts. One local user, netadmin, privilege 15. Console the same.                                                                               |
| Remote access       | SSH version 2 only, 2048-bit key, 10 minute timeout. Allowed from 10.24.10.0/24 and 10.24.20.15. Web server off, HTTP and HTTPS.                                 |
| Out-of-band port    | Gi0/0 shut                                                                                                                                                       |
| Login banner        | Promenade Findings & Chain, Inc. Authorized users only.                                                                                                          |

##### 4. Uplinks

Two 1 Gb fiber links to the core in one LACP bundle, Gi1/1/1 and Gi1/1/2, Port-channel 1 on the access switch. Active on both ends. Native and allowed VLANs match the core side exactly. No DTP. UDLD aggressive on the fiber ports. Gi1/1/3 and Gi1/1/4 are shut. Description is UPLINK, then the core switch name and core port.

##### 5. Port profiles

Every copper port gets one of these. Nothing is left at factory defaults.

| **Profile** | **Goes on**                                                                                                                                        | **VLAN**                                                                                                   | **PoE**                                              |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| User        | PCs and phones, together or alone                                                                                                                  | Access 20, voice 30. Auto QoS for VoIP, trusting the phone’s markings (the Yealinks are not Cisco phones). | On                                                   |
| Data        | Printers, label printers, shop terminals, desk switches                                                                                            | Access 20                                                                                                  | Off                                                  |
| Production  | Machine tools, lasers, furnaces, casting, plating and process controllers, analyzers, 3D printers, scales, and the serial servers in front of them | Access 40                                                                                                  | Off                                                  |
| Camera      | Cameras                                                                                                                                            | Access 50                                                                                                  | On                                                   |
| AP          | Wireless access points                                                                                                                             | Trunk, native 10, tagged 20, 40 and 60 only                                                                | On                                                   |
| Facilities  | Door controllers, time clocks, building controls gateways                                                                                          | Access 70                                                                                                  | On if the inventory shows a PoE class, otherwise off |
| Mgmt        | UPS cards                                                                                                                                          | Access 10                                                                                                  | Off                                                  |
| Parked      | Anything with no device on it                                                                                                                      | Access 999, shut down                                                                                      | Off                                                  |

On every profile except Parked: edge port (PortFast) with BPDU guard, broadcast storm control at 1% that sends a trap and leaves the port up, and no DTP. DHCP snooping rate limit is 15 packets per second on access ports and 100 on AP ports.

Speed and duplex are auto. The exception is a device the inventory lists as fixed, where the switch port is fixed to match.

Descriptions are the jack, a space, then the asset tag, for example 1A-03 PR-F1-01. Two devices on one jack are joined with a slash, PC first: 1A-05 WS-F1-ACT1/PH-2102. A device in the rack uses LOCAL for the jack. A parked port is the jack and PARKED.

##### 6. PoE budget

Add up what the switch sets aside for each device’s class, not what the device happens to draw: class 1 is 4.0 W, class 2 is 7.0 W, class 3 is 15.4 W, class 4 is 30.0 W. The total stays under 80% of the switch’s PoE budget.

##### 7. Passwords

No real passwords or keys in config files. Use these tokens and fill them from the vault when the switch is on the bench.

| **Token**         | **For**                |
|-------------------|------------------------|
| \<\<ENABLE\>\>    | Enable secret          |
| \<\<NETADMIN\>\>  | netadmin password      |
| \<\<SNMP-AUTH\>\> | nmsread authentication |
| \<\<SNMP-PRIV\>\> | nmsread encryption     |

##### Revision history

| **Rev** | **Date**   | **Change**                                                                             |
|---------|------------|----------------------------------------------------------------------------------------|
| D       | 7/1/2026   | VLAN 999 replaces VLAN 1 as native. LACP uplinks. Auto QoS wording for Catalyst 9200L. |
| C       | 9/18/2024  | Facilities VLAN added. SNMP v2 retired.                                                |
| B       | 2/6/2023   | Yealink phones, LLDP.                                                                  |
| A       | 10/11/2021 | First issue.                                                                           |

## core\_switch\_running-config\_2026-08-17.txt

[Open the file](inputs/core_switch_running-config_2026-08-17.txt) · text, 7 KB

```
PVD-CORE-SW1#show running-config
Building configuration...

Current configuration : 7246 bytes
!
! Last configuration change at 17:26:03 EDT Thu Aug 13 2026 by netadmin
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname PVD-CORE-SW1
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
enable secret 9 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
!
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300l-24t-4g
!
ip routing
!
no ip domain lookup
ip domain name promenadefindings.com
!
vtp mode off
!
license boot level network-essentials addon dna-essentials
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
username netadmin privilege 15 secret 9 <removed>
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PRODUCTION
!
vlan 50
 name CAMERAS
!
vlan 60
 name GUEST
!
vlan 70
 name FACILITIES
!
vlan 999
 name UNUSED
!
lldp run
!
interface Port-channel11
 description PVD-F1-SW1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!
interface Port-channel12
 description PVD-F2-SW1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!
interface Port-channel13
 description PVD-F3-SW1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport mode trunk
 switchport nonegotiate
 spanning-tree guard root
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description PVD-FW1 inside
 no switchport
 ip address 10.24.1.2 255.255.255.252
!
interface GigabitEthernet1/0/2
 description SRV-DC1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description SRV-ERP1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description SRV-NMS
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description UNIFI-CK
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description NVR-01
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description UPS-F1
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/9
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/10
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/11
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/12
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/13
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/14
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/15
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/16
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/17
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description PVD-F1-SW1 Gi1/0/23
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 11 mode active
!
interface GigabitEthernet1/0/20
 description PVD-F1-SW1 Gi1/0/24
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 channel-group 11 mode active
!
interface GigabitEthernet1/0/21
 description OLD PVD-2960-F2 Gi1/0/48 (copper riser, pull after cutover)
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
!
interface GigabitEthernet1/0/22
 description OLD PVD-2960-F3 Gi1/0/24 (copper riser, pull after cutover)
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport mode trunk
!
interface GigabitEthernet1/0/23
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/1
 description PVD-F2-SW1 Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 udld port aggressive
 channel-group 12 mode active
!
interface GigabitEthernet1/1/2
 description PVD-F2-SW1 Gi1/1/2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
 switchport nonegotiate
 udld port aggressive
 channel-group 12 mode active
!
interface GigabitEthernet1/1/3
 description PVD-F3-SW1 Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport mode trunk
 switchport nonegotiate
 udld port aggressive
 channel-group 13 mode active
!
interface GigabitEthernet1/1/4
 description PVD-F3-SW1 Gi1/1/2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport mode trunk
 switchport nonegotiate
 udld port aggressive
 channel-group 13 mode active
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description MGMT
 ip address 10.24.10.1 255.255.255.0
 ip helper-address 10.24.20.10
!
interface Vlan20
 description OFFICE
 ip address 10.24.20.1 255.255.255.0
!
interface Vlan30
 description VOICE
 ip address 10.24.30.1 255.255.255.0
 ip helper-address 10.24.20.10
!
interface Vlan40
 description PRODUCTION
 ip address 10.24.40.1 255.255.255.0
!
interface Vlan50
 description CAMERAS
 ip address 10.24.50.1 255.255.255.0
!
interface Vlan60
 description GUEST
 ip address 10.24.60.1 255.255.255.0
 ip helper-address 10.24.20.10
 ip access-group GUEST-IN in
!
interface Vlan70
 description FACILITIES
 ip address 10.24.70.1 255.255.255.0
 ip helper-address 10.24.20.10
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip route 0.0.0.0 0.0.0.0 10.24.1.1
ip ssh version 2
!
ip access-list extended GUEST-IN
 10 permit udp any any eq bootps
 20 permit udp any host 10.24.20.10 eq domain
 30 deny ip any 10.24.0.0 0.0.255.255
 40 permit ip any any
ip access-list standard MGMT-ACCESS
 10 permit 10.24.10.0 0.0.0.255
 20 permit 10.24.20.15
!
logging host 10.24.10.6
!
snmp-server group NETMON v3 priv
snmp-server location Floor 1 closet, rack 1
snmp-server contact Tamika Oliver
!
banner login ^C
Promenade Findings & Chain, Inc. Authorized users only.
^C
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-ACCESS in
 exec-timeout 10 0
 transport input ssh
!
ntp server 10.24.1.1
!
end

PVD-CORE-SW1#
```

## network\_device\_inventory.xlsx

[Open the file](inputs/network_device_inventory.xlsx) · Excel workbook, 12 KB

**Sheet: Network devices**

| Promenade Findings &amp; Chain: network device inventory |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Kept by Sharon Hart. Last walk-through 8/12/2026. PoE class is the class the device reports; blank means it has its own power supply. |   |   |   |   |   |   |   |   |   |
| Asset tag | Type | Make / model | Location | MAC address | IP address | Addressing | PoE class | Speed / duplex | Remarks |
| SRV-DC1 | Server | Dell PowerEdge T350 | F1 closet | D0:94:66:33:FA:E7 | 10.24.20.10 | static |   | auto | AD, DNS, DHCP for all scopes |
| SRV-ERP1 | Server | Dell PowerEdge T350 | F1 closet | D0:94:66:39:71:4D | 10.24.20.12 | static |   | auto | Job tracking + ERP |
| SRV-NMS | Server | Dell OptiPlex 7010 | F1 closet | A4:BB:6D:76:85:03 | 10.24.10.6 | static |   | auto | Monitoring and syslog |
| UNIFI-CK | Controller | UniFi Cloud Key G2+ | F1 closet | AC:8B:A9:E8:85:18 | 10.24.10.5 | static |   | auto | AP controller |
| NVR-01 | Video recorder | Axis S1216 | F1 closet | B8:A4:4F:DC:54:50 | 10.24.50.10 | static |   | auto |   |
| UPS-F1 | UPS card | APC AP9640 | F1 closet | 00:C0:B7:12:7D:9C | 10.24.10.31 | static |   | auto |   |
| WS-F1-FRT1 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:3B:3B:E3 | DHCP | DHCP |   | auto |   |
| PH-2101 | Phone | Yealink T43U | F1 offices | 80:5E:C0:E9:DA:6D | DHCP | DHCP | 2 | auto |   |
| WS-F1-ACT1 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:ED:71:99 | DHCP | DHCP |   | auto |   |
| PH-2102 | Phone | Yealink T43U | F1 offices | 80:5E:C0:F2:B6:EB | DHCP | DHCP | 2 | auto |   |
| WS-F1-ACT2 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:CD:5F:24 | DHCP | DHCP |   | auto |   |
| PH-2103 | Phone | Yealink T43U | F1 offices | 80:5E:C0:73:63:53 | DHCP | DHCP | 2 | auto |   |
| WS-F1-SAL1 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:A4:A5:C6 | DHCP | DHCP |   | auto |   |
| PH-2104 | Phone | Yealink T43U | F1 offices | 80:5E:C0:10:32:72 | DHCP | DHCP | 2 | auto |   |
| WS-F1-SAL2 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:CB:72:53 | DHCP | DHCP |   | auto |   |
| PH-2105 | Phone | Yealink T43U | F1 offices | 80:5E:C0:2B:35:38 | DHCP | DHCP | 2 | auto |   |
| WS-F1-OPS1 | Workstation | Dell OptiPlex 7010 | F1 offices | A4:BB:6D:3C:FB:2B | 10.24.20.15 | DHCP resv. |   | auto | T. Oliver |
| PH-2106 | Phone | Yealink T43U | F1 offices | 80:5E:C0:D7:D9:56 | DHCP | DHCP | 2 | auto |   |
| PR-F1-01 | Printer | HP LaserJet M507 | F1 offices | 3C:52:82:77:8D:20 | 10.24.20.40 | static |   | auto |   |
| AP-F1-01 | Access point | UniFi U6-Pro | F1 hall | AC:8B:A9:E1:3A:0A | DHCP | DHCP | 4 | auto |   |
| WS-F2-SUP1 | Workstation | Dell OptiPlex 7010 | F2 supervisors | A4:BB:6D:81:8A:8D | DHCP | DHCP |   | auto |   |
| PH-2201 | Phone | Yealink T43U | F2 supervisors | 80:5E:C0:7E:F4:D2 | DHCP | DHCP | 2 | auto |   |
| WS-F2-SUP2 | Workstation | Dell OptiPlex 7010 | F2 supervisors | A4:BB:6D:FE:55:18 | DHCP | DHCP |   | auto |   |
| PH-2202 | Phone | Yealink T43U | F2 supervisors | 80:5E:C0:EE:D7:21 | DHCP | DHCP | 2 | auto |   |
| PR-F2-01 | Printer | HP LaserJet M507 | F2 supervisors | 3C:52:82:96:30:67 | 10.24.20.41 | static |   | auto | Replaced the 4050 in March |
| WS-F2-QC1 | Workstation | Dell OptiPlex 7010 | F2 QC room | A4:BB:6D:61:8E:AA | DHCP | DHCP |   | auto |   |
| PH-2203 | Phone | Yealink T43U | F2 QC room | 80:5E:C0:28:65:82 | DHCP | DHCP | 2 | auto |   |
| WS-F2-QC2 | Workstation | Dell OptiPlex 7010 | F2 QC room | A4:BB:6D:D6:9F:F5 | DHCP | DHCP |   | auto | No phone |
| XRF-01 | Analyzer | Fischerscope X-Ray XAN | F2 QC room | 00:30:DE:F7:02:A9 | 10.24.40.31 | static |   | auto | Karat / plating thickness |
| CNC-01 | Machine tool | Haas OM-2 | F2 CNC row | 00:E0:4B:EC:D2:2E | 10.24.40.11 | static |   | auto |   |
| CNC-02 | Machine tool | Haas OM-2 | F2 CNC row | 00:E0:4B:DC:D2:AD | 10.24.40.12 | static |   | auto |   |
| CNC-03 | Machine tool | Haas DT-1 | F2 CNC row | 00:E0:4B:C0:79:18 | 10.24.40.13 | static |   | auto |   |
| CNC-04 | Machine tool | Haas DT-1 | F2 CNC row |   | 10.24.40.14 | static (planned) |   | auto | On order, due October |
| ST-F2-01 | Shop terminal | Dell OptiPlex 3000 TC | F2 CNC row | 6C:2B:59:C9:51:EB | DHCP | DHCP |   | auto |   |
| EDM-01 | Machine tool | Sodick AL400G | F2 CNC row | 00:30:DE:51:A1:62 | 10.24.40.15 | static |   | auto |   |
| CAM-2-01 | Camera | Axis P3245-LV | F2 CNC row | B8:A4:4F:C2:10:E1 | 10.24.50.21 | static | 3 | auto |   |
| CAM-2-02 | Camera | Axis P3245-LV | F2 main aisle | B8:A4:4F:62:16:D4 | 10.24.50.22 | static | 3 | auto |   |
| LAS-01 | Laser | LaserStar 1900 | F2 laser bench | 00:30:DE:C0:30:0D | 10.24.40.16 | static |   | auto |   |
| LAS-02 | Laser | LaserStar 1900 | F2 laser bench | 00:30:DE:21:BD:86 | 10.24.40.17 | static |   | auto |   |
| CST-01 | Casting machine | Indutherm VC650V | F2 casting | 00:30:DE:6B:8C:E7 | 10.24.40.21 | static |   | auto |   |
| FRN-01 | Furnace (serial server) | Moxa NPort 5110 | F2 casting | 00:90:E8:23:B2:96 | 10.24.40.22 | static |   | auto (10/100) |   |
| FRN-02 | Furnace (serial server) | Moxa NPort 5110 | F2 casting | 00:90:E8:B6:EA:0D | 10.24.40.23 | static |   | auto (10/100) |   |
| ST-F2-02 | Shop terminal | Dell OptiPlex 3000 TC | F2 casting | 6C:2B:59:E5:68:16 | DHCP | DHCP |   | auto |   |
| AP-F2-01 | Access point | UniFi U6-Pro | F2 casting / CNC | AC:8B:A9:AC:00:9E | DHCP | DHCP | 4 | auto |   |
| CAM-2-03 | Camera | Axis P3245-LV | F2 casting | B8:A4:4F:53:3A:9A | 10.24.50.23 | static | 3 | auto |   |
| PLT-01 | Process controller | AB MicroLogix 1400 | F2 plating | 00:1D:9C:CD:1D:1A | 10.24.40.24 | static |   | fixed 100/full | Rectifier line. Port speed is fixed in the controller setup, vendor will not change it |
| PLT-02 | Process controller | Walchem W900 | F2 plating | 00:30:DE:CC:CE:28 | 10.24.40.25 | static |   | auto | Bath pH / temp |
| ST-F2-03 | Shop terminal | Dell OptiPlex 3000 TC | F2 plating | 6C:2B:59:DD:FE:AB | DHCP | DHCP |   | auto |   |
| CAM-2-04 | Camera | Axis P3265-LV | F2 plating | B8:A4:4F:F4:73:60 | 10.24.50.24 | static | 3 | auto | New, address set on bench 8/12 |
| PH-2204 | Phone | Yealink T43U | F2 plating office | 80:5E:C0:5D:2A:53 | DHCP | DHCP | 2 | auto |   |
| WWT-01 | Process controller | AB MicroLogix 1400 | F2 plating, waste treatment | 00:1D:9C:7C:FF:5A | 10.24.40.26 | static |   | fixed 100/full | Same setup as PLT-01 |
| SW-MINI-01 | Desk switch, unmanaged | Netgear GS308 | F2 polishing |   | none | none |   | auto | Feeds ST-F2-04 and LP-F2-01. Leave until bench move in Q4 |
| ST-F2-04 | Shop terminal | Dell OptiPlex 3000 TC | F2 polishing | 6C:2B:59:75:64:75 | DHCP | DHCP |   | auto | Behind SW-MINI-01 |
| LP-F2-01 | Label printer | Zebra ZD421 | F2 polishing | 00:07:4D:D4:E8:9D | 10.24.20.51 | static |   | auto | Behind SW-MINI-01 |
| DCG-01 | Building controls gateway | Contemporary Controls BASrouter | F2 polishing | 00:30:DE:E6:7B:B0 | 10.24.70.21 | static |   | auto (10/100) | Dust collector |
| CAM-2-05 | Camera | Axis P3245-LV | F2 polishing | B8:A4:4F:7C:7E:CA | 10.24.50.25 | static | 3 | auto |   |
| AP-F2-02 | Access point | UniFi U6-Pro | F2 polishing | AC:8B:A9:CB:38:29 | DHCP | DHCP | 4 | auto |   |

… (39 more rows in the original file)

## old\_2nd\_floor\_switch\_2026-08-17.txt

[Open the file](inputs/old_2nd_floor_switch_2026-08-17.txt) · text, 20 KB

```
PVD-2960-F2#terminal length 0
PVD-2960-F2#show clock
09:42:17.338 EDT Mon Aug 17 2026
PVD-2960-F2#show version | include IOS|uptime|Model number|System serial
Cisco IOS Software, C2960S Software (C2960S-UNIVERSALK9-M), Version 15.2(2)E6, RELEASE SOFTWARE (fc1)
PVD-2960-F2 uptime is 2 years, 11 weeks, 3 days, 14 hours, 6 minutes
Model number                    : WS-C2960S-48FPS-L
System serial number            : FOC1738Z2KD
PVD-2960-F2#show running-config
Building configuration...

Current configuration : 8654 bytes
!
! Last configuration change at 16:12:40 EST Tue Mar 3 2026
!
version 15.2
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname PVD-2960-F2
!
boot-start-marker
boot-end-marker
!
enable secret 5 <removed>
!
username admin privilege 15 secret 5 <removed>
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision ws-c2960s-48fps-l
!
no ip domain-lookup
ip domain-name promenadefindings.com
vtp mode transparent
!
mls qos
!
spanning-tree mode pvst
spanning-tree extend system-id
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PRODUCTION
!
vlan 50
 name CAMERAS
!
vlan 60
 name GUEST
!
vlan 70
 name FACILITIES
!
lldp run
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description sup office 1
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description sup office 2
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description QC
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description QC
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description HP4050 sup office
 switchport access vlan 20
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description XRF
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description plating phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description break room
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description CNC 1
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description CNC 2
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description CNC 3
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description shop term CNC
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description EDM
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description laser welder
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description caster
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description furnace 1 moxa
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description furnace 2 moxa
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description shop term casting
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description shop term plating
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description plating rectifiers DO NOT CHANGE
 switchport access vlan 40
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description plating pH
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 switchport access vlan 40
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description polishing
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description cam CNC
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description cam aisle
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description cam casting
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description cam polishing
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description cam vault
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description cam dock REMOVED
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description dust collector
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description stockroom
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description stock labels
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description stock scale moxa
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description maintenance
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description time clock
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/37
 description door vault
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/38
 description door stair B
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/39
 description old kiln pc
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/40
 description old kiln pc
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/41
 description AP
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/42
 description AP
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/43
 description fax
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/44
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/45
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/46
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/47
 description UPS
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/48
 description uplink core
 switchport trunk allowed vlan 10,20,30,40,50,60,70
 switchport mode trunk
!
interface GigabitEthernet1/0/49
!
interface GigabitEthernet1/0/50
!
interface GigabitEthernet1/0/51
!
interface GigabitEthernet1/0/52
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 ip address 10.24.10.12 255.255.255.0
!
ip default-gateway 10.24.10.1
ip http server
ip http secure-server
ip ssh version 2
!
snmp-server community <removed> RO
snmp-server location 2nd floor closet
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.24.10.1
end

PVD-2960-F2#show interfaces status

Port      Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1   sup office 1       connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2   sup office 2       connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3   QC                 connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4   QC                 connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5   HP4050 sup office  connected    20           full    100 10/100/1000BaseTX
Gi1/0/6   XRF                connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/7   plating phone      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/8   break room         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/9   CNC 1              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/10  CNC 2              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/11  CNC 3              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/12  shop term CNC      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/13  EDM                connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/14  laser welder       connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/15  caster             connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/16  furnace 1 moxa     connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/17                     connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/18  furnace 2 moxa     connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/19  shop term casting  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/20  shop term plating  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/21  plating rectifiers connected    40           full    100 10/100/1000BaseTX
Gi1/0/22  plating pH         connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/23                     connected    40           full    100 10/100/1000BaseTX
Gi1/0/24  polishing          connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/25  cam CNC            connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/26  cam aisle          connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/27  cam casting        connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/28  cam polishing      connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/29  cam vault          connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/30  cam dock REMOVED   notconnect   50           auto   auto 10/100/1000BaseTX
Gi1/0/31  dust collector     connected    70         a-full  a-100 10/100/1000BaseTX
Gi1/0/32  stockroom          connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/33  stock labels       connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/34  stock scale moxa   connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/35  maintenance        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/36  time clock         connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/37  door vault         connected    70         a-full  a-100 10/100/1000BaseTX
Gi1/0/38  door stair B       connected    70         a-full  a-100 10/100/1000BaseTX
Gi1/0/39  old kiln pc        notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/40  old kiln pc        notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/41  AP                 connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/42  AP                 connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/43  fax                notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/44                     notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/45                     notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/46                     notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/47  UPS                connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/48  uplink core        connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/49                     notconnect   1            auto   auto Not Present
Gi1/0/50                     notconnect   1            auto   auto Not Present
Gi1/0/51                     notconnect   1            auto   auto Not Present
Gi1/0/52                     notconnect   1            auto   auto Not Present
Fa0                          disabled     routed       auto   auto 10/100BaseTX

PVD-2960-F2#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    00c0.b7b4.6020    DYNAMIC     Gi1/0/47
  10    a4bb.6d76.8503    DYNAMIC     Gi1/0/48
  10    ac8b.a9ac.009e    DYNAMIC     Gi1/0/41
  10    ac8b.a9cb.3829    DYNAMIC     Gi1/0/42
  10    ac8b.a9e8.8518    DYNAMIC     Gi1/0/48
  10    f87a.41c2.d04a    DYNAMIC     Gi1/0/48
  20    0007.4d5d.e673    DYNAMIC     Gi1/0/33
  20    0007.4dd4.e89d    DYNAMIC     Gi1/0/24
  20    0030.de50.3de0    DYNAMIC     Gi1/0/36
  20    3c52.8296.3067    DYNAMIC     Gi1/0/5
  20    6c2b.5975.6475    DYNAMIC     Gi1/0/24
  20    6c2b.59c9.51eb    DYNAMIC     Gi1/0/12
  20    6c2b.59dd.feab    DYNAMIC     Gi1/0/20
  20    6c2b.59e5.6816    DYNAMIC     Gi1/0/19
  20    82c9.9f76.7c45    DYNAMIC     Gi1/0/41
  20    a4bb.6d19.2831    DYNAMIC     Gi1/0/35
  20    a4bb.6d25.b251    DYNAMIC     Gi1/0/32
  20    a4bb.6d61.8eaa    DYNAMIC     Gi1/0/3
  20    a4bb.6d81.8a8d    DYNAMIC     Gi1/0/1
  20    a4bb.6dd6.9ff5    DYNAMIC     Gi1/0/4
  20    a4bb.6dfe.5518    DYNAMIC     Gi1/0/2
  20    b691.bde5.c099    DYNAMIC     Gi1/0/41
  20    be5b.1cfb.10f6    DYNAMIC     Gi1/0/42
  20    c2f2.3f1f.65a8    DYNAMIC     Gi1/0/42
  20    d094.6633.fae7    DYNAMIC     Gi1/0/48
  20    d094.6639.714d    DYNAMIC     Gi1/0/48
  20    f87a.41c2.d054    DYNAMIC     Gi1/0/48
  30    805e.c028.6582    DYNAMIC     Gi1/0/3
  30    805e.c042.5ac1    DYNAMIC     Gi1/0/35
  30    805e.c05d.2a53    DYNAMIC     Gi1/0/7
  30    805e.c07e.f4d2    DYNAMIC     Gi1/0/1
  30    805e.c0ac.f4b3    DYNAMIC     Gi1/0/8
  30    805e.c0ce.bfd6    DYNAMIC     Gi1/0/32
  30    805e.c0ee.d721    DYNAMIC     Gi1/0/2
  30    f87a.41c2.d05e    DYNAMIC     Gi1/0/48
  40    001d.9c7c.ff5a    DYNAMIC     Gi1/0/23
  40    001d.9ccd.1d1a    DYNAMIC     Gi1/0/21
  40    0030.de21.bd86    DYNAMIC     Gi1/0/17
  40    0030.de51.a162    DYNAMIC     Gi1/0/13
  40    0030.de6b.8ce7    DYNAMIC     Gi1/0/15
  40    0030.dec0.300d    DYNAMIC     Gi1/0/14
  40    0030.decc.ce28    DYNAMIC     Gi1/0/22
  40    0030.def7.02a9    DYNAMIC     Gi1/0/6
  40    0090.e823.b296    DYNAMIC     Gi1/0/16
  40    0090.e832.d7c0    DYNAMIC     Gi1/0/34
  40    0090.e8b6.ea0d    DYNAMIC     Gi1/0/18
  40    00e0.4bc0.7918    DYNAMIC     Gi1/0/11
  40    00e0.4bdc.d2ad    DYNAMIC     Gi1/0/10
  40    00e0.4bec.d22e    DYNAMIC     Gi1/0/9
  40    1a8c.a623.3255    DYNAMIC     Gi1/0/41
  40    3635.8b33.e968    DYNAMIC     Gi1/0/42
  40    7e83.f17f.d374    DYNAMIC     Gi1/0/41
  40    7ea8.92ed.cf45    DYNAMIC     Gi1/0/42
  40    f87a.41c2.d068    DYNAMIC     Gi1/0/48
  50    b8a4.4f53.3a9a    DYNAMIC     Gi1/0/27
  50    b8a4.4f56.b2c6    DYNAMIC     Gi1/0/29
  50    b8a4.4f62.16d4    DYNAMIC     Gi1/0/26
  50    b8a4.4f7c.7eca    DYNAMIC     Gi1/0/28
  50    b8a4.4fc2.10e1    DYNAMIC     Gi1/0/25
  50    b8a4.4fdc.5450    DYNAMIC     Gi1/0/48
  50    f87a.41c2.d072    DYNAMIC     Gi1/0/48
  60    524e.e6a1.6a3b    DYNAMIC     Gi1/0/41
  60    d2f9.377b.9aa2    DYNAMIC     Gi1/0/42
  60    f87a.41c2.d07c    DYNAMIC     Gi1/0/48
  70    0030.dee6.7bb0    DYNAMIC     Gi1/0/31
  70    accc.8e76.329a    DYNAMIC     Gi1/0/38
  70    accc.8ee8.ab6a    DYNAMIC     Gi1/0/37
  70    f87a.41c2.d086    DYNAMIC     Gi1/0/48
Total Mac Addresses for this criterion: 68

PVD-2960-F2#show power inline

Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1           740.0      261.4       478.6
Interface Admin  Oper       Power   Device              Class Max
                            (Watts)
--------- ------ ---------- ------- ------------------- ----- ----
Gi1/0/1   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/2   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/3   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/4   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/5   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/6   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/7   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/8   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/9   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/10  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/11  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/12  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/13  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/14  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/15  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/16  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/17  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/18  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/19  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/20  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/21  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/22  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/23  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/24  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/25  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/26  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/27  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/28  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/29  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/30  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/31  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/32  auto   on         7.0     Ieee PD             2     30.0
Gi1/0/33  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/34  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/35  auto   on         7.0     Ieee PD             2     30.0
Gi1/0/36  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/37  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/38  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/39  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/40  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/41  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/42  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/43  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/44  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/45  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/46  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/47  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/48  auto   off        0.0     n/a                 n/a   30.0

PVD-2960-F2#
```

## old\_3rd\_floor\_switch\_2026-08-17.txt

[Open the file](inputs/old_3rd_floor_switch_2026-08-17.txt) · text, 12 KB

```
PVD-2960-F3#terminal length 0
PVD-2960-F3#show clock
09:43:17.338 EDT Mon Aug 17 2026
PVD-2960-F3#show version | include IOS|uptime|Model number|System serial
Cisco IOS Software, C2960S Software (C2960S-UNIVERSALK9-M), Version 15.2(2)E6, RELEASE SOFTWARE (fc1)
PVD-2960-F3 uptime is 2 years, 11 weeks, 3 days, 14 hours, 6 minutes
Model number                    : WS-C2960S-24PS-L
System serial number            : FOC1739X0QN
PVD-2960-F3#show running-config
Building configuration...

Current configuration : 5302 bytes
!
! Last configuration change at 16:12:40 EST Tue Mar 3 2026
!
version 15.2
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname PVD-2960-F3
!
boot-start-marker
boot-end-marker
!
enable secret 5 <removed>
!
username admin privilege 15 secret 5 <removed>
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision ws-c2960s-24ps-l
!
no ip domain-lookup
ip domain-name promenadefindings.com
vtp mode transparent
!
mls qos
!
spanning-tree mode pvst
spanning-tree extend system-id
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name PRODUCTION
!
vlan 50
 name CAMERAS
!
vlan 60
 name GUEST
!
lldp run
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description design
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description design
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description design
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description plotter
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description assy term 1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description assy term 2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description sample room
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description assy lead
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description wax printer
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description packing
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description training
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust dscp
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description pack labels
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description pack scale moxa
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description packing printer
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description label printer (old)
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description cam assy
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description cam packing
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description cam spare
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description AP
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/22
 description AP
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,20,40,60
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/23
 description UPS
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description uplink core
 switchport trunk allowed vlan 10,20,30,40,50,60
 switchport mode trunk
!
interface GigabitEthernet1/0/25
!
interface GigabitEthernet1/0/26
!
interface GigabitEthernet1/0/27
!
interface GigabitEthernet1/0/28
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 ip address 10.24.10.13 255.255.255.0
!
ip default-gateway 10.24.10.1
ip http server
ip http secure-server
ip ssh version 2
!
snmp-server community <removed> RO
snmp-server location 3rd floor closet
!
line con 0
 logging synchronous
line vty 0 4
 login local
 transport input ssh
line vty 5 15
 login local
 transport input ssh
!
ntp server 10.24.10.1
end

PVD-2960-F3#show interfaces status

Port      Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1   design             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2   design             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3   design             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4   plotter            connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5   assy term 1        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6   assy term 2        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7   sample room        connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/8   assy lead          connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/9   wax printer        connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/10  packing            connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/11  training           connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/12  pack labels        connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/13                     connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/14  pack scale moxa    connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/15  packing printer    connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/16  label printer (old notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/17  cam assy           connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/18  cam packing        connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/19  cam spare          notconnect   50           auto   auto 10/100/1000BaseTX
Gi1/0/20                     notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/21  AP                 connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/22  AP                 connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/23  UPS                connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/24  uplink core        connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/25                     notconnect   1            auto   auto Not Present
Gi1/0/26                     notconnect   1            auto   auto Not Present
Gi1/0/27                     notconnect   1            auto   auto Not Present
Gi1/0/28                     notconnect   1            auto   auto Not Present
Fa0                          disabled     routed       auto   auto 10/100BaseTX

PVD-2960-F3#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    00c0.b770.b0c1    DYNAMIC     Gi1/0/23
  10    a4bb.6d76.8503    DYNAMIC     Gi1/0/24
  10    ac8b.a948.3bda    DYNAMIC     Gi1/0/21
  10    ac8b.a94f.4dba    DYNAMIC     Gi1/0/22
  10    ac8b.a9e8.8518    DYNAMIC     Gi1/0/24
  10    f87a.41c2.d04a    DYNAMIC     Gi1/0/24
  20    0007.4da2.0658    DYNAMIC     Gi1/0/13
  20    0007.4dbb.6703    DYNAMIC     Gi1/0/12
  20    02b8.df14.61aa    DYNAMIC     Gi1/0/22
  20    3c52.829a.8924    DYNAMIC     Gi1/0/15
  20    3c52.82eb.d5b6    DYNAMIC     Gi1/0/4
  20    56eb.fb7f.f337    DYNAMIC     Gi1/0/22
  20    5e39.478c.281d    DYNAMIC     Gi1/0/21
  20    6c2b.5967.374d    DYNAMIC     Gi1/0/6
  20    6c2b.597f.6c14    DYNAMIC     Gi1/0/5
  20    a4bb.6d4c.1b6b    DYNAMIC     Gi1/0/2
  20    a4bb.6d64.df63    DYNAMIC     Gi1/0/3
  20    a4bb.6d81.2acd    DYNAMIC     Gi1/0/1
  20    a4bb.6dad.bc82    DYNAMIC     Gi1/0/10
  20    a4bb.6dc7.bb6c    DYNAMIC     Gi1/0/7
  20    c664.c406.9545    DYNAMIC     Gi1/0/21
  20    d094.6633.fae7    DYNAMIC     Gi1/0/24
  20    d094.6639.714d    DYNAMIC     Gi1/0/24
  20    f87a.41c2.d054    DYNAMIC     Gi1/0/24
  30    805e.c023.8e73    DYNAMIC     Gi1/0/1
  30    805e.c02d.a604    DYNAMIC     Gi1/0/8
  30    805e.c045.c133    DYNAMIC     Gi1/0/10
  30    805e.c05b.efca    DYNAMIC     Gi1/0/11
  30    805e.c062.eeae    DYNAMIC     Gi1/0/2
  30    805e.c0e5.5334    DYNAMIC     Gi1/0/7
  30    f87a.41c2.d05e    DYNAMIC     Gi1/0/24
  40    0030.de2b.9dfe    DYNAMIC     Gi1/0/9
  40    0090.e833.534d    DYNAMIC     Gi1/0/14
  40    26d4.cc11.d357    DYNAMIC     Gi1/0/21
  40    563d.df56.1d80    DYNAMIC     Gi1/0/22
  40    a296.4a0f.e75d    DYNAMIC     Gi1/0/22
  40    e2c1.9e11.5e4b    DYNAMIC     Gi1/0/21
  40    f87a.41c2.d068    DYNAMIC     Gi1/0/24
  50    b8a4.4f36.3fc9    DYNAMIC     Gi1/0/18
  50    b8a4.4f85.b9e5    DYNAMIC     Gi1/0/17
  50    b8a4.4fdc.5450    DYNAMIC     Gi1/0/24
  50    f87a.41c2.d072    DYNAMIC     Gi1/0/24
  60    42b5.206f.5c66    DYNAMIC     Gi1/0/21
  60    66d4.f623.6bf2    DYNAMIC     Gi1/0/22
  60    f87a.41c2.d07c    DYNAMIC     Gi1/0/24
Total Mac Addresses for this criterion: 45

PVD-2960-F3#show power inline

Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1           370.0      132.8       237.2
Interface Admin  Oper       Power   Device              Class Max
                            (Watts)
--------- ------ ---------- ------- ------------------- ----- ----
Gi1/0/1   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/2   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/3   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/4   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/5   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/6   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/7   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/8   auto   on         7.0     Ieee PD             2     30.0
Gi1/0/9   auto   off        0.0     n/a                 n/a   30.0
Gi1/0/10  auto   on         7.0     Ieee PD             2     30.0
Gi1/0/11  auto   on         7.0     Ieee PD             2     30.0
Gi1/0/12  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/13  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/14  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/15  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/16  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/17  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/18  auto   on         15.4    Ieee PD             3     30.0
Gi1/0/19  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/20  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/21  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/22  auto   on         30.0    Ieee PD             4     30.0
Gi1/0/23  auto   off        0.0     n/a                 n/a   30.0
Gi1/0/24  auto   off        0.0     n/a                 n/a   30.0

PVD-2960-F3#
```

## packing\_slip\_PS-118402.pdf

[Open the file](inputs/packing_slip_PS-118402.pdf) · PDF, 3 KB

```
Quinnipin Network Supply
Warwick, Rhode Island
Ship to
Promenade Findings & Chain, Inc.
Attn: Tamika Oliver
Promenade Street, 1st floor receiving
Providence, RI 02908
Packing slip PS-118402
Customer PO 26-1183
Shipped August 10, 2026
Cartons 4
Line
Part
Description
Ordered
Shipped
1
C9200L-48P-4G-E
Catalyst 9200L 48-port PoE+, 4 x 1G SFP uplink, Network
Essentials.
PWR-C5-1KWAC installed, 740 W PoE. IOS XE 17.12.4 loaded.
S/N FJB2914L0TK
1
1
2
C9200L-24P-4G-E
Catalyst 9200L 24-port PoE+, 4 x 1G SFP uplink, Network
Essentials.
PWR-C5-600WAC installed, 370 W PoE. IOS XE 17.12.4
loaded.
S/N FJB2917L1MW
1
1
3
C9200L-DNA-E-48-3Y
DNA Essentials, 48-port, 3 year term (e-delivery)
1
1
4
C9200L-DNA-E-24-3Y
DNA Essentials, 24-port, 3 year term (e-delivery)
1
1
5
GLC-SX-MMD
1000BASE-SX SFP, LC, multimode
8
8
6
LC-LC-OM3-2M
Fiber patch cord, duplex, OM3, 2 m
8
8
7
C6-006IN-BL-25
Cat6 patch cord, 6 in., blue, pack of 25
3
3
8
CAB-CONSOLE-USB
Console cable, USB-A to mini-B
1
1
Received complete. 8/11/26, T. Oliver
Report shortages or damage within 5 business days of delivery.
```

## panel\_schedule\_2A\_3A\_rev2.xlsx

[Open the file](inputs/panel_schedule_2A_3A_rev2.xlsx) · Excel workbook, 11 KB

**Sheet: Panel 2A**

| Blackstone Low Voltage, LLC   \|   Panel schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Customer: Promenade Findings &amp; Chain, Inc.   Job 26-0417   2nd floor closet, panel 2A (48-port Cat6) |   |   |   |   |   |   |   |
| Rev 2, 8/14/2026.  Tested to TIA Cat6 permanent link.  Names are off the asset stickers on the equipment. |   |   |   |   |   |   |   |
| Panel port | Jack | Location | On it now | Old switch port | Length (ft) | Cat6 test | Notes |
| 1 | 2A-01 | Supervisors, desk 1 | WS-F2-SUP1 + PH-2201 | Gi1/0/1 | 108 | PASS |   |
| 2 | 2A-02 | Supervisors, desk 2 | WS-F2-SUP2 + PH-2202 | Gi1/0/2 | 199 | PASS |   |
| 3 | 2A-03 | Supervisors, copier nook | PR-F2-01 | Gi1/0/5 | 187 | PASS |   |
| 4 | 2A-04 | QC room | WS-F2-QC1 + PH-2203 | Gi1/0/3 | 81 | PASS |   |
| 5 | 2A-05 | QC room | WS-F2-QC2 | Gi1/0/4 | 142 | PASS |   |
| 6 | 2A-06 | QC room, bench | XRF-01 | Gi1/0/6 | 202 | PASS |   |
| 7 | 2A-07 | CNC row | CNC-01 | Gi1/0/9 | 169 | PASS |   |
| 8 | 2A-08 | CNC row | CNC-02 | Gi1/0/10 | 208 | PASS |   |
| 9 | 2A-09 | CNC row | CNC-03 | Gi1/0/11 | 196 | PASS |   |
| 10 | 2A-10 | CNC row |   |   | 64 | PASS | For CNC-04, machine due Oct. Nothing on it |
| 11 | 2A-11 | CNC row, column C4 | ST-F2-01 | Gi1/0/12 | 203 | PASS |   |
| 12 | 2A-12 | CNC row | EDM-01 | Gi1/0/13 | 51 | PASS |   |
| 13 | 2A-13 | CNC row, ceiling | CAM-2-01 | Gi1/0/25 | 168 | PASS |   |
| 14 | 2A-14 | Main aisle, ceiling | CAM-2-02 | Gi1/0/26 | 114 | PASS |   |
| 15 | 2A-15 | Laser bench | LAS-01 | Gi1/0/14 | 189 | PASS |   |
| 16 | 2A-16 | Laser bench | ? | Gi1/0/17 | 107 | PASS | LIVE, NO LABEL |
| 17 | 2A-17 | Casting | CST-01 | Gi1/0/15 | 97 | PASS |   |
| 18 | 2A-18 | Casting, furnace wall | FRN-01 | Gi1/0/16 | 231 | PASS |   |
| 19 | 2A-19 | Casting, furnace wall | FRN-02 | Gi1/0/18 | 168 | PASS |   |
| 20 | 2A-20 | Casting | ST-F2-02 | Gi1/0/19 | 186 | PASS |   |
| 21 | 2A-21 | Casting, ceiling | AP-F2-01 | Gi1/0/41 | 188 | PASS |   |
| 22 | 2A-22 | Casting, ceiling | CAM-2-03 | Gi1/0/27 | 169 | PASS |   |
| 23 | 2A-23 | Plating, control cabinet | PLT-01 | Gi1/0/21 | 149 | PASS |   |
| 24 | 2A-24 | Plating, control cabinet | PLT-02 | Gi1/0/22 | 211 | PASS |   |
| 25 | 2A-25 | Plating | ST-F2-03 | Gi1/0/20 | 86 | PASS |   |
| 26 | 2A-26 | Plating, ceiling | CAM-2-04 |   | 107 | PASS | New drop |
| 27 | 2A-27 | Plating office | PH-2204 | Gi1/0/7 | 210 | PASS | Phone only |
| 28 | 2A-28 | Plating, rear wall | ? | Gi1/0/23 | 86 | PASS | LIVE, NO LABEL |
| 29 | 2A-29 | Polishing, bench end | SW-MINI-01 | Gi1/0/24 | 181 | PASS | Little 8-port switch, 2 things on it |
| 30 | 2A-30 | Polishing, dust collector | DCG-01 | Gi1/0/31 | 147 | PASS |   |
| 31 | 2A-31 | Polishing, ceiling | CAM-2-05 | Gi1/0/28 | 51 | PASS |   |
| 32 | 2A-32 | Polishing, ceiling | AP-F2-02 | Gi1/0/42 | 219 | PASS |   |
| 33 | 2A-33 | Stockroom, window | WS-F2-STK1 + PH-2205 | Gi1/0/32 | 64 | PASS |   |
| 34 | 2A-34 | Stockroom | LP-F2-02 | Gi1/0/33 | 88 | PASS |   |
| 35 | 2A-35 | Stockroom, weigh station | SCL-01 | Gi1/0/34 | 199 | PASS | Retest 8/14, first punch-down was bad |
| 36 | 2A-36 | Vault, ceiling | CAM-2-06 | Gi1/0/29 | 58 | PASS |   |
| 37 | 2A-37 | Vault door | DR-F2-01 | Gi1/0/37 | 125 | PASS |   |
| 38 | 2A-38 | Stair B door | DR-F2-02 | Gi1/0/38 | 55 | PASS |   |
| 39 | 2A-39 | Stair B, wall | TC-F2-01 | Gi1/0/36 | 116 | PASS |   |
| 40 | 2A-40 | Break room, wall | PH-2206 | Gi1/0/8 | 169 | PASS | Phone only |
| 41 | 2A-41 | Maintenance | WS-F2-MNT1 + PH-2207 | Gi1/0/35 | 200 | PASS |   |
| 42 | 2A-42 | Freight elevator, ceiling | CAM-2-07 |   | 232 | PASS | New drop |
| 43 | 2A-43 | Stockroom hall, ceiling | AP-F2-03 |   | 147 | PASS | New drop |
| 44 | 2A-44 | Main aisle, column B2 |   |   | 230 | PASS | Spare |
| 45 | 2A-45 | Main aisle, column B5 |   |   | 157 | PASS | Spare |
| 46 | 2A-46 | Polishing |   |   | 149 | PASS | Spare |
| 47 | 2A-47 | Stockroom |   |   | 234 | PASS | Spare |
| 48 |   | Closet, in rack | UPS-F2 | Gi1/0/47 |   |   | Not on panel. Plugs straight into the switch |

**Sheet: Panel 3A**

| Blackstone Low Voltage, LLC   \|   Panel schedule |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Customer: Promenade Findings &amp; Chain, Inc.   Job 26-0417   3rd floor closet, panel 3A (24-port Cat6) |   |   |   |   |   |   |   |
| Rev 2, 8/14/2026.  Tested to TIA Cat6 permanent link.  Names are off the asset stickers on the equipment. |   |   |   |   |   |   |   |
| Panel port | Jack | Location | On it now | Old switch port | Length (ft) | Cat6 test | Notes |
| 1 | 3A-01 | Design, desk 1 | WS-F3-CAD1 + PH-2301 | Gi1/0/1 | 195 | PASS |   |
| 2 | 3A-02 | Design, desk 2 | WS-F3-CAD2 + PH-2302 | Gi1/0/2 | 161 | PASS |   |
| 3 | 3A-03 | Design, desk 3 | WS-F3-CAD3 | Gi1/0/3 | 82 | PASS |   |
| 4 | 3A-04 | Design, wax room | WAX-01 | Gi1/0/9 | 141 | PASS |   |
| 5 | 3A-05 | Design | PR-F3-01 | Gi1/0/4 | 72 | PASS |   |
| 6 | 3A-06 | Design, ceiling | AP-F3-01 | Gi1/0/21 | 57 | PASS |   |
| 7 | 3A-07 | Assembly, line 1 | ST-F3-01 | Gi1/0/5 | 82 | PASS |   |
| 8 | 3A-08 | Assembly, line 2 | ST-F3-02 | Gi1/0/6 | 174 | PASS |   |
| 9 | 3A-09 | Assembly, ceiling | CAM-3-01 | Gi1/0/17 | 103 | PASS |   |
| 10 | 3A-10 | Sample room | WS-F3-SMP1 + PH-2303 | Gi1/0/7 | 114 | PASS |   |
| 11 | 3A-11 | Assembly lead desk | PH-2304 | Gi1/0/8 | 220 | PASS | Phone only |
| 12 | 3A-12 | Assembly, line 3 |   |   | 159 | PASS | Spare |
| 13 | 3A-13 | Packing, desk | WS-F3-PK1 + PH-2305 | Gi1/0/10 | 208 | PASS |   |
| 14 | 3A-14 | Packing, line end | ? | Gi1/0/13 | 125 | PASS | LIVE, NO LABEL |
| 15 | 3A-15 | Packing | LP-F3-02 | Gi1/0/12 | 155 | PASS |   |
| 16 | 3A-16 | Packing, scale | SCL-02 | Gi1/0/14 | 177 | PASS |   |
| 17 | 3A-17 | Packing, ceiling | CAM-3-02 | Gi1/0/18 | 146 | PASS |   |
| 18 | 3A-18 | Stair B, ceiling | CAM-3-03 |   | 194 | PASS | New drop |
| 19 | 3A-19 | Packing, ceiling | AP-F3-02 | Gi1/0/22 | 137 | PASS |   |
| 20 | 3A-20 | Training table | PH-2306 | Gi1/0/11 | 184 | PASS | Phone stays, people plug laptops into it |
| 21 | 3A-21 | Packing | PR-F3-02 | Gi1/0/15 | 197 | PASS |   |
| 22 | 3A-22 | Assembly, window |   |   | 152 | PASS | Spare |
| 23 | 3A-23 | Packing |   |   | 197 | PASS | Spare |
| 24 |   | Closet, in rack | UPS-F3 | Gi1/0/23 |   |   | Not on panel. Plugs straight into the switch |

**Sheet: Fiber**

| Riser fiber, OM3, LC duplex |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-0417. Two duplex pairs per floor from the 1st floor closet. Polarity A-B checked end to end. |   |   |   |   |   |
| Pair | 1st floor panel | Upper panel | Length (ft) | Loss 850 nm (dB) | Result |
| R2-1 | FP1 1-2 | FP2 1-2 | 96 | 0.71 | PASS |
| R2-2 | FP1 3-4 | FP2 3-4 | 96 | 0.66 | PASS |
| R3-1 | FP1 5-6 | FP3 1-2 | 118 | 0.74 | PASS |
| R3-2 | FP1 7-8 | FP3 3-4 | 118 | 0.79 | PASS |
