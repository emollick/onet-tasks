# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_core\_switch\_configs\_2026-07-05.txt

[Open the file](inputs/01_core_switch_configs_2026-07-05.txt) · text, 17 KB

```
!===== SW-ADM-C1 ===== running-config, pulled 2026-07-05 02:10 PDT by oxidized
!
! Last configuration change at 09:12:44 PDT Tue Mar 17 2026 by jryan
!
version 17.12
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname SW-ADM-C1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ TAC-SPS
 server name TAC1
 server name TAC2
aaa authentication login default group TAC-SPS local
aaa authorization exec default group TAC-SPS local
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip routing
!
ip name-server 10.20.20.11 10.20.20.12
ip domain name squalicumpacific.com
!
license boot level network-advantage addon dna-advantage
!
spanning-tree mode rapid-pvst
spanning-tree pathcost method short
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 24576
!
redundancy
 mode sso
!
vtp mode transparent
!
vlan 10
 name USERS-ADM
!
vlan 20
 name SERVERS
!
vlan 30
 name VOICE
!
vlan 40
 name PRINT
!
vlan 50
 name PLANT-WKS
!
vlan 60
 name GUEST
!
vlan 99
 name FW-TRANSIT
!
vlan 130
 name REFRIG
!
vlan 140
 name CCTV
!
vlan 150
 name WMS-RF
!
vlan 160
 name ACCESS-CTRL
!
vlan 900
 name NET-MGMT
!
vlan 999
 name NATIVE-UNUSED
!
interface Port-channel1
 description CORE LINK to SW-P1-C2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TwentyFiveGigE1/0/1
 description CORE LINK to SW-P1-C2 TwentyFiveGigE1/0/1 - F-01 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
 channel-group 1 mode active
!
interface TwentyFiveGigE1/0/2
 description CORE LINK to SW-P1-C2 TwentyFiveGigE1/0/2 - F-01 str 3-4
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
 channel-group 1 mode active
!
interface TwentyFiveGigE1/0/3
 description SPS-FW-A port x1 (inside)
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface TwentyFiveGigE1/0/4
 description SPS-FW-B port x1 (inside)
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface TwentyFiveGigE1/0/5
 description SW-SRV-1 TenGigabitEthernet1/1/1 - data room patch
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,60,140,150,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/6
 description SW-ADM-1 TenGigabitEthernet1/1/1 - F-15 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,60,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/7
 description SW-ADM-2 TenGigabitEthernet1/1/1 - F-12 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,60,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/8
 description SW-CS4-1 TenGigabitEthernet1/1/1 - F-03 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,50,130,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/9
 description SW-ENG-1 GigabitEthernet1/0/49 - F-03 str 3-4, patched at CS4 to F-04 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,50,130,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/10
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/11
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/12
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/13
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/14
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/15
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/16
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/17
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/18
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/19
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/20
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/21
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/22
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/23
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/24
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface HundredGigE1/0/25
 description SPARE
 shutdown
!
interface HundredGigE1/0/26
 description SPARE
 shutdown
!
interface HundredGigE1/0/27
 description SPARE
 shutdown
!
interface HundredGigE1/0/28
 description SPARE
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description USERS-ADM
 ip address 10.20.10.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 10 ip 10.20.10.1
 standby 10 priority 110
 standby 10 preempt
!
interface Vlan20
 description SERVERS
 ip address 10.20.20.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 20 ip 10.20.20.1
 standby 20 priority 110
 standby 20 preempt
!
interface Vlan30
 description VOICE
 ip address 10.20.30.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 30 ip 10.20.30.1
 standby 30 priority 110
 standby 30 preempt
!
interface Vlan40
 description PRINT
 ip address 10.20.40.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 40 ip 10.20.40.1
 standby 40 priority 110
 standby 40 preempt
!
interface Vlan50
 description PLANT-WKS
 ip address 10.20.50.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 50 ip 10.20.50.1
 standby 50 priority 110
 standby 50 preempt
!
interface Vlan60
 description GUEST
 ip address 10.20.60.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 60 ip 10.20.60.1
 standby 60 priority 110
 standby 60 preempt
!
interface Vlan99
 description Transit to SPS-FW
 ip address 10.20.99.2 255.255.255.0
 no ip redirects
!
interface Vlan130
 description REFRIG - controllers, PLCs, ammonia gateways
 ip address 10.20.130.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan140
 description CCTV
 ip address 10.20.140.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 140 ip 10.20.140.1
 standby 140 priority 110
 standby 140 preempt
!
interface Vlan150
 description WMS-RF
 ip address 10.20.150.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 150 ip 10.20.150.1
 standby 150 priority 110
 standby 150 preempt
!
interface Vlan160
 description ACCESS-CTRL
 ip address 10.20.160.2 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 160 ip 10.20.160.1
 standby 160 priority 110
 standby 160 preempt
!
interface Vlan900
 description NET-MGMT
 ip address 10.20.90.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 900 ip 10.20.90.1
 standby 900 priority 110
 standby 900 preempt
!
ip route 0.0.0.0 0.0.0.0 10.20.99.1
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.0.255
 permit 10.20.10.32 0.0.0.15
!
logging source-interface Vlan900
logging host 10.20.20.25
snmp-server group NETMON v3 priv read NETMON-RO access MGMT-HOSTS
snmp-server location ADM-DC
snmp-server contact IT Network 360-555-0142
!
tacacs server TAC1
 address ipv4 10.20.20.11
 key 7 <removed>
tacacs server TAC2
 address ipv4 10.20.20.12
 key 7 <removed>
!
banner login ^C
Squalicum Pacific Seafoods. Authorized use only. Activity is logged.
^C
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.20.20.11
ntp server 10.20.20.12
!
end


!===== SW-P1-C2 ===== running-config, pulled 2026-07-05 02:10 PDT by oxidized
!
! Last configuration change at 22:41:07 PDT Tue Nov 12 2024 by jryan
!
version 17.12
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname SW-P1-C2
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ TAC-SPS
 server name TAC1
 server name TAC2
aaa authentication login default group TAC-SPS local
aaa authorization exec default group TAC-SPS local
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip routing
!
ip name-server 10.20.20.11 10.20.20.12
ip domain name squalicumpacific.com
!
license boot level network-essentials addon dna-essentials
!
spanning-tree mode rapid-pvst
spanning-tree pathcost method short
spanning-tree extend system-id
spanning-tree vlan 1-99 priority 28672
!
redundancy
 mode sso
!
vtp mode transparent
!
vlan 10
 name USERS-ADM
!
vlan 20
 name SERVERS
!
vlan 30
 name VOICE
!
vlan 40
 name PRINT
!
vlan 50
 name PLANT-WKS
!
vlan 60
 name GUEST
!
vlan 99
 name FW-TRANSIT
!
vlan 140
 name CCTV
!
vlan 150
 name WMS-RF
!
vlan 160
 name ACCESS-CTRL
!
vlan 900
 name NET-MGMT
!
vlan 999
 name NATIVE-UNUSED
!
interface Port-channel1
 description CORE LINK to SW-ADM-C1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TwentyFiveGigE1/0/1
 description CORE LINK to SW-ADM-C1 TwentyFiveGigE1/0/1 - F-01 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
 channel-group 1 mode active
!
interface TwentyFiveGigE1/0/2
 description CORE LINK to SW-ADM-C1 TwentyFiveGigE1/0/2 - F-01 str 3-4
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99,140,150,160,900
 switchport mode trunk
 channel-group 1 mode active
!
interface TwentyFiveGigE1/0/3
 description SW-P1-N TenGigabitEthernet1/1/1 - F-10 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,40,50,60,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/4
 description SW-P1-S TenGigabitEthernet1/1/1 - F-11 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,40,50,60,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/5
 description SW-P2-1 TenGigabitEthernet1/1/1 - F-06 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,40,50,60,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/6
 description SW-ENG-1 GigabitEthernet1/0/50 - F-05 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 30,50,140,150,160,900
 switchport mode trunk
!
interface TwentyFiveGigE1/0/7
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/8
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/9
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/10
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/11
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/12
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/13
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/14
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/15
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/16
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/17
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/18
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/19
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/20
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/21
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/22
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/23
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface TwentyFiveGigE1/0/24
 description SPARE
 switchport mode access
 switchport access vlan 999
 shutdown
!
interface HundredGigE1/0/25
 description SPARE
 shutdown
!
interface HundredGigE1/0/26
 description SPARE
 shutdown
!
interface HundredGigE1/0/27
 description SPARE
 shutdown
!
interface HundredGigE1/0/28
 description SPARE
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description USERS-ADM
 ip address 10.20.10.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 10 ip 10.20.10.1
 standby 10 priority 100
 standby 10 preempt
!
interface Vlan20
 description SERVERS
 ip address 10.20.20.3 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 20 ip 10.20.20.1
 standby 20 priority 100
 standby 20 preempt
!
interface Vlan30
 description VOICE
 ip address 10.20.30.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 30 ip 10.20.30.1
 standby 30 priority 100
 standby 30 preempt
!
interface Vlan40
 description PRINT
 ip address 10.20.40.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 40 ip 10.20.40.1
 standby 40 priority 100
 standby 40 preempt
!
interface Vlan50
 description PLANT-WKS
 ip address 10.20.50.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 50 ip 10.20.50.1
 standby 50 priority 100
 standby 50 preempt
!
interface Vlan60
 description GUEST
 ip address 10.20.60.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 60 ip 10.20.60.1
 standby 60 priority 100
 standby 60 preempt
!
interface Vlan99
 description Transit to SPS-FW
 ip address 10.20.99.3 255.255.255.0
 no ip redirects
!
interface Vlan140
 description CCTV
 ip address 10.20.140.3 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 140 ip 10.20.140.1
 standby 140 priority 100
 standby 140 preempt
!
interface Vlan150
 description WMS-RF
 ip address 10.20.150.3 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 150 ip 10.20.150.1
 standby 150 priority 100
 standby 150 preempt
!
interface Vlan160
 description ACCESS-CTRL
 ip address 10.20.160.3 255.255.255.0
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 160 ip 10.20.160.1
 standby 160 priority 100
 standby 160 preempt
!
interface Vlan900
 description NET-MGMT
 ip address 10.20.90.3 255.255.255.0
 ip helper-address 10.20.20.11
 ip helper-address 10.20.20.12
 no ip redirects
 no ip proxy-arp
 standby version 2
 standby 900 ip 10.20.90.1
 standby 900 priority 100
 standby 900 preempt
!
ip route 0.0.0.0 0.0.0.0 10.20.99.2
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.0.255
 permit 10.20.10.32 0.0.0.15
!
logging source-interface Vlan900
logging host 10.20.20.25
snmp-server group NETMON v3 priv read NETMON-RO access MGMT-HOSTS
snmp-server location P1-MDF
snmp-server contact IT Network 360-555-0142
!
tacacs server TAC1
 address ipv4 10.20.20.11
 key 7 <removed>
tacacs server TAC2
 address ipv4 10.20.20.12
 key 7 <removed>
!
banner login ^C
Squalicum Pacific Seafoods. Authorized use only. Activity is logged.
^C
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.20.20.11
ntp server 10.20.20.12
!
end
```

