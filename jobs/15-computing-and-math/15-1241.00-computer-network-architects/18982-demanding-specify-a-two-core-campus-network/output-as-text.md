# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## configs/HOU-ADM-AS1.txt

[Open the file](output/configs/HOU-ADM-AS1.txt) · text, 39 KB

```
! HOU-ADM-AS1  2 x C9300-48P-E, stacked  management 10.20.90.21
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
! Stack: number the members 1 (top) and 2 and form the stack before loading this file.
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-ADM-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-48p
switch 2 provision c9300-48p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 10,20,30,50,70
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V10
 permit ip host 10.20.10.9 mac host e0d9.e34c.53b9
 permit ip host 10.20.10.11 mac host f48e.38bc.a5a4
 permit ip host 10.20.10.12 mac host f48e.3812.7d4b
 permit ip host 10.20.10.21 mac host f48e.3839.ca6a
 permit ip host 10.20.10.22 mac host f48e.388a.174c
 permit ip host 10.20.10.25 mac host 0050.569d.13d7
 permit ip host 10.20.10.28 mac host 0050.561d.4078
 permit ip host 10.20.10.30 mac host 0050.567d.b47c
 permit ip host 10.20.10.31 mac host 0050.56bb.2557
 permit ip host 10.20.10.35 mac host f48e.38fc.dc6a
 permit ip host 10.20.10.36 mac host 0050.563f.6fa1
 permit ip host 10.20.10.44 mac host 0050.561d.59ac
 permit ip host 10.20.10.46 mac host 0050.5679.b641
 permit ip host 10.20.10.50 mac host e0d9.e356.226b
!
arp access-list FIXED-V20
 permit ip host 10.20.20.200 mac host 3c52.8257.2abe
 permit ip host 10.20.20.201 mac host 9c93.4ee6.e760
 permit ip host 10.20.20.202 mac host 9c93.4ea9.084b
 permit ip host 10.20.20.203 mac host 3c52.82ed.2984
!
arp access-list FIXED-V50
 permit ip host 10.20.50.3 mac host f48e.3883.36f7
 permit ip host 10.20.50.11 mac host accc.8e25.de09
 permit ip host 10.20.50.12 mac host accc.8e12.5832
 permit ip host 10.20.50.13 mac host b8a4.4f83.c091
 permit ip host 10.20.50.14 mac host accc.8ea7.9c86
!
ip arp inspection vlan 10,20,30,50,70
ip arp inspection filter FIXED-V10 vlan 10
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description FRONT DESK X4101
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description AR X4102
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description AR X4103
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description AP X4104
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description PAYROLL X4105
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description HR X4106
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description HR X4107
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description CONTROLLER X4108
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description BUYER X4109
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description BUYER X4110
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description IT X4111
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description IT X4112
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description CONF A X4113
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description SALES X4114
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description SALES X4115
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description SALES X4116
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/17
 description INSIDE SALES X4117
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/18
 description INSIDE SALES X4118
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/19
 description TRAFFIC X4119
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description TRAFFIC X4120
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/21
 description VP OPS X4121
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/22
 description PRESIDENT X4122
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/23
 description EA X4123
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/24
 description SAFETY X4124
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/25
 description AP-ADMIN-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/26
 description AP-ADMIN-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/27
 description AP-ADMIN-03
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/28
 description AP-ADMIN-04
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/29
 description AP-ADMIN-05
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/30
 description AP-ADMIN-06
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/31
 description IT BENCH 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/32
 description IT BENCH 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/33
 description IT BENCH 3
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/34
 description IT BENCH 4
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/35
 description IT BENCH 5
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/36
 description OLD FAX ATA
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/37
 description HOUESX1-NIC1
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/38
 description HOUESX1-NIC2
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/39
 description HOUESX2-NIC1
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/40
 description HOUESX2-NIC2
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/41
 description HOUDC01
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 ip dhcp snooping trust
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/42
 description HOUDC02
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 ip dhcp snooping trust
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/43
 description HOUDNC01
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/44
 description NVR-01
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/45
 description FW-A INSIDE
 switchport access vlan 5
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/46
 description FW-B INSIDE
 switchport access vlan 5
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/47
 description FW-A GUEST
 switchport access vlan 64
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/48
 description FW-B GUEST
 switchport access vlan 64
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet2/0/1
 description CUBE X4125
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet2/0/2
 description DESK X4126
 switchport access vlan 20

… (the rest is in the original file)
```

## configs/HOU-ADM-CR1.txt

[Open the file](output/configs/HOU-ADM-CR1.txt) · text, 13 KB

```
! HOU-ADM-CR1  C9500-24Y4C-A  management 10.20.90.2
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-ADM-CR1
!
license boot level network-advantage
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
ip routing
ip multicast-routing
!
no ip forward-protocol udp netbios-ns
no ip forward-protocol udp netbios-dgm
no ip forward-protocol udp tacacs
ip forward-protocol udp 6500
!
vtp mode off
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
spanning-tree mst 0-1 priority 0
spanning-tree mst 2 priority 4096
!
udld enable
!
port-channel load-balance src-dst-ip
!
interface Loopback1
 description ANYCAST MULTICAST RP, SAME ADDRESS ON BOTH CORES
 ip address 10.20.255.10 255.255.255.255
 ip pim sparse-mode
!
interface Port-channel1
 description INTER-CORE TO HOU-TS2-CR2 Po1, IC1 + IC2
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TwentyFiveGigE1/0/1
 description U01 TO HOU-ADM-AS1 Te1/1/1 VIA 3 M DAC
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/2
 description U03 TO HOU-TS1-AS1 Te1/1/1 VIA SM-01/14 SM-06/5
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/3
 description U05 TO HOU-TS2-AS1 Te1/1/1 VIA SM-01/11-12
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/4
 description U07 TO HOU-INS-AS1 Te1/1/1 VIA SM-02/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,45,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/5
 description U09 TO HOU-QAL-AS1 Te1/1/1 VIA MM-02/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/6
 description U11 TO HOU-MNT-AS1 Te1/1/1 VIA SM-04/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/7
 description U13 TO HOU-GTH-AS1 Te1/1/1 VIA MM-01/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/8
 description U15 TO HOU-YRD-AS1 Te1/1/1 VIA SM-01/13 SM-07/3
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/9
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/10
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/11
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/12
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/13
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/14
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/15
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/16
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/17
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/18
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/19
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/20
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/21
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/22
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/23
 description IC1 TO HOU-TS2-CR2 Twe1/0/23 VIA SM-01/9-10
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
!
interface TwentyFiveGigE1/0/24
 description IC2 TO HOU-TS2-CR2 Twe1/0/24 VIA SM-04/5-6 SM-05/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
!
interface HundredGigE1/0/25
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/26
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/27
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/28
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan5
 description TO FIREWALL INSIDE
 ip address 10.20.5.5 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 5 ip 10.20.5.2
 standby 5 priority 110
 standby 5 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan10
 description SERVERS
 ip address 10.20.10.2 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 10 ip 10.20.10.1
 standby 10 priority 110
 standby 10 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan20
 description OFFICE
 ip address 10.20.20.2 255.255.254.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip pim sparse-mode
 ip pim dr-priority 100
 ip pim query-interval 5
 standby version 2
 standby 20 ip 10.20.20.1
 standby 20 priority 110
 standby 20 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan30
 description VOICE
 ip address 10.20.30.2 255.255.255.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 30 ip 10.20.30.1
 standby 30 priority 110
 standby 30 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan40
 description SHOP FLOOR CONTROLLERS
 ip address 10.20.40.251 255.255.255.0
 ip helper-address 10.20.10.35
 no ip redirects
 no ip unreachables
 ip proxy-arp
 standby version 2
 standby 40 ip 10.20.40.254
 standby 40 priority 100
 standby 40 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan45
 description EMI LINES
 ip address 10.20.45.251 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip pim sparse-mode
 ip pim dr-priority 100
 ip pim query-interval 5
 standby version 2
 standby 45 ip 10.20.45.1
 standby 45 priority 100
 standby 45 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan50
 description CCTV
 ip address 10.20.50.2 255.255.254.0
 ip access-group CCTV-IN in
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 50 ip 10.20.50.1
 standby 50 priority 100
 standby 50 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan60
 description AP MANAGEMENT
 ip address 10.20.60.2 255.255.255.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 60 ip 10.20.60.1
 standby 60 priority 100
 standby 60 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan62
 description WIFI CORP
 ip address 10.20.62.2 255.255.254.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 62 ip 10.20.62.1
 standby 62 priority 100
 standby 62 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan70
 description SCALE AND BADGE
 ip address 10.20.70.126 255.255.255.128
 ip access-group SCALE-IN in
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 70 ip 10.20.70.1
 standby 70 priority 100
 standby 70 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan90
 description NET MGMT
 ip address 10.20.90.2 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 90 ip 10.20.90.1
 standby 90 priority 110
 standby 90 preempt delay minimum 120 reload 180
 no shutdown
!
ip pim rp-address 10.20.255.10 EMI-GROUPS
ip msdp peer 10.20.90.3 connect-source Vlan90
ip msdp description 10.20.90.3 HOU-TS2-CR2
ip msdp originator-id Vlan90
!
ip route 0.0.0.0 0.0.0.0 10.20.5.1
ip route 172.16.8.0 255.255.252.0 10.20.10.9
ip route 192.168.77.0 255.255.255.0 10.20.70.6
!
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.1.255
 permit 10.20.10.44
!
ip access-list standard EMI-GROUPS
 permit 239.192.45.0 0.0.0.255
!
ip access-list extended CCTV-IN
 remark CORE TO CORE HSRP HELLOS. ADDED BY NET-26-001, DEPARTURE D07
 permit udp host 10.20.50.2 host 224.0.0.102 eq 1985
 permit udp host 10.20.50.252 host 224.0.0.102 eq 1985
 remark CAMERAS TALK TO NTP AND BADGE VM ONLY, RECORDER GOES ANYWHERE
 permit udp 10.20.50.0 0.0.1.255 host 10.20.10.21 eq ntp
 permit ip host 10.20.50.3 10.20.0.0 0.0.255.255
 permit tcp 10.20.50.0 0.0.1.255 host 10.20.10.46 eq 8443
 permit icmp 10.20.50.0 0.0.1.255 any echo-reply
 deny   ip any any
!
ip access-list extended SCALE-IN
 remark VENDOR ROUTER REACHES SCALES AND ERP ONLY
 permit tcp host 10.20.70.6 host 10.20.10.30 eq 1433
 permit tcp 192.168.77.0 0.0.0.255 host 10.20.10.30 eq 1433
 deny   ip host 10.20.70.6 any
 deny   ip 192.168.77.0 0.0.0.255 any
 permit ip 10.20.70.0 0.0.0.127 any
!
logging buffered 65536 informational
logging trap notifications
logging source-interface Vlan90
logging host 10.20.10.44
!
snmp-server group NMSRO v3 priv
snmp-server user <<SNMP_USER>> NMSRO v3 auth sha <<SNMP_AUTH_KEY>> priv aes 128 <<SNMP_PRIV_KEY>>
snmp-server location ADMIN MDF
snmp-server contact IT HELP DESK X4111
snmp-server trap-source Vlan90
snmp-server host 10.20.10.44 version 3 priv <<SNMP_USER>>
!
line con 0
 exec-timeout 15 0
 logging synchronous
line vty 0 4
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 16 31
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.10.21 prefer
ntp server 10.20.10.22
!
end
```

## configs/HOU-GTH-AS1.txt

[Open the file](output/configs/HOU-GTH-AS1.txt) · text, 13 KB

```
! HOU-GTH-AS1  C9300-24P-E  management 10.20.90.27
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-GTH-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-24p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,50,70
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.20.208 mac host 9c93.4e19.8267
!
arp access-list FIXED-V50
 permit ip host 10.20.50.55 mac host b8a4.4f1a.117d
 permit ip host 10.20.50.56 mac host b8a4.4f86.6029
 permit ip host 10.20.50.57 mac host accc.8e6e.ba36
 permit ip host 10.20.50.58 mac host accc.8e97.d47c
!
arp access-list FIXED-V70
 permit ip host 10.20.70.2 mac host 000d.4b20.ddc9
 permit ip host 10.20.70.5 mac host 000d.4bfb.9769
 permit ip host 10.20.70.6 mac host e0d9.e3c1.d288
 permit ip host 10.20.70.20 mac host 000d.4b48.0ad3
 permit ip host 10.20.70.30 mac host 000d.4baf.5fde
!
ip arp inspection vlan 20,30,50,70
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V50 vlan 50
ip arp inspection filter FIXED-V70 vlan 70
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description SCALE IN
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description SCALE OUT
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description SCALE VENDOR RTR
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description BADGE CTLR GATE
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description DRIVER KIOSK
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description DESK X4176
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description SUPV X4177
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description SUPV X4178
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description AP-GATEHO-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description CAM-045
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description CAM-046
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description CAM-047
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description CAM-048
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description PRT SCALE TICKETS
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/17
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/18
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface TenGigabitEthernet1/1/1
 description U13 TO HOU-ADM-CR1 Twe1/0/7 VIA MM-01/3-4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/2
 description U14 TO HOU-ADM-AS1 Te2/1/2 VIA MM-01/5-6
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/5
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/6
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/7
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/8
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan90
 description NET MGMT
 ip address 10.20.90.27 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 no shutdown
!
ip default-gateway 10.20.90.1
!
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.1.255
 permit 10.20.10.44
!
logging buffered 65536 informational
logging trap notifications
logging source-interface Vlan90
logging host 10.20.10.44
!
snmp-server group NMSRO v3 priv
snmp-server user <<SNMP_USER>> NMSRO v3 auth sha <<SNMP_AUTH_KEY>> priv aes 128 <<SNMP_PRIV_KEY>>
snmp-server location GATEHOUSE CLOSET
snmp-server contact IT HELP DESK X4111
snmp-server trap-source Vlan90
snmp-server host 10.20.10.44 version 3 priv <<SNMP_USER>>
!
line con 0
 exec-timeout 15 0
 logging synchronous
line vty 0 4
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 16 31
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.10.21 prefer
ntp server 10.20.10.22
!
end
```

## configs/HOU-INS-AS1.txt

[Open the file](output/configs/HOU-INS-AS1.txt) · text, 21 KB

