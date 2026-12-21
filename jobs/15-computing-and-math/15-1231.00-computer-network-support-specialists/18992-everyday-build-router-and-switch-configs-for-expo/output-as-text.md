# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SWIE26-CORE.txt

[Open the file](output/SWIE26-CORE.txt) · text, 10 KB

```
! SWIE26-CORE - Southwest Water & Irrigation Expo 2026
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname SWIE26-CORE
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
enable secret 9 $9$EqLrMUdH2WmnC5$XPI4HUawH7bEhBKVGBysjxvbeAA3k9UzXlA95uULtbQ
!
aaa new-model
!
aaa authentication login default local
aaa authorization exec default local 
!
aaa session-id common
clock timezone MST -7 0
switch 1 provision c9200l-24p-4g
!
no ip domain lookup
ip domain name show.ocotilloeventnet.com
!
login on-success log
vtp domain OCO-SHOW
vtp mode transparent
!
ip dhcp snooping vlan 10,20,30,50,101-103,202,204,205,207,209
no ip dhcp snooping information option
ip dhcp snooping
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
errdisable recovery cause bpduguard
errdisable recovery cause psecure-violation
errdisable recovery interval 300
!
username ocoadmin privilege 15 secret 9 $9$RntZoRH83YBZMQ$rogeXsetMqnlT9WcoFbRKBjzlGlE17gLnjo9zifruzz
username ocofloor privilege 5 secret 9 $9$NTLlZkGVxQYV57$bVf5a39wfOtb00J9ZHWwm9KAOyxfaApZGGDt0YbnG/l
!
redundancy
 mode sso
!
vlan 10
 name MGMT
!
vlan 20
 name OFFICE
!
vlan 30
 name SESSION
!
vlan 50
 name ATTENDEE-WIFI
!
vlan 101
 name SHARED-CORE
!
vlan 102
 name SHARED-A
!
vlan 103
 name SHARED-B
!
vlan 201
 name DED-7106
!
vlan 202
 name DED-7111
!
vlan 203
 name DED-7114
!
vlan 204
 name DED-7119
!
vlan 205
 name DED-7123
!
vlan 206
 name DED-7131
!
vlan 207
 name DED-7137
!
vlan 208
 name DED-7140
!
vlan 209
 name DED-7144
!
vlan 999
 name PARKED
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description C-01 / Registration / Badge printer 1 / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description C-02 / Registration / Badge printer 2 / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description C-03 / Registration / Badge printer 3 / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description C-04 / Registration / Registration desk L / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description C-05 / Registration / Registration desk R / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description C-06 / Show office / Show office desk / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description C-07 / Show office / Show office copier / SO-7101
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description C-08 / Foyer W / AP-01 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description C-09 / Foyer E / AP-02 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description C-10 / F-1 / Arizona Well Drillers Guild / SO-7105
 switchport access vlan 101
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description C-11 / F-2 / Desert Turf Alliance / SO-7110
 switchport access vlan 101
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description C-12 / F-3 / Maricopa Master Growers / SO-7118
 switchport access vlan 101
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description C-13 / F-4 / Phoenix Landscape Trades School / SO-7129
 switchport access vlan 101
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description C-14 / Ballroom stage / Show Mgmt - webcast / SO-7119
 switchport access vlan 204
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description C-15 / Ballroom L / AP-03 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description C-16 / Ballroom R / AP-04 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description C-17 / Room S101 / Session room lectern / SO-7102
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description C-18 / Room S102 / Session room lectern / SO-7102
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description C-19 / Room S103 / Session room lectern / SO-7102
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description C-20 / Room S104 / Session room lectern / SO-7102
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/23
 description NOC TEST PORT
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description TRUNK to SWIE26-RTR Gi0/0/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,50,101-103,201-209
 switchport mode trunk
 switchport nonegotiate
 power inline never
 spanning-tree portfast trunk
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/1
 description TRUNK to SWIE26-IDFA Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,102,201-203,205,208
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet1/1/2
 description TRUNK to SWIE26-IDFB Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,103,205-207,209
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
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
 ip address 10.2.10.2 255.255.255.0
!
ip default-gateway 10.2.10.1
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-ONLY
 10 permit 10.2.10.0 0.0.0.255
 20 deny   any log
!
logging host 10.2.10.50
!
snmp-server community 0c0t1ll0-ro RO MGMT-ONLY
snmp-server location Papago Crossing Conference Center - Room S114
!
control-plane
!
banner login ^C
SWIE26-CORE - Ocotillo Event Networks temporary show network - Southwest Water & Irrigation Expo 2026
Authorized staff only. Show help desk 602-555-0148.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.2.10.1
!
end
```

## SWIE26-IDFA.txt

[Open the file](output/SWIE26-IDFA.txt) · text, 16 KB