## 02\_access\_switch\_configs\_2026-07-05.txt

[Open the file](inputs/02_access_switch_configs_2026-07-05.txt) · text, 89 KB

```
!===== SW-SRV-1 ===== running-config, pulled 2026-07-05 02:14 PDT by oxidized
!
! Last configuration change at 21:15:30 PST Tue Jan 20 2026 by jryan
!
version 17.12
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname SW-SRV-1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ TAC-SPS
 server name TAC1
 server name TAC2
aaa authentication login default group TAC-SPS local
aaa authorization exec default group TAC-SPS local
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip domain name squalicumpacific.com
!
license boot level network-essentials addon dna-essentials
!
switch 1 provision c9300-24t
switch 1 priority 15
switch 2 provision c9300-24t
switch 2 priority 10
!
spanning-tree mode rapid-pvst
spanning-tree pathcost method short
spanning-tree extend system-id
!
vtp mode transparent
!
vlan 20
 name SERVERS
!
vlan 60
 name GUEST
!
vlan 140
 name CCTV
!
vlan 150
 name WMS-RF
!
vlan 900
 name NET-MGMT
!
vlan 999
 name NATIVE-UNUSED
!
interface GigabitEthernet1/0/1
 description SPS-DC1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description SPS-VH1 vmnic0
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description SPS-VH2 vmnic0
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description SPS-SCADA1 nic A
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description SPS-WLC1 p1
 switchport trunk native vlan 20
 switchport trunk allowed vlan 20,60,150
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/6
 description SPS-NVR1 p1
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description SPS-NVR2 p1
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description SPS-BKP1 p1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description SPS-WMS-APP1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description SPS-SYSLOG
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description SPS-NAS1 p2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/13
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/14
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/15
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/16
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/17
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/1/1
 description SW-ADM-C1 TwentyFiveGigE1/0/5 - data room patch
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,60,140,150,900
 switchport mode trunk
!
interface TenGigabitEthernet1/1/2
 shutdown
!
interface TenGigabitEthernet1/1/3
 shutdown
!
interface TenGigabitEthernet1/1/4
 shutdown
!
interface TenGigabitEthernet1/1/5
 shutdown
!
interface TenGigabitEthernet1/1/6
 shutdown
!
interface TenGigabitEthernet1/1/7
 shutdown
!
interface TenGigabitEthernet1/1/8
 shutdown
!
interface GigabitEthernet2/0/1
 description SPS-DC2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/2
 description SPS-VH1 vmnic1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/3
 description SPS-VH2 vmnic1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/4
 description SPS-SCADA1 nic B
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/5
 description SPS-WLC1 p2
 switchport trunk native vlan 20
 switchport trunk allowed vlan 20,60,150
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet2/0/6
 description SPS-NVR1 p2
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/7
 description SPS-NVR2 p2
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/8
 description SPS-BKP1 p2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/9
 description SPS-WMS-APP2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/10
 description SPS-NAS1 p1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet2/0/11
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/12
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/13
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/14
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/15
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/16
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/17
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/18
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/19
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/20
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/21
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/22
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/23
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/24
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet2/1/1
 shutdown
!
interface TenGigabitEthernet2/1/2
 shutdown
!
interface TenGigabitEthernet2/1/3
 shutdown
!
interface TenGigabitEthernet2/1/4
 shutdown
!
interface TenGigabitEthernet2/1/5
 shutdown
!
interface TenGigabitEthernet2/1/6
 shutdown
!
interface TenGigabitEthernet2/1/7
 shutdown
!
interface TenGigabitEthernet2/1/8
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan900
 ip address 10.20.90.10 255.255.255.0
!
ip default-gateway 10.20.90.1
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.0.255
 permit 10.20.10.32 0.0.0.15
!
logging source-interface Vlan900
logging host 10.20.20.25
snmp-server group NETMON v3 priv read NETMON-RO access MGMT-HOSTS
snmp-server location ADM-DC
snmp-server contact IT Network 360-555-0142
!
tacacs server TAC1
 address ipv4 10.20.20.11
 key 7 <removed>
tacacs server TAC2
 address ipv4 10.20.20.12
 key 7 <removed>
!
banner login ^C
Squalicum Pacific Seafoods. Authorized use only. Activity is logged.
^C
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.20.20.11
ntp server 10.20.20.12
!
end


!===== SW-ADM-1 ===== running-config, pulled 2026-07-05 02:14 PDT by oxidized
!
! Last configuration change at 14:02:11 PDT Wed May 6 2026 by jryan
!
version 17.12
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname SW-ADM-1
!
boot-start-marker
boot-end-marker
!
logging buffered 64000
enable secret 9 <removed>
!
aaa new-model
aaa group server tacacs+ TAC-SPS
 server name TAC1
 server name TAC2
aaa authentication login default group TAC-SPS local
aaa authorization exec default group TAC-SPS local
!
clock timezone PST -8 0
clock summer-time PDT recurring
!
ip domain name squalicumpacific.com
!
license boot level network-essentials addon dna-essentials
!
spanning-tree mode rapid-pvst
spanning-tree pathcost method short
spanning-tree extend system-id
!
vtp mode transparent
!
vlan 10
 name USERS-ADM
!
vlan 30
 name VOICE
!
vlan 40
 name PRINT
!
vlan 60
 name GUEST
!
vlan 140
 name CCTV
!
vlan 150
 name WMS-RF
!
vlan 160
 name ACCESS-CTRL
!
vlan 900
 name NET-MGMT
!
vlan 999
 name NATIVE-UNUSED
!
interface GigabitEthernet1/0/1
 description AP-101
 switchport access vlan 900
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description AP-102
 switchport access vlan 900
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description AP-103
 switchport access vlan 900
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description AP-104
 switchport access vlan 900
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description AP-105
 switchport access vlan 900
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PHN-101
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description PHN-102
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description PHN-103
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description PHN-104
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description PHN-105
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description PHN-106
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description PHN-107
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description PHN-108
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description PHN-109
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description PHN-110
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description PHN-111
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description PHN-112
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description WKS-101
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/19
 description WKS-102
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/20
 description WKS-103
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/21
 description WKS-104
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/22
 description WKS-105
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/23
 description WKS-106
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/24
 description WKS-107
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/25
 description WKS-108
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/26
 description WKS-109
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/27
 description WKS-110
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/28
 description WKS-111
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/29
 description WKS-112
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/30
 description WKS-113
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/31
 description WKS-114
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/32
 description PRN-101
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/33
 description PRN-102
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/34
 description PRN-103
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
 power inline never
!
interface GigabitEthernet1/0/35
 description CAM-F-101
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/36
 description CAM-F-102
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/37
 description CAM-F-103
 switchport access vlan 140
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/38
 description DOOR-101
 switchport access vlan 160
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/39
 description DOOR-102
 switchport access vlan 160
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/40
 description DOOR-103
 switchport access vlan 160
 switchport mode access
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/41
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description SPARE
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface TenGigabitEthernet1/1/1
 description SW-ADM-C1 TwentyFiveGigE1/0/6 - F-15 str 1-2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,30,40,60,140,150,160,900
 switchport mode trunk
!
interface TenGigabitEthernet1/1/2
 shutdown
!
interface TenGigabitEthernet1/1/3
 shutdown
!
interface TenGigabitEthernet1/1/4
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan900
 ip address 10.20.90.11 255.255.255.0
!
ip default-gateway 10.20.90.1
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.0.255
 permit 10.20.10.32 0.0.0.15
!
logging source-interface Vlan900
logging host 10.20.20.25
snmp-server group NETMON v3 priv read NETMON-RO access MGMT-HOSTS
snmp-server location ADM-1
snmp-server contact IT Network 360-555-0142
!
tacacs server TAC1
 address ipv4 10.20.20.11
 key 7 <removed>
tacacs server TAC2
 address ipv4 10.20.20.12
 key 7 <removed>
!
banner login ^C
Squalicum Pacific Seafoods. Authorized use only. Activity is logged.
^C
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.20.20.11
ntp server 10.20.20.12
!
end


!===== SW-ADM-2 ===== running-config, pulled 2026-07-05 02:14 PDT by oxidized
!
! Last configuration change at 14:20:38 PDT Wed May 6 2026 by jryan
!
version 17.12
no service pad

… (the rest is in the original file)
```

## 03\_show\_output\_2026-07-05.txt

[Open the file](inputs/03_show_output_2026-07-05.txt) · text, 31 KB