```
! HOU-INS-AS1  C9300-48P-E  management 10.20.90.24
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-INS-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-48p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,45,50
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.20.206 mac host 3c52.8206.4741
!
arp access-list FIXED-V45
 permit ip host 10.20.45.2 mac host 0030.642d.6c7e
 permit ip host 10.20.45.3 mac host 0030.64c1.3887
 permit ip host 10.20.45.4 mac host 0030.6446.0f6e
 permit ip host 10.20.45.11 mac host d4be.d98e.b2e9
 permit ip host 10.20.45.12 mac host d4be.d982.34bc
 permit ip host 10.20.45.13 mac host 8c04.ba66.c7d1
 permit ip host 10.20.45.14 mac host e454.e8fd.094d
 permit ip host 10.20.45.15 mac host 8c04.bad8.4110
 permit ip host 10.20.45.16 mac host e454.e812.8173
!
arp access-list FIXED-V50
 permit ip host 10.20.50.37 mac host b8a4.4f1b.33f6
 permit ip host 10.20.50.38 mac host accc.8e6a.6ac3
 permit ip host 10.20.50.39 mac host accc.8e4f.20f7
 permit ip host 10.20.50.40 mac host b8a4.4fed.1cdc
 permit ip host 10.20.50.41 mac host b8a4.4fa0.49ac
 permit ip host 10.20.50.42 mac host b8a4.4f6a.073d
 permit ip host 10.20.50.43 mac host b8a4.4fea.5cdb
 permit ip host 10.20.50.44 mac host b8a4.4ff1.16ab
 permit ip host 10.20.50.45 mac host accc.8e91.32fa
 permit ip host 10.20.50.46 mac host b8a4.4f24.992e
 permit ip host 10.20.50.47 mac host b8a4.4fcd.1dff
 permit ip host 10.20.50.48 mac host b8a4.4f44.9277
 permit ip host 10.20.50.49 mac host b8a4.4ff8.9974
 permit ip host 10.20.50.50 mac host accc.8eea.51b0
!
ip arp inspection vlan 20,30,45,50
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V45 vlan 45
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description EMI HEAD 1
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description EMI HEAD 2
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description EMI HEAD 3
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description EMI CONSOLE 1
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description EMI CONSOLE 2
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description EMI CONSOLE 3
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description EMI CONSOLE 4
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description EMI CONSOLE 5
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description EMI CONSOLE 6
 switchport access vlan 45
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description CUBE X4158
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description SUPV X4159
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description OFFICE X4160
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description DESK X4161
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description DESK X4162
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description SUPV X4163
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description SUPV X4164
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/17
 description SUPV X4165
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/18
 description AP-INSPEC-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/19
 description AP-INSPEC-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description AP-INSPEC-03
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/21
 description AP-INSPEC-04
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/22
 description AP-INSPEC-05
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/23
 description AP-INSPEC-06
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/24
 description AP-INSPEC-07
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/25
 description AP-INSPEC-08
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/26
 description CAM-027
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/27
 description CAM-028
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/28
 description CAM-029
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/29
 description CAM-030
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/30
 description CAM-031
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/31
 description CAM-032
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/32
 description CAM-033
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/33
 description CAM-034
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/34
 description CAM-035
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/35
 description CAM-036
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/36
 description CAM-037
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/37
 description CAM-038
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/38
 description CAM-039
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/39
 description CAM-040
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/40
 description PRT INSP REPORTS
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/41
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/44
 description TPI DESK
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/48
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface TenGigabitEthernet1/1/1
 description U07 TO HOU-ADM-CR1 Twe1/0/4 VIA SM-02/3-4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,45,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/2
 description U08 TO HOU-TS2-CR2 Twe1/0/4 VIA SM-03/3-4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,45,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 998

… (the rest is in the original file)
```

## configs/HOU-MNT-AS1.txt

[Open the file](output/configs/HOU-MNT-AS1.txt) · text, 13 KB

```
! HOU-MNT-AS1  C9300-24P-E  management 10.20.90.26
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-MNT-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-24p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name SHOPFLOOR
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,40,50
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.20.207 mac host 9c93.4e1c.1888
!
arp access-list FIXED-V40
 permit ip host 10.20.40.90 mac host 00e0.e472.659e
!
arp access-list FIXED-V50
 permit ip host 10.20.50.53 mac host b8a4.4f2e.aa90
 permit ip host 10.20.50.54 mac host b8a4.4f02.e329
!
ip arp inspection vlan 20,30,40,50
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V40 vlan 40
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description BALANCING MACH
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description OFFICE X4170
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description CUBE X4171
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description OFFICE X4172
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description CUBE X4173
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description DESK X4174
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description CUBE X4175
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description STORES PC
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description PARTS COUNTER
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 6
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description AP-MAINTE-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description AP-MAINTE-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description CAM-043
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description CAM-044
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description PRT STORES
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/17
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/18
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/19
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface TenGigabitEthernet1/1/1
 description U11 TO HOU-ADM-CR1 Twe1/0/6 VIA SM-04/3-4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/2
 description U12 TO HOU-TS2-CR2 Twe1/0/6 VIA SM-05/1-2
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/5
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/6
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/7
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/8
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan90
 description NET MGMT
 ip address 10.20.90.26 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 no shutdown
!
ip default-gateway 10.20.90.1
!
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.1.255
 permit 10.20.10.44
!
logging buffered 65536 informational
logging trap notifications
logging source-interface Vlan90
logging host 10.20.10.44
!
snmp-server group NMSRO v3 priv
snmp-server user <<SNMP_USER>> NMSRO v3 auth sha <<SNMP_AUTH_KEY>> priv aes 128 <<SNMP_PRIV_KEY>>
snmp-server location MAINTENANCE CLOSET
snmp-server contact IT HELP DESK X4111
snmp-server trap-source Vlan90
snmp-server host 10.20.10.44 version 3 priv <<SNMP_USER>>
!
line con 0
 exec-timeout 15 0
 logging synchronous
line vty 0 4
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 16 31
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.10.21 prefer
ntp server 10.20.10.22
!
end
```

## configs/HOU-QAL-AS1.txt

[Open the file](output/configs/HOU-QAL-AS1.txt) · text, 13 KB

```
! HOU-QAL-AS1  C9300-24P-E  management 10.20.90.25
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-QAL-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-24p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name SHOPFLOOR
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,40,50
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.21.44 mac host e454.e8a3.d6a3
!
arp access-list FIXED-V40
 permit ip host 10.20.40.95 mac host 001b.1b4b.2a60
 permit ip host 10.20.40.96 mac host 001b.1b41.3f34
!
arp access-list FIXED-V50
 permit ip host 10.20.50.51 mac host b8a4.4f61.0b56
 permit ip host 10.20.50.52 mac host b8a4.4fcf.98f2
!
ip arp inspection vlan 20,30,40,50
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V40 vlan 40
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description QA REVIEW STN
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description HYDROTEST CTLR
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description LAB PC 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description LAB PC 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description LAB PC 3
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description OFFICE X4166
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description SUPV X4167
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description SUPV X4168
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description DESK X4169
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description AP-QALAB-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description AP-QALAB-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description CAM-041
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description CAM-042
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/16
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/17
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/18
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/19
 description HYDRO CAL CART
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/21
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/22
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/23
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/24
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface TenGigabitEthernet1/1/1
 description U09 TO HOU-ADM-CR1 Twe1/0/5 VIA MM-02/3-4
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/2
 description U10 TO HOU-TS2-CR2 Twe1/0/5 VIA MM-03/1-2
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/5
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/6
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/7
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/8
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan90
 description NET MGMT
 ip address 10.20.90.25 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 no shutdown
!
ip default-gateway 10.20.90.1
!
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.1.255
 permit 10.20.10.44
!
logging buffered 65536 informational
logging trap notifications
logging source-interface Vlan90
logging host 10.20.10.44
!
snmp-server group NMSRO v3 priv
snmp-server user <<SNMP_USER>> NMSRO v3 auth sha <<SNMP_AUTH_KEY>> priv aes 128 <<SNMP_PRIV_KEY>>
snmp-server location QA LAB CLOSET
snmp-server contact IT HELP DESK X4111
snmp-server trap-source Vlan90
snmp-server host 10.20.10.44 version 3 priv <<SNMP_USER>>
!
line con 0
 exec-timeout 15 0
 logging synchronous
line vty 0 4
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 16 31
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.10.21 prefer
ntp server 10.20.10.22
!
end
```

## configs/HOU-TS1-AS1.txt

[Open the file](output/configs/HOU-TS1-AS1.txt) · text, 22 KB

```
! HOU-TS1-AS1  C9300-48P-E  management 10.20.90.22
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-TS1-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-48p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name SHOPFLOOR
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,40,50
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.20.204 mac host 3c52.826f.b18c
!
arp access-list FIXED-V40
 permit ip host 10.20.40.2 mac host 00e0.e4fe.3c9f
 permit ip host 10.20.40.3 mac host 00e0.e439.4d87
 permit ip host 10.20.40.4 mac host 00e0.e46c.fbbe
 permit ip host 10.20.40.5 mac host 00e0.e4dc.f49a
 permit ip host 10.20.40.6 mac host 00e0.e482.9bd6
 permit ip host 10.20.40.7 mac host 00e0.e412.da6e
 permit ip host 10.20.40.8 mac host 00e0.e49e.866d
 permit ip host 10.20.40.9 mac host 00e0.e456.5902
 permit ip host 10.20.40.10 mac host 00e0.e4e6.bca9
 permit ip host 10.20.40.11 mac host 00e0.e47a.20cb
 permit ip host 10.20.40.12 mac host 00e0.e460.0067
 permit ip host 10.20.40.13 mac host 00e0.e42c.e7a5
 permit ip host 10.20.40.41 mac host 000d.4b98.ee03
 permit ip host 10.20.40.42 mac host 000d.4bcd.a930
 permit ip host 10.20.40.43 mac host 000d.4ba5.efbb
 permit ip host 10.20.40.60 mac host 0090.e814.c052
 permit ip host 10.20.40.61 mac host 001b.1b21.cb99
 permit ip host 10.20.40.62 mac host 001b.1b00.6de6
 permit ip host 10.20.40.63 mac host 001b.1b4a.c357
 permit ip host 10.20.40.64 mac host 001b.1b08.9b0c
 permit ip host 10.20.40.65 mac host 001b.1bb7.1def
 permit ip host 10.20.40.66 mac host 001b.1bdb.304f
 permit ip host 10.20.40.67 mac host 001b.1b32.7a6d
 permit ip host 10.20.40.68 mac host 001b.1be4.6e27
 permit ip host 10.20.40.69 mac host 001b.1bae.9594
 permit ip host 10.20.40.70 mac host 001b.1b9c.a9e5
 permit ip host 10.20.40.253 mac host 0090.e895.d1a5
!
arp access-list FIXED-V50
 permit ip host 10.20.50.15 mac host b8a4.4f5b.eef7
 permit ip host 10.20.50.16 mac host accc.8e11.23e4
 permit ip host 10.20.50.17 mac host b8a4.4fcb.e735
 permit ip host 10.20.50.18 mac host accc.8e17.bb4c
 permit ip host 10.20.50.19 mac host accc.8e56.4099
 permit ip host 10.20.50.20 mac host b8a4.4fc8.1c2d
 permit ip host 10.20.50.21 mac host b8a4.4f1b.a566
 permit ip host 10.20.50.22 mac host accc.8e0a.7ba7
 permit ip host 10.20.50.23 mac host accc.8e17.58e0
 permit ip host 10.20.50.24 mac host b8a4.4fb8.ffc5
!
ip arp inspection vlan 20,30,40,50
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V40 vlan 40
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description LATHE T1-01
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description LATHE T1-02
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description LATHE T1-03
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description LATHE T1-04
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description LATHE T1-05
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description LATHE T1-06
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description LATHE T1-07
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description LATHE T1-08
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description LATHE T1-09
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description LATHE T1-10
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description LATHE T1-11
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description LATHE T1-12
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description PNL TB-3 SW
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 12
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 spanning-tree portfast disable
 spanning-tree bpduguard disable
 spanning-tree guard root
 no shutdown
!
interface GigabitEthernet1/0/14
 description DNC TERM 1
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description DNC TERM 2
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description DNC TERM 3
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/17
 description DESK X4143
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/18
 description OFFICE X4144
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/19
 description OFFICE X4145
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description SUPV X4146
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/21
 description SUPV X4147
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/22
 description SUPV X4148
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/23
 description OFFICE X4149
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/24
 description AP-TS1-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/25
 description AP-TS1-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/26
 description AP-TS1-03
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/27
 description AP-TS1-04
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/28
 description AP-TS1-05
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/29
 description CAM-005
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/30
 description CAM-006
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/31
 description CAM-007
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/32
 description CAM-008
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/33
 description CAM-009
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/34
 description CAM-010
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/35
 description CAM-011
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/36
 description CAM-012
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/37
 description CAM-013
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/38
 description CAM-014
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/39
 description PRT TS1 TRAVELERS
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/40
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/41
 description DNC SERIAL GW
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/48
 description SPARE

… (the rest is in the original file)
```

## configs/HOU-TS2-AS1.txt

[Open the file](output/configs/HOU-TS2-AS1.txt) · text, 22 KB

```
! HOU-TS2-AS1  C9300-48P-E  management 10.20.90.23
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-TS2-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-48p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
!
vlan 40
 name SHOPFLOOR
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,40,50
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V20
 permit ip host 10.20.20.205 mac host 9c93.4e56.faa1
!
arp access-list FIXED-V40
 permit ip host 10.20.40.21 mac host 00e0.e444.192d
 permit ip host 10.20.40.22 mac host 00e0.e447.8751
 permit ip host 10.20.40.23 mac host 00e0.e428.2f17
 permit ip host 10.20.40.24 mac host 00e0.e422.8aef
 permit ip host 10.20.40.25 mac host 00e0.e49d.fa20
 permit ip host 10.20.40.26 mac host 00e0.e4dc.43a2
 permit ip host 10.20.40.27 mac host 00e0.e49d.48ef
 permit ip host 10.20.40.28 mac host 00e0.e4c1.9133
 permit ip host 10.20.40.29 mac host 00e0.e4d1.94e3
 permit ip host 10.20.40.30 mac host 00e0.e4eb.825f
 permit ip host 10.20.40.44 mac host 000d.4baf.5295
 permit ip host 10.20.40.45 mac host 000d.4b57.1c2a
 permit ip host 10.20.40.46 mac host 000d.4b2f.f86f
 permit ip host 10.20.40.80 mac host 0090.e8c7.ec20
 permit ip host 10.20.40.81 mac host 001b.1b90.bc16
 permit ip host 10.20.40.82 mac host 001b.1b81.aa85
 permit ip host 10.20.40.83 mac host 001b.1bd5.09f8
 permit ip host 10.20.40.84 mac host 001b.1b01.7e37
 permit ip host 10.20.40.85 mac host 001b.1b5f.626e
 permit ip host 10.20.40.86 mac host 001b.1bc7.2ac8
 permit ip host 10.20.40.87 mac host 001b.1ba3.b980
 permit ip host 10.20.40.98 mac host 001b.1ba9.63d3
!
arp access-list FIXED-V50
 permit ip host 10.20.50.25 mac host b8a4.4f58.ef07
 permit ip host 10.20.50.26 mac host accc.8ea6.40e4
 permit ip host 10.20.50.27 mac host b8a4.4f43.d249
 permit ip host 10.20.50.28 mac host accc.8e39.5537
 permit ip host 10.20.50.29 mac host accc.8eb9.eb02
 permit ip host 10.20.50.30 mac host accc.8ebd.4efc
 permit ip host 10.20.50.31 mac host b8a4.4f52.5b1b
 permit ip host 10.20.50.32 mac host b8a4.4f8b.5dc4
 permit ip host 10.20.50.33 mac host accc.8ee5.4ab8
 permit ip host 10.20.50.34 mac host b8a4.4f8b.45fa
 permit ip host 10.20.50.35 mac host b8a4.4f7f.8d2e
 permit ip host 10.20.50.36 mac host b8a4.4faf.5f9b
!
ip arp inspection vlan 20,30,40,50
ip arp inspection filter FIXED-V20 vlan 20
ip arp inspection filter FIXED-V40 vlan 40
ip arp inspection filter FIXED-V50 vlan 50
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description LATHE T2-01
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description LATHE T2-02
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description LATHE T2-03
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description LATHE T2-04
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description LATHE T2-05
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description LATHE T2-06
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description LATHE T2-07
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description LATHE T2-08
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed 100
 duplex full
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description LATHE T2-09
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description LATHE T2-10
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description DNC TERM 4
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description DNC TERM 5
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description DNC TERM 6
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description BUCKING UNIT 2
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description PNL TB-7 SW
 switchport access vlan 40
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 9
 switchport port-security violation restrict
 switchport port-security
 ip arp inspection limit rate 100
 spanning-tree portfast disable
 spanning-tree bpduguard disable
 spanning-tree guard root
 no shutdown
!
interface GigabitEthernet1/0/16
 description CUBE X4150
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/17
 description DESK X4151
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/18
 description CUBE X4152
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/19
 description DESK X4153
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description OFFICE X4154
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/21
 description SUPV X4155
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/22
 description DESK X4156
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/23
 description DESK X4157
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/24
 description AP-TS2-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/25
 description AP-TS2-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/26
 description AP-TS2-03
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/27
 description AP-TS2-04
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/28
 description AP-TS2-05
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/29
 description CAM-015
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/30
 description CAM-016
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/31
 description CAM-017
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/32
 description CAM-018
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/33
 description CAM-019
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/34
 description CAM-020
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/35
 description CAM-021
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/36
 description CAM-022
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/37
 description CAM-023
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/38
 description CAM-024
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/39
 description CAM-025
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/40
 description CAM-026
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/41
 description PRT TS2 TRAVELERS
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/42
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/48
 description SUPV LAPTOP JACK
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3

… (the rest is in the original file)
```

