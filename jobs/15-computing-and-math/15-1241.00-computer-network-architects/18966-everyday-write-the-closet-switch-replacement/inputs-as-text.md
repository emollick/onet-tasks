# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FIN-ES-IDF1.cfg

[Open the file](inputs/FIN-ES-IDF1.cfg) · CFG file, 9 KB

```
! FIN-ES-IDF1.cfg   built by A. Lopez 2026-09-11   for C9200L-48P-4G, IOS XE 17.12.05
! Copy for reading. Secrets and community strings removed. Load the copy on the share.
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname FIN-ES-IDF1
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
!
enable secret 9 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization console
aaa authorization exec default local
!
clock timezone MST -7 0
clock summer-time MDT recurring
switch 1 provision c9200l-48p-4g
!
no ip routing
no ip domain lookup
ip domain name net.tpschooltech.org
!
ip dhcp snooping vlan 10,20,30,40,50,60
no ip dhcp snooping information option
ip dhcp snooping
vtp mode transparent
!
license boot level network-essentials addon dna-essentials
!
username tpstc-net privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
lldp run
!
vlan 10
 name STAFF
!
vlan 20
 name STUDENT
!
vlan 30
 name VOICE
!
vlan 40
 name AP-MGMT
!
vlan 50
 name CAMERAS
!
vlan 60
 name FACILITIES
!
vlan 99
 name SWITCH-MGMT
!
vlan 999
 name UNUSED
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Rm 4 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description Rm 4 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description Rm 5 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description Rm 5 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description Rm 6 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description Rm 6 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description Rm 7 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description Rm 7 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description Rm 8 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description Rm 8 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description Rm 9 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description Rm 9 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description Rm 10 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description Rm 10 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description Rm 11 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description Rm 11 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description Rm 12 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description Rm 12 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description Rm 13 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description Rm 13 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description Rm 14 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description Rm 14 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description Rm 15 A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description Rm 15 B
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description Office 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description Office 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description Office 3
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description Office 4
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description Office 5
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description Office 6
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/32
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/33
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/34
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/35
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/36
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/37
 description AP Hall E1
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/38
 description AP Hall E2
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/39
 description AP Cafeteria
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/40
 description AP Rm 7
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/41
 description AP Rm 13
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/42
 description CAM East door
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/43
 description CAM Playground
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/44
 description Paging-bell
 switchport access vlan 60
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet1/0/45
 description Door ctl East
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/46
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/1
 description UPLINK to FIN-ES-MDF Gi1/0/5
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 ip dhcp snooping trust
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
interface Vlan99
 description switch management
 ip address 10.21.99.11 255.255.255.0
!
ip default-gateway 10.21.99.1
no ip http server
no ip http secure-server
ip ssh version 2
!
snmp-server community <removed> RO
snmp-server location Finlay Elementary, East hall custodial closet
!
banner login ^C
Trans-Pecos Schools Technology Cooperative. Authorized use only.
^C
!
line con 0
 exec-timeout 15 0
 stopbits 1
line vty 0 4
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.21.99.1
!
end
```

## FIN-HS-IDF1.cfg

[Open the file](inputs/FIN-HS-IDF1.cfg) · CFG file, 18 KB