```
Collected Sunday 2026-07-05, 02:20 to 02:41 PDT, read-only session (jryan)

==================== SW-ADM-C1 ====================
SW-ADM-C1#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-ADM-C1 uptime is 1 year, 34 weeks, 5 days
Base ethernet MAC Address          : b0:8b:d0:a4:1c:00
Model Number                       : C9500-24Y4C
System Serial Number               : FDO2614J0KR

SW-ADM-C1#show etherchannel summary | begin Group
Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP        Twe1/0/1(P)     Twe1/0/2(P)

SW-ADM-C1#show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State   Active          Standby         Virtual IP
Vl10        10   110 P Active  local           10.20.10.3      10.20.10.1
Vl20        20   110 P Active  local           10.20.20.3      10.20.20.1
Vl30        30   110 P Active  local           10.20.30.3      10.20.30.1
Vl40        40   110 P Active  local           10.20.40.3      10.20.40.1
Vl50        50   110 P Active  local           10.20.50.3      10.20.50.1
Vl60        60   110 P Active  local           10.20.60.3      10.20.60.1
Vl140       140  110 P Active  local           10.20.140.3     10.20.140.1
Vl150       150  110 P Active  local           10.20.150.3     10.20.150.1
Vl160       160  110 P Active  local           10.20.160.3     10.20.160.1
Vl900       900  110 P Active  local           10.20.90.3      10.20.90.1

SW-ADM-C1#show ip route 0.0.0.0 | include via|Known|\*
  Known via "static", distance 1, metric 0, candidate default path
  * 10.20.99.1

SW-ADM-C1#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-P1-C2         Twe 1/0/1         159        R S I       C9500-24Y4C    Twe 1/0/1
SW-P1-C2         Twe 1/0/2         143        R S I       C9500-24Y4C    Twe 1/0/2
SW-SRV-1         Twe 1/0/5         160        S I         C9300-24T      Ten 1/1/1
SW-ADM-1         Twe 1/0/6         139        S I         C9200L-48P-4X  Ten 1/1/1
SW-ADM-2         Twe 1/0/7         133        S I         C9200L-48P-4X  Ten 1/1/1
SW-CS4-1         Twe 1/0/8         142        S I         C9200L-48P-4X  Ten 1/1/1
SW-ENG-1         Twe 1/0/9         150        S I         WS-C2960X      Gig 1/0/49

Total cdp entries displayed : 7

SW-ADM-C1#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-ADM-C1#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0010         24586 b08b.d0a4.1c00         0    2   20  15
VLAN0020         24596 b08b.d0a4.1c00         0    2   20  15
VLAN0030         24606 b08b.d0a4.1c00         0    2   20  15
VLAN0040         24616 b08b.d0a4.1c00         0    2   20  15
VLAN0050         24626 b08b.d0a4.1c00         0    2   20  15
VLAN0060         24636 b08b.d0a4.1c00         0    2   20  15
VLAN0099         24675 b08b.d0a4.1c00         0    2   20  15
VLAN0130         32898 0042.5a1f.9d00         4    2   20  15  Twe1/0/9
VLAN0140         32908 0042.5a1f.9d00         4    2   20  15  Twe1/0/9
VLAN0150         32918 0042.5a1f.9d00         4    2   20  15  Twe1/0/9
VLAN0160         32928 0042.5a1f.9d00         4    2   20  15  Twe1/0/9
VLAN0900         33668 0042.5a1f.9d00         4    2   20  15  Twe1/0/9

SW-ADM-C1#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-ADM-C1#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Twe1/0/1     CORE LINK to SW-P1 connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/2     CORE LINK to SW-P1 connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/5     SW-SRV-1           connected    trunk      full    10G    SFP-10GBase-SR
Twe1/0/6     SW-ADM-1           connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/7     SW-ADM-2           connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/8     SW-CS4-1           connected    trunk      full    10G    SFP-10GBase-SR
Twe1/0/9     SW-ENG-1           connected    trunk      a-full  a-1000  1000BaseSX SFP

SW-ADM-C1#show environment power all
SW  PID                 Serial#     Status           Sys Pwr  PoE Pwr  Watts
--  ------------------  ----------  ---------------  -------  -------  -----
1A  C9K-PWR-650WAC-R    ART2609F12K  OK               Good     n/a      650
1B  C9K-PWR-650WAC-R    ART2609F13D  OK               Good     n/a      650

==================== SW-P1-C2 ====================
SW-P1-C2#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-P1-C2 uptime is 1 year, 34 weeks, 5 days
Base ethernet MAC Address          : b0:8b:d0:a4:5e:80
Model Number                       : C9500-24Y4C
System Serial Number               : FDO2614J0M2

SW-P1-C2#show etherchannel summary | begin Group
Group  Port-channel  Protocol    Ports
------+-------------+-----------+-----------------------------------------------
1      Po1(SU)         LACP        Twe1/0/1(P)     Twe1/0/2(P)

SW-P1-C2#show standby brief
                     P indicates configured to preempt.
                     |
Interface   Grp  Pri P State   Active          Standby         Virtual IP
Vl10        10   100 P Standby 10.20.10.2      local           10.20.10.1
Vl20        20   100 P Standby 10.20.20.2      local           10.20.20.1
Vl30        30   100 P Standby 10.20.30.2      local           10.20.30.1
Vl40        40   100 P Standby 10.20.40.2      local           10.20.40.1
Vl50        50   100 P Standby 10.20.50.2      local           10.20.50.1
Vl60        60   100 P Standby 10.20.60.2      local           10.20.60.1
Vl140       140  100 P Standby 10.20.140.2     local           10.20.140.1
Vl150       150  100 P Standby 10.20.150.2     local           10.20.150.1
Vl160       160  100 P Standby 10.20.160.2     local           10.20.160.1
Vl900       900  100 P Standby 10.20.90.2      local           10.20.90.1

SW-P1-C2#show ip route 0.0.0.0 | include via|Known|\*
  Known via "static", distance 1, metric 0, candidate default path
  * 10.20.99.2

SW-P1-C2#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-ADM-C1        Twe 1/0/1         126        R S I       C9500-24Y4C    Twe 1/0/1
SW-ADM-C1        Twe 1/0/2         137        R S I       C9500-24Y4C    Twe 1/0/2
SW-P1-N          Twe 1/0/3         175        S I         C9300-48P      Ten 1/1/1
SW-P1-S          Twe 1/0/4         129        S I         C9300-48P      Ten 1/1/1
SW-P2-1          Twe 1/0/5         170        S I         C9200L-48P-4X  Ten 1/1/1
SW-ENG-1         Twe 1/0/6         133        S I         WS-C2960X      Gig 1/0/50

Total cdp entries displayed : 6

SW-P1-C2#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-P1-C2#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0010         24586 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0020         24596 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0030         24606 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0040         24616 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0050         24626 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0060         24636 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0099         24675 b08b.d0a4.1c00         1    2   20  15  Po1
VLAN0140         32908 0042.5a1f.9d00         4    2   20  15  Twe1/0/6
VLAN0150         32918 0042.5a1f.9d00         4    2   20  15  Twe1/0/6
VLAN0160         32928 0042.5a1f.9d00         4    2   20  15  Twe1/0/6
VLAN0900         33668 0042.5a1f.9d00         4    2   20  15  Twe1/0/6

SW-P1-C2#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------
VLAN0140             Po1
VLAN0150             Po1
VLAN0160             Po1
VLAN0900             Po1

Number of blocked ports (segments) in the system : 4

SW-P1-C2#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Twe1/0/1     CORE LINK to SW-AD connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/2     CORE LINK to SW-AD connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/3     SW-P1-N            connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/4     SW-P1-S            connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/5     SW-P2-1            connected    trunk      full    10G    SFP-10GBase-LR
Twe1/0/6     SW-ENG-1           connected    trunk      a-full  a-1000  1000BaseSX SFP

SW-P1-C2#show environment power all
SW  PID                 Serial#     Status           Sys Pwr  PoE Pwr  Watts
--  ------------------  ----------  ---------------  -------  -------  -----
1A  C9K-PWR-650WAC-R    ART2609F17C  OK               Good     n/a      650
1B  C9K-PWR-650WAC-R    ART2609F18A  OK               Good     n/a      650

==================== SW-SRV-1 ====================
SW-SRV-1#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-SRV-1 uptime is 1 year, 9 weeks, 2 days
Base ethernet MAC Address          : 6c:8b:d3:f1:0a:00
Model Number                       : C9300-24T
System Serial Number               : FCW2551G0QT

SW-SRV-1#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-ADM-C1        Ten 1/1/1         156        R S I       C9500-24Y4C    Twe 1/0/5

Total cdp entries displayed : 1

SW-SRV-1#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-SRV-1#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0020         24596 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0060         24636 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0140         32908 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0150         32918 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0900         33668 0042.5a1f.9d00         6    2   20  15  Te1/1/1

SW-SRV-1#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-SRV-1#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/1/1      SW-ADM-C1          connected    trunk      full    10G    SFP-10GBase-SR

==================== SW-ADM-1 ====================
SW-ADM-1#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-ADM-1 uptime is 1 year, 9 weeks, 2 days
Base ethernet MAC Address          : 5c:71:0d:62:7b:00
Model Number                       : C9200L-48P-4X
System Serial Number               : JAE2519082W

SW-ADM-1#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-ADM-C1        Ten 1/1/1         147        R S I       C9500-24Y4C    Twe 1/0/6

Total cdp entries displayed : 1

SW-ADM-1#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-ADM-1#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0010         24586 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0030         24606 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0040         24616 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0060         24636 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0140         32908 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0150         32918 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0160         32928 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0900         33668 0042.5a1f.9d00         6    2   20  15  Te1/1/1

SW-ADM-1#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-ADM-1#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/1/1      SW-ADM-C1          connected    trunk      full    10G    SFP-10GBase-LR

SW-ADM-1#show power inline | include Module|Available|^[0-9]
Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1            740.0      326.4       413.6

SW-ADM-1#show environment power | include ^1
1A  PWR-C5-1KWAC        ARTESYN     OK               Good     Good     1000
1B  Not Present

==================== SW-ADM-2 ====================
SW-ADM-2#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-ADM-2 uptime is 1 year, 9 weeks, 2 days
Base ethernet MAC Address          : 5c:71:0d:62:9f:80
Model Number                       : C9200L-48P-4X
System Serial Number               : JAE251908C1

SW-ADM-2#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-ADM-C1        Ten 1/1/1         176        R S I       C9500-24Y4C    Twe 1/0/7

Total cdp entries displayed : 1

SW-ADM-2#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-ADM-2#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0010         24586 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0030         24606 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0040         24616 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0060         24636 b08b.d0a4.1c00         2    2   20  15  Te1/1/1
VLAN0140         32908 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0150         32918 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0160         32928 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0900         33668 0042.5a1f.9d00         6    2   20  15  Te1/1/1

SW-ADM-2#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-ADM-2#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/1/1      SW-ADM-C1          connected    trunk      full    10G    SFP-10GBase-LR

SW-ADM-2#show power inline | include Module|Available|^[0-9]
Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1            740.0      263.4       476.6

SW-ADM-2#show environment power | include ^1
1A  PWR-C5-1KWAC        ARTESYN     OK               Good     Good     1000
1B  Not Present

==================== SW-P1-N ====================
SW-P1-N#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-P1-N uptime is 1 year, 9 weeks, 2 days
Base ethernet MAC Address          : 6c:8b:d3:f4:22:80
Model Number                       : C9300-48P
System Serial Number               : FCW2551G11L

SW-P1-N#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-P1-C2         Ten 1/1/1         168        R S I       C9500-24Y4C    Twe 1/0/3

Total cdp entries displayed : 1

SW-P1-N#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-P1-N#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0030         24606 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0040         24616 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0050         24626 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0060         24636 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0140         32908 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0150         32918 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0160         32928 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0900         33668 0042.5a1f.9d00         6    2   20  15  Te1/1/1

SW-P1-N#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-P1-N#show interfaces status | include trunk
Port         Name               Status       Vlan       Duplex  Speed Type
Te1/1/1      SW-P1-C2           connected    trunk      full    10G    SFP-10GBase-LR

SW-P1-N#show power inline | include Module|Available|^[0-9]
Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1           1152.0      414.4       737.6

==================== SW-P1-S ====================
SW-P1-S#show version | include uptime|Version|Base|Model Number|System Serial
Cisco IOS XE Software, Version 17.12.04
SW-P1-S uptime is 1 year, 9 weeks, 2 days
Base ethernet MAC Address          : 6c:8b:d3:f4:31:00
Model Number                       : C9300-48P
System Serial Number               : FCW2551G11P

SW-P1-S#show cdp neighbors
Capability Codes: R - Router, S - Switch, I - IGMP

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
SW-P1-C2         Ten 1/1/1         132        R S I       C9500-24Y4C    Twe 1/0/4

Total cdp entries displayed : 1

SW-P1-S#show spanning-tree summary | include mode
Switch is in rapid-pvst mode

SW-P1-S#show spanning-tree root

                                        Root    Hello Max Fwd
Vlan                   Root ID          Cost    Time  Age Dly  Root Port
---------------- -------------------- --------- ----- --- ---  ------------
VLAN0030         24606 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0040         24616 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0050         24626 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0060         24636 b08b.d0a4.1c00         3    2   20  15  Te1/1/1
VLAN0140         32908 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0150         32918 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0160         32928 0042.5a1f.9d00         6    2   20  15  Te1/1/1
VLAN0900         33668 0042.5a1f.9d00         6    2   20  15  Te1/1/1

SW-P1-S#show spanning-tree blockedports

Name                 Blocked Interfaces List
-------------------- ------------------------------------

Number of blocked ports (segments) in the system : 0

SW-P1-S#show interfaces status | include trunk

… (the rest is in the original file)
```