## configs/HOU-TS2-CR2.txt

[Open the file](output/configs/HOU-TS2-CR2.txt) · text, 13 KB

```
! HOU-TS2-CR2  C9500-24Y4C-A  management 10.20.90.3
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-TS2-CR2
!
license boot level network-advantage
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
ip routing
ip multicast-routing
!
no ip forward-protocol udp netbios-ns
no ip forward-protocol udp netbios-dgm
no ip forward-protocol udp tacacs
ip forward-protocol udp 6500
!
vtp mode off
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
spanning-tree mst 2 priority 0
spanning-tree mst 0-1 priority 4096
!
udld enable
!
port-channel load-balance src-dst-ip
!
interface Loopback1
 description ANYCAST MULTICAST RP, SAME ADDRESS ON BOTH CORES
 ip address 10.20.255.10 255.255.255.255
 ip pim sparse-mode
!
interface Port-channel1
 description INTER-CORE TO HOU-ADM-CR1 Po1, IC1 + IC2
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface TwentyFiveGigE1/0/1
 description U02 TO HOU-ADM-AS1 Te2/1/1 VIA SM-03/5-6 SM-02/5-6
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/2
 description U04 TO HOU-TS1-AS1 Te1/1/2 VIA SM-06/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/3
 description U06 TO HOU-TS2-AS1 Te1/1/2 VIA 3 M DAC
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/4
 description U08 TO HOU-INS-AS1 Te1/1/2 VIA SM-03/3-4
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,45,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/5
 description U10 TO HOU-QAL-AS1 Te1/1/2 VIA MM-03/1-2
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/6
 description U12 TO HOU-MNT-AS1 Te1/1/2 VIA SM-05/1-2
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,40,50,60,62,64,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/7
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/8
 description U16 TO HOU-YRD-AS1 Te1/1/2 VIA SM-07/5
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 no shutdown
!
interface TwentyFiveGigE1/0/9
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/10
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/11
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/12
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/13
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/14
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/15
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/16
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/17
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/18
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/19
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/20
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/21
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/22
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TwentyFiveGigE1/0/23
 description IC1 TO HOU-ADM-CR1 Twe1/0/23 VIA SM-01/9-10
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
!
interface TwentyFiveGigE1/0/24
 description IC2 TO HOU-ADM-CR1 Twe1/0/24 VIA SM-05/3-4 SM-04/5-6
 switchport
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 5,10,20,30,40,45,50,60,62,64,70,90
 switchport nonegotiate
 channel-group 1 mode active
 no shutdown
!
interface HundredGigE1/0/25
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/26
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/27
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface HundredGigE1/0/28
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan5
 description TO FIREWALL INSIDE
 ip address 10.20.5.6 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 5 ip 10.20.5.2
 standby 5 priority 100
 standby 5 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan10
 description SERVERS
 ip address 10.20.10.3 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 10 ip 10.20.10.1
 standby 10 priority 100
 standby 10 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan20
 description OFFICE
 ip address 10.20.20.3 255.255.254.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip pim sparse-mode
 ip pim dr-priority 200
 ip pim query-interval 5
 standby version 2
 standby 20 ip 10.20.20.1
 standby 20 priority 100
 standby 20 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan30
 description VOICE
 ip address 10.20.30.3 255.255.255.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 30 ip 10.20.30.1
 standby 30 priority 100
 standby 30 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan40
 description SHOP FLOOR CONTROLLERS
 ip address 10.20.40.252 255.255.255.0
 ip helper-address 10.20.10.35
 no ip redirects
 no ip unreachables
 ip proxy-arp
 standby version 2
 standby 40 ip 10.20.40.254
 standby 40 priority 110
 standby 40 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan45
 description EMI LINES
 ip address 10.20.45.252 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip pim sparse-mode
 ip pim dr-priority 200
 ip pim query-interval 5
 standby version 2
 standby 45 ip 10.20.45.1
 standby 45 priority 110
 standby 45 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan50
 description CCTV
 ip address 10.20.50.252 255.255.254.0
 ip access-group CCTV-IN in
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 50 ip 10.20.50.1
 standby 50 priority 110
 standby 50 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan60
 description AP MANAGEMENT
 ip address 10.20.60.3 255.255.255.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 60 ip 10.20.60.1
 standby 60 priority 110
 standby 60 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan62
 description WIFI CORP
 ip address 10.20.62.3 255.255.254.0
 ip helper-address 10.20.10.21
 ip helper-address 10.20.10.22
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 62 ip 10.20.62.1
 standby 62 priority 110
 standby 62 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan70
 description SCALE AND BADGE
 ip address 10.20.70.3 255.255.255.128
 ip access-group SCALE-IN in
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 70 ip 10.20.70.1
 standby 70 priority 110
 standby 70 preempt delay minimum 120 reload 180
 no shutdown
!
interface Vlan90
 description NET MGMT
 ip address 10.20.90.3 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 standby version 2
 standby 90 ip 10.20.90.1
 standby 90 priority 100
 standby 90 preempt delay minimum 120 reload 180
 no shutdown
!
ip pim rp-address 10.20.255.10 EMI-GROUPS
ip msdp peer 10.20.90.2 connect-source Vlan90
ip msdp description 10.20.90.2 HOU-ADM-CR1
ip msdp originator-id Vlan90
!
ip route 0.0.0.0 0.0.0.0 10.20.5.1
ip route 172.16.8.0 255.255.252.0 10.20.10.9
ip route 192.168.77.0 255.255.255.0 10.20.70.6
!
no ip http server
no ip http secure-server
!
ip access-list standard MGMT-HOSTS
 permit 10.20.20.0 0.0.1.255
 permit 10.20.10.44
!
ip access-list standard EMI-GROUPS
 permit 239.192.45.0 0.0.0.255
!
ip access-list extended CCTV-IN
 remark CORE TO CORE HSRP HELLOS. ADDED BY NET-26-001, DEPARTURE D07
 permit udp host 10.20.50.2 host 224.0.0.102 eq 1985
 permit udp host 10.20.50.252 host 224.0.0.102 eq 1985
 remark CAMERAS TALK TO NTP AND BADGE VM ONLY, RECORDER GOES ANYWHERE
 permit udp 10.20.50.0 0.0.1.255 host 10.20.10.21 eq ntp
 permit ip host 10.20.50.3 10.20.0.0 0.0.255.255
 permit tcp 10.20.50.0 0.0.1.255 host 10.20.10.46 eq 8443
 permit icmp 10.20.50.0 0.0.1.255 any echo-reply
 deny   ip any any
!
ip access-list extended SCALE-IN
 remark VENDOR ROUTER REACHES SCALES AND ERP ONLY
 permit tcp host 10.20.70.6 host 10.20.10.30 eq 1433
 permit tcp 192.168.77.0 0.0.0.255 host 10.20.10.30 eq 1433
 deny   ip host 10.20.70.6 any
 deny   ip 192.168.77.0 0.0.0.255 any
 permit ip 10.20.70.0 0.0.0.127 any
!
logging buffered 65536 informational
logging trap notifications
logging source-interface Vlan90
logging host 10.20.10.44
!
snmp-server group NMSRO v3 priv
snmp-server user <<SNMP_USER>> NMSRO v3 auth sha <<SNMP_AUTH_KEY>> priv aes 128 <<SNMP_PRIV_KEY>>
snmp-server location SHOP 2 DATA ROOM
snmp-server contact IT HELP DESK X4111
snmp-server trap-source Vlan90
snmp-server host 10.20.10.44 version 3 priv <<SNMP_USER>>
!
line con 0
 exec-timeout 15 0
 logging synchronous
line vty 0 4
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
line vty 16 31
 access-class MGMT-HOSTS in
 exec-timeout 15 0
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.10.21 prefer
ntp server 10.20.10.22
!
end
```

## configs/HOU-YRD-AS1.txt

[Open the file](output/configs/HOU-YRD-AS1.txt) · text, 21 KB

```
! HOU-YRD-AS1  C9300-48P-E  management 10.20.90.28
! NET-26-001 build specification, configuration file, revision 0, 23 February 2026
! State of the network on the evening of 14 March 2026. IOS XE 17.12.
! Replace every <<TOKEN>> from the IT password safe before loading. Tokens are listed
! in the build schedule, sheet "Load and check".
! After the load: crypto key generate rsa modulus 3072
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
no service pad
!
hostname HOU-YRD-AS1
!
license boot level network-essentials
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
security passwords min-length 8
enable algorithm-type scrypt secret <<ENABLE_SECRET>>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
!
username tmorris privilege 15 algorithm-type scrypt secret <<TMORRIS_SECRET>>
username vrose privilege 15 algorithm-type scrypt secret <<VROSE_SECRET>>
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
switch 1 provision c9300-48p
!
no ip source-route
no ip domain lookup
ip domain name carpentersbayoutubular.com
ip ssh version 2
ip ssh time-out 60
!
no ip routing
!
vtp mode off
!
vlan 20
 name OFFICE
!
vlan 30
 name VOICE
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
vlan 90
 name NET-MGMT
!
vlan 998
 name PARKING
!
vlan 999
 name NATIVE-UNUSED
!
spanning-tree mode mst
spanning-tree extend system-id
spanning-tree mst configuration
 name CBTS
 revision 1
 instance 1 vlan 5, 10, 20, 30, 90
 instance 2 vlan 40, 45, 50, 60, 62, 64, 70
!
udld enable
!
ip dhcp snooping vlan 20,30,50,70
no ip dhcp snooping information option
ip dhcp snooping database flash:dhcp-snooping.db
ip dhcp snooping
!
arp access-list FIXED-V50
 permit ip host 10.20.50.59 mac host accc.8eb4.de57
 permit ip host 10.20.50.60 mac host accc.8e51.11e0
 permit ip host 10.20.50.61 mac host b8a4.4f41.402b
 permit ip host 10.20.50.62 mac host b8a4.4f5e.21ca
 permit ip host 10.20.50.63 mac host b8a4.4f9f.46a6
 permit ip host 10.20.50.64 mac host b8a4.4f70.02d6
 permit ip host 10.20.50.65 mac host accc.8e7c.dfb2
 permit ip host 10.20.50.66 mac host b8a4.4f24.ceb7
 permit ip host 10.20.50.67 mac host accc.8e1e.be12
 permit ip host 10.20.50.68 mac host b8a4.4fa9.732e
 permit ip host 10.20.50.69 mac host b8a4.4faa.c050
 permit ip host 10.20.50.70 mac host b8a4.4f74.213d
 permit ip host 10.20.50.71 mac host accc.8e58.1555
 permit ip host 10.20.50.72 mac host accc.8efc.94f9
 permit ip host 10.20.50.73 mac host b8a4.4f95.d973
 permit ip host 10.20.50.74 mac host accc.8e1e.e0cf
!
arp access-list FIXED-V70
 permit ip host 10.20.70.21 mac host 000d.4bc6.341b
!
ip arp inspection vlan 20,30,50,70
ip arp inspection filter FIXED-V50 vlan 50
ip arp inspection filter FIXED-V70 vlan 70
!
errdisable recovery cause arp-inspection
errdisable recovery interval 300
!
interface GigabitEthernet0/0
 description NOT USED
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description CAM-049 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/2
 description CAM-050 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/3
 description CAM-051 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/4
 description CAM-052 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/5
 description CAM-053 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/6
 description CAM-054 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/7
 description CAM-055 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/8
 description CAM-056 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/9
 description CAM-057 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/10
 description CAM-058 PTZ
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/11
 description CAM-059
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/12
 description CAM-060
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/13
 description CAM-061
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/14
 description CAM-062
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/15
 description CAM-063
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/16
 description CAM-064
 switchport access vlan 50
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/17
 description AP-NORTHR-01
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/18
 description AP-NORTHR-02
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/19
 description AP-NORTHR-03
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/20
 description AP-NORTHR-04
 switchport mode trunk
 switchport trunk native vlan 60
 switchport trunk allowed vlan 60,62,64
 switchport nonegotiate
 speed auto
 duplex auto
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/21
 description OFFICE X4179
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/22
 description OFFICE X4180
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/23
 description DESK X4181
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/24
 description DESK X4182
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/25
 description CUBE X4183
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/26
 description OFFICE X4184
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/27
 description SUPV X4185
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/28
 description CUBE X4186
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/29
 description DESK X4187
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/30
 description RAIL OFFICE PC 1
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/31
 description RAIL OFFICE PC 2
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/32
 description BADGE CTLR RAIL
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/33
 description UPS NMC
 switchport access vlan 90
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/34
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/35
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/36
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/37
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/38
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/39
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/40
 description TRAILER PHONE
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 30
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 no shutdown
!
interface GigabitEthernet1/0/41
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/42
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/43
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/44
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/45
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/46
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/47
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface GigabitEthernet1/0/48
 description SPARE
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 speed auto
 duplex auto
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 shutdown
!
interface TenGigabitEthernet1/1/1
 description U15 TO HOU-ADM-CR1 Twe1/0/8 VIA SM-07/3 SM-01/13
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/2
 description U16 TO HOU-TS2-CR2 Twe1/0/8 VIA SM-07/5
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 20,30,50,60,62,64,70,90
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
 no shutdown
!
interface TenGigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 998
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface TenGigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 998
 switchport mode access

… (the rest is in the original file)
```

## NET-26-001\_Build\_Schedule.xlsx

[Open the file](output/NET-26-001_Build_Schedule.xlsx) · Excel workbook, 118 KB

**Sheet: Start here**

| Core and closet switch replacement: build schedule |   |
|---|---|
| Carpenters Bayou Tubular Services, LP. Sheldon Road site, Houston, TX 77049 |   |
| Document | NET-26-001 build schedule, revision 0, 23 February 2026 |
| Goes with | Ten configuration files, drawings NET-26-001-01 to -05, cover memo |
| Standard | CBTS-IT-STD-07 Rev C, with 13 departures (sheet Departures) |
| Sheet | What it is for |
| Links | The 18 links: ports, optics, strands, loss, margin |
| Fiber path | Brazos Point works from this one. Every patch in order, pass-through panels included |
| Strand map | Every strand on site: ours, the old core, fire alarm, spare, bad |
| Copper ports | All 360 copper ports, old to new |
| Core and uplink ports | Every fiber-side port, used or shut |
| Addresses | Gateways, devices, VLANs |
| Fixed devices | Everything with a fixed address |
| PoE | Power drawn, power reserved, supplies |
| Equipment | Serial to hostname, optics count, jumpers |
| To buy | What we are short, priced |
| Departures | Each departure in the form STD-07 section 10 asks for |
| Load and check | Tokens, loading steps, tests |
| If something fails | Which buildings stay up |
| Word | Meaning |
| CR1, CR2 | HOU-ADM-CR1 in the Admin MDF and HOU-TS2-CR2 in the Shop 2 data room |
| ADM TS1 TS2 INS QAL MNT GTH YRD | The eight closets. Switch name is HOU-xxx-AS1 |
| SM-01/9-10 | Cable SM-01, strands 9 and 10 |
| Twe, Te, Gi, Hu | TwentyFiveGigE, TenGigabitEthernet, GigabitEthernet, HundredGigE. The files use the full word |
| Assumed | Because the folder does not say |
| Optic figures | Reach, power budget and compatibility are the published figures for these parts. No data sheet was in the folder. |
| Grade of MM-02 | Treated as true OM1 (200 MHz km at 850 nm, 275 m for SX), as the test report says. The old 1 Gb/s SX link on the same cable shows no errors. The old SX link to the Gatehouse, 312 m, shows 81,946, which is why it changes optic. |
| Free addresses | 10.20.5.5, 10.20.5.6, 10.20.40.251 and .252, 10.20.45.251 and .252, 10.20.50.2 and .252, 10.20.70.3 and .126, and .2 and .3 in VLANs 10, 20, 30, 60 and 62 are in neither the walk nor the old core ARP table. DHCP scopes were not in the folder: check they leave .2 and .3 out. |
| Three devices not on the walk | Bucking unit 2, CAM-022 and CAM-038 are in the census and the ARP table only. Treated as fixed addresses. |
| Idle days | Counted at the January census. CONF B FLOOR BOX (88 days) and SUPV LAPTOP JACK (61 days) were under 90 then, so they stay live. |
| Old closet switches | Stay racked, powered and on their fiber to 13 April. There is rack space, outlets and patch-lead length for both sets side by side. |
| Distance in the MDF and data room | The 3 m direct attach cables and 3 m mode-conditioning cords reach. Admin switch and CR1 in or beside rack 1. |
| Virtual server hosts | Second network ports have no address of their own in the ARP table. If a host uses a private address to move servers, add it to FIXED-V10 on HOU-ADM-AS1. |
| Phones and PCs | Every VLAN 20 and 30 device not on the walk gets its address by DHCP. |