```
! FIN-HS-IDF1.cfg   built by A. Lopez 2026-09-14   for C9200L-48P-4G, IOS XE 17.12.05
! Copy for reading. Secrets and community strings removed. Load the copy on the share.
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname FIN-HS-IDF1
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
!
enable secret 9 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization console
aaa authorization exec default local
!
clock timezone MST -7 0
clock summer-time MDT recurring
switch 1 provision c9200l-48p-4g
switch 2 provision c9200l-48p-4g
!
no ip routing
no ip domain lookup
ip domain name net.tpschooltech.org
!
ip dhcp snooping vlan 10,20,30,40,50,60
no ip dhcp snooping information option
ip dhcp snooping
vtp mode transparent
!
license boot level network-essentials addon dna-essentials
!
username tpstc-net privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
lldp run
!
vlan 10
 name STAFF
!
vlan 20
 name STUDENT
!
vlan 30
 name VOICE
!
vlan 40
 name AP-MGMT
!
vlan 50
 name CAMERAS
!
vlan 60
 name FACILITIES
!
vlan 99
 name SWITCH-MGMT
!
vlan 999
 name UNUSED
!
interface Port-channel1
 description UPLINK to FIN-HS-MDF Po11
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Data-voice 1-01
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description Data-voice 1-02
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description Data-voice 1-03
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description Data-voice 1-04
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description Data-voice 1-05
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description Data-voice 1-06
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description Data-voice 1-07
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description Data-voice 1-08
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description Data-voice 1-09
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description Data-voice 1-10
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description Data-voice 1-11
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description Data-voice 1-12
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description Data-voice 1-13
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description Data-voice 1-14
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description Data-voice 1-15
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description Data-voice 1-16
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description Data-voice 1-17
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description Data-voice 1-18
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description Data-voice 1-19
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description Data-voice 1-20
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description Data-voice 1-21
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description Data-voice 1-22
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description Data-voice 1-23
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description Data-voice 1-24
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description Data-voice 1-25
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description Data-voice 1-26
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description Data-voice 1-27
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description Data-voice 1-28
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description Data-voice 1-29
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description Data-voice 1-30
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description Data-voice 1-31
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description Data-voice 1-32
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description Data-voice 1-33
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description Data-voice 1-34
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description Data-voice 1-35
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description Data-voice 1-36
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet1/0/37
 description AP 1-37
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/38
 description AP 1-38
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/39
 description AP 1-39
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/40
 description AP 1-40
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/41
 description AP 1-41
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/42
 description CAM 1-42
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/43
 description CAM 1-43
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/44
 description CAM 1-44
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/45
 description CAM 1-45
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/46
 description Paging-bell
 switchport access vlan 60
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet1/0/47
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/1
 description UPLINK to FIN-HS-MDF Gi1/0/5
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 channel-group 1 mode active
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
interface GigabitEthernet2/0/1
 description Data-voice 2-01
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/2
 description Data-voice 2-02
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/3
 description Data-voice 2-03
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/4
 description Data-voice 2-04
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/5
 description Data-voice 2-05
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/6
 description Data-voice 2-06
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/7
 description Data-voice 2-07
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/8
 description Data-voice 2-08
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/9
 description Data-voice 2-09
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/10
 description Data-voice 2-10
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/11
 description Data-voice 2-11
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/12
 description Data-voice 2-12
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/13
 description Data-voice 2-13
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/14
 description Data-voice 2-14
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/15
 description Data-voice 2-15
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/16
 description Data-voice 2-16
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/17
 description Data-voice 2-17
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/18
 description Data-voice 2-18
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/19
 description Data-voice 2-19
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/20
 description Data-voice 2-20
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/21
 description Data-voice 2-21
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/22
 description Data-voice 2-22
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/23
 description Data-voice 2-23
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/24
 description Data-voice 2-24
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/25
 description Data-voice 2-25
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/26
 description Data-voice 2-26
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/27
 description Data-voice 2-27
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/28
 description Data-voice 2-28
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 30
 spanning-tree portfast
!
interface GigabitEthernet2/0/29
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/30
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/31
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/32
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/33
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/34
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/35
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/36
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/37
 description AP 2-37
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet2/0/38
 description AP 2-38
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet2/0/39
 description AP 2-39
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet2/0/40
 description AP 2-40
 switchport trunk native vlan 40
 switchport trunk allowed vlan 10,20,40
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet2/0/41
 description CAM 2-41
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/42
 description CAM 2-42
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/43
 description CAM 2-43
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/44
 description CAM 2-44
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/45
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/46
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/47
 description Door ctl Main
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet2/0/48
 description HVAC
 switchport access vlan 60
 switchport mode access
 speed 100
 duplex full
 spanning-tree portfast
!
interface GigabitEthernet2/1/1
 description UPLINK to FIN-HS-MDF Gi1/0/6
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,40,50,60,99
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet2/1/2
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/3
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/4
 description unused
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 description switch management
 ip address 10.22.99.11 255.255.255.0
!
ip default-gateway 10.22.99.1
no ip http server
no ip http secure-server
ip ssh version 2
!
snmp-server community <removed> RO
snmp-server location Finlay High School, Main building rm 118A
!
banner login ^C
Trans-Pecos Schools Technology Cooperative. Authorized use only.
^C
!
line con 0
 exec-timeout 15 0
 stopbits 1
line vty 0 4
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.22.99.1
!
end
```

## NP-000\_format\_and\_change\_rules.docx

[Open the file](inputs/NP-000_format_and_change_rules.docx) · Word document, 39 KB

#### NP-000 Network procedures: format and change rules

| **Document**   | NP-000                                                      |
|----------------|-------------------------------------------------------------|
| **Revision**   | 4                                                           |
| **Date**       | August 4, 2025                                              |
| **Owner**      | Elizabeth Ortega, Director of Network Services              |
| **Applies to** | Everyone who writes or uses a network procedure (NP series) |

##### 1. Format

Procedures are Word documents on letter paper. They get printed and carried, so they have to work in black and white and without a laptop open beside them. Each one starts with a block like the one above (document, revision, date, author, approved by) and has the number, revision and page count on every page. A new procedure goes out as Rev 1. Elizabeth signs it before anyone uses it in a school.

Sections, in this order:

| **Section**              | **What goes in it**                                                      |
|--------------------------|--------------------------------------------------------------------------|
| 1 Purpose and scope      | What the job is, which equipment and sites, and what it does not cover.  |
| 2 People and notice      | Who does it, who is told, and when.                                      |
| 3 Tools, parts and files | A list the tech can pack from.                                           |
| 4 Safety and cautions    | What can hurt someone, or take a school down.                            |
| 5 Work before the visit  | Anything done at the office.                                             |
| 6 On-site procedure      | The steps.                                                               |
| 7 Checks                 | How the tech knows it worked. Pass or fail for each.                     |
| 8 Back-out               | When to stop, and how to put it back the way it was.                     |
| 9 Troubleshooting        | What the tech sees, likely cause, what to do, and when to stop and call. |
| 10 Records               | What is written down and where it goes.                                  |
| Attachments              | Site data, port tables, sign-off sheet.                                  |

##### 2. Writing the steps

- One action to a step. Number the steps so that two people on the phone can say "I am at 6.14".

- Give commands exactly as typed, in a fixed-width font, with anything the tech has to fill in marked clearly.

- After a command or an action that can go wrong, say what the tech should see.

- Put a caution before the step it belongs to, not after.

- Give a time for each stage.

- No passwords, SNMP strings or keys in any procedure. Say where they are kept. The bench password and the switch login are on the card in the crew kit.

- Write for a field tech who can rack, patch and use a console cable, and who may not have seen this equipment before.