## 04\_firewall\_excerpt\_2026-07-05.txt

[Open the file](inputs/04_firewall_excerpt_2026-07-05.txt) · text, 2 KB

```
SPS-FW-A / SPS-FW-B   FortiGate 200F HA pair, FortiOS 7.4.8   excerpt pulled 2026-07-05 02:45 PDT
Both units are in the Admin data room, rack 2.

Cabling
  unit        port   goes to                                         medium
  SPS-FW-A    x1     SW-ADM-C1 TwentyFiveGigE1/0/3                   10G DAC, 2 m
  SPS-FW-B    x1     SW-ADM-C1 TwentyFiveGigE1/0/4                   10G DAC, 2 m
  SPS-FW-A    ha1/ha2   SPS-FW-B ha1/ha2                             Cat6, direct
  SPS-FW-A/B  wan1   carrier NID, one handoff to each unit           Cat6
  x1 on both units is SFP+. SFP-10G-LR-S is the module we have run in these units (lab, Feb 2025, link up, no alarms).

config system ha
    set group-id 12
    set group-name "SPS-EDGE"
    set mode a-p
    set password ENC <removed>
    set hbdev "ha1" 50 "ha2" 50
    set session-pickup enable
    set override disable
    set priority 200
    set monitor "wan1" "x1"
end
config system interface
    edit "x1"
        set vdom "root"
        set ip 10.20.99.1 255.255.255.0
        set allowaccess ping
        set type physical
        set alias "INSIDE"
        set role lan
    next
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.10 255.255.255.248
        set allowaccess ping
        set type physical
        set role wan
    next
end
config router static
    edit 1
        set gateway 203.0.113.9
        set device "wan1"
    next
    edit 2
        set dst 10.20.0.0 255.255.0.0
        set gateway 10.20.99.2
        set device "x1"
        set comment "all inside networks"
    next
end
config firewall address
    edit "REFRIG-ALARM-DEST"
        set subnet 198.51.100.40 255.255.255.255
        set comment "Alarm monitoring center, refrigeration call-out"
    next
    edit "SPS-SCADA1"
        set subnet 10.20.20.41 255.255.255.255
    next
end
config firewall policy
    edit 14
        set name "SCADA to alarm center"
        set srcintf "x1"
        set dstintf "wan1"
        set action accept
        set srcaddr "SPS-SCADA1"
        set dstaddr "REFRIG-ALARM-DEST"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
end

SPS-FW-A # get system ha status | grep -i -E 'health|mode|primary|secondary|monitor'
HA Health Status: OK
Mode: HA A-P
Primary     : SPS-FW-A, FG200FT922905117, HA cluster index = 0
Secondary   : SPS-FW-B, FG200FT922905204, HA cluster index = 1
```

## 05\_ipam\_export\_2026-07-06.csv

[Open the file](inputs/05_ipam_export_2026-07-06.csv) · CSV table, 9 KB

| vlan | address | name | kind | note |
|---|---|---|---|---|
| 10 | 10.20.10.1 | HSRP virtual | static | gateway |
| 10 | 10.20.10.2 | SW-ADM-C1 Vlan10 | static |   |
| 10 | 10.20.10.3 | SW-P1-C2 Vlan10 | static |   |
| 10 | 10.20.10.50-10.20.10.239 | DHCP scope | dhcp | served by SPS-DC1/DC2 |
| 20 | 10.20.20.1 | HSRP virtual | static | gateway |
| 20 | 10.20.20.2 | SW-ADM-C1 Vlan20 | static |   |
| 20 | 10.20.20.3 | SW-P1-C2 Vlan20 | static |   |
| 20 | 10.20.20.11 | SPS-DC1 | static |   |
| 20 | 10.20.20.12 | SPS-DC2 | static |   |
| 20 | 10.20.20.21 | SPS-VH1 | static |   |
| 20 | 10.20.20.22 | SPS-VH2 | static |   |
| 20 | 10.20.20.23 | SPS-WLC1 | static |   |
| 20 | 10.20.20.24 | SPS-BKP1 | static |   |
| 20 | 10.20.20.25 | SPS-SYSLOG | static |   |
| 20 | 10.20.20.26 | SPS-NAS1 | static |   |
| 20 | 10.20.20.41 | SPS-SCADA1 | static | polls every controller on VLAN 130 |
| 20 | 10.20.20.51 | SPS-WMS-APP1 | static |   |
| 20 | 10.20.20.52 | SPS-WMS-APP2 | static |   |
| 30 | 10.20.30.1 | HSRP virtual | static | gateway |
| 30 | 10.20.30.2 | SW-ADM-C1 Vlan30 | static |   |
| 30 | 10.20.30.3 | SW-P1-C2 Vlan30 | static |   |
| 30 | 10.20.30.50-10.20.30.239 | DHCP scope | dhcp | served by SPS-DC1/DC2 |
| 40 | 10.20.40.1 | HSRP virtual | static | gateway |
| 40 | 10.20.40.2 | SW-ADM-C1 Vlan40 | static |   |
| 40 | 10.20.40.3 | SW-P1-C2 Vlan40 | static |   |
| 40 | 10.20.40.100-10.20.40.239 | DHCP scope | dhcp | served by SPS-DC1/DC2 |
| 50 | 10.20.50.1 | HSRP virtual | static | gateway |
| 50 | 10.20.50.2 | SW-ADM-C1 Vlan50 | static |   |
| 50 | 10.20.50.3 | SW-P1-C2 Vlan50 | static |   |
| 50 | 10.20.50.50-10.20.50.239 | DHCP scope | dhcp | served by SPS-DC1/DC2 |
| 60 | 10.20.60.1 | HSRP virtual | static | gateway |
| 60 | 10.20.60.2 | SW-ADM-C1 Vlan60 | static |   |
| 60 | 10.20.60.3 | SW-P1-C2 Vlan60 | static |   |
| 60 | 10.20.60.50-10.20.60.239 | DHCP scope | dhcp | served by SPS-DC1/DC2 |
| 99 | 10.20.99.1 | SPS-FW cluster x1 | static | inside interface |
| 99 | 10.20.99.2 | SW-ADM-C1 Vlan99 | static |   |
| 99 | 10.20.99.3 | SW-P1-C2 Vlan99 | static |   |
| 99 | 10.20.99.4 | SPS-TAP1 | static | packet capture appliance, data room rack 2 |
| 99 | 10.20.99.6 | SPS-FW-TEST | reserved | lab FortiGate, powered off |
| 130 | 10.20.130.1 | SW-ADM-C1 Vlan130 | static | gateway set in every controller |
| 130 | 10.20.130.2 | PLC-101 | static | ENG-1 |
| 130 | 10.20.130.3 | PLC-102 | static | ENG-1 |
| 130 | 10.20.130.4 | PLC-103 | static | ENG-1 |
| 130 | 10.20.130.5 | PLC-104 | static | ENG-1 |
| 130 | 10.20.130.6 | PLC-105 | static | ENG-1 |
| 130 | 10.20.130.7 | PLC-106 | static | ENG-1 |
| 130 | 10.20.130.8 | PLC-107 | static | ENG-1 |
| 130 | 10.20.130.9 | PLC-108 | static | ENG-1 |
| 130 | 10.20.130.10 | PLC-109 | static | ENG-1 |
| 130 | 10.20.130.11 | PLC-110 | static | ENG-1 |
| 130 | 10.20.130.12 | PLC-111 | static | ENG-1 |
| 130 | 10.20.130.21 | EVAP-101 | static | CS4-1 |
| 130 | 10.20.130.22 | EVAP-102 | static | CS4-1 |
| 130 | 10.20.130.23 | EVAP-103 | static | CS4-1 |
| 130 | 10.20.130.24 | EVAP-104 | static | CS4-1 |
| 130 | 10.20.130.25 | EVAP-105 | static | CS4-1 |
| 130 | 10.20.130.26 | EVAP-106 | static | CS4-1 |
| 130 | 10.20.130.27 | EVAP-107 | static | CS4-1 |
| 130 | 10.20.130.28 | EVAP-108 | static | CS4-1 |