**Sheet: Links**

| Uplinks and inter-core links, end to end |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per link. Strand-by-strand patching is on the next sheet. Optic reach and loss limits are the manufacturer and IEEE 802.3 published figures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Link | From device | Port | Optic | To device | Port | Optic | Speed | Fiber | Path: panel cable/strand | Length, m | Optic reach, m | Loss A or single, dB | Loss B, dB | Worst loss, dB | Loss limit, dB |
| IC1 | HOU-ADM-CR1 | Twe1/0/23 | SFP-10G-LR-S | HOU-TS2-CR2 | Twe1/0/23 | SFP-10G-LR-S | 10G | SM OS2 | ADM SM-01/9-10 &gt; TS2 | 640 | 10000 | 1.07 | 1.05 | 1.07 | 6.2 |
| IC2 | HOU-ADM-CR1 | Twe1/0/24 | SFP-10G-LR-S | HOU-TS2-CR2 | Twe1/0/24 | SFP-10G-LR-S | 10G | SM OS2 | ADM SM-04/5-6 &gt; MNT SM-05/3-4 &gt; TS2 | 890 | 10000 | 1.91 | 1.96 | 1.96 | 6.2 |
| U01 | HOU-ADM-CR1 | Twe1/0/1 | SFP-H10GB-CU3M | HOU-ADM-AS1 | Te1/1/1 | SFP-H10GB-CU3M | 10G | Copper | 3 m direct attach, same room | 3 | 3 |   |   |   |   |
| U02 | HOU-TS2-CR2 | Twe1/0/1 | SFP-10G-LR-S | HOU-ADM-AS1 | Te2/1/1 | SFP-10G-LR-S | 10G | SM OS2 | TS2 SM-03/5-6 &gt; INS SM-02/5-6 &gt; ADM | 880 | 10000 | 2 | 1.82 | 2 | 6.2 |
| U03 | HOU-ADM-CR1 | Twe1/0/2 | SFP-10G-BX10D-I | HOU-TS1-AS1 | Te1/1/1 | SFP-10G-BX10U-I | 10G | SM OS2 | ADM SM-01/14 &gt; TS2 SM-06/5 &gt; TS1 | 930 | 10000 | 1.78 |   | 1.78 | 6.2 |
| U04 | HOU-TS2-CR2 | Twe1/0/2 | SFP-10G-LR-S | HOU-TS1-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | SM OS2 | TS2 SM-06/3-4 &gt; TS1 | 290 | 10000 | 0.91 | 1.03 | 1.03 | 6.2 |
| U05 | HOU-ADM-CR1 | Twe1/0/3 | SFP-10G-LR-S | HOU-TS2-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | SM OS2 | ADM SM-01/11-12 &gt; TS2 | 640 | 10000 | 1.2 | 1.15 | 1.2 | 6.2 |
| U06 | HOU-TS2-CR2 | Twe1/0/3 | SFP-H10GB-CU3M | HOU-TS2-AS1 | Te1/1/2 | SFP-H10GB-CU3M | 10G | Copper | 3 m direct attach, same room | 3 | 3 |   |   |   |   |
| U07 | HOU-ADM-CR1 | Twe1/0/4 | SFP-10G-LR-S | HOU-INS-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | SM OS2 | ADM SM-02/3-4 &gt; INS | 525 | 10000 | 0.82 | 1.08 | 1.08 | 6.2 |
| U08 | HOU-TS2-CR2 | Twe1/0/4 | SFP-10G-LR-S | HOU-INS-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | SM OS2 | TS2 SM-03/3-4 &gt; INS | 355 | 10000 | 0.77 | 0.79 | 0.79 | 6.2 |
| U09 | HOU-ADM-CR1 | Twe1/0/5 | GLC-SX-MMD | HOU-QAL-AS1 | Te1/1/1 | GLC-SX-MMD | 1G | MM 62.5/125 OM1 | ADM MM-02/3-4 &gt; QAL | 238 | 275 | 1.56 | 1.57 | 1.57 | 2.6 |
| U10 | HOU-TS2-CR2 | Twe1/0/5 | SFP-10G-SR-S | HOU-QAL-AS1 | Te1/1/2 | SFP-10G-SR-S | 10G | MM 50/125 OM3 | TS2 MM-03/1-2 &gt; QAL | 262 | 300 | 1.31 | 1.46 | 1.46 | 2.6 |
| U11 | HOU-ADM-CR1 | Twe1/0/6 | SFP-10G-LR-S | HOU-MNT-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | SM OS2 | ADM SM-04/3-4 &gt; MNT | 470 | 10000 | 0.79 | 0.92 | 0.92 | 6.2 |
| U12 | HOU-TS2-CR2 | Twe1/0/6 | SFP-10G-LR-S | HOU-MNT-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | SM OS2 | TS2 SM-05/1-2 &gt; MNT | 420 | 10000 | 0.77 | 0.8 | 0.8 | 6.2 |
| U13 | HOU-ADM-CR1 | Twe1/0/7 | GLC-LH-SMD | HOU-GTH-AS1 | Te1/1/1 | GLC-LH-SMD | 1G | MM 62.5/125 OM1 | ADM MM-01/3-4 &gt; GTH | 312 | 550 | 1.09 | 1.08 | 1.09 | 2.35 |
| U14 | HOU-ADM-AS1 | Te2/1/2 | GLC-LH-SMD | HOU-GTH-AS1 | Te1/1/2 | GLC-LH-SMD | 1G | MM 62.5/125 OM1 | ADM MM-01/5-6 &gt; GTH | 312 | 550 | 1.09 | 0.87 | 1.09 | 2.35 |
| U15 | HOU-ADM-CR1 | Twe1/0/8 | SFP-10G-BX10D-I | HOU-YRD-AS1 | Te1/1/1 | SFP-10G-BX10U-I | 10G | SM OS2 | ADM SM-01/13 &gt; TS2 SM-07/3 &gt; YRD | 2520 | 10000 | 2.68 |   | 2.68 | 6.2 |
| U16 | HOU-TS2-CR2 | Twe1/0/8 | SFP-10G-BX10D-I | HOU-YRD-AS1 | Te1/1/2 | SFP-10G-BX10U-I | 10G | SM OS2 | TS2 SM-07/5 &gt; YRD | 1880 | 10000 | 4.1 |   | 4.1 | 6.2 |
| Loss limit. Single-mode: the optic power budget, 6.2 dB for SFP-10G-LR-S and the BX10 pair. STD-07 3.4 wants at least 1.5 dB left. Multimode: the loss the link type allows at its reach (SR on OM3 2.6 dB, SX on OM1 2.6 dB, LX on OM1 2.35 dB). Penalties are already inside those limits, so any … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| BX10 optics transmit at 1270 and 1330 nm; the cables were tested at 1310 nm. Allow about 0.1 dB more on the yard runs. U16 still keeps about 2.0 dB. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| IC1 and IC2 share no duct bank, manhole or pole line: IC1 is in duct bank A (MH-3, MH-4, MH-5), IC2 in duct bank B (MH-1, MH-2). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Forwarding or Standby is the normal state with everything healthy. IC1 and IC2 work as one link, Port-channel 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MM-04, Admin to Shop 2, has 12 good strands but is not used: 655 m of OM1 is past the reach of every optic here (550 m at most). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fiber path**

| Fiber path, step by step |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Patch in step order, strand for strand. "A" carries light from the first device to the second, "B" carries it back. "Single" links use one strand for both directions. Loss in dB, one-jumper reference, both panel connections included. |   |   |   |   |   |   |   |   |   |
| Link | Step | Action | Fiber | From | To | Cable or cord | 1310 or 850 nm loss | 1550 or 1300 nm loss | Loss used |
| IC1 | 1 | Patch | A | HOU-ADM-CR1 Twe1/0/23 transmit, optic SFP-10G-LR-S | Admin MDF rack 1, SM-01 strand 9 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC1 | 1 | Patch | B | HOU-ADM-CR1 Twe1/0/23 receive, optic SFP-10G-LR-S | Admin MDF rack 1, SM-01 strand 10 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC1 | 2 | Cable | A | Admin MDF rack 1, SM-01 strand 9 | Shop 2 data room rack 1, SM-01 strand 9 | SM-01, 640 m | 1.07 | 0.98 | 1.07 |
| IC1 | 2 | Cable | B | Admin MDF rack 1, SM-01 strand 10 | Shop 2 data room rack 1, SM-01 strand 10 | SM-01, 640 m | 1.05 | 0.81 | 1.05 |
| IC1 | 3 | Patch | A | Shop 2 data room rack 1, SM-01 strand 9 | HOU-TS2-CR2 Twe1/0/23 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC1 | 3 | Patch | B | Shop 2 data room rack 1, SM-01 strand 10 | HOU-TS2-CR2 Twe1/0/23 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 1 | Patch | A | HOU-ADM-CR1 Twe1/0/24 transmit, optic SFP-10G-LR-S | Admin MDF rack 1, SM-04 strand 5 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 1 | Patch | B | HOU-ADM-CR1 Twe1/0/24 receive, optic SFP-10G-LR-S | Admin MDF rack 1, SM-04 strand 6 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 2 | Cable | A | Admin MDF rack 1, SM-04 strand 5 | Maintenance and Stores wall cabinet, SM-04 strand 5 | SM-04, 470 m | 1.13 | 0.86 | 1.13 |
| IC2 | 2 | Cable | B | Admin MDF rack 1, SM-04 strand 6 | Maintenance and Stores wall cabinet, SM-04 strand 6 | SM-04, 470 m | 0.97 | 0.84 | 0.97 |
| IC2 | 3 | Patch through | A | Maintenance and Stores wall cabinet, SM-04 strand 5 | Maintenance and Stores wall cabinet, SM-05 strand 3 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 3 | Patch through | B | Maintenance and Stores wall cabinet, SM-04 strand 6 | Maintenance and Stores wall cabinet, SM-05 strand 4 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 4 | Cable | A | Maintenance and Stores wall cabinet, SM-05 strand 3 | Shop 2 data room rack 1, SM-05 strand 3 | SM-05, 420 m | 0.78 | 0.9 | 0.78 |
| IC2 | 4 | Cable | B | Maintenance and Stores wall cabinet, SM-05 strand 4 | Shop 2 data room rack 1, SM-05 strand 4 | SM-05, 420 m | 0.99 | 0.69 | 0.99 |
| IC2 | 5 | Patch | A | Shop 2 data room rack 1, SM-05 strand 3 | HOU-TS2-CR2 Twe1/0/24 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| IC2 | 5 | Patch | B | Shop 2 data room rack 1, SM-05 strand 4 | HOU-TS2-CR2 Twe1/0/24 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U01 | 1 | Plug | Copper | HOU-ADM-CR1 Twe1/0/1 | HOU-ADM-AS1 Te1/1/1 | SFP-H10GB-CU3M direct attach cable, 3 m |   |   |   |
| U02 | 1 | Patch | A | HOU-TS2-CR2 Twe1/0/1 transmit, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-03 strand 5 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U02 | 1 | Patch | B | HOU-TS2-CR2 Twe1/0/1 receive, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-03 strand 6 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U02 | 2 | Cable | A | Shop 2 data room rack 1, SM-03 strand 5 | Inspection wall cabinet, SM-03 strand 5 | SM-03, 355 m | 0.88 | 0.89 | 0.88 |
| U02 | 2 | Cable | B | Shop 2 data room rack 1, SM-03 strand 6 | Inspection wall cabinet, SM-03 strand 6 | SM-03, 355 m | 0.77 | 0.76 | 0.77 |
| U02 | 3 | Patch through | A | Inspection wall cabinet, SM-03 strand 5 | Inspection wall cabinet, SM-02 strand 5 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U02 | 3 | Patch through | B | Inspection wall cabinet, SM-03 strand 6 | Inspection wall cabinet, SM-02 strand 6 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U02 | 4 | Cable | A | Inspection wall cabinet, SM-02 strand 5 | Admin MDF rack 1, SM-02 strand 5 | SM-02, 525 m | 1.12 | 0.76 | 1.12 |
| U02 | 4 | Cable | B | Inspection wall cabinet, SM-02 strand 6 | Admin MDF rack 1, SM-02 strand 6 | SM-02, 525 m | 1.05 | 0.84 | 1.05 |
| U02 | 5 | Patch | A | Admin MDF rack 1, SM-02 strand 5 | HOU-ADM-AS1 Te2/1/1 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U02 | 5 | Patch | B | Admin MDF rack 1, SM-02 strand 6 | HOU-ADM-AS1 Te2/1/1 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U03 | 1 | Patch | Single | HOU-ADM-CR1 Twe1/0/2, optic SFP-10G-BX10D-I | Admin MDF rack 1, SM-01 strand 14 | OS2 single-mode jumper, simplex, LC to LC |   |   |   |
| U03 | 2 | Cable | Single | Admin MDF rack 1, SM-01 strand 14 | Shop 2 data room rack 1, SM-01 strand 14 | SM-01, 640 m | 0.96 | 0.94 | 0.96 |
| U03 | 3 | Patch through | Single | Shop 2 data room rack 1, SM-01 strand 14 | Shop 2 data room rack 1, SM-06 strand 5 | OS2 single-mode jumper, simplex, LC to LC |   |   |   |
| U03 | 4 | Cable | Single | Shop 2 data room rack 1, SM-06 strand 5 | Threading Shop 1 wall cabinet, SM-06 strand 5 | SM-06, 290 m | 0.82 | 0.72 | 0.82 |
| U03 | 5 | Patch | Single | Threading Shop 1 wall cabinet, SM-06 strand 5 | HOU-TS1-AS1 Te1/1/1, optic SFP-10G-BX10U-I | OS2 single-mode jumper, simplex, LC to LC |   |   |   |
| U04 | 1 | Patch | A | HOU-TS2-CR2 Twe1/0/2 transmit, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-06 strand 3 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U04 | 1 | Patch | B | HOU-TS2-CR2 Twe1/0/2 receive, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-06 strand 4 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U04 | 2 | Cable | A | Shop 2 data room rack 1, SM-06 strand 3 | Threading Shop 1 wall cabinet, SM-06 strand 3 | SM-06, 290 m | 0.91 | 0.91 | 0.91 |
| U04 | 2 | Cable | B | Shop 2 data room rack 1, SM-06 strand 4 | Threading Shop 1 wall cabinet, SM-06 strand 4 | SM-06, 290 m | 1.03 | 0.82 | 1.03 |
| U04 | 3 | Patch | A | Threading Shop 1 wall cabinet, SM-06 strand 3 | HOU-TS1-AS1 Te1/1/2 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U04 | 3 | Patch | B | Threading Shop 1 wall cabinet, SM-06 strand 4 | HOU-TS1-AS1 Te1/1/2 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U05 | 1 | Patch | A | HOU-ADM-CR1 Twe1/0/3 transmit, optic SFP-10G-LR-S | Admin MDF rack 1, SM-01 strand 11 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U05 | 1 | Patch | B | HOU-ADM-CR1 Twe1/0/3 receive, optic SFP-10G-LR-S | Admin MDF rack 1, SM-01 strand 12 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U05 | 2 | Cable | A | Admin MDF rack 1, SM-01 strand 11 | Shop 2 data room rack 1, SM-01 strand 11 | SM-01, 640 m | 1.2 | 0.7 | 1.2 |
| U05 | 2 | Cable | B | Admin MDF rack 1, SM-01 strand 12 | Shop 2 data room rack 1, SM-01 strand 12 | SM-01, 640 m | 1.15 | 0.78 | 1.15 |
| U05 | 3 | Patch | A | Shop 2 data room rack 1, SM-01 strand 11 | HOU-TS2-AS1 Te1/1/1 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U05 | 3 | Patch | B | Shop 2 data room rack 1, SM-01 strand 12 | HOU-TS2-AS1 Te1/1/1 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U06 | 1 | Plug | Copper | HOU-TS2-CR2 Twe1/0/3 | HOU-TS2-AS1 Te1/1/2 | SFP-H10GB-CU3M direct attach cable, 3 m |   |   |   |
| U07 | 1 | Patch | A | HOU-ADM-CR1 Twe1/0/4 transmit, optic SFP-10G-LR-S | Admin MDF rack 1, SM-02 strand 3 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U07 | 1 | Patch | B | HOU-ADM-CR1 Twe1/0/4 receive, optic SFP-10G-LR-S | Admin MDF rack 1, SM-02 strand 4 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U07 | 2 | Cable | A | Admin MDF rack 1, SM-02 strand 3 | Inspection wall cabinet, SM-02 strand 3 | SM-02, 525 m | 0.82 | 0.87 | 0.82 |
| U07 | 2 | Cable | B | Admin MDF rack 1, SM-02 strand 4 | Inspection wall cabinet, SM-02 strand 4 | SM-02, 525 m | 1.08 | 0.84 | 1.08 |
| U07 | 3 | Patch | A | Inspection wall cabinet, SM-02 strand 3 | HOU-INS-AS1 Te1/1/1 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U07 | 3 | Patch | B | Inspection wall cabinet, SM-02 strand 4 | HOU-INS-AS1 Te1/1/1 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U08 | 1 | Patch | A | HOU-TS2-CR2 Twe1/0/4 transmit, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-03 strand 3 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U08 | 1 | Patch | B | HOU-TS2-CR2 Twe1/0/4 receive, optic SFP-10G-LR-S | Shop 2 data room rack 1, SM-03 strand 4 | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U08 | 2 | Cable | A | Shop 2 data room rack 1, SM-03 strand 3 | Inspection wall cabinet, SM-03 strand 3 | SM-03, 355 m | 0.77 | 0.86 | 0.77 |
| U08 | 2 | Cable | B | Shop 2 data room rack 1, SM-03 strand 4 | Inspection wall cabinet, SM-03 strand 4 | SM-03, 355 m | 0.79 | 0.7 | 0.79 |
| U08 | 3 | Patch | A | Inspection wall cabinet, SM-03 strand 3 | HOU-INS-AS1 Te1/1/2 receive, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |
| U08 | 3 | Patch | B | Inspection wall cabinet, SM-03 strand 4 | HOU-INS-AS1 Te1/1/2 transmit, optic SFP-10G-LR-S | OS2 single-mode jumper, duplex, LC to LC |   |   |   |