##### 3. Change rules for school campuses

- Work that takes service down is done Monday to Thursday, 4:30 pm to 8:30 pm. No Fridays, and no evening when the building has a public event.

- Service is back by 8:30 pm, on the new equipment or the old. Every procedure gives the clock time by which the crew has to decide to back out. Count back from 8:30 by the back-out time.

- Use a back-out time that somebody has really timed. If the timing was for one switch and the job is a stack, add 15 minutes for each extra switch.

- The campus contact gets two school days' notice by email, with the rooms and systems that will be down, and a call on the day before anything is unplugged.

- Desk phones go down with the closet, and so does 911 from those phones. Before the cut, the crew tells the front office and anyone still in the affected rooms, and makes sure the campus contact has a working cell phone in hand. After the cut, dial 933 from one phone in the affected area. It reads back the address that 911 would get. It has to be the right campus.

- Bells and paging get a live test with the campus contact before the crew leaves. Doors with badge readers get a badge test.

- Nobody leaves a campus with a check failed unless Elizabeth has agreed to it by phone.

##### 4. Equipment and records

- Nearly all campus switches are E-rate purchases. Record the serial number, asset tag, campus and room of every switch that goes in or comes out. The signed sheet is scanned to the E-rate inventory folder the next working day.

- A switch that has been taken out stays at the campus, labeled with its hostname and the date, for five school days. It is the spare if the new one fails. After that it comes back to the office to be wiped.

- Save the before and after captures as text files named with the hostname and date, for example FIN-ES-IDF1_2026-09-10_before.txt, in the procedure's folder on \\files\network.

- The monitoring system (LibreNMS) is checked before the crew leaves. The closet should be green.

## closet\_switch\_schedule.xlsx

[Open the file](inputs/closet_switch_schedule.xlsx) · Excel workbook, 12 KB

**Sheet: Closets**

| Closet switch replacement, 2026-27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Port counts are from the May 2026 survey, copper ports in use, uplink not counted. Uplink ports are as labeled on the OLD switch. Updated 9/16/26 EO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Closet / hostname | District | Campus | Location | Install date | Old switch | New switch | Mgmt IP (VLAN 99, /24, same as today) | Gateway | Uplink port, old switch | Connects to | Uplink cable | New optics | Ports in use | Phones | APs |
| FIN-ES-IDF1 | Finlay ISD | Finlay Elementary | East hall, custodial closet | DONE 9/10 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.21.99.11 | 10.21.99.1 | Gi1/0/49 | FIN-ES-MDF Gi1/0/5 | OM3 multimode | 1 x GLC-SX-MMD | 31 | 20 | 5 |
| FIN-ES-IDF2 | Finlay ISD | Finlay Elementary | Library workroom | 2026-09-28 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.21.99.12 | 10.21.99.1 | Gi1/0/25 | FIN-ES-MDF Gi1/0/6 | OM3 multimode | 1 x GLC-SX-MMD | 16 | 9 | 3 |
| FIN-HS-IDF1 | Finlay ISD | Finlay High School | Main building, rm 118A | 2026-10-01 | 2 x WS-C2960X-48FPS-L (stack) | 2 x C9200L-48P-4G-E (stack) | 10.22.99.11 | 10.22.99.1 | Gi1/0/49 + Gi2/0/49 (Po1) | FIN-HS-MDF Po11 (Gi1/0/5 + Gi1/0/6) | OM3 multimode | 2 x GLC-SX-MMD | 71 | 44 | 9 |
| FIN-HS-IDF2 | Finlay ISD | Finlay High School | CTE / ag shop | 2026-09-29 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.22.99.12 | 10.22.99.1 | Gi1/0/49 | FIN-HS-MDF Gi1/0/7 | OM3 multimode | 1 x GLC-SX-MMD | 29 | 14 | 5 |
| FIN-HS-IDF3 | Finlay ISD | Finlay High School | Field house | 2026-09-30 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.22.99.13 | 10.22.99.1 | Gi1/0/25 | FIN-HS-MDF Gi1/0/8 | OS2 single-mode | 1 x GLC-LH-SMD | 11 | 3 | 2 |
| ACA-ES-IDF1 | Acala ISD | Acala Elementary | Cafeteria hall | 2026-10-05 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.31.99.11 | 10.31.99.1 | Gi1/0/49 | ACA-ES-MDF Gi1/0/3 | OM3 multimode | 1 x GLC-SX-MMD | 34 | 21 | 6 |
| ACA-ES-IDF2 | Acala ISD | Acala Elementary | 2nd grade wing | 2026-10-06 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.31.99.12 | 10.31.99.1 | Gi1/0/25 | ACA-ES-MDF Gi1/0/4 | OM3 multimode | 1 x GLC-SX-MMD | 18 | 11 | 4 |
| ACA-HS-IDF1 | Acala ISD | Acala Jr/Sr High | Admin, rm 101 | 2026-10-07 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.32.99.11 | 10.32.99.1 | Gi1/0/49 + Gi1/0/50 (Po1) | ACA-HS-MDF Po11 (Gi1/0/3 + Gi1/0/4) | OM3 multimode | 2 x GLC-SX-MMD | 41 | 27 | 5 |
| ACA-HS-IDF2 | Acala ISD | Acala Jr/Sr High | Gym mezzanine | 2026-10-08 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.32.99.12 | 10.32.99.1 | Gi1/0/49 | ACA-HS-MDF Gi1/0/5 | OM3 multimode | 1 x GLC-SX-MMD | 27 | 12 | 5 |
| ACA-HS-IDF3 | Acala ISD | Acala Jr/Sr High | Portables P1-P4 | 2026-10-13 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.32.99.13 | 10.32.99.1 | Gi1/0/24 | ACA-HS-IDF2 Gi1/0/47 | Copper Cat 6 | none | 12 | 4 | 4 |
| COR-K12-IDF1 | Cornudas ISD | Cornudas School (PK-12) | Main building, rm 9 | 2026-10-14 | 2 x WS-C2960X-48FPS-L (stack) | 2 x C9200L-48P-4G-E (stack) | 10.41.99.11 | 10.41.99.1 | Gi1/0/49 + Gi2/0/49 (Po1) | COR-K12-MDF Po11 (Gi1/0/3 + Gi1/0/4) | OM3 multimode | 2 x GLC-SX-MMD | 63 | 38 | 8 |
| COR-K12-IDF2 | Cornudas ISD | Cornudas School (PK-12) | Old band hall | 2026-10-15 | WS-C2960X-48FPS-L | C9200L-24P-4G-E | 10.41.99.12 | 10.41.99.1 | Gi1/0/49 | COR-K12-MDF Gi1/0/5 | OM3 multimode | 1 x GLC-SX-MMD | 17 | 8 | 3 |
| COR-K12-IDF3 | Cornudas ISD | Cornudas School (PK-12) | Bus barn | 2026-10-19 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.41.99.13 | 10.41.99.1 | Gi1/0/28 | COR-K12-MDF Gi1/0/6 | OM3 multimode | 1 x GLC-SX-MMD | 8 | 2 | 1 |
| LAS-K12-IDF1 | Lasca ISD | Lasca School (PK-12) | Main hall | 2026-10-20 | WS-C2960X-48FPS-L | C9200L-48P-4G-E | 10.51.99.11 | 10.51.99.1 | Gi1/0/52 | LAS-K12-MDF Gi1/0/3 | OM3 multimode | 1 x GLC-SX-MMD | 36 | 22 | 6 |
| LAS-K12-IDF2 | Lasca ISD | Lasca School (PK-12) | Gym | 2026-10-21 | WS-C2960X-24PS-L | C9200L-24P-4G-E | 10.51.99.12 | 10.51.99.1 | Gi1/0/25 | LAS-K12-MDF Gi1/0/4 | OM3 multimode | 1 x GLC-SX-MMD | 13 | 4 | 3 |