```
! SWIE26-IDFA - Southwest Water & Irrigation Expo 2026
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname SWIE26-IDFA
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
enable secret 9 $9$EqLrMUdH2WmnC5$XPI4HUawH7bEhBKVGBysjxvbeAA3k9UzXlA95uULtbQ
!
aaa new-model
!
aaa authentication login default local
aaa authorization exec default local 
!
aaa session-id common
clock timezone MST -7 0
switch 1 provision c9200l-48p-4g
!
no ip domain lookup
ip domain name show.ocotilloeventnet.com
!
login on-success log
vtp domain OCO-SHOW
vtp mode transparent
!
ip dhcp snooping vlan 10,50,102,202,205
no ip dhcp snooping information option
ip dhcp snooping
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
errdisable recovery cause bpduguard
errdisable recovery cause psecure-violation
errdisable recovery interval 300
!
username ocoadmin privilege 15 secret 9 $9$RntZoRH83YBZMQ$rogeXsetMqnlT9WcoFbRKBjzlGlE17gLnjo9zifruzz
username ocofloor privilege 5 secret 9 $9$NTLlZkGVxQYV57$bVf5a39wfOtb00J9ZHWwm9KAOyxfaApZGGDt0YbnG/l
!
redundancy
 mode sso
!
vlan 10
 name MGMT
!
vlan 50
 name ATTENDEE-WIFI
!
vlan 102
 name SHARED-A
!
vlan 201
 name DED-7106
!
vlan 202
 name DED-7111
!
vlan 203
 name DED-7114
!
vlan 205
 name DED-7123
!
vlan 208
 name DED-7140
!
vlan 999
 name PARKED
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description A-01 / 104 / Casa Grande Drip Supply / SO-7104
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description A-02 / 115 / Agave Pump & Motor / SO-7111
 switchport access vlan 202
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description A-03 / 122 / Salt Creek Meter Co. / SO-7112
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description A-04 / 133 / Dos Cabezas Fertigation / SO-7126
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description A-05 / Column C2 / AP-05 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description A-06 / 140 / Tonto Rim Excavating / SO-7138
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description A-07 / 232 / Kingman Poly Tank / SO-7132
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description A-08 / 226 / Palo Brea Water Analytics / SO-7140
 switchport access vlan 208
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description A-09 / 215 / Pima Sprinkler Parts / SO-7120
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description A-10 / 209 / Hassayampa Pipe & Fitting / SO-7108
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description A-11 / 209 / Hassayampa Pipe & Fitting / SO-7108
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description A-12 / Column C5 / AP-06 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description A-13 / Column C6 / SPARE
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/14
 description A-14 / 301 / Sonoran Flow Controls / SO-7106
 switchport access vlan 201
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description A-15 / 301 / Sonoran Flow Controls / SO-7106
 switchport access vlan 201
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description A-16 / 309 / Bisbee Brass Nozzle / SO-7136
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description A-17 / 318 / Tres Alamos Nursery Tech / SO-7115
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description A-18 / Column E3 / AP-07 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description A-19 / 326 / Rincon Leak Detection / SO-7125
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description A-20 / 336 / Quartzsite Water Haulers / SO-7142
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/21
 description A-21 / 424 / ORDER CANCELLED / SO-7134
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/22
 description A-22 / 418 / Verde Valley Irrigation Supply / SO-7123
 switchport access vlan 205
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/23
 description A-23 / Column G2 / AP-08 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description A-24 / 405 / Canyon Lake Hose & Reel / SO-7121
 switchport access vlan 102
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/25
 description A-25 / Column G5 / AP-09 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/26
 description A-26 / 412 / HydroLogic Telemetry / SO-7114
 switchport access vlan 203
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/27
 description A-27 / 412 / HydroLogic Telemetry / SO-7114
 switchport access vlan 203
 switchport mode access
 switchport nonegotiate
 power inline auto
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/28
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/29
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/30
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/31
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/32
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/33
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/34
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/35
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/37
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/38
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/39
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/40
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/41
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/42
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/43
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/44
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/45
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/46
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/47
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/48
 description NOC TEST PORT
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/1/1
 description TRUNK to SWIE26-CORE Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,102,201-203,205,208
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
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
 ip address 10.2.10.3 255.255.255.0
!
ip default-gateway 10.2.10.1
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-ONLY
 10 permit 10.2.10.0 0.0.0.255
 20 deny   any log
!
logging host 10.2.10.50
!
snmp-server community 0c0t1ll0-ro RO MGMT-ONLY
snmp-server location Papago Crossing Conference Center - Room N207
!
control-plane
!
banner login ^C
SWIE26-IDFA - Ocotillo Event Networks temporary show network - Southwest Water & Irrigation Expo 2026
Authorized staff only. Show help desk 602-555-0148.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.2.10.1
!
end
```

## SWIE26-IDFB.txt

[Open the file](output/SWIE26-IDFB.txt) · text, 16 KB