… (44 more rows in the original file)

**Sheet: Strand map**

| Every strand, every panel |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| All 126 strands and what each one is for from 2 March. Do not move anything marked STAYS or DO NOT TOUCH. |   |   |   |   |   |   |   |   |
| Cable | Strand | Panel, first end | Panel, second end | Short wave loss, dB | Long wave loss, dB | Test result | Use from 2 March | Detail |
| SM-01 | 1 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.96 | 0.74 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/1 to HOU-TS2-SW01 |
| SM-01 | 2 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.08 | 0.71 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/1 to HOU-TS2-SW01 |
| SM-01 | 3 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.04 | 0.8 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/2 to HOU-TS1-SW01 (patched at TS2 to SM-06 1/2) |
| SM-01 | 4 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.86 | 0.84 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/2 to HOU-TS1-SW01 (patched at TS2 to SM-06 1/2) |
| SM-01 | 5 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.86 | 0.82 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/6 to HOU-YRD-SW01 (patched at TS2 to SM-07 1/2) |
| SM-01 | 6 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.87 | 0.72 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/6 to HOU-YRD-SW01 (patched at TS2 to SM-07 1/2) |
| SM-01 | 7 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1 | 0.94 | PASS | DO NOT TOUCH | Fire alarm, FACP-1 to FACP-3 |
| SM-01 | 8 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.89 | 0.76 | PASS | DO NOT TOUCH | Fire alarm, FACP-1 to FACP-3 |
| SM-01 | 9 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.07 | 0.98 | PASS | NEW NETWORK IC1 | HOU-ADM-CR1 Twe1/0/23 to HOU-TS2-CR2 Twe1/0/23 |
| SM-01 | 10 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.05 | 0.81 | PASS | NEW NETWORK IC1 | HOU-ADM-CR1 Twe1/0/23 to HOU-TS2-CR2 Twe1/0/23 |
| SM-01 | 11 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.2 | 0.7 | PASS | NEW NETWORK U05 | HOU-ADM-CR1 Twe1/0/3 to HOU-TS2-AS1 Te1/1/1 |
| SM-01 | 12 | Admin MDF rack 1 | Shop 2 data room rack 1 | 1.15 | 0.78 | PASS | NEW NETWORK U05 | HOU-ADM-CR1 Twe1/0/3 to HOU-TS2-AS1 Te1/1/1 |
| SM-01 | 13 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.9 | 0.73 | PASS | NEW NETWORK U15 | HOU-ADM-CR1 Twe1/0/8 to HOU-YRD-AS1 Te1/1/1 |
| SM-01 | 14 | Admin MDF rack 1 | Shop 2 data room rack 1 | 0.96 | 0.94 | PASS | NEW NETWORK U03 | HOU-ADM-CR1 Twe1/0/2 to HOU-TS1-AS1 Te1/1/1 |
| SM-01 | 15 | Admin MDF rack 1 | Shop 2 data room rack 1 | 7.5 | 8.83 | FAIL | Not usable | High loss, re-splice needed |
| SM-01 | 16 | Admin MDF rack 1 | Shop 2 data room rack 1 | 7.6 | 8.18 | FAIL | Not usable | High loss, re-splice needed |
| SM-01 | 17 | Admin MDF rack 1 | Shop 2 data room rack 1 | 7.7 | 9.08 | FAIL | Not usable | High loss, re-splice needed |
| SM-01 | 18 | Admin MDF rack 1 | Shop 2 data room rack 1 | 7.8 | 9.06 | FAIL | Not usable | High loss, re-splice needed |
| SM-01 | 19 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 20 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 21 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 22 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 23 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-01 | 24 | Admin MDF rack 1 | Shop 2 data room rack 1 |   |   | FAIL | Not usable | Open at 312 m (tube 4, Sept 2023 dig-in) |
| SM-02 | 1 | Admin MDF rack 1 | Inspection wall cabinet | 0.95 | 0.89 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/3 to HOU-INS-SW01 |
| SM-02 | 2 | Admin MDF rack 1 | Inspection wall cabinet | 0.86 | 0.81 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/3 to HOU-INS-SW01 |
| SM-02 | 3 | Admin MDF rack 1 | Inspection wall cabinet | 0.82 | 0.87 | PASS | NEW NETWORK U07 | HOU-ADM-CR1 Twe1/0/4 to HOU-INS-AS1 Te1/1/1 |
| SM-02 | 4 | Admin MDF rack 1 | Inspection wall cabinet | 1.08 | 0.84 | PASS | NEW NETWORK U07 | HOU-ADM-CR1 Twe1/0/4 to HOU-INS-AS1 Te1/1/1 |
| SM-02 | 5 | Admin MDF rack 1 | Inspection wall cabinet | 1.12 | 0.76 | PASS | NEW NETWORK U02 | HOU-TS2-CR2 Twe1/0/1 to HOU-ADM-AS1 Te2/1/1 |
| SM-02 | 6 | Admin MDF rack 1 | Inspection wall cabinet | 1.05 | 0.84 | PASS | NEW NETWORK U02 | HOU-TS2-CR2 Twe1/0/1 to HOU-ADM-AS1 Te2/1/1 |
| SM-02 | 7 | Admin MDF rack 1 | Inspection wall cabinet | 1.01 | 0.8 | PASS | DO NOT TOUCH | Hydrotest Modbus converter pair |
| SM-02 | 8 | Admin MDF rack 1 | Inspection wall cabinet | 1.11 | 0.95 | PASS | DO NOT TOUCH | Hydrotest Modbus converter pair |
| SM-02 | 9 | Admin MDF rack 1 | Inspection wall cabinet | 0.97 | 0.86 | PASS | DO NOT TOUCH | Badge system panel loop |
| SM-02 | 10 | Admin MDF rack 1 | Inspection wall cabinet | 0.83 | 0.88 | PASS | DO NOT TOUCH | Badge system panel loop |
| SM-02 | 11 | Admin MDF rack 1 | Inspection wall cabinet | 8.1 | 9.67 | FAIL | Not usable | High loss, re-splice needed |
| SM-02 | 12 | Admin MDF rack 1 | Inspection wall cabinet | 8.2 | 9.57 | FAIL | Not usable | High loss, re-splice needed |
| SM-03 | 1 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.75 | 0.77 | PASS | DO NOT TOUCH | Hydrotest Modbus converter pair |
| SM-03 | 2 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.8 | 0.66 | PASS | DO NOT TOUCH | Hydrotest Modbus converter pair |
| SM-03 | 3 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.77 | 0.86 | PASS | NEW NETWORK U08 | HOU-TS2-CR2 Twe1/0/4 to HOU-INS-AS1 Te1/1/2 |
| SM-03 | 4 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.79 | 0.7 | PASS | NEW NETWORK U08 | HOU-TS2-CR2 Twe1/0/4 to HOU-INS-AS1 Te1/1/2 |
| SM-03 | 5 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.88 | 0.89 | PASS | NEW NETWORK U02 | HOU-TS2-CR2 Twe1/0/1 to HOU-ADM-AS1 Te2/1/1 |
| SM-03 | 6 | Inspection wall cabinet | Shop 2 data room rack 1 | 0.77 | 0.76 | PASS | NEW NETWORK U02 | HOU-TS2-CR2 Twe1/0/1 to HOU-ADM-AS1 Te2/1/1 |
| SM-03 | 7 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-03 | 8 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-03 | 9 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-03 | 10 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-03 | 11 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-03 | 12 | Inspection wall cabinet | Shop 2 data room rack 1 |   |   | NOT TERM | Not usable | Not terminated, coiled in tray |
| SM-04 | 1 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 0.87 | 0.8 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/5 to HOU-MNT-SW01 |
| SM-04 | 2 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 1 | 0.73 | PASS | STAYS: OLD CORE, to 13 April | HOU-CORE1 Gi2/5 to HOU-MNT-SW01 |
| SM-04 | 3 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 0.79 | 0.78 | PASS | NEW NETWORK U11 | HOU-ADM-CR1 Twe1/0/6 to HOU-MNT-AS1 Te1/1/1 |
| SM-04 | 4 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 0.92 | 0.82 | PASS | NEW NETWORK U11 | HOU-ADM-CR1 Twe1/0/6 to HOU-MNT-AS1 Te1/1/1 |
| SM-04 | 5 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 1.13 | 0.86 | PASS | NEW NETWORK IC2 | HOU-ADM-CR1 Twe1/0/24 to HOU-TS2-CR2 Twe1/0/24 |
| SM-04 | 6 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 0.97 | 0.84 | PASS | NEW NETWORK IC2 | HOU-ADM-CR1 Twe1/0/24 to HOU-TS2-CR2 Twe1/0/24 |
| SM-04 | 7 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 1.03 | 0.67 | PASS | DO NOT TOUCH | Fire alarm, FACP-1 to FACP-2 |
| SM-04 | 8 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 1.11 | 0.89 | PASS | DO NOT TOUCH | Fire alarm, FACP-1 to FACP-2 |
| SM-04 | 9 | Admin MDF rack 1 | Maintenance and Stores wall cabinet | 6.9 | 7.91 | FAIL | Not usable | High loss, re-splice needed |

… (69 more rows in the original file)

**Sheet: Copper ports**

| Every copper port, old to new |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Old port 17 is new port 17. At Admin, old slot 3 is stack member 1 and old slot 4 is member 2. Census of 29 January 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet | Old switch | Old port | New switch | New port | Member | Description | Link at census | Idle days | State 14 March | Mode | VLAN | Voice VLAN | Speed | Duplex | Port security limit |
| ADM | HOU-CORE1 | Gi3/1 | HOU-ADM-AS1 | Gi1/0/1 | 1 | FRONT DESK X4101 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/2 | HOU-ADM-AS1 | Gi1/0/2 | 1 | AR X4102 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/3 | HOU-ADM-AS1 | Gi1/0/3 | 1 | AR X4103 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/4 | HOU-ADM-AS1 | Gi1/0/4 | 1 | AP X4104 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/5 | HOU-ADM-AS1 | Gi1/0/5 | 1 | PAYROLL X4105 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/6 | HOU-ADM-AS1 | Gi1/0/6 | 1 | HR X4106 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/7 | HOU-ADM-AS1 | Gi1/0/7 | 1 | HR X4107 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/8 | HOU-ADM-AS1 | Gi1/0/8 | 1 | CONTROLLER X4108 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/9 | HOU-ADM-AS1 | Gi1/0/9 | 1 | BUYER X4109 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/10 | HOU-ADM-AS1 | Gi1/0/10 | 1 | BUYER X4110 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/11 | HOU-ADM-AS1 | Gi1/0/11 | 1 | IT X4111 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/12 | HOU-ADM-AS1 | Gi1/0/12 | 1 | IT X4112 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/13 | HOU-ADM-AS1 | Gi1/0/13 | 1 | CONF A X4113 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/14 | HOU-ADM-AS1 | Gi1/0/14 | 1 | SALES X4114 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/15 | HOU-ADM-AS1 | Gi1/0/15 | 1 | SALES X4115 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/16 | HOU-ADM-AS1 | Gi1/0/16 | 1 | SALES X4116 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/17 | HOU-ADM-AS1 | Gi1/0/17 | 1 | INSIDE SALES X4117 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/18 | HOU-ADM-AS1 | Gi1/0/18 | 1 | INSIDE SALES X4118 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/19 | HOU-ADM-AS1 | Gi1/0/19 | 1 | TRAFFIC X4119 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/20 | HOU-ADM-AS1 | Gi1/0/20 | 1 | TRAFFIC X4120 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/21 | HOU-ADM-AS1 | Gi1/0/21 | 1 | VP OPS X4121 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/22 | HOU-ADM-AS1 | Gi1/0/22 | 1 | PRESIDENT X4122 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/23 | HOU-ADM-AS1 | Gi1/0/23 | 1 | EA X4123 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/24 | HOU-ADM-AS1 | Gi1/0/24 | 1 | SAFETY X4124 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/25 | HOU-ADM-AS1 | Gi1/0/25 | 1 | AP-ADMIN-01 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/26 | HOU-ADM-AS1 | Gi1/0/26 | 1 | AP-ADMIN-02 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/27 | HOU-ADM-AS1 | Gi1/0/27 | 1 | AP-ADMIN-03 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/28 | HOU-ADM-AS1 | Gi1/0/28 | 1 | AP-ADMIN-04 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/29 | HOU-ADM-AS1 | Gi1/0/29 | 1 | AP-ADMIN-05 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/30 | HOU-ADM-AS1 | Gi1/0/30 | 1 | AP-ADMIN-06 | connected | 0 | LIVE | Trunk | 60 native, 62, 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/31 | HOU-ADM-AS1 | Gi1/0/31 | 1 | IT BENCH 1 | connected | 0 | LIVE | Access | 20 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/32 | HOU-ADM-AS1 | Gi1/0/32 | 1 | IT BENCH 2 | connected | 0 | LIVE | Access | 20 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/33 | HOU-ADM-AS1 | Gi1/0/33 | 1 | IT BENCH 3 | connected | 0 | LIVE | Access | 20 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/34 | HOU-ADM-AS1 | Gi1/0/34 | 1 | IT BENCH 4 | connected | 0 | LIVE | Access | 20 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/35 | HOU-ADM-AS1 | Gi1/0/35 | 1 | IT BENCH 5 | connected | 0 | LIVE | Access | 20 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/36 | HOU-ADM-AS1 | Gi1/0/36 | 1 | OLD FAX ATA | notconnect | never | SHUT | Access | 998 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/37 | HOU-ADM-AS1 | Gi1/0/37 | 1 | HOUESX1-NIC1 | connected | 0 | LIVE | Access | 10 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/38 | HOU-ADM-AS1 | Gi1/0/38 | 1 | HOUESX1-NIC2 | connected | 0 | LIVE | Access | 10 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/39 | HOU-ADM-AS1 | Gi1/0/39 | 1 | HOUESX2-NIC1 | connected | 0 | LIVE | Access | 10 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/40 | HOU-ADM-AS1 | Gi1/0/40 | 1 | HOUESX2-NIC2 | connected | 0 | LIVE | Access | 10 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/41 | HOU-ADM-AS1 | Gi1/0/41 | 1 | HOUDC01 | connected | 0 | LIVE | Access | 10 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/42 | HOU-ADM-AS1 | Gi1/0/42 | 1 | HOUDC02 | connected | 0 | LIVE | Access | 10 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/43 | HOU-ADM-AS1 | Gi1/0/43 | 1 | HOUDNC01 | connected | 0 | LIVE | Access | 10 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/44 | HOU-ADM-AS1 | Gi1/0/44 | 1 | NVR-01 | connected | 0 | LIVE | Access | 50 |   | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi3/45 | HOU-ADM-AS1 | Gi1/0/45 | 1 | FW-A INSIDE | connected | 0 | LIVE | Access | 5 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/46 | HOU-ADM-AS1 | Gi1/0/46 | 1 | FW-B INSIDE | connected | 0 | LIVE | Access | 5 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/47 | HOU-ADM-AS1 | Gi1/0/47 | 1 | FW-A GUEST | connected | 0 | LIVE | Access | 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi3/48 | HOU-ADM-AS1 | Gi1/0/48 | 1 | FW-B GUEST | connected | 0 | LIVE | Access | 64 |   | auto | auto | Off |
| ADM | HOU-CORE1 | Gi4/1 | HOU-ADM-AS1 | Gi2/0/1 | 2 | CUBE X4125 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/2 | HOU-ADM-AS1 | Gi2/0/2 | 2 | DESK X4126 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/3 | HOU-ADM-AS1 | Gi2/0/3 | 2 | SUPV X4127 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/4 | HOU-ADM-AS1 | Gi2/0/4 | 2 | OFFICE X4128 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/5 | HOU-ADM-AS1 | Gi2/0/5 | 2 | SUPV X4129 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/6 | HOU-ADM-AS1 | Gi2/0/6 | 2 | CUBE X4130 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/7 | HOU-ADM-AS1 | Gi2/0/7 | 2 | DESK X4131 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/8 | HOU-ADM-AS1 | Gi2/0/8 | 2 | SUPV X4132 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |
| ADM | HOU-CORE1 | Gi4/9 | HOU-ADM-AS1 | Gi2/0/9 | 2 | OFFICE X4133 | connected | 0 | LIVE | Access | 20 | 30 | auto | auto | 3 |