… (more columns in the original file)

**Sheet: Fixed ports**

| Building systems on closet switches |   |   |   |   |
|---|---|---|---|---|
| Not phones, PCs, APs or cameras. Port numbers are the old switch. |   |   |   |   |
| Closet | Port | What it is | Speed / duplex | VLAN |
| FIN-ES-IDF1 | Gi1/0/44 | Paging/bell controller | 100 / full | 60 |
| FIN-ES-IDF1 | Gi1/0/45 | Door controller, east entry | auto | 60 |
| FIN-ES-IDF2 | Gi1/0/23 | Door controller, library entry | auto | 60 |
| FIN-HS-IDF1 | Gi1/0/46 | Paging/bell controller | 100 / full | 60 |
| FIN-HS-IDF1 | Gi2/0/47 | Door controller, main entry | auto | 60 |
| FIN-HS-IDF1 | Gi2/0/48 | HVAC controller | 100 / full | 60 |
| FIN-HS-IDF2 | Gi1/0/46 | HVAC controller, shop | 100 / full | 60 |
| FIN-HS-IDF3 | Gi1/0/22 | Scoreboard controller | auto | 60 |
| ACA-ES-IDF1 | Gi1/0/44 | Paging/bell controller | 100 / full | 60 |
| ACA-ES-IDF1 | Gi1/0/45 | Door controller, front entry | auto | 60 |
| ACA-HS-IDF1 | Gi1/0/44 | Paging/bell controller | 100 / full | 60 |
| ACA-HS-IDF1 | Gi1/0/45 | Door controller, front entry | auto | 60 |
| ACA-HS-IDF2 | Gi1/0/46 | HVAC controller, gym | 100 / full | 60 |
| COR-K12-IDF1 | Gi1/0/46 | Paging/bell controller | 100 / full | 60 |
| COR-K12-IDF1 | Gi2/0/47 | Door controller, front entry | auto | 60 |
| COR-K12-IDF2 | Gi1/0/47 | HVAC controller, band hall (Gi1/0/24 on the new switch) | 100 / full | 60 |
| LAS-K12-IDF1 | Gi1/0/44 | Paging/bell controller | 100 / full | 60 |
| LAS-K12-IDF1 | Gi1/0/45 | Door controller, front entry | auto | 60 |
| LAS-K12-IDF2 | Gi1/0/23 | Door controller, gym entry | auto | 60 |

**Sheet: Port moves**