```
! SWIE26-IDFB - Southwest Water & Irrigation Expo 2026
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname SWIE26-IDFB
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
enable secret 9 $9$EqLrMUdH2WmnC5$XPI4HUawH7bEhBKVGBysjxvbeAA3k9UzXlA95uULtbQ
!
aaa new-model
!
aaa authentication login default local
aaa authorization exec default local 
!
aaa session-id common
clock timezone MST -7 0
switch 1 provision c9200l-48p-4g
!
no ip domain lookup
ip domain name show.ocotilloeventnet.com
!
login on-success log
vtp domain OCO-SHOW
vtp mode transparent
!
ip dhcp snooping vlan 10,50,103,205,207,209
no ip dhcp snooping information option
ip dhcp snooping
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
errdisable recovery cause bpduguard
errdisable recovery cause psecure-violation
errdisable recovery interval 300
!
username ocoadmin privilege 15 secret 9 $9$RntZoRH83YBZMQ$rogeXsetMqnlT9WcoFbRKBjzlGlE17gLnjo9zifruzz
username ocofloor privilege 5 secret 9 $9$NTLlZkGVxQYV57$bVf5a39wfOtb00J9ZHWwm9KAOyxfaApZGGDt0YbnG/l
!
redundancy
 mode sso
!
vlan 10
 name MGMT
!
vlan 50
 name ATTENDEE-WIFI
!
vlan 103
 name SHARED-B
!
vlan 205
 name DED-7123
!
vlan 206
 name DED-7131
!
vlan 207
 name DED-7137
!
vlan 209
 name DED-7144
!
vlan 999
 name PARKED
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description B-01 / 512 / Ironwood Filtration / SO-7107
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description B-02 / 517 / Verde Valley Irrigation Supply / SO-7123
 switchport access vlan 205
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description B-03 / 524 / Yavapai Ditch Lining / SO-7116
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description B-04 / Column J2 / AP-10 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description B-05 / 529 / Blue Mesa Greenhouse / SO-7127
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description B-06 / 538 / Santan Booster Pumps / SO-7141
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description B-07 / 641 / Vulture Peak Controls / SO-7145
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description B-08 / 633 / ORDER CANCELLED / SO-7128
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/9
 description B-09 / 626 / Agua Dulce Softeners / SO-7133
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description B-10 / Column J5 / AP-11 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description B-11 / 620 / Gila Basin Aerial Survey / SO-7137
 switchport access vlan 207
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description B-12 / 611 / Arroyo Soil Sensors / SO-7122
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description B-13 / 605 / Catalina Backflow Testing / SO-7109
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description B-14 / 702 / Copper State SCADA / SO-7131
 switchport access vlan 206
 switchport mode access
 switchport nonegotiate
 power inline never
 speed 100
 duplex full
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description B-15 / 708 / Mesquite Trenching / SO-7124
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description B-16 / Column L3 / AP-12 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description B-17 / 714 / Bajada Solar Pumping / SO-7113
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description B-18 / 720 / Sunflower Rain Harvesting / SO-7135
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description B-19 / 731 / Gila Bend Hay Moisture / SO-7143
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description B-20 / Column L6 / SPARE
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/21
 description B-21 / 824 / Painted Rock Geotextile / SO-7139
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/22
 description B-22 / 815 / Superstition Tank & Liner / SO-7144
 switchport access vlan 209
 switchport mode access
 switchport nonegotiate
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/23
 description B-23 / Column N2 / AP-13 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description B-24 / 807 / Sierra Estrella Weirs / SO-7130
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/25
 description B-25 / 803 / White Tank Chemical Feed / SO-7117
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/26
 description B-26 / 803 / White Tank Chemical Feed / SO-7117
 switchport access vlan 103
 switchport mode access
 switchport nonegotiate
 switchport protected
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 power inline never
 no cdp enable
 no lldp transmit
 no lldp receive
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/27
 description B-27 / Column N5 / AP-14 / SO-7103
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/28
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/29
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/30
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/31
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/32
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/33
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/34
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/35
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/37
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/38
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/39
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/40
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/41
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/42
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/43
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/44
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/45
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/46
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/47
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/48
 description NOC TEST PORT
 switchport access vlan 10
 switchport mode access
 switchport nonegotiate
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/1/1
 description TRUNK to SWIE26-CORE Gi1/1/2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,103,205-207,209
 switchport mode trunk
 switchport nonegotiate
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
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
 ip address 10.2.10.4 255.255.255.0
!
ip default-gateway 10.2.10.1
ip forward-protocol nd
no ip http server
no ip http secure-server
ip ssh version 2
!
ip access-list standard MGMT-ONLY
 10 permit 10.2.10.0 0.0.0.255
 20 deny   any log
!
logging host 10.2.10.50
!
snmp-server community 0c0t1ll0-ro RO MGMT-ONLY
snmp-server location Papago Crossing Conference Center - Room S231
!
control-plane
!
banner login ^C
SWIE26-IDFB - Ocotillo Event Networks temporary show network - Southwest Water & Irrigation Expo 2026
Authorized staff only. Show help desk 602-555-0148.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
!
ntp server 10.2.10.1
!
end
```

## SWIE26-PATCH.xlsx

[Open the file](output/SWIE26-PATCH.xlsx) · Excel workbook, 18 KB

**Sheet: CORE**