… (163 more rows in the original file)

## 06\_fiber\_plant\_record.xlsx

[Open the file](inputs/06_fiber_plant_record.xlsx) · Excel workbook, 14 KB

**Sheet: Cables**

| Squalicum Pacific Seafoods, waterfront campus: fiber plant record |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by Joe Ryan, Facilities cabling. Revised 2026-06-30. Panels are LC. Cables that meet at a panel can be joined with a jumper. |   |   |   |   |   |   |   |   |
| Cable | From | To | Pathway | Fiber | Strands | Length, panel to panel (m) | Installed | Note |
| F-01 | ADM data room | P1 MDF | Pipe bridge | 9/125 OS2 | 24 | 285 | 2021-06-18 |   |
| F-02 | ADM data room | P1 MDF | Pipe bridge | 62.5/125 OM1 (200 MHz-km at 850 nm) | 12 | 290 | 1998-09-01 | Abandoned in place. Cut back at the P1 end in the 2021 reroof, not terminated. |
| F-03 | ADM data room | CS4-1 | Duct bank | 50/125 OM3 | 12 | 195 | 2013-10-04 |   |
| F-04 | CS4-1 | ENG-1 | Duct bank | 50/125 OM3 | 12 | 90 | 2013-10-04 | Leaves Cold Store 4 by the same handhole F-03 comes in by. |
| F-05 | P1 MDF | ENG-1 | Yard tray | 62.5/125 OM1 (200 MHz-km at 850 nm) | 12 | 240 | 1998-09-01 | Over the low-side receivers. |
| F-06 | P1 MDF | P2-1 | Wharf tray | 9/125 OS2 | 12 | 130 | 2021-06-25 |   |
| F-07 | P2-1 | DOCK-1 | Dock tray | 62.5/125 OM1 (200 MHz-km at 850 nm) | 6 | 95 | 2001-04-12 |   |
| F-08 | CS4-1 | CS6-1 | Roof conduit | 62.5/125 OM1 (200 MHz-km at 850 nm) | 6 | 140 | 2003-05-20 |   |
| F-09 | ADM data room | P2-1 | Street conduit | 9/125 OS2 | 12 | 410 | 2019-08-14 | Roeder Avenue side, from the guardhouse vault. |
| F-10 | P1 MDF | P1-N | P1 riser north | 9/125 OS2 | 12 | 60 | 2021-06-18 | In building |
| F-11 | P1 MDF | P1-S | P1 riser south | 9/125 OS2 | 12 | 85 | 2021-06-18 | In building |
| F-12 | ADM data room | ADM-2 | ADM riser | 9/125 OS2 | 12 | 45 | 2021-06-16 | In building |
| F-13 | CS6-1 | BF3-1 | BF3 conduit west | 9/125 OS2 | 12 | 75 | 2026-08-28 | By the BF3 general contractor. Terminated and tested by Aug 28. |
| F-14 | ENG-1 | BF3-1 | BF3 conduit south | 9/125 OS2 | 12 | 110 | 2026-08-28 | By the BF3 general contractor. Terminated and tested by Aug 28. |
| F-15 | ADM data room | ADM-1 | ADM floor 1 ceiling | 9/125 OS2 | 12 | 40 | 2021-06-16 | In building |

**Sheet: Strands**

| Strand assignments and last test |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Tested May 11 to 15, 2026, both directions, worse reading shown. |   |   |   |   |   |   |
| Cable | Strand | State | Used for | Test wavelength (nm) | End-to-end loss (dB) | Result |
| F-01 | 1 | In use | Po1, Twe1/0/1 | 1310 | 0.58 | Pass |
| F-01 | 2 | In use | Po1, Twe1/0/1 | 1310 | 0.52 | Pass |
| F-01 | 3 | In use | Po1, Twe1/0/2 | 1310 | 0.66 | Pass |
| F-01 | 4 | In use | Po1, Twe1/0/2 | 1310 | 0.54 | Pass |
| F-01 | 5 | In use | Fire alarm panel network. Facilities | 1310 | 0.5 | Pass |
| F-01 | 6 | In use | Fire alarm panel network. Facilities | 1310 | 0.66 | Pass |
| F-01 | 7 | In use | Plant paging. Facilities | 1310 | 0.91 | Pass |
| F-01 | 8 | In use | Plant paging. Facilities | 1310 | 0.85 | Pass |
| F-01 | 9 | In use | Leased, harbor tenant, to 2028 | 1310 | 0.84 | Pass |
| F-01 | 10 | In use | Leased, harbor tenant, to 2028 | 1310 | 0.57 | Pass |
| F-01 | 11 | Spare |   | 1310 | 0.73 | Pass |
| F-01 | 12 | Spare |   | 1310 | 0.6 | Pass |
| F-01 | 13 | Spare |   | 1310 | 0.55 | Pass |
| F-01 | 14 | Spare |   | 1310 | 0.52 | Pass |
| F-01 | 15 | Spare |   | 1310 | 0.57 | Pass |
| F-01 | 16 | Spare |   | 1310 | 0.91 | Pass |
| F-01 | 17 | Spare |   | 1310 | 0.87 | Pass |
| F-01 | 18 | Spare |   | 1310 | 0.86 | Pass |
| F-01 | 19 | Spare |   | 1310 | 6.61 | Fail |
| F-01 | 20 | Spare |   | 1310 | 9.19 | Fail |
| F-01 | 21 | Spare |   | 1310 | 10.87 | Fail |
| F-01 | 22 | Spare |   | 1310 | 5.95 | Fail |
| F-01 | 23 | Spare |   | 1310 | 9.63 | Fail |
| F-01 | 24 | Spare |   | 1310 | 6.37 | Fail |
| F-02 | 1 | Abandoned |   |   |   |   |
| F-02 | 2 | Abandoned |   |   |   |   |
| F-02 | 3 | Abandoned |   |   |   |   |
| F-02 | 4 | Abandoned |   |   |   |   |
| F-02 | 5 | Abandoned |   |   |   |   |
| F-02 | 6 | Abandoned |   |   |   |   |
| F-02 | 7 | Abandoned |   |   |   |   |
| F-02 | 8 | Abandoned |   |   |   |   |
| F-02 | 9 | Abandoned |   |   |   |   |
| F-02 | 10 | Abandoned |   |   |   |   |
| F-02 | 11 | Abandoned |   |   |   |   |
| F-02 | 12 | Abandoned |   |   |   |   |
| F-03 | 1 | In use | SW-CS4-1 uplink | 850 | 1.17 | Pass |
| F-03 | 2 | In use | SW-CS4-1 uplink | 850 | 0.99 | Pass |
| F-03 | 3 | In use | SW-ENG-1 uplink, patched to F-04 | 850 | 1.39 | Pass |
| F-03 | 4 | In use | SW-ENG-1 uplink, patched to F-04 | 850 | 1.36 | Pass |
| F-03 | 5 | Spare |   | 850 | 1.21 | Pass |
| F-03 | 6 | Spare |   | 850 | 1.09 | Pass |
| F-03 | 7 | Spare |   | 850 | 1.38 | Pass |
| F-03 | 8 | Spare |   | 850 | 1.22 | Pass |
| F-03 | 9 | Spare |   | 850 | 1.37 | Pass |
| F-03 | 10 | Spare |   | 850 | 1.35 | Pass |
| F-03 | 11 | Spare |   | 850 | 1.19 | Pass |
| F-03 | 12 | Spare |   | 850 | 1.14 | Pass |
| F-04 | 1 | In use | SW-ENG-1 uplink, patched to F-03 | 850 | 0.92 | Pass |
| F-04 | 2 | In use | SW-ENG-1 uplink, patched to F-03 | 850 | 0.84 | Pass |
| F-04 | 3 | Spare |   | 850 | 0.71 | Pass |
| F-04 | 4 | Spare |   | 850 | 0.78 | Pass |
| F-04 | 5 | Spare |   | 850 | 1.02 | Pass |
| F-04 | 6 | Spare |   | 850 | 0.65 | Pass |
| F-04 | 7 | Spare |   | 850 | 0.65 | Pass |
| F-04 | 8 | Spare |   | 850 | 0.93 | Pass |
| F-04 | 9 | Spare |   | 850 | 0.76 | Pass |