| COR-K12-IDF2, 48-port to 24-port |   |   |
|---|---|---|
| Config is built to this list. Every other closet keeps its copper port numbers. |   |   |
| Old port | New port | Device |
| Gi1/0/1 | Gi1/0/1 | Rm 20 phone + PC |
| Gi1/0/2 | Gi1/0/2 | Rm 20 printer |
| Gi1/0/5 | Gi1/0/3 | Rm 21 phone + PC |
| Gi1/0/6 | Gi1/0/4 | Rm 21 PC |
| Gi1/0/9 | Gi1/0/5 | Rm 22 phone + PC |
| Gi1/0/13 | Gi1/0/6 | Rm 23 phone + PC |
| Gi1/0/14 | Gi1/0/7 | Rm 23 PC |
| Gi1/0/18 | Gi1/0/8 | Rm 24 phone + PC |
| Gi1/0/21 | Gi1/0/9 | Band office phone + PC |
| Gi1/0/27 | Gi1/0/10 | Storage, phone |
| Gi1/0/30 | Gi1/0/11 | Stage, phone |
| Gi1/0/37 | Gi1/0/17 | AP hall |
| Gi1/0/38 | Gi1/0/18 | AP band hall |
| Gi1/0/41 | Gi1/0/19 | AP stage |
| Gi1/0/43 | Gi1/0/21 | Camera, rear door |
| Gi1/0/44 | Gi1/0/22 | Camera, lot |
| Gi1/0/47 | Gi1/0/24 | HVAC controller |
| Gi1/0/49 (uplink) | Gi1/1/1 | COR-K12-MDF Gi1/0/5 |

**Sheet: Contacts**

| Contacts |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Role | Organization | Phone | Email | Notes |
| Elizabeth Ortega | Director of Network Services | TPSTC | 915-555-0112 | eortega@tpschooltech.org | Approves procedures. Call for any stop or back-out. |
| Adaeze Lopez | Network Architect | TPSTC | 915-555-0118 | alopez@tpschooltech.org | Configs and design questions. On call evenings of installs. |
| Ryan Hughes | Senior Network Technician | TPSTC | 915-555-0121 | rhughes@tpschooltech.org | Did the pilot. |
| Hector Henderson | Field Technician | TPSTC | 915-555-0126 | hhenderson@tpschooltech.org | Install crew |
| Danielle Medina | Field Technician | TPSTC | 915-555-0127 | dmedina@tpschooltech.org | Install crew |
| Laura Peterson | Campus contact | Finlay ISD | 915-555-0151 | via district office | ES and HS. Has keys until 9 pm. |
| Olga Andrews | Campus contact | Acala ISD | 915-555-0162 | via district office | ES and HS. |
| Virginia Shaw | Campus contact | Cornudas ISD | 915-555-0173 | via district office |   |
| Deborah Johnston | Campus contact | Lasca ISD | 915-555-0184 | via district office | Also runs the after-school program, ends 5:15. |

## pilot\_console\_log.txt

[Open the file](inputs/pilot_console_log.txt) · text, 18 KB