… (303 more rows and more columns in the original file)

**Sheet: Core and uplink ports**

| Every port on the cores and every uplink-module port |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Ports not listed as a link are shut and parked in VLAN 998. |   |   |   |   |   |   |   |   |
| Device | Port | Link | Far device | Far port | Optic | Speed | VLANs | State |
| HOU-ADM-CR1 | Twe1/0/1 | U01 | HOU-ADM-AS1 | Te1/1/1 | SFP-H10GB-CU3M | 10G | 5,10,20,30,50,60,62,64,70,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/2 | U03 | HOU-TS1-AS1 | Te1/1/1 | SFP-10G-BX10D-I | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/3 | U05 | HOU-TS2-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/4 | U07 | HOU-INS-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | 20,30,45,50,60,62,64,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/5 | U09 | HOU-QAL-AS1 | Te1/1/1 | GLC-SX-MMD | 1G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/6 | U11 | HOU-MNT-AS1 | Te1/1/1 | SFP-10G-LR-S | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/7 | U13 | HOU-GTH-AS1 | Te1/1/1 | GLC-LH-SMD | 1G | 20,30,50,60,62,64,70,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/8 | U15 | HOU-YRD-AS1 | Te1/1/1 | SFP-10G-BX10D-I | 10G | 20,30,50,60,62,64,70,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/9 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/10 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/11 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/12 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/13 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/14 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/15 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/16 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/17 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/18 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/19 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/20 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/21 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/22 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Twe1/0/23 | IC1 | HOU-TS2-CR2 | Twe1/0/23 | SFP-10G-LR-S | 10G | 5,10,20,30,40,45,50,60,62,64,70,90 | LIVE |
| HOU-ADM-CR1 | Twe1/0/24 | IC2 | HOU-TS2-CR2 | Twe1/0/24 | SFP-10G-LR-S | 10G | 5,10,20,30,40,45,50,60,62,64,70,90 | LIVE |
| HOU-ADM-CR1 | Hu1/0/25 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Hu1/0/26 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Hu1/0/27 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-CR1 | Hu1/0/28 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/1 | U02 | HOU-ADM-AS1 | Te2/1/1 | SFP-10G-LR-S | 10G | 5,10,20,30,50,60,62,64,70,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/2 | U04 | HOU-TS1-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/3 | U06 | HOU-TS2-AS1 | Te1/1/2 | SFP-H10GB-CU3M | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/4 | U08 | HOU-INS-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | 20,30,45,50,60,62,64,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/5 | U10 | HOU-QAL-AS1 | Te1/1/2 | SFP-10G-SR-S | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/6 | U12 | HOU-MNT-AS1 | Te1/1/2 | SFP-10G-LR-S | 10G | 20,30,40,50,60,62,64,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/7 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/8 | U16 | HOU-YRD-AS1 | Te1/1/2 | SFP-10G-BX10D-I | 10G | 20,30,50,60,62,64,70,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/9 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/10 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/11 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/12 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/13 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/14 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/15 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/16 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/17 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/18 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/19 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/20 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/21 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/22 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Twe1/0/23 | IC1 | HOU-ADM-CR1 | Twe1/0/23 | SFP-10G-LR-S | 10G | 5,10,20,30,40,45,50,60,62,64,70,90 | LIVE |
| HOU-TS2-CR2 | Twe1/0/24 | IC2 | HOU-ADM-CR1 | Twe1/0/24 | SFP-10G-LR-S | 10G | 5,10,20,30,40,45,50,60,62,64,70,90 | LIVE |
| HOU-TS2-CR2 | Hu1/0/25 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Hu1/0/26 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Hu1/0/27 |   |   |   |   |   | 998 | SHUT |
| HOU-TS2-CR2 | Hu1/0/28 |   |   |   |   |   | 998 | SHUT |
| HOU-ADM-AS1 | Te1/1/1 | U01 | HOU-ADM-CR1 | Twe1/0/1 | SFP-H10GB-CU3M | 10G | 5,10,20,30,50,60,62,64,70,90 | LIVE |

… (71 more rows in the original file)

**Sheet: Addresses**

| Address table |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Shared address is what every device uses as its gateway. Addresses in yellow are not where STD-07 7.2 puts them (departure D05). |   |   |   |   |   |   |   |   |
| Gateways |   |   |   |   |   |   |   |   |
| VLAN | Name | Mask | Shared address (HSRP) | CR1 address | CR2 address | HSRP group | Active core | Note |
| 5 | FW-TRANSIT | 255.255.255.248 (/29) | 10.20.5.2 | 10.20.5.5 | 10.20.5.6 | 5 | CR1 | Firewalls route to 10.20.5.2, so .2 must be the shared address. .1, .3 and .4 are the firewalls. .5 and .6 are the only two left. |

… (the rest is in the original file)

## NET-26-001\_Cover\_Memo.docx

[Open the file](output/NET-26-001_Cover_Memo.docx) · Word document, 41 KB

**Core and closet switch replacement: build specification NET-26-001, revision 0**

**To:** Joyce Roberts, Director of IT and Plant Systems **From:** Vikram Rose, Network Architect **Date:** 23 February 2026

##### Can it be built as approved?

**Not exactly. It can be built for 14 March, with two independent cores as approved, if you release \$1,957.00 of the \$2,500.00 left.** A core is one of the two main switches all traffic passes through. The concept assumed every building had modern fiber to both. The test results show four buildings where that is not so:

- **Gatehouse.** One 1998 cable, to Admin only. Both links run at 1 Gb/s, not 10. One goes to the Admin core. The other goes to the Admin switch, which is tied to the second core, so the gate does not depend on one core.

- **QA Lab.** 10 Gb/s to the Shop 2 core on multimode fiber instead of single-mode. 1 Gb/s to the Admin core as the backup.

- **Threading Shop 1 and North Rail Yard.** Each reaches both cores at full speed, but over the one cable into the building. Losing a core does not take them down. Cutting that cable does, as it would today.

##### What I need from you

|     | **Decision**                                                                                                                                                                                                                                                                                                                              | **By**                                                               | **If not**                                                                                             |
|-----|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| 1   | **Sign the purchase, \$1,957.00.** 4 gigabit optics (\$756.00) and 4 conditioning cords (\$296.00) for the Gatehouse. 1 power supply (\$905.00) for Inspection, where cameras, wireless and phones need 511.6 W reserved and one supply gives 437 W. The yard needs a second supply too and gets the spare in the cage. \$543.00 is left. | Fri 27 Feb, when the quote ends. Today is better: files load 6 March | The gate cannot join the new network on 14 March. Some Inspection cameras or wireless may not power up |
| 2   | **Four more power cords.** 15 supplies to feed, 11 cords received. They are not on the quote, so I have no price. May Timothy take them from stock, or Mary ask for a price?                                                                                                                                                              | 2 March                                                              | Both cores run on one supply each, and the added supplies at Inspection and the yard stay unplugged    |
| 3   | **Accept the Gatehouse link through the Admin switch** (D02). STD-07 forbids it. The other choice is both links to one core, which is what Stephanie asked us to avoid.                                                                                                                                                                   | 27 Feb                                                               | I re-issue four files, the schedule and the drawings                                                   |
| 4   | **Accept the other twelve departures** below and sign the sheet "Departures" in the schedule.                                                                                                                                                                                                                                             | 27 Feb                                                               | Nothing is racked 2 March                                                                              |
| 5   | **Staff the way back.** Old and new networks cannot be joined, so going back means all eight buildings together: 288 plugs, 87 of them in Admin. No fiber work. One hour needs people in every building. I have not timed it.                                                                                                             | 14 March                                                             | The hour Stephanie asked for is not assured                                                            |
| 6   | **Put new fiber to the March capital meeting:** Gatehouse, QA Lab, a second way into Shop 1 and the yard. Also one spare pair of the single-strand optics at Shop 1 and the yard (\$1,170.00, 12 weeks). All six we own are in use.                                                                                                       | March meeting                                                        | The limits above stay. A failed optic leaves that building on one link for 12 weeks                    |

##### What Stephanie and the others asked for

- **Old core to 13 April:** all 18 fiber strands it uses are left alone. The new network uses only free ones.

- **Machines:** no address, mask, card or panel setting changes. Lathes find their program server as they do now.

- **EMI witness, 18 March:** the QA Lab screen runs through the Shop 2 core alone. If that core failed, the picture would stop for up to about half a minute, by my estimate, and return through the other. Timothy runs it four hours before the day.

- **One weak strand:** the yard link to the Shop 2 core uses a strand with a lossy pole splice. It passes (2.10 dB to spare, 1.5 needed). From 14 April it can move to a better one.

##### Departures from STD-07 and the concept

The full form that section 10 requires, with the risk left over for each, is in the schedule. D07, D11 and D13 should become part of the standard.

| **No.** | **Clause**        | **Where**                     | **Why**                                                                                                            | **What I did instead**                                                      | **Risk left over**                                        | **Ends**                         |
|---------|-------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|-----------------------------------------------------------|----------------------------------|
| D01     | 3.1, concept      | QA Lab                        | The only fiber to Admin dates from 1998 and is too long (238 m) for 10 Gb/s                                        | 1 Gb/s to the Admin core. 10 Gb/s multimode to the Shop 2 core              | Slower if the Shop 2 core or its cable is lost            | New fiber, after 2 June          |
| D02     | 3.1, 3.2, concept | Gatehouse                     | One cable, 312 m, and it goes only to Admin                                                                        | Two links at 1 Gb/s, one to the Admin core and one through the Admin switch | A cable cut takes the gate down                           | New fiber, after 2 June          |
| D03     | 3.2               | Shop 1                        | One cable into the building, three free strands                                                                    | Both links in that cable, to different cores                                | A cut stops 12 lathes                                     | Second cable                     |
| D04     | 3.2               | Rail yard                     | One cable on poles, two free strands                                                                               | One strand per link, to different cores                                     | A cut takes the yard down. One strand is weak             | Second route                     |
| D05     | 7.2               | Gateway addresses, 5 networks | Lathes, EMI heads, a scale, the recorder and the firewalls already hold the addresses the standard gives the cores | Cores take free addresses. Every device keeps the gateway it has            | Someone works from the standard and not the address table | As devices change, June or later |
| D06     | 7.3               | Shop floor network            | Nine lathes have no gateway setting. They reach their program server only if the core answers for it (proxy ARP)   | Left on for this network, off everywhere else                               | Small: a stray machine could reach further than it should | OEM work, June or later          |
| D07     | 7.4               | Camera access list            | Unchanged, it would stop the two cores hearing each other, and both would take charge                              | Two lines added, nothing removed                                            | None that matters                                         | Permanent                        |
| D08     | 5.2               | 9 machine ports               | The machine network cards are fixed at 100 Mb/s                                                                    | Ports fixed to match, as today                                              | Another machine may not work there                        | OEM work, June or later          |
| D09     | 5.2               | Panels TB-3 and TB-7          | Each panel has its own switch. Our loop guard would shut it out, and it has more than 3 addresses                  | A milder guard. Limits of 12 and 9 addresses                                | A wiring loop in the panel is caught less directly        | OEM work, June or later          |
| D10     | 5.2               | Parts counter                 | Five devices share one jack. The limit is 3                                                                        | Limit of 6                                                                  | An extra device could go unseen                           | More jacks                       |
| D11     | 5.2               | 8 server and firewall ports   | Their addresses move between ports by design. The limit would cut them off                                         | Address limit off on those eight                                            | Anyone let into the MDF could plug in                     | Permanent                        |
| D12     | 5.4               | 3 idle jacks                  | Inspector desk (24 March), calibration cart (17 March), storm trailer phone                                        | Left live                                                                   | Three jacks live with nothing in them                     | Review after June drill          |
| D13     | 6.1               | 2 server ports                | These servers hand out addresses to phones, PCs and wireless. The rule would block them                            | Trusted for that one job                                                    | A false server in those jacks                             | Permanent                        |

##### What I assumed

- **Optics.** Reach and loss limits are the published figures. No data sheets were in the folder.

- **New core addresses.** None shows up in Timothy's walk or the old core's tables. He must confirm that the address servers do not hand them out.

- **Missed on the walk.** Bucking unit 2 and cameras 022 and 038 are live but not on Timothy's list. I treated them as fixed-address.

- **Not carried over.** Two networks with no ports (weld shop, Baytown) and a route to an address that does not answer, as STD-07 says.

- **Idle jacks.** Conference B and the Shop 2 supervisor jack were under 90 days in January, so they stay live.