… (123 more rows in the original file)

**Sheet: Pathways**

| Pathways between buildings |   |   |   |
|---|---|---|---|
| Pathway | Runs | Cables in it | Remarks |
| Pipe bridge | Admin to Plant 1, overhead across the truck court | F-01, F-02 | Struck by a boom truck Feb 2024, steel repaired, no fiber damage. |
| Duct bank | Admin to Cold Store 4 to Engine Room, underground | F-03, F-04 | One trench, two 4-inch conduits. Second conduit holds refrigeration power. |
| Yard tray | Plant 1 to Engine Room | F-05 | Passes over the low-side receivers. Hot-work permit for any pull. |
| Wharf tray | Plant 1 to Plant 2 | F-06 |   |
| Dock tray | Plant 2 to Fish Dock | F-07 | Room for two more cables. |
| Roof conduit | Cold Store 4 to Cold Store 6 | F-08 | Full. |
| Street conduit | Admin to Plant 2, by the guardhouse | F-09 |   |
| BF3 conduit west | Cold Store 6 to Blast Freezer 3 | F-13 | New, BF3 contract |
| BF3 conduit south | Engine Room to Blast Freezer 3 | F-14 | New, BF3 contract |

## 07\_room\_and\_device\_register.xlsx

[Open the file](inputs/07_room_and_device_register.xlsx) · Excel workbook, 26 KB

**Sheet: Rooms**

| Telecom rooms, waterfront campus |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Checked on site 2026-06-24 |   |   |   |   |   |   |   |   |
| Room | Building | Switch | Wall circuits for the rack | UPS now | UPS battery date | Other load on the UPS (W) | Other load is | Rack units free |
| ADM-DC | Admin, data room | SW-ADM-C1, SW-SRV-1 | A and B feeds, 2 x 6 kVA UPS | 2 x 6000 VA | 2024-10 |   | servers, firewalls | 11 |
| P1-MDF | Plant 1, electrical mezzanine | SW-P1-C2 | 2 x 20 A, separate breakers, 5-20R | 3000 VA / 2700 W, core supply A only | 2025-03 |   |   | 14 |
| ADM-1 | Admin, floor 1 | SW-ADM-1 | 1 x 20 A, 5-20R | 1500 VA / 1000 W | 2024-02 | 0 |   | 6 |
| ADM-2 | Admin, floor 2 | SW-ADM-2 | 1 x 20 A, 5-20R | 1500 VA / 1000 W | 2024-02 | 0 |   | 9 |
| P1-N | Plant 1, north | SW-P1-N | 1 x 20 A, 5-20R | 1500 VA / 1000 W | 2023-09 | 0 |   | 7 |
| P1-S | Plant 1, south | SW-P1-S | 1 x 20 A, 5-20R | 1500 VA / 1000 W | 2023-09 | 0 |   | 7 |
| P2-1 | Plant 2 | SW-P2-1 | 1 x 20 A, 5-20R | 1500 VA / 1000 W | 2023-09 | 0 |   | 12 |
| DOCK-1 | Fish Dock | SW-DOCK-1 | 1 x 20 A, 5-20R | 1000 VA / 700 W | 2022-05 | 0 |   | 5 |
| CS4-1 | Cold Store 4 | SW-CS4-1 | 2 x 20 A, separate breakers, 5-20R | 1500 VA / 1000 W | 2021-07 | 40 | door panel supply | 10 |
| CS6-1 | Cold Store 6 | SW-CS6-1 | 2 x 20 A, separate breakers, 5-20R | 1000 VA / 700 W | 2018-11 | 35 | door panel supply | 8 |
| ENG-1 | Engine Room, control room closet | SW-ENG-1 | 2 x 20 A, separate breakers, 5-20R | 1500 VA / 1000 W | 2019-04 | 180 | operator displays, door panel supply | 12 |
| BF3-1 | Blast Freezer 3 | none yet | 2 x 20 A, separate breakers, 5-20R | none |   | 60 | door panel supply, operator display | 38 |

**Sheet: Switches**

| Switch assets |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Switch | Room | Model | Serial | Software | Supplies fitted | Bought |
| SW-ADM-C1 | ADM-DC | C9500-24Y4C | FDO2614J0KR | IOS XE 17.12.4 | 2 x 650 W | 2022-07 |
| SW-P1-C2 | P1-MDF | C9500-24Y4C | FDO2614J0M2 | IOS XE 17.12.4 | 2 x 650 W | 2022-07 |
| SW-SRV-1 | ADM-DC | C9300-24T (stack of 2, NM-8X each) | FCW2551G0QT | IOS XE 17.12.4 | 2 x 350 W per member | 2022-02 |
| SW-ADM-1 | ADM-1 | C9200L-48P-4X | JAE2519082W | IOS XE 17.12.4 | 1 x 1000 W | 2021-06 |
| SW-ADM-2 | ADM-2 | C9200L-48P-4X | JAE251908C1 | IOS XE 17.12.4 | 1 x 1000 W | 2021-06 |
| SW-P1-N | P1-N | C9300-48P (NM-8X) | FCW2551G11L | IOS XE 17.12.4 | 2 x 715 W | 2022-02 |
| SW-P1-S | P1-S | C9300-48P (NM-8X) | FCW2551G11P | IOS XE 17.12.4 | 2 x 715 W | 2022-02 |
| SW-P2-1 | P2-1 | C9200L-48P-4X | JAE251908D7 | IOS XE 17.12.4 | 1 x 1000 W | 2021-06 |
| SW-DOCK-1 | DOCK-1 | WS-C2960X-24PS-L | FOC1932S1ZB | IOS 15.2(7)E10 | 1 fixed | 2015-08 |
| SW-CS4-1 | CS4-1 | C9200L-48P-4X | JAE251908E2 | IOS XE 17.12.4 | 1 x 1000 W | 2021-06 |
| SW-CS6-1 | CS6-1 | WS-C2960X-24PS-L | FOC2044S0LE | IOS 15.2(7)E10 | 1 fixed | 2016-11 |
| SW-ENG-1 | ENG-1 | WS-C2960X-48FPS-L | FOC1911S3HY | IOS 15.2(7)E10 | 1 fixed | 2015-03 |

**Sheet: Devices**

| Connected and planned devices, server room excluded |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Revision 2026-07-02. Includes the FY27 wireless and camera additions and Blast Freezer 3. |   |   |   |   |   |   |   |   |   |
| Tag | Device | Room | VLAN | Switch port now | PoE standard | PoE class | Max draw at the device (W) | Planning traffic (Mbps) | Status |
| AP-101 | Access point | ADM-1 | 900 | Gi1/0/1 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-102 | Access point | ADM-1 | 900 | Gi1/0/2 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-103 | Access point | ADM-1 | 900 | Gi1/0/3 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-104 | Access point | ADM-1 | 900 | Gi1/0/4 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-105 | Access point | ADM-1 | 900 | Gi1/0/5 | 802.3at | 4 | 25.4 | 25 | Installed |
| PHN-101 | Desk / wall phone | ADM-1 | 30 | Gi1/0/6 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-102 | Desk / wall phone | ADM-1 | 30 | Gi1/0/7 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-103 | Desk / wall phone | ADM-1 | 30 | Gi1/0/8 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-104 | Desk / wall phone | ADM-1 | 30 | Gi1/0/9 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-105 | Desk / wall phone | ADM-1 | 30 | Gi1/0/10 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-106 | Desk / wall phone | ADM-1 | 30 | Gi1/0/11 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-107 | Desk / wall phone | ADM-1 | 30 | Gi1/0/12 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-108 | Desk / wall phone | ADM-1 | 30 | Gi1/0/13 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-109 | Desk / wall phone | ADM-1 | 30 | Gi1/0/14 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-110 | Desk / wall phone | ADM-1 | 30 | Gi1/0/15 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-111 | Desk / wall phone | ADM-1 | 30 | Gi1/0/16 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-112 | Desk / wall phone | ADM-1 | 30 | Gi1/0/17 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| WKS-101 | Workstation | ADM-1 | 10 | Gi1/0/18 | - | - | - | 2 | Installed |
| WKS-102 | Workstation | ADM-1 | 10 | Gi1/0/19 | - | - | - | 2 | Installed |
| WKS-103 | Workstation | ADM-1 | 10 | Gi1/0/20 | - | - | - | 2 | Installed |
| WKS-104 | Workstation | ADM-1 | 10 | Gi1/0/21 | - | - | - | 2 | Installed |
| WKS-105 | Workstation | ADM-1 | 10 | Gi1/0/22 | - | - | - | 2 | Installed |
| WKS-106 | Workstation | ADM-1 | 10 | Gi1/0/23 | - | - | - | 2 | Installed |
| WKS-107 | Workstation | ADM-1 | 10 | Gi1/0/24 | - | - | - | 2 | Installed |
| WKS-108 | Workstation | ADM-1 | 10 | Gi1/0/25 | - | - | - | 2 | Installed |
| WKS-109 | Workstation | ADM-1 | 10 | Gi1/0/26 | - | - | - | 2 | Installed |
| WKS-110 | Workstation | ADM-1 | 10 | Gi1/0/27 | - | - | - | 2 | Installed |
| WKS-111 | Workstation | ADM-1 | 10 | Gi1/0/28 | - | - | - | 2 | Installed |
| WKS-112 | Workstation | ADM-1 | 10 | Gi1/0/29 | - | - | - | 2 | Installed |
| WKS-113 | Workstation | ADM-1 | 10 | Gi1/0/30 | - | - | - | 2 | Installed |
| WKS-114 | Workstation | ADM-1 | 10 | Gi1/0/31 | - | - | - | 2 | Installed |
| PRN-101 | Printer | ADM-1 | 40 | Gi1/0/32 | - | - | - | 0.5 | Installed |
| PRN-102 | Printer | ADM-1 | 40 | Gi1/0/33 | - | - | - | 0.5 | Installed |
| PRN-103 | Printer | ADM-1 | 40 | Gi1/0/34 | - | - | - | 0.5 | Installed |
| CAM-F-101 | Fixed dome camera, 4K | ADM-1 | 140 | Gi1/0/35 | 802.3af | 3 | 11.6 | 8 | Installed |
| CAM-F-102 | Fixed dome camera, 4K | ADM-1 | 140 | Gi1/0/36 | 802.3af | 3 | 11.6 | 8 | Installed |
| CAM-F-103 | Fixed dome camera, 4K | ADM-1 | 140 | Gi1/0/37 | 802.3af | 3 | 11.6 | 8 | Installed |
| DOOR-101 | Door controller | ADM-1 | 160 | Gi1/0/38 | 802.3af | 3 | 9.2 | 0.1 | Installed |
| DOOR-102 | Door controller | ADM-1 | 160 | Gi1/0/39 | 802.3af | 3 | 9.2 | 0.1 | Installed |
| DOOR-103 | Door controller | ADM-1 | 160 | Gi1/0/40 | 802.3af | 3 | 9.2 | 0.1 | Installed |
| AP-106 | Access point | ADM-2 | 900 | Gi1/0/1 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-107 | Access point | ADM-2 | 900 | Gi1/0/2 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-108 | Access point | ADM-2 | 900 | Gi1/0/3 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-109 | Access point | ADM-2 | 900 | Gi1/0/4 | 802.3at | 4 | 25.4 | 25 | Installed |
| AP-110 | Access point | ADM-2 | 900 | Gi1/0/5 | 802.3at | 4 | 25.4 | 25 | Installed |
| PHN-113 | Desk / wall phone | ADM-2 | 30 | Gi1/0/6 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-114 | Desk / wall phone | ADM-2 | 30 | Gi1/0/7 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-115 | Desk / wall phone | ADM-2 | 30 | Gi1/0/8 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-116 | Desk / wall phone | ADM-2 | 30 | Gi1/0/9 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-117 | Desk / wall phone | ADM-2 | 30 | Gi1/0/10 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-118 | Desk / wall phone | ADM-2 | 30 | Gi1/0/11 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-119 | Desk / wall phone | ADM-2 | 30 | Gi1/0/12 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-120 | Desk / wall phone | ADM-2 | 30 | Gi1/0/13 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-121 | Desk / wall phone | ADM-2 | 30 | Gi1/0/14 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-122 | Desk / wall phone | ADM-2 | 30 | Gi1/0/15 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-123 | Desk / wall phone | ADM-2 | 30 | Gi1/0/16 | 802.3af | 2 | 5.1 | 0.1 | Installed |
| PHN-124 | Desk / wall phone | ADM-2 | 30 | Gi1/0/17 | 802.3af | 2 | 5.1 | 0.1 | Installed |