| Port | Drop | Location | Exhibitor or use | Order | Service | VLAN | Address | PoE | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Gi1/0/1 | C-01 | Registration | Badge printer 1 | SO-7101 | OFC | 20 | DHCP | Off | REG-PRN1, MAC 00:07:4D:8E:20:1B, reserved 10.2.20.11. 25 / 25 Mbps shared by all office drops |
| Gi1/0/2 | C-02 | Registration | Badge printer 2 | SO-7101 | OFC | 20 | DHCP | Off | REG-PRN2, MAC 00:07:4D:8E:1F:D4, reserved 10.2.20.12. 25 / 25 Mbps shared by all office drops |
| Gi1/0/3 | C-03 | Registration | Badge printer 3 | SO-7101 | OFC | 20 | DHCP | Off | REG-PRN3, MAC 00:07:4D:91:6A:07, reserved 10.2.20.13. 25 / 25 Mbps shared by all office drops |
| Gi1/0/4 | C-04 | Registration | Registration desk L | SO-7101 | OFC | 20 | DHCP | Off | 25 / 25 Mbps shared by all office drops |
| Gi1/0/5 | C-05 | Registration | Registration desk R | SO-7101 | OFC | 20 | DHCP | Off | 25 / 25 Mbps shared by all office drops |
| Gi1/0/6 | C-06 | Show office | Show office desk | SO-7101 | OFC | 20 | DHCP | Off | 25 / 25 Mbps shared by all office drops |
| Gi1/0/7 | C-07 | Show office | Show office copier | SO-7101 | OFC | 20 | DHCP | Off | 25 / 25 Mbps shared by all office drops |
| Gi1/0/8 | C-08 | Foyer W | AP-01 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/9 | C-09 | Foyer E | AP-02 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/10 | C-10 | F-1 | Arizona Well Drillers Guild | SO-7105 | WS | 101 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/11 | C-11 | F-2 | Desert Turf Alliance | SO-7110 | WS | 101 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/12 | C-12 | F-3 | Maricopa Master Growers | SO-7118 | WS | 101 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/13 | C-13 | F-4 | Phoenix Landscape Trades School | SO-7129 | WS | 101 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/14 | C-14 | Ballroom stage | Show Mgmt - webcast | SO-7119 | DP | 204 | DHCP | Off | 10 down / 50 up Mbps. Stage left, cue desk |
| Gi1/0/15 | C-15 | Ballroom L | AP-03 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/16 | C-16 | Ballroom R | AP-04 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/17 | C-17 | Room S101 | Session room lectern | SO-7102 | SES | 30 | DHCP | Off | 25 / 25 Mbps shared by all session drops |
| Gi1/0/18 | C-18 | Room S102 | Session room lectern | SO-7102 | SES | 30 | DHCP | Off | 25 / 25 Mbps shared by all session drops |
| Gi1/0/19 | C-19 | Room S103 | Session room lectern | SO-7102 | SES | 30 | DHCP | Off | 25 / 25 Mbps shared by all session drops |
| Gi1/0/20 | C-20 | Room S104 | Session room lectern | SO-7102 | SES | 30 | DHCP | Off | 25 / 25 Mbps shared by all session drops |
| Gi1/0/21 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/22 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/23 |   | MDF S114 | NOC TEST PORT |   | MGMT | 10 | DHCP | On | Our laptops only |
| Gi1/0/24 | U-3 | MDF S114 | TRUNK to SWIE26-RTR Gi0/0/1 |   | TRUNK | 10,20,30,50,101-103,201-209 | Trunk | Off | Native VLAN 999. Cat6 patch in the rack. Venue fiber (U-4, rack 3 panel F2 port 11) goes to router Gi0/0/0, never to a switch |
| Gi1/1/1 | U-1 | MDF S114 | TRUNK to SWIE26-IDFA Gi1/1/1 |   | TRUNK | 10,50,102,201-203,205,208 | Trunk | n/a | Native VLAN 999. SM fiber, house pair 7-8, 1000BASE-LX both ends |
| Gi1/1/2 | U-2 | MDF S114 | TRUNK to SWIE26-IDFB Gi1/1/1 |   | TRUNK | 10,50,103,205-207,209 | Trunk | n/a | Native VLAN 999. SM fiber, house pair 3-4, 1000BASE-LX both ends |
| Gi1/1/3 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |
| Gi1/1/4 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |

**Sheet: IDF-A**