```
=~=~=~=~=~=~=~= PuTTY log, R. Hughes laptop. Three sessions pasted together, long output cut where marked [...] =~=~=~=~=~=~=~=

################ 1. BENCH, El Paso office, Wed 2026-09-09.  New C9200L-48P-4G for FIN-ES-IDF1 ################

         --- System Configuration Dialog ---

Would you like to enter the initial configuration dialog? [yes/no]: no

  The enable secret is a password used to protect
  access to privileged EXEC and configuration modes.
[...]
  Enter enable secret: **********
  Confirm enable secret: **********
[0] Go to the IOS command prompt without saving this config.
[1] Return back to the setup without saving this config.
[2] Save this configuration to nvram and exit.

Enter your selection [2]: 0

Press RETURN to get started!

Switch>enable
Password:
Switch#show version | include Version|INSTALL
Cisco IOS XE Software, Version 17.06.04
[...]
*    1 52    C9200L-48P-4G      17.06.04          CAT9K_LITE_IOSXE      INSTALL
Switch#dir usbflash0: | include cat9k|cfg
   12  -rw-        553648412   Sep 8 2026 15:20:06 -06:00  cat9k_lite_iosxe.17.12.05.SPA.bin
   13  -rw-             9806   Sep 8 2026 15:41:30 -06:00  FIN-ES-IDF1.cfg
Switch#copy usbflash0:cat9k_lite_iosxe.17.12.05.SPA.bin flash:
Destination filename [cat9k_lite_iosxe.17.12.05.SPA.bin]?
Copy in progress...CCCCCCCCCCCCCCCCCCCCCCCCCCCC[...]
553648412 bytes copied in 347.118 secs (1594986 bytes/sec)
Switch#verify /md5 flash:cat9k_lite_iosxe.17.12.05.SPA.bin 5b0e9c7d41f2a86e3c915df07ab48e26
..............................[...]Done!
Verified (flash:cat9k_lite_iosxe.17.12.05.SPA.bin) = 5b0e9c7d41f2a86e3c915df07ab48e26
Switch#install add file flash:cat9k_lite_iosxe.17.12.05.SPA.bin activate commit
install_add_activate_commit: START
[...]
This operation may require a reload of the system. Do you want to proceed? [y/n]y
[...]
SUCCESS: install_add_activate_commit
[... reloads by itself, setup questions again, same answers ...]

Switch>enable
Switch#show version | include INSTALL
*    1 52    C9200L-48P-4G      17.12.05          CAT9K_LITE_IOSXE      INSTALL
Switch#copy usbflash0:FIN-ES-IDF1.cfg startup-config
Destination filename [startup-config]?
[OK]
Switch#reload

System configuration has been modified. Save? [yes/no]: yes
Building configuration...
[OK]
Proceed with reload? [confirm]
[... came back as a blank "Switch". see my notes. loaded the file again ...]

Switch#copy usbflash0:FIN-ES-IDF1.cfg startup-config
Destination filename [startup-config]?
[OK]
Switch#reload

System configuration has been modified. Save? [yes/no]: no
Proceed with reload? [confirm]
[...]

Trans-Pecos Schools Technology Cooperative. Authorized use only.

Username: tpstc-net
Password:
FIN-ES-IDF1#show vlan brief | include active
1    default                          active
10   STAFF                            active
20   STUDENT                          active
30   VOICE                            active
40   AP-MGMT                          active
50   CAMERAS                          active
60   FACILITIES                       active
99   SWITCH-MGMT                      active
999  UNUSED                           active
[port lists cut]

################ 2. ON SITE, Finlay Elementary, Thu 2026-09-10 ################

---- OLD SWITCH, before ----
FIN-ES-IDF1#show clock
16:36:12.480 MDT Thu Sep 10 2026
FIN-ES-IDF1#show version | include Model number|SW Version|2960X
*    1 52    WS-C2960X-48FPS-L  15.2(7)E7             C2960X-UNIVERSALK9-M
FIN-ES-IDF1#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      Rm 4 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      Rm 4 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      Rm 5 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      Rm 5 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      Rm 6 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      Rm 6 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      Rm 7 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      Rm 7 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      Rm 8 A             notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/10     Rm 8 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     Rm 9 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     Rm 9 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     Rm 10 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     Rm 10 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     Rm 11 A            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/16     Rm 11 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     Rm 12 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     Rm 12 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     Rm 13 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     Rm 13 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     Rm 14 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     Rm 14 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     Rm 15 A            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/24     Rm 15 B            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/25     Office 1           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     Office 2           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     Office 3           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     Office 4           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/29     Office 5           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/30     Office 6           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/31     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/32     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/33     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/34     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/35     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/36     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/37     AP Hall E1         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/38     AP Hall E2         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/39     AP Cafeteria       connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/40     AP Rm 7            connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/41     AP Rm 13           connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/42     CAM East door      connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/43     CAM Playground     connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/44     Paging-bell        connected    60           full    100 10/100/1000BaseTX
Gi1/0/45     Door ctl East      connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/46     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/49     UPLINK to FIN-ES-M connected    trunk      a-full a-1000 1000BaseSX SFP
Gi1/0/50                        notconnect   1            auto   auto Not Present
Gi1/0/51                        notconnect   1            auto   auto Not Present
Gi1/0/52                        notconnect   1            auto   auto Not Present

FIN-ES-IDF1#show interfaces status | count connected
Number of lines which match regexp = 33
[33 = 32 copper + the uplink. may survey says 31 copper so somebody added one]
FIN-ES-IDF1#show cdp neighbors gi1/0/49
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
FIN-ES-MDF.net.tpschooltech.org
                 Gig 1/0/49        141             R S I  C9300-24S Gig 1/0/5
FIN-ES-IDF1#show power inline | include Available
Available:740.0(w)  Used:162.4(w)  Remaining:577.6(w)

---- NEW SWITCH, in the rack ----
Username: tpstc-net
Password:
FIN-ES-IDF1#show interfaces status | include 1/1/
Gi1/1/1      UPLINK to FIN-ES-M notconnect   1            auto   auto unknown
Gi1/1/2      unused             disabled     999          auto   auto 1000BaseSX SFP
Gi1/1/3      unused             disabled     999          auto   auto unknown
Gi1/1/4      unused             disabled     999          auto   auto unknown
[SFP was in the second cage. moved SFP and fiber to the first one]
*Sep 10 17:51:20.114: %LINK-3-UPDOWN: Interface GigabitEthernet1/1/1, changed state to up
*Sep 10 17:51:21.116: %LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet1/1/1, changed state to up
FIN-ES-IDF1#show interfaces gi1/1/1 trunk

Port           Mode             Encapsulation  Status        Native vlan
Gi1/1/1        on               802.1q         trunking      999

Port           Vlans allowed on trunk
Gi1/1/1        10,20,30,40,50,60,99
[...]
FIN-ES-IDF1#ping 10.21.99.1
Type escape sequence to abort.
Sending 5, 100-byte ICMP Echos to 10.21.99.1, timeout is 2 seconds:
.!!!!
Success rate is 80 percent (4/5), round-trip min/avg/max = 1/1/2 ms
*Sep 10 17:54:02.551: %SPANTREE-2-BLOCK_BPDUGUARD: Received BPDU on port Gi1/0/17 with BPDU Guard enabled. Disabling port.
*Sep 10 17:54:02.551: %PM-4-ERR_DISABLE: bpduguard error detected on Gi1/0/17, putting Gi1/0/17 in err-disable state
FIN-ES-IDF1#show interfaces status err-disabled

Port         Name               Status       Reason               Err-disabled Vlans
Gi1/0/17     Rm 12 A            err-disabled bpduguard
FIN-ES-IDF1#conf t
FIN-ES-IDF1(config)#interface gi1/0/17
FIN-ES-IDF1(config-if)#shutdown
FIN-ES-IDF1(config-if)#no shutdown
FIN-ES-IDF1(config-if)#end
FIN-ES-IDF1#show interfaces gi1/0/44 status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/44     Paging-bell        connected    60         a-half  a-100 10/100/1000BaseTX
FIN-ES-IDF1#conf t
FIN-ES-IDF1(config)#interface gi1/0/44
FIN-ES-IDF1(config-if)#speed 100
FIN-ES-IDF1(config-if)#duplex full
FIN-ES-IDF1(config-if)#end
FIN-ES-IDF1#show ip ssh
SSH Disabled - version 2.0
%Please create RSA keys to enable SSH (and of atleast 2048 bits for SSH v2).
[...]
FIN-ES-IDF1#conf t
FIN-ES-IDF1(config)#crypto key generate rsa modulus 2048
The name for the keys will be: FIN-ES-IDF1.net.tpschooltech.org

% The key modulus size is 2048 bits
% Generating 2048 bit RSA keys, keys will be non-exportable...
[OK] (elapsed time was 3 seconds)
FIN-ES-IDF1(config)#end
FIN-ES-IDF1#show ip ssh | include SSH
SSH Enabled - version 2.0
FIN-ES-IDF1#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      Rm 4 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      Rm 4 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      Rm 5 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      Rm 5 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      Rm 6 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      Rm 6 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      Rm 7 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      Rm 7 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      Rm 8 A             notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/10     Rm 8 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     Rm 9 A             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     Rm 9 B             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     Rm 10 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     Rm 10 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     Rm 11 A            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/16     Rm 11 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     Rm 12 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     Rm 12 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     Rm 13 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     Rm 13 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     Rm 14 A            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     Rm 14 B            connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     Rm 15 A            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/24     Rm 15 B            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/25     Office 1           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     Office 2           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     Office 3           connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     Office 4           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/29     Office 5           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/30     Office 6           notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/31     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/32     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/33     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/34     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/35     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/36     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/37     AP Hall E1         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/38     AP Hall E2         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/39     AP Cafeteria       connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/40     AP Rm 7            connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/41     AP Rm 13           connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/42     CAM East door      connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/43     CAM Playground     connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/44     Paging-bell        connected    60           full    100 10/100/1000BaseTX
Gi1/0/45     Door ctl East      connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/46     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48     unused             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/1/1      UPLINK to FIN-ES-M connected    trunk      a-full a-1000 1000BaseSX SFP
Gi1/1/2      unused             disabled     999          auto   auto unknown
Gi1/1/3      unused             disabled     999          auto   auto unknown
Gi1/1/4      unused             disabled     999          auto   auto unknown

FIN-ES-IDF1#show interfaces status | count connected
Number of lines which match regexp = 33
FIN-ES-IDF1#show cdp neighbors gi1/1/1 | begin Device
Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
FIN-ES-MDF.net.tpschooltech.org
                 Gig 1/1/1         156             R S I  C9300-24S Gig 1/0/5
FIN-ES-IDF1#show power inline
Module   Available     Used     Remaining
          (Watts)     (Watts)    (Watts)
------   ---------   --------   ---------
1           740.0      171.3       568.7
[...]
FIN-ES-IDF1#write memory
Building configuration...
[OK]

################ 3. BENCH, El Paso office, Mon 2026-09-14.  Stack for FIN-HS-IDF1, with D. Medina ################
[both units already on 17.12.05, done one at a time like above. this is the unit that will be no. 2, on its own]

Switch#switch 1 renumber 2
WARNING: Changing the switch number may result in a
configuration change for that switch. The interface configuration
associated with the old switch number will remain as a provisioned
configuration. New Switch Number will be effective after next reload.
Do you want to continue?[y/n]? [yes]: y
Switch#reload
[... save no, confirm, let it come back, then power off both, stack cables on, power unit 1, then unit 2 ...]

[console on unit 1]
Switch#switch 1 priority 15
WARNING: Changing the switch priority may result in a configuration change for that switch. Do you want to continue?[y/n]? [yes]: y
Switch#copy usbflash0:FIN-HS-IDF1.cfg startup-config
Destination filename [startup-config]?
[OK]
Switch#reload

System configuration has been modified. Save? [yes/no]: no
[...]
FIN-HS-IDF1#show switch
Switch/Stack Mac Address : 7c21.0d3a.1e80 - Local Mac Address
Mac persistency wait time: Indefinite
                                             H/W   Current
Switch#   Role    Mac Address     Priority Version  State
-------------------------------------------------------------------------------------
*1       Active   7c21.0d3a.1e80     15     V01     Ready
 2       Standby  7c21.0d3b.4400     1      V01     Ready

FIN-HS-IDF1#show switch stack-ports
  Switch#    Port1       Port2
----------------------------------
    1         OK          OK
    2         OK          OK
FIN-HS-IDF1#conf t
FIN-HS-IDF1(config)#crypto key generate rsa modulus 2048
[...]
[OK] (elapsed time was 4 seconds)
FIN-HS-IDF1(config)#end
FIN-HS-IDF1#write memory
Building configuration...
[OK]
```