… (328 more rows in the original file)

**Sheet: Status key**

| Status | Meaning |
|---|---|
| Installed | In service and staying. |
| Approved | Funded from its own budget, installed by 2026-09-30. Plan ports, power and traffic for it. |
| Retire | Comes out when the approved unit replacing it goes in. |
| On hold | Not funded. Leave out of capacity. |

## 08\_fairhaven\_proposal\_and\_prices.xlsx

[Open the file](inputs/08_fairhaven_proposal_and_prices.xlsx) · Excel workbook, 15 KB

**Sheet: Proposal FN-26-0417**

| Fairhaven Network Supply, 1400 Harris Avenue, Bellingham, WA |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Proposal FN-26-0417 for Squalicum Pacific Seafoods, July 2, 2026. Prepared by Justin Robinson. Good through August 14, 2026. |   |   |   |   |   |   |
| Redundant campus: every telecom room on two 10G uplinks, a single virtual core, failover under one second, no blocked links. |   |   |   |   |   |   |
| Line | Where | Part | Qty | Unit \$ | Extended \$ | What it does |
| 1 | Core: StackWise Virtual pair | C9500-24Y4C-E-A | 1 | 8450 | 8450 | Upgrade SW-P1-C2 and run the two C9500s as one logical switch. |
| 2 | Core: StackWise Virtual pair | SFP-10G-LR-S | 2 | 540 | 1080 | Dual-active detection link on F-01. Virtual link reuses the four strands and optics of Po1. |
| 3 | Admin, servers, Plant 1 | SFP-10G-LR-S | 10 | 540 | 5400 | Second 10G uplink for ADM-1, ADM-2, SRV-1, P1-N and P1-S over F-01, EtherChannel across both cores. |
| 4 | Plant 2 | SFP-10G-LR-S | 2 | 540 | 1080 | Second 10G uplink, F-06 patched at P1 to F-01. |
| 5 | Fish Dock | GLC-SX-MMD | 2 | 140 | 280 | Second strand pair on F-07 to SW-P2-1, two-port EtherChannel. |
| 6 | Engine Room | C9200L-48P-4X-E | 1 | 4350 | 4350 | Replaces SW-ENG-1. |
| 7 | Engine Room | SFP-10G-SR-S | 4 | 260 | 1040 | Both uplinks to 10G, on F-03/F-04 and on F-05. |
| 8 | Cold Store 4 | SFP-10G-SR-S | 2 | 260 | 520 | Second 10G uplink to SW-P1-C2, F-04 patched at ENG-1 to F-05. |
| 9 | Cold Store 6 | C9200L-24P-4X-E | 1 | 2690 | 2690 | Replaces SW-CS6-1. |
| 10 | Cold Store 6 | PWR-C5-600WAC/2 | 1 | 540 | 540 | Brings PoE to 740 W. |
| 11 | Cold Store 6 | SFP-10G-SR-S | 2 | 260 | 520 | Uplink to SW-CS4-1 to 10G on F-08. |
| 12 | Blast Freezer 3 | C9200L-48P-4X-E | 1 | 4350 | 4350 | PoE+ on every port. 1440 W with both supplies, about twice the load of the cameras and access points. |
| 13 | Blast Freezer 3 | PWR-C5-1KWAC/2 | 1 | 720 | 720 |   |
| 14 | Blast Freezer 3 | SFP-10G-LR-S | 4 | 540 | 2160 | Two-port 10G EtherChannel to SW-ENG-1 on F-14. |
| 15 | All new C9200L | C9200L-DNA-E-3Y | 3 | 780 | 2340 |   |
| 16 | ENG-1, CS4-1, CS6-1, BF3-1 | UPS-3000LI | 4 | 2480 | 9920 | Over 30 minutes at 800 W. |
| 17 | All | PATCH-LC-2M | 40 | 18 | 720 |   |
|   | Subtotal |   |   |   | 46160 |   |
|   | Sales tax, Bellingham, 9.1% |   |   |   | 4200.56 |   |
|   | Total |   |   |   | 50360.6 |   |
|   | Excludes electrical work, pathway work and installation labor. |   |   |   |   |   |
|   | F-01 is a 24-strand cable with 12 strands taken per the 2021 as-built. Lines 2 to 4 use strands 13 to 24. |   |   |   |   |   |
|   | Equipment delivered by September 4 if ordered by July 24. |   |   |   |   |   |

**Sheet: Price list**

| Customer price list, contract SPS-2025 |   |   |   |   |
|---|---|---|---|---|
| Prices before tax. 9.1% sales tax applies to every line, field services included. 10GBASE-LRM is not listed: it is not supported on the C9500-24Y4C. |   |   |   |   |
| Part | Description | Unit \$ | Lead time (weeks from order) | Notes |
| C9200L-48P-4X-E | Catalyst 9200L 48-port 1G PoE+ (802.3at, 30 W max per port), 4 x SFP+ uplinks, one 1000 W supply | 4350 | 6 | PoE budget 740 W on one 1000 W supply, 1440 W on two. 90 W system draw before PoE. Must be ordered with a DNA term licence. |
| C9200L-24P-4X-E | Catalyst 9200L 24-port 1G PoE+ (802.3at, 30 W max per port), 4 x SFP+ uplinks, one 600 W supply | 2690 | 6 | PoE budget 370 W on one 600 W supply, 740 W on two. 70 W system draw before PoE. Must be ordered with a DNA term licence. |
| C9300-48H-E | Catalyst 9300 48-port 1G UPOE+ (802.3bt, 90 W max per port), one 1100 W supply, no uplink module | 8890 | 11 | PoE budget 822 W on one 1100 W supply. 130 W system draw before PoE. Must be ordered with a DNA term licence. Needs C9300-NM-8X for uplinks. |
| C9300-NM-8X | Catalyst 9300 network module, 8 x 1G/10G SFP+ | 1960 | 11 |   |
| C9200L-DNA-E-3Y | DNA Essentials 3-year term, C9200L (24- or 48-port) | 780 | 1 | One per switch, mandatory on new C9200L |
| C9300-DNA-E-48-3Y | DNA Essentials 3-year term, C9300 48-port | 1290 | 1 | One per switch, mandatory on new C9300 |
| PWR-C5-1KWAC/2 | 1000 W secondary supply, C9200L-48P | 720 | 4 | Hot-swap |
| PWR-C5-600WAC/2 | 600 W secondary supply, C9200L-24P | 540 | 4 | Hot-swap |
| PWR-C1-1100WAC-P/2 | 1100 W secondary supply, C9300-48H | 1080 | 8 | Hot-swap |
| C9500-24Y4C-E-A | Licence upgrade, C9500-24Y4C Network Essentials to Network Advantage, incl. 3-year DNA Advantage | 8450 | 1 | StackWise Virtual needs Network Advantage on both members |
| INJ-BT60 | 802.3bt Type 3 single-port midspan injector, 60 W out, 120 V AC | 189 | 1 | In stock Kent. Gigabit pass-through |
| SFP-10G-SR-S | 10GBASE-SR, 850 nm multimode, duplex LC | 260 | 2 |   |
| SFP-10G-LR-S | 10GBASE-LR, 1310 nm single-mode, duplex LC | 540 | 2 |   |
| SFP-10G-BXD-I | 10GBASE-BX10-D bidirectional, single strand single-mode, LC | 860 | 3 | Use with BXU at the far end |
| SFP-10G-BXU-I | 10GBASE-BX10-U bidirectional, single strand single-mode, LC | 860 | 3 | Use with BXD at the far end |
| GLC-SX-MMD | 1000BASE-SX, 850 nm multimode, duplex LC | 140 | 2 |   |
| GLC-LH-SMD | 1000BASE-LX/LH, 1310 nm, duplex LC | 165 | 2 |   |
| PATCH-LC-2M | LC-LC duplex jumper 2 m (state OM1, OM3 or OS2) | 18 | 1 |   |
| UPS-1500LI | 1500 VA / 1000 W line-interactive, 2U | 960 | 2 | Input plug 5-15P |
| UPS-2200LI | 2200 VA / 1980 W line-interactive, 2U | 1790 | 3 | Input plug 5-20P. Takes up to 2 x EBM-48 |
| UPS-3000LI | 3000 VA / 2700 W line-interactive, 2U | 2480 | 3 | Input plug L5-30P. Takes up to 2 x EBM-72 |
| EBM-48 | External battery module for UPS-2200LI, 2U | 890 | 3 |   |
| EBM-72 | External battery module for UPS-3000LI, 2U | 1160 | 3 |   |