| Port | Drop | Location | Exhibitor or use | Order | Service | VLAN | Address | PoE | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Gi1/0/1 | A-01 | 104 | Casa Grande Drip Supply | SO-7104 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/2 | A-02 | 115 | Agave Pump &amp; Motor | SO-7111 | DP | 202 | DHCP | Off | 20 down / 20 up Mbps |
| Gi1/0/3 | A-03 | 122 | Salt Creek Meter Co. | SO-7112 | WS | 102 | DHCP | Off | Card reader only. One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/4 | A-04 | 133 | Dos Cabezas Fertigation | SO-7126 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/5 | A-05 | Column C2 | AP-05 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/6 | A-06 | 140 | Tonto Rim Excavating | SO-7138 | WS | 102 | DHCP | Off | Drop at rear of booth. One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/7 | A-07 | 232 | Kingman Poly Tank | SO-7132 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/8 | A-08 | 226 | Palo Brea Water Analytics | SO-7140 | DS | 208 | Static | Off | 25 down / 25 up Mbps. Addresses on STATICS tab |
| Gi1/0/9 | A-09 | 215 | Pima Sprinkler Parts | SO-7120 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/10 | A-10 | 209 | Hassayampa Pipe &amp; Fitting | SO-7108 | WS | 102 | DHCP | Off | Two drops, for one payment terminal and one laptop. One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/11 | A-11 | 209 | Hassayampa Pipe &amp; Fitting | SO-7108 | WS | 102 | DHCP | Off | Two drops, for one payment terminal and one laptop. One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/12 | A-12 | Column C5 | AP-06 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/13 | A-13 | Column C6 | SPARE |   |   | 999 |   | Off | Shut down. Extra pull, coiled. Leave dark. |
| Gi1/0/14 | A-14 | 301 | Sonoran Flow Controls | SO-7106 | DS | 201 | Static | Off | 25 down / 25 up Mbps, both drops together. Addresses on STATICS tab |
| Gi1/0/15 | A-15 | 301 | Sonoran Flow Controls | SO-7106 | DS | 201 | Static | Off | 25 down / 25 up Mbps, both drops together. Addresses on STATICS tab |
| Gi1/0/16 | A-16 | 309 | Bisbee Brass Nozzle | SO-7136 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/17 | A-17 | 318 | Tres Alamos Nursery Tech | SO-7115 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/18 | A-18 | Column E3 | AP-07 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/19 | A-19 | 326 | Rincon Leak Detection | SO-7125 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/20 | A-20 | 336 | Quartzsite Water Haulers | SO-7142 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/21 | A-21 | 424 | ORDER CANCELLED | SO-7134 |   | 999 |   | Off | Shut down. Pulled, coiled and tagged. Leave dark. |
| Gi1/0/22 | A-22 | 418 | Verde Valley Irrigation Supply | SO-7123 | DP | 205 | DHCP | Off | Same network as B-02, booth 517. 30 down / 30 up Mbps, both booths together |
| Gi1/0/23 | A-23 | Column G2 | AP-08 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/24 | A-24 | 405 | Canyon Lake Hose &amp; Reel | SO-7121 | WS | 102 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/25 | A-25 | Column G5 | AP-09 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/26 | A-26 | 412 | HydroLogic Telemetry | SO-7114 | DS | 203 | Static | Off | Exhibitor's own firewall, no PoE. 50 down / 50 up Mbps, both drops together. Addresses on STATICS tab |
| Gi1/0/27 | A-27 | 412 | HydroLogic Telemetry | SO-7114 | DS | 203 | Static | On | PoE ON for exhibitor camera. 50 down / 50 up Mbps, both drops together. Addresses on STATICS tab. Back wall, camera mount 9 ft |
| Gi1/0/28 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/29 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/30 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/31 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/32 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/33 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/34 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/35 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/36 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/37 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/38 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/39 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/40 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/41 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/42 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/43 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/44 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/45 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/46 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/47 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/48 |   | Closet N207 | NOC TEST PORT |   | MGMT | 10 | DHCP | On | Our laptops only |
| Gi1/1/1 | U-1 | Closet N207 | TRUNK to SWIE26-CORE Gi1/1/1 |   | TRUNK | 10,50,102,201-203,205,208 | Trunk | n/a | Native VLAN 999. SM fiber, house pair 7-8, 1000BASE-LX both ends |
| Gi1/1/2 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |
| Gi1/1/3 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |
| Gi1/1/4 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |

**Sheet: IDF-B**