## pilot\_notes\_RHughes.docx

[Open the file](inputs/pilot_notes_RHughes.docx) · Word document, 39 KB

#### 9200L pilot, FIN-ES-IDF1, and the stack on the bench

Ryan Hughes, 9/15/26. For Adaeze, for the write-up. Console log is in the other file, same order as this.

##### Bench, Wed 9/9

- Console is the RJ45 with the blue cable, 9600 8N1, same as the old ones. USB stick goes in the front and shows up as usbflash0:. My own 128 GB stick was not seen at all. The small FAT32 ones in the crew kit are fine.

- They ship on 17.06.04. We are standardizing on 17.12.05. File is cat9k_lite_iosxe.17.12.05.SPA.bin, MD5 is 5b0e9c7d41f2a86e3c915df07ab48e26. Both are in \\files\network\NP-021\image.

- First power-up asks about an initial configuration dialog. Say no. It then makes you set an enable secret before it gives you a prompt. I used the bench password and picked 0, don't save. It goes away when our config is loaded.

- The upgrade reloads by itself at the end. Don't pull power, it may look dead for a few minutes.

- My mistake: after copying the config file to startup-config I typed reload, it asked "Save? \[yes/no\]" and I said yes. That writes the blank running config over the top of the file you just loaded. It came back as "Switch" and I had to load it again. The answer is NO.