**Sheet: UPS runtime**

| Manufacturer runtime in minutes, new batteries, 77 F |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Interpolate between columns. |   |   |   |   |   |   |   |   |   |
| Configuration | 200 W | 400 W | 600 W | 700 W | 800 W | 900 W | 1000 W | 1200 W | 1400 W |
| UPS-1500LI | 52 | 23 | 13 | 10 | 8 | 6 | 5 | - | - |
| UPS-2200LI | 96 | 52 | 33 | 27 | 22 | 19 | 16 | 12 | 9 |
| UPS-2200LI + 1 x EBM-48 | 268 | 148 | 97 | 82 | 70 | 61 | 54 | 42 | 34 |
| UPS-3000LI | 128 | 70 | 46 | 38 | 33 | 28 | 25 | 20 | 16 |
| UPS-3000LI + 1 x EBM-72 | 350 | 195 | 128 | 109 | 94 | 83 | 74 | 60 | 50 |

**Sheet: Field services**

| Field services, Marine Reach Cabling and contract electrician |   |   |   |   |
|---|---|---|---|---|
| Before tax. |   |   |   |   |
| Item | Work | Price \$ | Lead time (weeks from order) | Notes |
| SVC-FIB-DOCK | 12-strand OS2, P2-1 to DOCK-1 through the dock tray, 95 m, terminated and tested | 6850 | 5 | Quote MR-2614. Replaces nothing; F-07 stays. |
| SVC-FIB-ROOF | 12-strand OS2, CS4-1 to CS6-1 through the roof conduit, 140 m, terminated and tested | 12400 | 10 | Quote MR-2615. Conduit is full, so F-08 comes out first. CS6-1 is off the network for two nights. |
| SVC-FIB-YARD | 24-strand OS2, P1 MDF to ENG-1 through the yard tray, 240 m, terminated and tested | 31600 | 16 | Quote MR-2616. Tray passes over the low-side receivers; hot-work permit, refrigeration shutdown needed. |
| SVC-ELE-L530 | New 30 A circuit and L5-30R receptacle, per telecom room | 980 | 4 | Licensed electrician, permit included |
| SVC-ELE-520 | New 20 A circuit and 5-20R receptacle, per telecom room | 640 | 4 | Licensed electrician, permit included |

## 09\_campus\_pathways\_F-201.png

[Open the file](inputs/09_campus_pathways_F-201.png) · picture, 121 KB

Picture, 1300 x 921 pixels (121 KB).

## 10\_insurer\_condition\_4.pdf

[Open the file](inputs/10_insurer_condition_4.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
CASCADE HARBOR MUTUAL INSURANCE COMPANY
Loss Control, Cold Storage and Food Processing
Everett, Washington
June 22, 2026
Maxine Peterson, Director of Risk
Squalicum Pacific Seafoods
Bellingham, Washington
Policy CHM-PR-118204. Condition 4, refrigeration monitoring network
Dear Ms. Peterson,
Following the May 12 survey and the product loss of February 9 in Cold Store 6, the renewal carries the
condition below. The spoilage sublimit returns to $14 million when the condition is closed. If it is open
after October 30, 2026 the sublimit stays at $2 million for the policy year.
4.1 Scope
"Refrigeration monitoring" is the traffic between the refrigeration controllers and ammonia
gateways and the SCADA server, and the alarm path from the SCADA server to the monitoring
center. "Refrigeration rooms" are the telecom rooms of the Engine Room, Cold Store 4, Cold
Store 6 and, from the day it takes product, Blast Freezer 3.
4.2 Single failure, refrigeration rooms
The failure of any one of the following shall not interrupt refrigeration monitoring at any
refrigeration room for more than five seconds: a core switch; an uplink or its transceiver; a
firewall; a power supply in a switch or firewall; a UPS; a fiber cable; a cable pathway.
4.3 Single failure, all telecom rooms
The failure of any one item listed in 4.2, or of any one access switch, shall not take network
service away from more than one telecom room.
4.4 Pathway
A pathway is a conduit run, duct bank, tray or bridge over its whole length, whatever number of
cables or conduits it holds.
4.5 Standby power
In each refrigeration room the UPS shall carry the full design load for not less than 30 minutes at
any time in the service life of its batteries.
4.6 Evidence
By October 30, 2026: a schedule of uplinks showing cable, pathway and strands for each telecom
room, and a signed record of a failover test for each refrigeration room, with the measured
interruption.

--- page 2 of 2 ---
Loss of the Admin data room as a whole, loss of the servers in it, and loss of the single carrier circuit
are outside this condition and are being handled with you separately.
I am glad to look at a design before equipment is ordered, but I need the recommendation in writing.
Sincerely,
Nadia Schmidt
Senior Loss Control Engineer
```

## 11\_NS-07\_network\_design\_rules.docx

[Open the file](inputs/11_NS-07_network_design_rules.docx) · Word document, 37 KB

#### NS-07 Campus network design rules

Squalicum Pacific Seafoods, IT Network. Revision 4, November 3, 2025. Owner: Cynthia Pruitt, Director of IT. Exceptions need her signature and a written reason.

##### 1. Core and gateways

- SW-ADM-C1 is primary and SW-P1-C2 is secondary, for gateways and for spanning tree.

- Gateway addressing on user and device VLANs: .1 virtual, .2 SW-ADM-C1, .3 SW-P1-C2.

- Trunks carry named VLANs only. Native VLAN is 999. The fiber and strand numbers go in the interface description.

##### 2. Fiber

- Assign only strands with a Pass on the last test.

- Strands held by Facilities or leased out are not ours to move.

- Leave the fiber record in a state where someone else can patch from it: both ends, strand numbers, optic.

##### 3. PoE

- Size on the power the switch port must allocate for the device class, not the draw measured or printed on the device.

- In a switch with two supplies, the load must fit on one of them.

##### 4. Power

- Switches in refrigeration rooms have two supplies: supply A on the UPS, supply B on the second wall circuit.

- UPS load (W) = (switch system draw + allocated PoE, injectors included) / 0.90, plus the other load listed for the room. Take supply A as carrying all of it.

- UPS load is not to exceed 80% of the watt rating.

- The UPS plug must suit the circuit in the room, or the circuit is part of the cost.

##### 5. Link load

- With any one link, cable, pathway or switch out, no uplink carries more than 70% of its rated speed at planning traffic. Count an EtherChannel as the sum of its members.

##### 6. Cost

- Price from the current contract list. Show quantity, unit price, lead time and the room or link each item is for.

- All-in cost = items + sales tax + contingency. Contingency is 10% of the pre-tax items.

- List what is already on hand and being reused.

##### 7. Changes

- Every step names the switch, gives the commands as typed, a check that proves it worked, and the way back.

- A step that can interrupt service is in a window. Say how long and for whom.

- Save and archive the running configuration before the first step of a window.

- No step may depend on one that has not been checked.

## 12\_fox\_season\_windows\_2026-07-07.eml

[Open the file](inputs/12_fox_season_windows_2026-07-07.eml) · email, 2 KB

```
From: Robert Fox <rfox@squalicumpacific.com>
To: Cynthia Pruitt <cpruitt@squalicumpacific.com>
Cc: Otis Garcia <ogarcia@squalicumpacific.com>, Maxine Peterson <mpeterson@squalicumpacific.com>
Date: Tue, 07 Jul 2026 15:48:10 -0700
Subject: Network work around refrigeration this season

Cynthia,

What I can live with, agreed with Otis this morning.

Season runs through Saturday September 19. Until then anything that can
interrupt the network is Sunday 22:00 to Monday 04:00 only. Not August 2
and not August 16, we have tenders offloading both nights. From
September 20 you can also have Tuesday and Thursday, same hours.

One refrigeration room per night for switch swaps or uplink moves. I
need one of my engineers in the engine room for each of them, so a
week's notice.

Why I am fussy: if a controller goes five seconds without hearing from
SCADA it drops to local control and stays there. Somebody then walks to
each panel and puts it back by hand. Cold Store 4 alone takes 40
minutes. If you know a step will trip them, tell me beforehand and I
will have people standing at the panels.

Every controller, PLC and ammonia gateway has a fixed address and
10.20.130.1 as its gateway. Changing that means the vendor comes out,
and they are not coming out before November.

Blast Freezer 3: we start charging on Monday September 14. The
refrigeration network and the cameras in there have to be working by end
of day Friday September 11. The contractor has the two fiber runs to us
by August 28 and the closet has power now. First product is September
28.

Robert Fox
Chief Refrigeration Engineer
Squalicum Pacific Seafoods
```