| Port | Drop | Location | Exhibitor or use | Order | Service | VLAN | Address | PoE | Notes |
|---|---|---|---|---|---|---|---|---|---|
| Gi1/0/1 | B-01 | 512 | Ironwood Filtration | SO-7107 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/2 | B-02 | 517 | Verde Valley Irrigation Supply | SO-7123 | DP | 205 | DHCP | Off | Same network as A-22, booth 418. 30 down / 30 up Mbps, both booths together |
| Gi1/0/3 | B-03 | 524 | Yavapai Ditch Lining | SO-7116 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/4 | B-04 | Column J2 | AP-10 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/5 | B-05 | 529 | Blue Mesa Greenhouse | SO-7127 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/6 | B-06 | 538 | Santan Booster Pumps | SO-7141 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/7 | B-07 | 641 | Vulture Peak Controls | SO-7145 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/8 | B-08 | 633 | ORDER CANCELLED | SO-7128 |   | 999 |   | Off | Shut down. Pulled, coiled and tagged. Leave dark. |
| Gi1/0/9 | B-09 | 626 | Agua Dulce Softeners | SO-7133 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/10 | B-10 | Column J5 | AP-11 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/11 | B-11 | 620 | Gila Basin Aerial Survey | SO-7137 | DP | 207 | DHCP | Off | 50 down / 10 up Mbps |
| Gi1/0/12 | B-12 | 611 | Arroyo Soil Sensors | SO-7122 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/13 | B-13 | 605 | Catalina Backflow Testing | SO-7109 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/14 | B-14 | 702 | Copper State SCADA | SO-7131 | DS | 206 | Static | Off | PORT FIXED AT 100/FULL, demo PLC gateway does not autonegotiate. 10 down / 10 up Mbps. Addresses on STATICS tab |
| Gi1/0/15 | B-15 | 708 | Mesquite Trenching | SO-7124 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/16 | B-16 | Column L3 | AP-12 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/17 | B-17 | 714 | Bajada Solar Pumping | SO-7113 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet. Overhead, behind the crane rail |
| Gi1/0/18 | B-18 | 720 | Sunflower Rain Harvesting | SO-7135 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/19 | B-19 | 731 | Gila Bend Hay Moisture | SO-7143 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/20 | B-20 | Column L6 | SPARE |   |   | 999 |   | Off | Shut down. Extra pull, coiled. Leave dark. |
| Gi1/0/21 | B-21 | 824 | Painted Rock Geotextile | SO-7139 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/22 | B-22 | 815 | Superstition Tank &amp; Liner | SO-7144 | DP | 209 | DHCP | Off | 20 down / 20 up Mbps |
| Gi1/0/23 | B-23 | Column N2 | AP-13 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/24 | B-24 | 807 | Sierra Estrella Weirs | SO-7130 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/25 | B-25 | 803 | White Tank Chemical Feed | SO-7117 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/26 | B-26 | 803 | White Tank Chemical Feed | SO-7117 | WS | 103 | DHCP | Off | One device per drop. 25 / 25 Mbps shared by this closet |
| Gi1/0/27 | B-27 | Column N5 | AP-14 | SO-7103 | WIFI | 10,50 | Trunk | On | Native VLAN 10 |
| Gi1/0/28 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/29 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/30 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/31 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/32 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/33 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/34 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/35 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/36 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/37 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/38 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/39 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/40 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/41 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/42 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/43 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/44 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/45 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/46 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/47 |   |   | UNUSED |   |   | 999 |   | Off | Shut down |
| Gi1/0/48 |   | Closet S231 | NOC TEST PORT |   | MGMT | 10 | DHCP | On | Our laptops only |
| Gi1/1/1 | U-2 | Closet S231 | TRUNK to SWIE26-CORE Gi1/1/2 |   | TRUNK | 10,50,103,205-207,209 | Trunk | n/a | Native VLAN 999. SM fiber, house pair 3-4, 1000BASE-LX both ends |
| Gi1/1/2 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |
| Gi1/1/3 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |
| Gi1/1/4 |   |   | UNUSED |   |   | 999 |   | n/a | Shut down |

**Sheet: STATICS**

| Order | Booth | Exhibitor | VLAN | Subnet | Mask | Gateway | First address | Last address | DNS | Rate down / up |
|---|---|---|---|---|---|---|---|---|---|---|
| SO-7106 | 301 | Sonoran Flow Controls | 201 | 203.0.113.72/29 | 255.255.255.248 | 203.0.113.73 | 203.0.113.74 | 203.0.113.78 | 198.51.100.10, 198.51.100.11 | 25 / 25 Mbps |
| SO-7114 | 412 | HydroLogic Telemetry | 203 | 203.0.113.80/28 | 255.255.255.240 | 203.0.113.81 | 203.0.113.82 | 203.0.113.91 | 198.51.100.10, 198.51.100.11 | 50 / 50 Mbps |
| SO-7131 | 702 | Copper State SCADA | 206 | 203.0.113.96/29 | 255.255.255.248 | 203.0.113.97 | 203.0.113.98 | 203.0.113.100 | 198.51.100.10, 198.51.100.11 | 10 / 10 Mbps |
| SO-7140 | 226 | Palo Brea Water Analytics | 208 | 203.0.113.104/29 | 255.255.255.248 | 203.0.113.105 | 203.0.113.106 | 203.0.113.110 | 198.51.100.10, 198.51.100.11 | 25 / 25 Mbps |

## SWIE26-RTR.txt

[Open the file](output/SWIE26-RTR.txt) · text, 12 KB