- The config file does not carry the SSH key. I didn't know that until I was in the closet and couldn't SSH. Make the key on the bench, then write memory, and it stays. I did it that way for the stack.

- New SFP goes in on the bench. Leave the old SFP in the old switch, so if we have to go back it is ready to go.

- All 15 config files are in \\files\network\NP-021\configs, named by hostname. Adaeze rebuilt them on 9/11 and 9/14 after the pilot, so the paging speed fix below is already in them.

| **Bench, one switch**                                  | **Minutes** |
|--------------------------------------------------------|-------------|
| Unbox, serial and asset tag, power up, get to a prompt | 12          |
| Copy image from USB and check MD5                      | 8           |
| Install, reload, back to a prompt                      | 16          |
| Load config, reload, SSH key, save, look it over       | 14          |

##### On site, Thu 9/10

Laura Peterson let us in. Hector came for the second half.

| **Time**     | **What**                                                                                               |
|--------------|--------------------------------------------------------------------------------------------------------|
| 4:30         | Told the front office and Laura that phones and wifi in the east hall would be off. She had her cell.  |
| 4:35 to 4:55 | Before captures on the old switch, photos of the front, labeled every patch cord with its port number. |
| 4:58         | Pulled the fiber, then power. East hall down.                                                          |
| 5:19         | Old one out, new one in, ground wire on, powered up. Same rack unit, there was no spare space.         |
| 5:26         | Login prompt. Fiber in.                                                                                |
| 5:28 to 5:45 | Moved the patch cords across, same number to same number, 1 to 48.                                     |
| 5:51         | Found the fiber problem (below). Uplink up.                                                            |
| 5:53         | PCs on. Phones took about 4 more minutes, APs about 6.                                                 |
| 5:54 to 6:25 | Checks, and the fixes below.                                                                           |
| 6:35         | Saved, after photos, cleaned up, gone.                                                                 |

##### What went wrong

- Fiber. On the 2960-X the four SFP cages are 49 to 52, part of the same run of numbers. On the 9200L they are their own group, Gi1/1/1 to Gi1/1/4. First cage is 1. I had the SFP in the second cage, which is shut down in the config. Every light on the copper side was green and nothing worked, PCs had 169.254 addresses. Moved it to the first cage and it came right up. So old 49 is new 1/1/1, 50 is 1/1/2, 51 is 1/1/3, 52 is 1/1/4, and on the 24s old 25 to 28 go the same way. Copper ports keep their numbers.

- Room 12, port 17. A teacher had a little desktop switch with both wall jacks plugged into it. Nothing happened until Laura went round turning on power strips for the test, then 17 went err-disabled, bpduguard. The old switch never cared. We took the little switch out, put the PC straight on the wall jack, and did shut / no shut on 17. If you don't clear the cause it just trips again.

- Paging. Bell tone was choppy. The controller is fixed at 100/full and the new switch was on auto, so it landed on half duplex. Set speed 100, duplex full on port 44 and it cleaned up. If it ever shows a-half on one of the fixed ports, that's it.

- Two phones sat at "Registering". Unplugged them from the wall for ten seconds, plugged back in, fine.

- SSH, see above. Also PuTTY pops up a warning that the host key changed the first time you connect. That is expected, same address and a new switch.

- Survey said 31 ports in use, the before capture said 32. Go by the capture on the day.

##### Stack for FIN-HS-IDF1, bench only, Mon 9/14

Danielle and I did this one. It has not been in a closet yet.

- Upgrade each unit on its own first, so they are both on 17.12.05 before they ever see each other.

- Put a 1 and a 2 on them with the label maker. On the one that will be 2, switch 1 renumber 2 and reload. After that it keeps its number.

- Stack kit is C9200L-STACK-KIT, one per switch. Each has two adapters and a cable. Adapters go in the back with the power off.

- Cables make a ring. Stack port 1 on the top to stack port 2 on the bottom, and the other one the opposite way.

- Power on 1, then 2 right after. Set priority 15 on 1. Load the config once, on 1, and reload. It covers both.

- show switch should say Active and Standby, both Ready. show switch stack-ports should say OK four times.

- They travel as two separate boxes. At the school, stack cables go back on before any power.

- On a stack the uplinks are one in each switch, old 1/0/49 and 2/0/49, new 1/1/1 and 2/1/1.

- About 25 minutes on top of doing two singles.

##### Going back

Also on 9/14 we timed a back-out on the bench rack, one 48-port with every port patched. New one out, the old one back in with its own SFP, cords back by label, boot, and check. 35 minutes from saying "stop" to everything up. The old switch still has its own config, so there is nothing to load.

##### What I had with me

Console cable and USB adapter, laptop, crew kit (USB sticks, password card), \#2 Phillips, cage nuts and 10-32 and 12-24 screws, label maker and spare tape, flashlight, velcro, fiber cleaner pen and dust caps, spare LC jumpers, a tone and cable tester, badge from the front office, phone with a camera. Use the rack ears and the power cord that come in the new box. I also wanted a step stool and didn't have one.