- **Room.** I assumed rack space, outlets and cord length for old and new side by side until 13 April.

- **Not yet proven on hardware.** The files agree with the schedule and drawings, but none has been loaded on a switch. Timothy adds the passwords, which STD-07 keeps out of the files, loads on 6 March and tests to 13 March.

Accepted, J. Roberts: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Purchase of \$1,957.00 approved: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_

## NET-26-001\_Drawings.pdf

[Open the file](output/NET-26-001_Drawings.pdf) · PDF, 33 KB

```
--- page 1 of 5 ---
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049. Core and closet switch replacement
PHYSICAL AND FIBER
DRAWING NO.
NET-26-001-01
REV
0
DATE
23 February 2026
AUTHOR
V. Rose
SHEET
1 of 5
Issued for build. Not to scale. Goes with the NET-26-001 build schedule and the ten configuration files.
LEGEND
Inter-core member, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, one strand (BX10 pair)
Uplink, 10 Gb/s, multimode
Uplink, 1 Gb/s, multimode
Uplink, 10 Gb/s, 3 m direct attach copper
Old core fiber, live, stays to 13 April
NOTES
1.
Layout follows Brazos Point drawing CP-104 Rev 2. Each colored line is one link. A label shows cable/strand, then the link on it. Black outlines across a route are
manholes and handholes.
2.
IC1 and IC2 share no duct bank, manhole or pole line: IC1 in duct bank A, IC2 in duct bank B.
3.
The dashed gray lines are the 18 strands the old core uses today. They are not touched before 13 April, so the site can go back by moving copper plugs only.
4.
Passive patch-through: MNT (IC2), INS (U02), TS2 (U03, U15). Strand detail is on sheet 02, panels on sheet 05.
5.
U14 ends on HOU-ADM-AS1, not on a core: no cable or optic reaches from the Gatehouse to CR2 (departure D02).
MH-1
MH-2
MH-3
MH-4
MH-5
MH-7
HH-6
HH-8
ADM  ADMIN
HOU-ADM-CR1
C9500-24Y4C-A   10.20.90.2
HOU-ADM-AS1
2 x C9300-48P-E stacked   10.20.90.21
U01  CR1 Twe1/0/1 to AS1 Te1/1/1
HOU-CORE1 (old) stays powered to 13 April
Panel: MDF rack 1
TS2  THREADING SHOP 2
HOU-TS2-CR2
C9500-24Y4C-A   10.20.90.3
HOU-TS2-AS1
C9300-48P-E   10.20.90.23
U06  CR2 Twe1/0/3 to AS1 Te1/1/2
Patch through: U03, U15
Panel: data room rack 1
MNT  MAINTENANCE AND STORES
HOU-MNT-AS1
C9300-24P-E   10.20.90.26
Patch through: IC2
Panel: wall cabinet
INS  INSPECTION
HOU-INS-AS1
C9300-48P-E   10.20.90.24
Patch through: U02
Panel: wall cabinet
QAL  QA LAB
HOU-QAL-AS1
C9300-24P-E   10.20.90.25
Panel: wall cabinet
TS1  THREADING SHOP 1
HOU-TS1-AS1
C9300-48P-E   10.20.90.22
Panel: wall cabinet
YRD  NORTH RAIL YARD
HOU-YRD-AS1
C9300-48P-E   10.20.90.28
Panel: wall cabinet
GTH  GATEHOUSE
HOU-GTH-AS1
C9300-24P-E   10.20.90.27
Panel: wall cabinet
SM-01 (24)  640 m
SM-01/9-10  IC1
SM-01/11-12  U05
SM-01/14  U03
SM-01/13  U15
SM-01/1-6  old core
SM-02 (12)  525 m
SM-02/3-4  U07
SM-02/5-6  U02
SM-02/1-2  old core
SM-03 (12)  355 m
SM-03/3-4  U08
SM-03/5-6  U02
SM-04 (12)  470 m
SM-04/3-4  U11
SM-04/5-6  IC2
SM-04/1-2  old core
SM-05 (12)  420 m
SM-05/1-2  U12
SM-05/3-4  IC2
SM-06 (6)  290 m
SM-06/3-4  U04
SM-06/5  U03
SM-06/1-2  old core
SM-07 (6)  1880 m
SM-07/3  U15
SM-07/5  U16
SM-07/1-2  old core
MM-02 (6)  238 m
MM-02/3-4  U09
MM-02/1-2  old core
MM-03 (12)  262 m
MM-03/1-2  U10
MM-01 (12)  312 m
MM-01/3-4  U13
MM-01/5-6  U14
MM-01/1-2  old core
Duct bank A: SM-01, SM-02, MM-04 (MM-04 not used)
Pole line, 1.1 mi along the spur
Duct bank B
Duct bank B
Duct D
Duct F
Duct E
Duct C
LINK ENDS
Link
From
To
IC1
CR1 Twe1/0/23
CR2 Twe1/0/23
IC2
CR1 Twe1/0/24
CR2 Twe1/0/24
U01
CR1 Twe1/0/1
ADM-AS1 Te1/1/1
U02
CR2 Twe1/0/1
ADM-AS1 Te2/1/1
U03
CR1 Twe1/0/2
TS1-AS1 Te1/1/1
U04
CR2 Twe1/0/2
TS1-AS1 Te1/1/2
U05
CR1 Twe1/0/3
TS2-AS1 Te1/1/1
U06
CR2 Twe1/0/3
TS2-AS1 Te1/1/2
U07
CR1 Twe1/0/4
INS-AS1 Te1/1/1
U08
CR2 Twe1/0/4
INS-AS1 Te1/1/2
U09
CR1 Twe1/0/5
QAL-AS1 Te1/1/1
U10
CR2 Twe1/0/5
QAL-AS1 Te1/1/2
U11
CR1 Twe1/0/6
MNT-AS1 Te1/1/1
U12
CR2 Twe1/0/6
MNT-AS1 Te1/1/2
U13
CR1 Twe1/0/7
GTH-AS1 Te1/1/1
U14
ADM-AS1 Te2/1/2
GTH-AS1 Te1/1/2
U15
CR1 Twe1/0/8
YRD-AS1 Te1/1/1
U16
CR2 Twe1/0/8
YRD-AS1 Te1/1/2
Optics are on sheet 02.
N

--- page 2 of 5 ---
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049. Core and closet switch replacement
LINKS, STRAND BY STRAND
DRAWING NO.
NET-26-001-02
REV
0
DATE
23 February 2026
AUTHOR
V. Rose
SHEET
2 of 5
Issued for build. Not to scale. Goes with the NET-26-001 build schedule and the ten configuration files.
LEGEND
Inter-core member, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, one strand (BX10 pair)
Uplink, 10 Gb/s, multimode
Uplink, 1 Gb/s, multimode
Uplink, 10 Gb/s, 3 m direct attach copper
NOTES
1.
Patch strand for strand. The lower strand number carries light away from the left-hand device, the higher one carries it back. On one-strand links the same strand does
both.
2.
Loss is the sum of the tested cable losses, lower strand / higher strand. Single-mode at 1310 nm, SX and SR at 850 nm, LX at 1300 nm. Margin is the loss limit less the
worse strand. Limits: LR and BX10 6.2 dB, SX and SR 2.6 dB, LX 2.35 dB.
3.
MC = mode-conditioning cord, 62.5 SC to LC, 3 m, one at each end of U13 and U14, offset leg on the transmit side.
4.
SC panels: MM-01 and MM-02. All others are LC. Panels: ADM is MDF rack 1, TS2 is data room rack 1, all others are the wall cabinet.
LINK
DEVICE, PORT, OPTIC
PANEL
PATCH-THROUGH PANEL
PANEL
DEVICE, PORT, OPTIC
LOSS, MARGIN
IC1
HOU-ADM-CR1  Twe1/0/23
SFP-10G-LR-S, TX 9 RX 10
HOU-TS2-CR2  Twe1/0/23
SFP-10G-LR-S, RX 9 TX 10
ADM panel
SM-01 / 9-10
TS2 panel
SM-01 / 9-10
SM-01, 640 m
1.07 / 1.05 dB
1.07 / 1.05 dB
margin 5.13 dB
IC2
HOU-ADM-CR1  Twe1/0/24
SFP-10G-LR-S, TX 5 RX 6
HOU-TS2-CR2  Twe1/0/24
SFP-10G-LR-S, RX 3 TX 4
ADM panel
SM-04 / 5-6
TS2 panel
SM-05 / 3-4
MNT panel
SM-04 / 5-6  to  SM-05 / 3-4
SM-04, 470 m
1.13 / 0.97 dB
SM-05, 420 m
0.78 / 0.99 dB
1.91 / 1.96 dB
margin 4.24 dB
U01
3 m direct attach cable, Admin MDF
HOU-ADM-CR1  Twe1/0/1
SFP-H10GB-CU3M
HOU-ADM-AS1  Te1/1/1
SFP-H10GB-CU3M
Same room
U02
HOU-TS2-CR2  Twe1/0/1
SFP-10G-LR-S, TX 5 RX 6
HOU-ADM-AS1  Te2/1/1
SFP-10G-LR-S, RX 5 TX 6
TS2 panel
SM-03 / 5-6
ADM panel
SM-02 / 5-6
INS panel
SM-03 / 5-6  to  SM-02 / 5-6
SM-03, 355 m
0.88 / 0.77 dB
SM-02, 525 m
1.12 / 1.05 dB
2.00 / 1.82 dB
margin 4.20 dB
U03
HOU-ADM-CR1  Twe1/0/2
SFP-10G-BX10D-I
HOU-TS1-AS1  Te1/1/1
SFP-10G-BX10U-I
ADM panel
SM-01 / 14
TS1 panel
SM-06 / 5
TS2 panel
SM-01 / 14  to  SM-06 / 5
SM-01, 640 m
0.96 dB
SM-06, 290 m
0.82 dB
1.78 dB
margin 4.42 dB
U04
HOU-TS2-CR2  Twe1/0/2
SFP-10G-LR-S, TX 3 RX 4
HOU-TS1-AS1  Te1/1/2
SFP-10G-LR-S, RX 3 TX 4
TS2 panel
SM-06 / 3-4
TS1 panel
SM-06 / 3-4
SM-06, 290 m
0.91 / 1.03 dB
0.91 / 1.03 dB
margin 5.17 dB
U05
HOU-ADM-CR1  Twe1/0/3
SFP-10G-LR-S, TX 11 RX 12
HOU-TS2-AS1  Te1/1/1
SFP-10G-LR-S, RX 11 TX 12
ADM panel
SM-01 / 11-12
TS2 panel
SM-01 / 11-12
SM-01, 640 m
1.20 / 1.15 dB
1.20 / 1.15 dB
margin 5.00 dB
U06
3 m direct attach cable, Shop 2 data room
HOU-TS2-CR2  Twe1/0/3
SFP-H10GB-CU3M
HOU-TS2-AS1  Te1/1/2
SFP-H10GB-CU3M
Same room
U07
HOU-ADM-CR1  Twe1/0/4
SFP-10G-LR-S, TX 3 RX 4
HOU-INS-AS1  Te1/1/1
SFP-10G-LR-S, RX 3 TX 4
ADM panel
SM-02 / 3-4
INS panel
SM-02 / 3-4
SM-02, 525 m
0.82 / 1.08 dB
0.82 / 1.08 dB
margin 5.12 dB
U08
HOU-TS2-CR2  Twe1/0/4
SFP-10G-LR-S, TX 3 RX 4
HOU-INS-AS1  Te1/1/2
SFP-10G-LR-S, RX 3 TX 4
TS2 panel
SM-03 / 3-4
INS panel
SM-03 / 3-4
SM-03, 355 m
0.77 / 0.79 dB
0.77 / 0.79 dB
margin 5.41 dB
U09
HOU-ADM-CR1  Twe1/0/5
GLC-SX-MMD, TX 3 RX 4
HOU-QAL-AS1  Te1/1/1
GLC-SX-MMD, RX 3 TX 4
ADM panel
MM-02 / 3-4
QAL panel
MM-02 / 3-4
MM-02, 238 m
1.56 / 1.57 dB
1.56 / 1.57 dB
margin 1.03 dB
U10
HOU-TS2-CR2  Twe1/0/5
SFP-10G-SR-S, TX 1 RX 2
HOU-QAL-AS1  Te1/1/2
SFP-10G-SR-S, RX 1 TX 2
TS2 panel
MM-03 / 1-2
QAL panel
MM-03 / 1-2
MM-03, 262 m
1.31 / 1.46 dB
1.31 / 1.46 dB
margin 1.14 dB
U11
HOU-ADM-CR1  Twe1/0/6
SFP-10G-LR-S, TX 3 RX 4
HOU-MNT-AS1  Te1/1/1
SFP-10G-LR-S, RX 3 TX 4
ADM panel
SM-04 / 3-4
MNT panel
SM-04 / 3-4
SM-04, 470 m
0.79 / 0.92 dB
0.79 / 0.92 dB
margin 5.28 dB
U12
HOU-TS2-CR2  Twe1/0/6
SFP-10G-LR-S, TX 1 RX 2
HOU-MNT-AS1  Te1/1/2
SFP-10G-LR-S, RX 1 TX 2
TS2 panel
SM-05 / 1-2
MNT panel
SM-05 / 1-2
SM-05, 420 m
0.77 / 0.80 dB
0.77 / 0.80 dB
margin 5.40 dB
U13
HOU-ADM-CR1  Twe1/0/7
GLC-LH-SMD + MC, TX 3 RX 4
HOU-GTH-AS1  Te1/1/1
GLC-LH-SMD + MC, RX 3 TX 4
ADM panel
MM-01 / 3-4
GTH panel
MM-01 / 3-4
MM-01, 312 m
1.09 / 1.08 dB
1.09 / 1.08 dB
margin 1.26 dB
U14
HOU-ADM-AS1  Te2/1/2
GLC-LH-SMD + MC, TX 5 RX 6
HOU-GTH-AS1  Te1/1/2
GLC-LH-SMD + MC, RX 5 TX 6
ADM panel
MM-01 / 5-6
GTH panel
MM-01 / 5-6
MM-01, 312 m
1.09 / 0.87 dB
1.09 / 0.87 dB
margin 1.26 dB
U15
HOU-ADM-CR1  Twe1/0/8
SFP-10G-BX10D-I
HOU-YRD-AS1  Te1/1/1
SFP-10G-BX10U-I
ADM panel
SM-01 / 13
YRD panel
SM-07 / 3
TS2 panel
SM-01 / 13  to  SM-07 / 3
SM-01, 640 m
0.90 dB
SM-07, 1880 m
1.78 dB
2.68 dB
margin 3.52 dB
U16
HOU-TS2-CR2  Twe1/0/8
SFP-10G-BX10D-I
HOU-YRD-AS1  Te1/1/2
SFP-10G-BX10U-I
TS2 panel
SM-07 / 5
YRD panel
SM-07 / 5
SM-07, 1880 m
4.10 dB
4.10 dB
margin 2.10 dB

--- page 3 of 5 ---
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049. Core and closet switch replacement
LAYER 2
DRAWING NO.
NET-26-001-03
REV
0
DATE
23 February 2026
AUTHOR
V. Rose
SHEET
3 of 5
Issued for build. Not to scale. Goes with the NET-26-001 build schedule and the ten configuration files.
LEGEND
Inter-core member, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, one strand (BX10 pair)
Uplink, 10 Gb/s, multimode
Uplink, 1 Gb/s, multimode
Uplink, 10 Gb/s, 3 m direct attach copper
1
VLANs 5 10 20 30 90 (instance 1): green forwards, white stands by
2
VLANs 40 45 50 60 62 64 70 (instance 2): same colors
NOTES
1.
Spanning tree is MST, region CBTS, revision 1. Instance 0 holds everything else, including 998 and 999. CR1 is root for 0 and 1 and secondary for 2. CR2 is the reverse.
2.
Every switch-to-switch trunk: native VLAN 999, DTP off, only the VLANs listed. VLAN 998 is for parked ports and is on no trunk. VTP is off.
3.
HOU-ADM-AS1 trunks carry VLAN 70 although Admin has no port in it, because the Gatehouse uses it when CR1 is down (U14).
4.
The QA Lab uses U10 for everything: 10 Gb/s by way of CR2 is a lower cost than 1 Gb/s straight to CR1.
5.
Wireless access point ports are trunks: native 60, with 62 and 64. Not a switch-to-switch trunk, so native 999 does not apply.
HOU-ADM-CR1
C9500-24Y4C-A   10.20.90.2   Admin MDF
Root for instances 0 and 1 (priority 0). Secondary for 2 (4096).
All other ports shut, VLAN 998: Twe1/0/9 to 22, Hu1/0/25 to 28
Twe1/0/1
Twe1/0/2
Twe1/0/3
Twe1/0/4
Twe1/0/5
Twe1/0/6
Twe1/0/7
Twe1/0/8
HOU-TS2-CR2
C9500-24Y4C-A   10.20.90.3   Shop 2 data room
Root for instance 2 (priority 0). Secondary for 0 and 1 (4096).
All other ports shut, VLAN 998: Twe1/0/7, Twe1/0/9 to 22, Hu1/0/25 to 28
Twe1/0/1
Twe1/0/2
Twe1/0/3
Twe1/0/4
Twe1/0/5
Twe1/0/6
Twe1/0/8
Twe1/0/23
Twe1/0/23
IC1
Twe1/0/24
Twe1/0/24
IC2
Port-channel 1, LACP
VLANs 5 10 20 30 40 45
50 60 62 64 70 90
U01
U01
Te1/1/1
1
2
U02
U02
Te2/1/1
1
2
U03
U03
Te1/1/1
1
2
U04
U04
Te1/1/2
1
2
U05
U05
Te1/1/1
1
2
U06
U06
Te1/1/2
1
2
U07
U07
Te1/1/1
1
2
U08
U08
Te1/1/2
1
2
U09
U09
Te1/1/1
1
2
U10
U10
Te1/1/2
1
2
U11
U11
Te1/1/1
1
2
U12
U12
Te1/1/2
1
2
U13
U13
Te1/1/1
1
2
U15
U15
Te1/1/1
1
2
U16
U16
Te1/1/2
1
2
HOU-ADM-AS1
2 x C9300-48P-E   10.20.90.21
Admin
Trunk VLANs
5 10 20 30 50 60 62 64 70 90
Copper ports
VLAN 5: 2
VLAN 10: 9
VLAN 20: 58
VLAN 50: 5
VLAN 64: 2
VLAN 90: 2
AP trunks: 10
Shut, 998: 8
Address protection on VLANs
10 20 30 50 70
23 fixed addresses permitted
U14 to Gatehouse on Te2/1/2
HOU-TS1-AS1
C9300-48P-E   10.20.90.22
Threading Shop 1
Trunk VLANs
20 30 40 50 60 62 64 90
Copper ports
VLAN 20: 8
VLAN 40: 17
VLAN 50: 10
VLAN 90: 1
AP trunks: 5
Shut, 998: 7
Address protection on VLANs
20 30 40 50
38 fixed addresses permitted
Gi1/0/13 panel TB-3: root guard
HOU-TS2-AS1
C9300-48P-E   10.20.90.23
Threading Shop 2
Trunk VLANs
20 30 40 50 60 62 64 90
Copper ports
VLAN 20: 10
VLAN 40: 15
VLAN 50: 12
VLAN 90: 1
AP trunks: 5
Shut, 998: 5
Address protection on VLANs
20 30 40 50
35 fixed addresses permitted
Gi1/0/15 panel TB-7: root guard
HOU-INS-AS1
C9300-48P-E   10.20.90.24
Inspection
Trunk VLANs
20 30 45 50 60 62 64 90
Copper ports
VLAN 20: 10
VLAN 45: 9
VLAN 50: 14
VLAN 90: 1
AP trunks: 8
Shut, 998: 6
Address protection on VLANs
20 30 45 50
24 fixed addresses permitted
HOU-QAL-AS1
C9300-24P-E   10.20.90.25
QA Lab
Trunk VLANs
20 30 40 50 60 62 64 90
Copper ports
VLAN 20: 8
VLAN 40: 2
VLAN 50: 2
VLAN 90: 1
AP trunks: 2
Shut, 998: 9
Address protection on VLANs
20 30 40 50
5 fixed addresses permitted
HOU-MNT-AS1
C9300-24P-E   10.20.90.26
Maintenance and Stores
Trunk VLANs
20 30 40 50 60 62 64 90
Copper ports
VLAN 20: 9
VLAN 40: 1
VLAN 50: 2
VLAN 90: 1
AP trunks: 2
Shut, 998: 9
Address protection on VLANs
20 30 40 50
4 fixed addresses permitted
HOU-GTH-AS1
C9300-24P-E   10.20.90.27
Gatehouse
Trunk VLANs
20 30 50 60 62 64 70 90
Copper ports
VLAN 20: 4
VLAN 50: 4
VLAN 70: 5
VLAN 90: 1
AP trunks: 1
Shut, 998: 9
Address protection on VLANs
20 30 50 70
10 fixed addresses permitted
U14 to Admin on Te1/1/2
HOU-YRD-AS1
C9300-48P-E   10.20.90.28
North Rail Yard
Trunk VLANs
20 30 50 60 62 64 70 90
Copper ports
VLAN 20: 12
VLAN 50: 16
VLAN 70: 1
VLAN 90: 1
AP trunks: 4
Shut, 998: 14
Address protection on VLANs
20 30 50 70
17 fixed addresses permitted
U14
Te2/1/2
U14
Te1/1/2
1
2
U14, 1 Gb/s, VLANs 20 30 50 60 62 64 70 90. Standby until CR1 or U13 is lost
Uplink marks are at the closet end. Every core-side port is forwarding; the closet port is the one that stands by.

--- page 4 of 5 ---
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049. Core and closet switch replacement
LAYER 3
DRAWING NO.
NET-26-001-04
REV
0
DATE
23 February 2026
AUTHOR
V. Rose
SHEET
4 of 5
Issued for build. Not to scale. Goes with the NET-26-001 build schedule and the ten configuration files.
LEGEND
Inter-core member, 10 Gb/s, single-mode, two strands
VLAN address on the core (logical, not a cable)
Core that is the active gateway for the VLAN
Core standing by
Address not where STD-07 7.2 puts it (departure D05)
NOTES
1.
HSRP version 2. Group number is the VLAN number. Active core priority 110, standby 100. Preempt after 120 s, or 180 s after a reload. Every device keeps the gateway
address it has now.
2.
All routing is on the two cores. Access switches are layer 2 only and use 10.20.90.1.
3.
Every gateway has proxy ARP, redirects and unreachables off, except that proxy ARP stays on in VLAN 40 (departure D06).
4.
Not carried forward: VLAN 35, VLAN 77 and the route 10.30.0.0/16 by 10.20.90.250, which does not answer.
HOU-ADM-CR1
10.20.90.2
HOU-TS2-CR2
10.20.90.3
10.20.5.5
10.20.5.6
VLAN 5  FW-TRANSIT
10.20.5.0/29
Shared  10.20.5.2
HSRP group 5
Firewall pair 10.20.5.1 (units .3 and .4), HOU-ADM-AS1 Gi1/0/45 and 46
10.20.10.2
10.20.10.3
VLAN 10  SERVERS
10.20.10.0/24
Shared  10.20.10.1
HSRP group 10
ERP router 10.20.10.9, Gi2/0/32. HOUDNC01 10.20.10.35, Gi1/0/43
10.20.20.2
10.20.20.3
VLAN 20  OFFICE
10.20.20.0/23
Shared  10.20.20.1
HSRP group 20
QA review station 10.20.21.44, HOU-QAL-AS1 Gi1/0/1
DHCP relay to 10.20.10.21 and 10.20.10.22
10.20.30.2
10.20.30.3
VLAN 30  VOICE
10.20.30.0/24
Shared  10.20.30.1
HSRP group 30
Phones
DHCP relay to 10.20.10.21 and 10.20.10.22
10.20.40.251
10.20.40.252
VLAN 40  SHOPFLOOR
10.20.40.0/24
Shared  10.20.40.254
HSRP group 40
Lathes and panels. Broadcast relay to HOUDNC01, UDP 6500
Proxy ARP on. Nine lathes have no gateway setting
10.20.45.251
10.20.45.252
VLAN 45  EMI
10.20.45.0/24
Shared  10.20.45.1
HSRP group 45
EMI heads .2 .3 .4 send 239.192.45.2, .3, .4
Multicast on (PIM). CR2 forwards, CR1 takes over
10.20.50.2
10.20.50.252
VLAN 50  CCTV
10.20.50.0/23
Shared  10.20.50.1
HSRP group 50
Recorder 10.20.50.3, HOU-ADM-AS1 Gi1/0/44. Access list CCTV-IN
10.20.60.2
10.20.60.3
VLAN 60  AP-MGMT
10.20.60.0/24
Shared  10.20.60.1
HSRP group 60
Wireless access points
DHCP relay to 10.20.10.21 and 10.20.10.22
10.20.62.2
10.20.62.3
VLAN 62  WIFI-CORP
10.20.62.0/23
Shared  10.20.62.1
HSRP group 62
Corporate wireless
DHCP relay to 10.20.10.21 and 10.20.10.22
10.20.70.126
10.20.70.3
VLAN 70  SCALE-BADGE
10.20.70.0/25
Shared  10.20.70.1
HSRP group 70
Scale vendor router 10.20.70.6, HOU-GTH-AS1 Gi1/0/3. Access list SCALE-IN
10.20.90.2
10.20.90.3
VLAN 90  NET-MGMT
10.20.90.0/24
Shared  10.20.90.1
HSRP group 90
Switch management, UPS cards
VLAN 64  WIFI-GUEST
No address on the cores
The firewall is gateway and DHCP server, HOU-ADM-AS1 Gi1/0/47 and 48
Layer 2 only
Port-channel 1 (IC1 + IC2) carries all VLANs between the cores. All hosts above are on copper ports.
STATIC ROUTES, BOTH CORES
0.0.0.0/0
10.20.5.1, firewall
172.16.8.0/22
10.20.10.9, ERP replication router
192.168.77.0/24
10.20.70.6, scale vendor router
OUTSIDE THE PROJECT
Firewall
Its route for 10.20.0.0/16 points to 10.20.5.2, the
shared address in VLAN 5. Nothing on it changes.
EMI LIVE SCREEN
Path
EMI heads, HOU-INS-AS1, U08, CR2, U10,
HOU-QAL-AS1 Gi1/0/1
Meeting point
10.20.255.10/32, Loopback1 on both cores
Groups
239.192.45.0/24
Between cores
MSDP, 10.20.90.2 to 10.20.90.3
Forwarder
CR2, priority 200. CR1 is 100. Hello every 5 s
ACCESS LISTS
CCTV-IN
VLAN 50, inbound. Two lines added so the cores
hear each other (departure D07)
SCALE-IN
VLAN 70, inbound. Unchanged
MGMT-HOSTS
SSH from 10.20.20.0/23 and 10.20.10.44
MANAGEMENT, VLAN 90
HOU-ADM-CR1
10.20.90.2
HOU-TS2-CR2
10.20.90.3
HOU-ADM-AS1
10.20.90.21
HOU-TS1-AS1
10.20.90.22
HOU-TS2-AS1
10.20.90.23
HOU-INS-AS1
10.20.90.24
HOU-QAL-AS1
10.20.90.25
HOU-MNT-AS1
10.20.90.26
HOU-GTH-AS1
10.20.90.27
HOU-YRD-AS1
10.20.90.28
SERVICES
Time
10.20.10.21, 10.20.10.22
Syslog, SNMPv3
10.20.10.44
DNC relay
VLAN 40 to 10.20.10.35

--- page 5 of 5 ---
CARPENTERS BAYOU TUBULAR SERVICES, LP
Sheldon Road site, Houston, TX 77049. Core and closet switch replacement
PATCH PANELS, STRAND BY STRAND
DRAWING NO.
NET-26-001-05
REV
0
DATE
23 February 2026
AUTHOR
V. Rose
SHEET
5 of 5
Issued for build. Not to scale. Goes with the NET-26-001 build schedule and the ten configuration files.
LEGEND
Inter-core member, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, two strands
Uplink, 10 Gb/s, single-mode, one strand (BX10 pair)
Uplink, 10 Gb/s, multimode
Uplink, 1 Gb/s, multimode
U07
New network, box color is the link type in the lines above
OLD
Old core, live, do not move before 13 April
FIRE
Fire alarm, process or badge circuit: never move
NOTES
1.
Strand numbers are the same at both ends of a cable. The box shows the link on that strand and, under it, the port at the end named first, then the port at the other end.
A cable and strand there instead of a port means it is patched through to that strand.
2.
Spare: tested good, not used. X: failed, open, or not terminated (see sheet "Strand map" in the schedule).
3.
SM-07/5 tested PASS with a 2.4 dB event at a pole splice case. It is used for U16 at 2.10 dB margin.
4.
MM-04 is all good but too long (655 m) for any multimode optic. It stays unused.
SM-01
ADM to TS2
24 strands, SM OS2, 640 m
LC/UPC panels. Duct bank A: MH-3, MH-4, MH-5
1
OLD
CORE
2
OLD
CORE
3
OLD
CORE
4
OLD
CORE
5
OLD
CORE
6
OLD
CORE
7
FIRE
ALARM
8
FIRE
ALARM
9
IC1
Twe1/0/23
Twe1/0/23
10
IC1
Twe1/0/23
Twe1/0/23
11
U05
Twe1/0/3
Te1/1/1
12
U05
Twe1/0/3
Te1/1/1
13
U15
Twe1/0/8
SM-07/3
14
U03
Twe1/0/2
SM-06/5
15
16
17
18
19
20
21
22
23
24
SM-02
ADM to INS
12 strands, SM OS2, 525 m
LC/UPC panels. Duct bank A (MH-3, MH-4) then duct D
1
OLD
CORE
2
OLD
CORE
3
U07
Twe1/0/4
Te1/1/1
4
U07
Twe1/0/4
Te1/1/1
5
U02
Te2/1/1
SM-03/5
6
U02
Te2/1/1
SM-03/6
7
HYDRO
TEST
8
HYDRO
TEST
9
BADGE
LOOP
10
BADGE
LOOP
11
12
SM-03
INS to TS2
12 strands, SM OS2, 355 m
LC/UPC panels. Duct D: MH-7
1
HYDRO
TEST
2
HYDRO
TEST
3
U08
Te1/1/2
Twe1/0/4
4
U08
Te1/1/2
Twe1/0/4
5
U02
SM-02/5
Twe1/0/1
6
U02
SM-02/6
Twe1/0/1
7
8
9
10
11
12
SM-04
ADM to MNT
12 strands, SM OS2, 470 m
LC/UPC panels. Duct bank B: MH-1
1
OLD
CORE
2
OLD
CORE
3
U11
Twe1/0/6
Te1/1/1
4
U11
Twe1/0/6
Te1/1/1
5
IC2
Twe1/0/24
SM-05/3
6
IC2
Twe1/0/24
SM-05/4
7
FIRE
ALARM
8
FIRE
ALARM
9
10
11
12
SM-05
MNT to TS2
12 strands, SM OS2, 420 m
LC/UPC panels. Duct bank B: MH-2
1
U12
Te1/1/2
Twe1/0/6
2
U12
Te1/1/2
Twe1/0/6
3
IC2
SM-04/5
Twe1/0/24
4
IC2
SM-04/6
Twe1/0/24
5
FIRE
ALARM
6
FIRE
ALARM
7
8
9
10
11
12
SM-06
TS2 to TS1
6 strands, SM OS2, 290 m
LC/UPC panels. Duct C
1
OLD
CORE
2
OLD
CORE
3
U04
Twe1/0/2
Te1/1/2
4
U04
Twe1/0/2
Te1/1/2
5
U03
SM-01/14

… (the rest is in the original file)
```