```
! SWIE26-RTR - Southwest Water & Irrigation Expo 2026
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform qfp utilization monitor load 80
platform hardware throughput level 1000000
!
hostname SWIE26-RTR
!
boot-start-marker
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
enable secret 9 $9$EqLrMUdH2WmnC5$XPI4HUawH7bEhBKVGBysjxvbeAA3k9UzXlA95uULtbQ
!
aaa new-model
!
aaa authentication login default local
aaa authorization exec default local 
!
aaa session-id common
clock timezone MST -7 0
!
ip name-server 198.51.100.10 198.51.100.11
no ip domain lookup
ip domain name show.ocotilloeventnet.com
!
ip dhcp excluded-address 10.2.10.1 10.2.10.100
ip dhcp excluded-address 10.2.20.1 10.2.20.20
ip dhcp excluded-address 10.2.30.1 10.2.30.20
ip dhcp excluded-address 10.2.128.1 10.2.128.20
ip dhcp excluded-address 10.2.101.1 10.2.101.20
ip dhcp excluded-address 10.2.102.1 10.2.102.20
ip dhcp excluded-address 10.2.103.1 10.2.103.20
ip dhcp excluded-address 10.2.202.1 10.2.202.20
ip dhcp excluded-address 10.2.204.1 10.2.204.20
ip dhcp excluded-address 10.2.205.1 10.2.205.20
ip dhcp excluded-address 10.2.207.1 10.2.207.20
ip dhcp excluded-address 10.2.209.1 10.2.209.20
!
ip dhcp pool VLAN10
 network 10.2.10.0 255.255.255.0
 default-router 10.2.10.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 1
!
ip dhcp pool VLAN20
 network 10.2.20.0 255.255.255.0
 default-router 10.2.20.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN30
 network 10.2.30.0 255.255.255.0
 default-router 10.2.30.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN50
 network 10.2.128.0 255.255.240.0
 default-router 10.2.128.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 2
!
ip dhcp pool VLAN101
 network 10.2.101.0 255.255.255.0
 default-router 10.2.101.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN102
 network 10.2.102.0 255.255.255.0
 default-router 10.2.102.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN103
 network 10.2.103.0 255.255.255.0
 default-router 10.2.103.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN202
 network 10.2.202.0 255.255.255.0
 default-router 10.2.202.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN204
 network 10.2.204.0 255.255.255.0
 default-router 10.2.204.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN205
 network 10.2.205.0 255.255.255.0
 default-router 10.2.205.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN207
 network 10.2.207.0 255.255.255.0
 default-router 10.2.207.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool VLAN209
 network 10.2.209.0 255.255.255.0
 default-router 10.2.209.1 
 dns-server 198.51.100.10 198.51.100.11 
 lease 0 8
!
ip dhcp pool REG-PRN1
 host 10.2.20.11 255.255.255.0
 client-identifier 0100.074d.8e20.1b
 default-router 10.2.20.1 
 dns-server 198.51.100.10 198.51.100.11 
!
ip dhcp pool REG-PRN2
 host 10.2.20.12 255.255.255.0
 client-identifier 0100.074d.8e1f.d4
 default-router 10.2.20.1 
 dns-server 198.51.100.10 198.51.100.11 
!
ip dhcp pool REG-PRN3
 host 10.2.20.13 255.255.255.0
 client-identifier 0100.074d.916a.07
 default-router 10.2.20.1 
 dns-server 198.51.100.10 198.51.100.11 
!
login block-for 120 attempts 5 within 60
login on-failure log
!
subscriber templating
multilink bundle-name authenticated
!
license udi pid ISR4431/K9 sn FOC24186Q2B
license boot level appxk9
diagnostic bootup level minimal
!
spanning-tree extend system-id
!
username ocoadmin privilege 15 secret 9 $9$RntZoRH83YBZMQ$rogeXsetMqnlT9WcoFbRKBjzlGlE17gLnjo9zifruzz
username ocofloor privilege 5 secret 9 $9$NTLlZkGVxQYV57$bVf5a39wfOtb00J9ZHWwm9KAOyxfaApZGGDt0YbnG/l
!
redundancy
 mode none
!
policy-map DOWN-10M
 class class-default
  shape average 10000000
policy-map DOWN-20M
 class class-default
  shape average 20000000
policy-map DOWN-25M
 class class-default
  shape average 25000000
policy-map DOWN-30M
 class class-default
  shape average 30000000
policy-map DOWN-50M
 class class-default
  shape average 50000000
policy-map DOWN-100M
 class class-default
  shape average 100000000
policy-map UP-10M
 class class-default
  police cir 10000000
   conform-action transmit 
   exceed-action drop 
policy-map UP-20M
 class class-default
  police cir 20000000
   conform-action transmit 
   exceed-action drop 
policy-map UP-25M
 class class-default
  police cir 25000000
   conform-action transmit 
   exceed-action drop 
policy-map UP-30M
 class class-default
  police cir 30000000
   conform-action transmit 
   exceed-action drop 
policy-map UP-50M
 class class-default
  police cir 50000000
   conform-action transmit 
   exceed-action drop 
policy-map UP-100M
 class class-default
  police cir 100000000
   conform-action transmit 
   exceed-action drop 
policy-map WAN-OUT
 class class-default
  shape average 500000000
!
interface GigabitEthernet0/0/0
 description WAN handoff - MDF S114 rack 3 panel F2 port 11 - 1000BASE-LX
 no ip address
 media-type sfp
 negotiation auto
 no cdp enable
 no lldp transmit
 no lldp receive
!
interface GigabitEthernet0/0/0.3412
 description WAN - Papago Crossing Conference Center ckt PXC-TS-20417
 encapsulation dot1Q 3412
 ip address 198.51.100.50 255.255.255.252
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat outside
 no cdp enable
 service-policy output WAN-OUT
!
interface GigabitEthernet0/0/1
 description TRUNK to SWIE26-CORE Gi1/0/24
 no ip address
 media-type rj45
 negotiation auto
!
interface GigabitEthernet0/0/1.10
 description MGMT - Management
 encapsulation dot1Q 10
 ip address 10.2.10.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
!
interface GigabitEthernet0/0/1.20
 description OFFICE - Show office / registration
 encapsulation dot1Q 20
 ip address 10.2.20.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.30
 description SESSION - Session rooms
 encapsulation dot1Q 30
 ip address 10.2.30.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.50
 description ATTENDEE-WIFI - Attendee Wi-Fi
 encapsulation dot1Q 50
 ip address 10.2.128.1 255.255.240.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-100M
 service-policy output DOWN-100M
!
interface GigabitEthernet0/0/1.101
 description SHARED-CORE - Shared wired MDF
 encapsulation dot1Q 101
 ip address 10.2.101.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.102
 description SHARED-A - Shared wired IDF-A
 encapsulation dot1Q 102
 ip address 10.2.102.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.103
 description SHARED-B - Shared wired IDF-B
 encapsulation dot1Q 103
 ip address 10.2.103.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.201
 description DED-7106 - Sonoran Flow Controls
 encapsulation dot1Q 201
 ip address 203.0.113.73 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.202
 description DED-7111 - Agave Pump & Motor
 encapsulation dot1Q 202
 ip address 10.2.202.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-20M
 service-policy output DOWN-20M
!
interface GigabitEthernet0/0/1.203
 description DED-7114 - HydroLogic Telemetry
 encapsulation dot1Q 203
 ip address 203.0.113.81 255.255.255.240
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-50M
 service-policy output DOWN-50M
!
interface GigabitEthernet0/0/1.204
 description DED-7119 - Show Mgmt - webcast
 encapsulation dot1Q 204
 ip address 10.2.204.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-50M
 service-policy output DOWN-10M
!
interface GigabitEthernet0/0/1.205
 description DED-7123 - Verde Valley Irrigation Supply
 encapsulation dot1Q 205
 ip address 10.2.205.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-30M
 service-policy output DOWN-30M
!
interface GigabitEthernet0/0/1.206
 description DED-7131 - Copper State SCADA
 encapsulation dot1Q 206
 ip address 203.0.113.97 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-10M
 service-policy output DOWN-10M
!
interface GigabitEthernet0/0/1.207
 description DED-7137 - Gila Basin Aerial Survey
 encapsulation dot1Q 207
 ip address 10.2.207.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-10M
 service-policy output DOWN-50M
!
interface GigabitEthernet0/0/1.208
 description DED-7140 - Palo Brea Water Analytics
 encapsulation dot1Q 208
 ip address 203.0.113.105 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
!
interface GigabitEthernet0/0/1.209
 description DED-7144 - Superstition Tank & Liner
 encapsulation dot1Q 209
 ip address 10.2.209.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-20M
 service-policy output DOWN-20M
!
interface GigabitEthernet0/0/2
 description UNUSED
 no ip address
 shutdown
 negotiation auto
!
interface GigabitEthernet0/0/3
 description UNUSED
 no ip address
 shutdown
 negotiation auto
!
interface GigabitEthernet0
 vrf forwarding Mgmt-intf
 no ip address
 shutdown
 negotiation auto
!
no ip http server
no ip http secure-server
ip forward-protocol nd
ip nat pool SHOW-PAT 203.0.113.65 203.0.113.70 prefix-length 29
ip nat inside source list NAT-INSIDE pool SHOW-PAT overload
ip route 0.0.0.0 0.0.0.0 198.51.100.49
ip route 203.0.113.64 255.255.255.192 Null0 250
ip ssh version 2
!
ip access-list standard NAT-INSIDE
 10 permit 10.2.0.0 0.0.255.255
ip access-list standard MGMT-ONLY
 10 permit 10.2.10.0 0.0.0.255
 20 deny   any log
!
ip access-list extended CUST-IN
 10 permit udp any eq bootpc any eq bootps
 20 deny   ip any 10.2.0.0 0.0.255.255
 30 deny   ip any 203.0.113.64 0.0.0.63
 40 deny   ip any 198.51.100.48 0.0.0.3
 50 permit ip any any
!
logging source-interface GigabitEthernet0/0/1.10
logging host 10.2.10.50
!
snmp-server community 0c0t1ll0-ro RO MGMT-ONLY
snmp-server location Papago Crossing Conference Center - Room S114
!
control-plane
!
banner login ^C
SWIE26-RTR - Ocotillo Event Networks temporary show network - Southwest Water & Irrigation Expo 2026
Authorized staff only. Show help desk 602-555-0148.
^C
!
line con 0
 exec-timeout 15 0
 logging synchronous
 stopbits 1
line aux 0
 no exec
line vty 0 4
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
line vty 5 15
 access-class MGMT-ONLY in
 exec-timeout 15 0
 transport input ssh
!
ntp server 129.6.15.28 prefer
ntp server 132.163.96.1
!
end
```
