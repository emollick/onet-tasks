# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AZFL26-CORE.txt

[Open the file](inputs/AZFL26-CORE.txt) · text, 7 KB

```
! Last configuration change at 21:20:07 MST Thu Oct 8 2026 by ocoadmin
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname AZFL26-CORE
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
ip dhcp snooping vlan 10,20,30,50,101,102,202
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
vlan 201
 name DED-6984
!
vlan 202
 name DED-6988
!
vlan 203
 name DED-6995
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
 description C-01 / Registration / Badge printer 1 / SO-6981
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
 description C-02 / Registration / Registration desk / SO-6981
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
 description C-03 / Show office / Show office / SO-6981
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
 description C-04 / Lobby / AP-01 / SO-6983
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description C-05 / Meeting room 1 / Session room / SO-6982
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
interface GigabitEthernet1/0/6
 description C-06 / Meeting room 2 / Session room / SO-6982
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
interface GigabitEthernet1/0/7
 description C-07 / Meeting room hall / AP-02 / SO-6983
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/9
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/10
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/11
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/12
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/13
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/14
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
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
 description TRUNK to AZFL26-RTR Gi0/0/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,30,50,101,102,201-203
 switchport mode trunk
 switchport nonegotiate
 power inline never
 spanning-tree portfast trunk
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/1
 description TRUNK to AZFL26-IDFA Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,102,201-203
 switchport mode trunk
 switchport nonegotiate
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
snmp-server location Rio Salado Expo Pavilion - Room 012
!
control-plane
!
banner login ^C
AZFL26-CORE - Ocotillo Event Networks temporary show network - Arizona Fleet & Charging Summit 2026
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

## AZFL26-IDFA.txt

[Open the file](inputs/AZFL26-IDFA.txt) · text, 13 KB

```
! Last configuration change at 08:41:33 MST Fri Oct 9 2026 by ocoadmin
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname AZFL26-IDFA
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
ip dhcp snooping vlan 10,50,102,202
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
 name DED-6984
!
vlan 202
 name DED-6988
!
vlan 203
 name DED-6995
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
 description A-01 / 101 / Mesa Ridge Tire / SO-6986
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
 description A-02 / 105 / Saltillo Charge Systems / SO-6984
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
interface GigabitEthernet1/0/3
 description A-03 / 105 / Saltillo Charge Systems / SO-6984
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
interface GigabitEthernet1/0/4
 description A-04 / 110 / Cholla Fuel Card Services / SO-6987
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
 description A-05 / Column B2 / AP-03 / SO-6983
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description A-06 / 114 / Tempe Transit Upfitters / SO-6988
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
interface GigabitEthernet1/0/7
 description A-07 / 118 / Pinnacle Lift Gates / SO-6990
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
 description A-08 / 203 / Dos Rios Van Conversions / SO-6991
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
interface GigabitEthernet1/0/9
 description A-09 / 207 / BrightAxle Telematics / SO-6995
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
interface GigabitEthernet1/0/10
 description A-10 / 211 / Sunward Fleet Wash / SO-6992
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
 description A-11 / Column D2 / AP-04 / SO-6983
 switchport trunk native vlan 10
 switchport trunk allowed vlan 10,50
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description A-12 / 216 / Kachina Truck Bodies / SO-6993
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
interface GigabitEthernet1/0/13
 description A-13 / Column D5 / SPARE
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/14
 description A-14 / 220 / Estrella Dash Cameras / SO-6996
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
interface GigabitEthernet1/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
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
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/25
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/26
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
!
interface GigabitEthernet1/0/27
 description UNUSED
 switchport access vlan 999
 switchport mode access
 switchport nonegotiate
 shutdown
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
 description TRUNK to AZFL26-CORE Gi1/1/1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,50,102,201-203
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
snmp-server location Rio Salado Expo Pavilion - IDF-A east wall
!
control-plane
!
banner login ^C
AZFL26-IDFA - Ocotillo Event Networks temporary show network - Arizona Fleet & Charging Summit 2026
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

## AZFL26-RTR.txt

[Open the file](inputs/AZFL26-RTR.txt) · text, 8 KB

```
! Last configuration change at 21:14:52 MST Thu Oct 8 2026 by ocoadmin
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform qfp utilization monitor load 80
platform hardware throughput level 1000000
!
hostname AZFL26-RTR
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
ip name-server 192.0.2.5 192.0.2.6
no ip domain lookup
ip domain name show.ocotilloeventnet.com
!
ip dhcp excluded-address 10.2.10.1 10.2.10.100
ip dhcp excluded-address 10.2.20.1 10.2.20.20
ip dhcp excluded-address 10.2.30.1 10.2.30.20
ip dhcp excluded-address 10.2.128.1 10.2.128.20
ip dhcp excluded-address 10.2.101.1 10.2.101.20
ip dhcp excluded-address 10.2.102.1 10.2.102.20
ip dhcp excluded-address 10.2.202.1 10.2.202.20
!
ip dhcp pool VLAN10
 network 10.2.10.0 255.255.255.0
 default-router 10.2.10.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 1
!
ip dhcp pool VLAN20
 network 10.2.20.0 255.255.255.0
 default-router 10.2.20.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 8
!
ip dhcp pool VLAN30
 network 10.2.30.0 255.255.255.0
 default-router 10.2.30.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 8
!
ip dhcp pool VLAN50
 network 10.2.128.0 255.255.240.0
 default-router 10.2.128.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 2
!
ip dhcp pool VLAN101
 network 10.2.101.0 255.255.255.0
 default-router 10.2.101.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 8
!
ip dhcp pool VLAN102
 network 10.2.102.0 255.255.255.0
 default-router 10.2.102.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 8
!
ip dhcp pool VLAN202
 network 10.2.202.0 255.255.255.0
 default-router 10.2.202.1 
 dns-server 192.0.2.5 192.0.2.6 
 lease 0 8
!
ip dhcp pool REG-PRN1
 host 10.2.20.11 255.255.255.0
 client-identifier 0100.074d.5a11.c2
 default-router 10.2.20.1 
 dns-server 192.0.2.5 192.0.2.6 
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
policy-map DOWN-20M
 class class-default
  shape average 20000000
policy-map DOWN-25M
 class class-default
  shape average 25000000
policy-map DOWN-30M
 class class-default
  shape average 30000000
policy-map DOWN-75M
 class class-default
  shape average 75000000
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
policy-map UP-75M
 class class-default
  police cir 75000000
   conform-action transmit 
   exceed-action drop 
policy-map WAN-OUT
 class class-default
  shape average 300000000
!
interface GigabitEthernet0/0/0
 description WAN - Rio Salado Expo Pavilion ckt RSP-0932
 ip address 192.0.2.18 255.255.255.252
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat outside
 media-type rj45
 negotiation auto
 no cdp enable
 service-policy output WAN-OUT
!
interface GigabitEthernet0/0/1
 description TRUNK to AZFL26-CORE Gi1/0/24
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
 service-policy input UP-75M
 service-policy output DOWN-75M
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
interface GigabitEthernet0/0/1.201
 description DED-6984 - Saltillo Charge Systems
 encapsulation dot1Q 201
 ip address 192.0.2.73 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-20M
 service-policy output DOWN-20M
!
interface GigabitEthernet0/0/1.202
 description DED-6988 - Tempe Transit Upfitters
 encapsulation dot1Q 202
 ip address 10.2.202.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip nat inside
 ip access-group CUST-IN in
 service-policy input UP-30M
 service-policy output DOWN-30M
!
interface GigabitEthernet0/0/1.203
 description DED-6995 - BrightAxle Telematics
 encapsulation dot1Q 203
 ip address 192.0.2.81 255.255.255.248
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip access-group CUST-IN in
 service-policy input UP-25M
 service-policy output DOWN-25M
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
ip nat pool SHOW-PAT 192.0.2.65 192.0.2.70 prefix-length 29
ip nat inside source list NAT-INSIDE pool SHOW-PAT overload
ip route 0.0.0.0 0.0.0.0 192.0.2.17
ip route 192.0.2.64 255.255.255.224 Null0 250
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
 30 deny   ip any 192.0.2.64 0.0.0.31
 40 deny   ip any 192.0.2.16 0.0.0.3
 50 permit ip any any
!
logging source-interface GigabitEthernet0/0/1.10
logging host 10.2.10.50
!
snmp-server community 0c0t1ll0-ro RO MGMT-ONLY
snmp-server location Rio Salado Expo Pavilion - Room 012
!
control-plane
!
banner login ^C
AZFL26-RTR - Ocotillo Event Networks temporary show network - Arizona Fleet & Charging Summit 2026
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

## OCO\_show\_network\_standard\_r7.docx

[Open the file](inputs/OCO_show_network_standard_r7.docx) · Word document, 39 KB

#### Show network build standard

Ocotillo Event Networks LLC, Phoenix. Revision 7, 08/24/2026. Owner: Agnieszka Reyes.

This covers the router and switches in a show kit. Access points are set up in the AP portal and are not covered here.

##### 1. Files and names

- Hostnames are \<show code\>-RTR, -CORE, -IDFA, -IDFB. The file name is the hostname plus .txt.

- Each file is a complete configuration. We copy it to startup-config from USB and reload. SSH keys stay on the device, so they are not in the file.

- Start from the files of the last show on the same kit. Keep logins, secrets, SNMP, NTP, logging and line settings as they are. Nothing else from the old show stays: no old addresses, exhibitors, order numbers, show name or unused policies.

- The SNMP location is the venue name and the closet room. The login banner carries the hostname and the show name.

##### 2. VLANs

K is the kit number. Every private network uses .1 for the router.

| **VLAN**   | **Name**             | **Use**                      | **Network**                                               |
|------------|----------------------|------------------------------|-----------------------------------------------------------|
| **10**     | MGMT                 | Switches, APs, our laptops   | 10.K.10.0/24. Core .2, IDF-A .3, IDF-B .4. DHCP from .101 |
| **20**     | OFFICE               | Show office and registration | 10.K.20.0/24                                              |
| **30**     | SESSION              | Session and meeting rooms    | 10.K.30.0/24                                              |
| **50**     | ATTENDEE-WIFI        | Attendee Wi-Fi               | 10.K.128.0/20                                             |
| **101**    | SHARED-CORE          | Shared wired, MDF            | 10.K.101.0/24                                             |
| **102**    | SHARED-A             | Shared wired, IDF-A          | 10.K.102.0/24                                             |
| **103**    | SHARED-B             | Shared wired, IDF-B          | 10.K.103.0/24                                             |
| **201 up** | DED-\<order number\> | One per dedicated order      | Private: 10.K.\<VLAN\>.0/24. Public: see section 3        |
| **999**    | PARKED               | Unused ports, trunk native   | None                                                      |

- Dedicated VLANs are numbered from 201 in order-number order. Cancelled orders are skipped, with no gap left for them.

- The core carries every VLAN. An IDF switch carries only VLAN 10 and the VLANs on its own ports. Trunks allow only what the far end needs.

##### 3. Addresses

- The first /29 of the venue's routed block is the NAT pool for all private networks. Use its six host addresses.

- Each DS order gets its own routed subnet from the rest of the block, with no NAT. It is the smallest subnet that holds the statics ordered plus our gateway, and never smaller than /29.

- Assign them in order-number order. Each takes the lowest free range that fits on its own boundary.

- The gateway is the first host address. The exhibitor gets the next addresses up, only as many as ordered.

- DHCP on private networks: .1 to .20 held back, 8 hour lease. Attendee Wi-Fi has a 2 hour lease, MGMT 1 day. No DHCP on DS networks.

- DNS is always the venue's resolvers.

- Fixed devices get a DHCP reservation by client identifier (01 plus the MAC), from .11 up, in the order listed.

- Route the venue block to Null0 with distance 250.

##### 4. Rates

- Rates are caps per VLAN, set on the router subinterface. 1 Mbps is 1,000,000 bits per second.

- Down is toward the customer: shape on output, policy DOWN-\<rate\>M. Up is from the customer: police on input, policy UP-\<rate\>M, drop on exceed. Leave bursts at the IOS default.

- Shared wired is 25 down / 25 up for each closet. The rest come from the order.

- MGMT has no cap. Shape the WAN to the circuit rate on output.

- The caps must add up to no more than the circuit rate, each way.

##### 5. Keeping customers apart

- CUST-IN goes inbound on every subinterface except MGMT. It lets DHCP through, blocks our private range, the venue block and the WAN link network, then permits the rest.

- Shared ports are protected and allow one device each (port security, restrict, 5 minute inactivity aging).

- DHCP snooping runs on every VLAN on the switch that we serve DHCP to. Trust only the port that leads to the router.

##### 6. Switch ports

The drop number is the port number. Drop A-07 lands on IDF-A port Gi1/0/7.

| **Port**                              | **Setup**                                                                                                                  |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| **Wired drop (WS, DP, DS, OFC, SES)** | Access, portfast, BPDU guard, CDP and LLDP off, PoE off. WS adds section 5. Follow the order notes for PoE or fixed speed. |
| **Access point**                      | Trunk, native 10, allowed 10 and 50, portfast trunk, BPDU guard, PoE on                                                    |
| **NOC test port**                     | Access VLAN 10. Core port 23, IDF port 48                                                                                  |
| **Core port 24**                      | Trunk to router Gi0/0/1                                                                                                    |
| **SFP ports**                         | Core Gi1/1/1 to IDF-A, core Gi1/1/2 to IDF-B. Gi1/1/1 on each IDF. Native 999                                              |
| **Spare, cancelled or unused**        | Access VLAN 999, shut down                                                                                                 |

- Description on a live drop: drop / booth or location / exhibitor or use / order number, for example A-01 / 101 / Mesa Ridge Tire / SO-6986.

- The core is the spanning tree root.

##### 7. Patch workbook

File name \<show code\>-PATCH.xlsx. The floor crew patches from it and the help desk answers exhibitors from it.

- Tabs CORE, IDF-A and IDF-B: one row for every copper and SFP port, in port order. Columns: Port, Drop, Location, Exhibitor or use, Order, Service, VLAN, Address (DHCP, Static or Trunk), PoE, Notes.

- Tab STATICS: one row per DS order. Columns: Order, Booth, Exhibitor, VLAN, Subnet, Mask, Gateway, First address, Last address, DNS, Rate down / up.

- Landscape, set to print one page wide.

##### Revisions

| **Rev** | **Date**   | **Change**                                                                          |
|---------|------------|-------------------------------------------------------------------------------------|
| **7**   | 08/24/2026 | Shared wired split into one VLAN per closet, so port isolation holds across closets |
| **6**   | 03/02/2026 | Reservations by client identifier. PoE off on wired drops                           |
| **5**   | 10/13/2025 | Patch workbook replaces the paper patch sheet                                       |

## PXC-TS-20417\_circuit\_handoff.pdf

[Open the file](inputs/PXC-TS-20417_circuit_handoff.pdf) · PDF, 3 KB

```
Papago Crossing Conference Center
Technology Services - temporary circuit handoff sheet
Order
Circuit
PXC-TS-20417
Event
Southwest Water & Irrigation Expo 2026
Customer
Ocotillo Event Networks, for Copper Basin Trade Shows LLC
Active
Mon 11/16/2026 06:00 to Fri 11/20/2026 12:00
Issued
11/05/2026, K. Fields
Physical handoff
Location
MDF, Room S114, rack 3, panel F2, port 11
Interface
1000BASE-LX, single-mode, duplex LC. Autonegotiation on.
Frame
802.1Q tagged, VLAN 3412. Untagged frames are dropped. MTU 1500.
Rate
500 Mbps down / 500 Mbps up, policed at our edge in both directions. Please
shape your egress to 500 Mbps.
IPv4
Link network
198.51.100.48/30
Venue router (your next hop)
198.51.100.49
Your router
198.51.100.50
Routed block
203.0.113.64/26, routed to 198.51.100.50
DNS resolvers
198.51.100.10 and 198.51.100.11
Routing
Static. No routing protocol, no DHCP, no IPv6 on this circuit.
Conditions
1. We accept traffic only from source addresses in 198.51.100.48/30 and 203.0.113.64/26. Anything else is dropped.
2. One device on the handoff. Do not connect a switch to panel F2.
3. Turn down CDP, LLDP and spanning tree on the port facing us.
4. Room S114 is open 05:30 to 22:00 on move-in and show days. Sign in at the dock office.
Contact
Keith Fields, Technology Services, 602-555-0173. Nights and weekends: dock office, 602-555-0170.
```

## SWIE26\_drops.xlsx

[Open the file](inputs/SWIE26_drops.xlsx) · Excel workbook, 10 KB

**Sheet: Drops**

| SWIE26 drop list - H. Bailey |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Walked 11/09/2026. All drops Cat6, labeled both ends. Numbers start at 01 in each closet. |   |   |   |   |   |   |
| Drop | Closet | Booth / location | For | Order | Length ft | Notes |
| C-01 | MDF | Registration | Badge printer 1 | SO-7101 | 160 |   |
| C-02 | MDF | Registration | Badge printer 2 | SO-7101 | 105 |   |
| C-03 | MDF | Registration | Badge printer 3 | SO-7101 | 185 |   |
| C-04 | MDF | Registration | Registration desk L | SO-7101 | 265 |   |
| C-05 | MDF | Registration | Registration desk R | SO-7101 | 75 |   |
| C-06 | MDF | Show office | Show office desk | SO-7101 | 80 |   |
| C-07 | MDF | Show office | Show office copier | SO-7101 | 230 |   |
| C-08 | MDF | Foyer W | AP-01 | SO-7103 | 90 |   |
| C-09 | MDF | Foyer E | AP-02 | SO-7103 | 175 |   |
| C-10 | MDF | F-1 | Arizona Well Drillers Guild | SO-7105 | 245 |   |
| C-11 | MDF | F-2 | Desert Turf Alliance | SO-7110 | 75 |   |
| C-12 | MDF | F-3 | Maricopa Master Growers | SO-7118 | 220 |   |
| C-13 | MDF | F-4 | Phoenix Landscape Trades School | SO-7129 | 125 |   |
| C-14 | MDF | Ballroom stage | Show Mgmt - webcast | SO-7119 | 70 | Stage left, cue desk |
| C-15 | MDF | Ballroom L | AP-03 | SO-7103 | 85 |   |
| C-16 | MDF | Ballroom R | AP-04 | SO-7103 | 195 |   |
| C-17 | MDF | Room S101 | Session room lectern | SO-7102 | 190 |   |
| C-18 | MDF | Room S102 | Session room lectern | SO-7102 | 80 |   |
| C-19 | MDF | Room S103 | Session room lectern | SO-7102 | 135 |   |
| C-20 | MDF | Room S104 | Session room lectern | SO-7102 | 85 |   |
| A-01 | IDF-A | 104 | Casa Grande Drip Supply | SO-7104 | 235 |   |
| A-02 | IDF-A | 115 | Agave Pump &amp; Motor | SO-7111 | 195 |   |
| A-03 | IDF-A | 122 | Salt Creek Meter Co. | SO-7112 | 75 |   |
| A-04 | IDF-A | 133 | Dos Cabezas Fertigation | SO-7126 | 240 |   |
| A-05 | IDF-A | Column C2 | AP-05 | SO-7103 | 95 |   |
| A-06 | IDF-A | 140 | Tonto Rim Excavating | SO-7138 | 130 |   |
| A-07 | IDF-A | 232 | Kingman Poly Tank | SO-7132 | 260 |   |
| A-08 | IDF-A | 226 | Palo Brea Water Analytics | SO-7140 | 260 |   |
| A-09 | IDF-A | 215 | Pima Sprinkler Parts | SO-7120 | 245 |   |
| A-10 | IDF-A | 209 | Hassayampa Pipe &amp; Fitting | SO-7108 | 75 |   |
| A-11 | IDF-A | 209 | Hassayampa Pipe &amp; Fitting | SO-7108 | 240 |   |
| A-12 | IDF-A | Column C5 | AP-06 | SO-7103 | 245 |   |
| A-13 | IDF-A | Column C6 | SPARE |   | 185 | Extra pull, coiled. Leave dark. |
| A-14 | IDF-A | 301 | Sonoran Flow Controls | SO-7106 | 75 |   |
| A-15 | IDF-A | 301 | Sonoran Flow Controls | SO-7106 | 130 |   |
| A-16 | IDF-A | 309 | Bisbee Brass Nozzle | SO-7136 | 70 |   |
| A-17 | IDF-A | 318 | Tres Alamos Nursery Tech | SO-7115 | 235 |   |
| A-18 | IDF-A | Column E3 | AP-07 | SO-7103 | 100 |   |
| A-19 | IDF-A | 326 | Rincon Leak Detection | SO-7125 | 150 |   |
| A-20 | IDF-A | 336 | Quartzsite Water Haulers | SO-7142 | 190 |   |
| A-21 | IDF-A | 424 | order cancelled | SO-7134 | 105 | Pulled, coiled and tagged. Leave dark. |
| A-22 | IDF-A | 418 | Verde Valley Irrigation Supply | SO-7123 | 230 |   |
| A-23 | IDF-A | Column G2 | AP-08 | SO-7103 | 95 |   |
| A-24 | IDF-A | 405 | Canyon Lake Hose &amp; Reel | SO-7121 | 240 |   |
| A-25 | IDF-A | Column G5 | AP-09 | SO-7103 | 155 |   |
| A-26 | IDF-A | 412 | HydroLogic Telemetry | SO-7114 | 235 |   |
| A-27 | IDF-A | 412 | HydroLogic Telemetry | SO-7114 | 275 | Back wall, camera mount 9 ft |
| B-01 | IDF-B | 512 | Ironwood Filtration | SO-7107 | 115 |   |
| B-02 | IDF-B | 517 | Verde Valley Irrigation Supply | SO-7123 | 90 |   |
| B-03 | IDF-B | 524 | Yavapai Ditch Lining | SO-7116 | 245 |   |
| B-04 | IDF-B | Column J2 | AP-10 | SO-7103 | 240 |   |
| B-05 | IDF-B | 529 | Blue Mesa Greenhouse | SO-7127 | 260 |   |
| B-06 | IDF-B | 538 | Santan Booster Pumps | SO-7141 | 120 |   |
| B-07 | IDF-B | 641 | Vulture Peak Controls | SO-7145 | 175 |   |
| B-08 | IDF-B | 633 | order cancelled | SO-7128 | 90 | Pulled, coiled and tagged. Leave dark. |
| B-09 | IDF-B | 626 | Agua Dulce Softeners | SO-7133 | 235 |   |
| B-10 | IDF-B | Column J5 | AP-11 | SO-7103 | 285 |   |

… (17 more rows in the original file)

**Sheet: Uplinks**

| Link | From | To | Media | Length ft | Notes |
|---|---|---|---|---|---|
| U-1 | MDF core Gi1/1/1 | IDF-A Gi1/1/1 | SM fiber, house pair 7-8, 1000BASE-LX both ends | 410 | House tie, tested by venue 11/06 |
| U-2 | MDF core Gi1/1/2 | IDF-B Gi1/1/1 | SM fiber, house pair 3-4, 1000BASE-LX both ends | 560 | House tie, tested by venue 11/06 |
| U-3 | MDF core Gi1/0/24 | Router Gi0/0/1 | Cat6 patch | 3 | In the rack |
| U-4 | Venue handoff panel | Router Gi0/0/0 | SM LC patch, LX SFP in router | 10 | See venue circuit sheet |

## SWIE26\_orders\_2026-11-10.xlsx

[Open the file](inputs/SWIE26_orders_2026-11-10.xlsx) · Excel workbook, 11 KB

**Sheet: Show info**

| Show code | SWIE26 |
|---|---|
| Show | Southwest Water &amp; Irrigation Expo 2026 |
| Organizer | Copper Basin Trade Shows LLC - Wanda Reed, event manager |
| Venue | Papago Crossing Conference Center, Phoenix, AZ - Hall 2, foyer, ballroom, rooms S101-S104 |
| Move-in | Mon 11/16/2026, 06:00 |
| Show days | Tue 11/17 to Thu 11/19/2026 |
| Move-out | Thu 11/19/2026, 17:00 |
| Kit | Kit 2 - one ISR4431, one C9200L-24P-4G (core), two C9200L-48P-4G (IDF-A, IDF-B) |
| MDF | Room S114 |
| IDF-A | Hall 2 north closet N207 - aisles 100 to 400 |
| IDF-B | Hall 2 south closet S231 - aisles 500 to 800 |
| Floor lead | Homer Bailey |
| Help desk on site | Tamika Nelson, 602-555-0148 |
| Venue technology contact | Keith Fields |

**Sheet: Orders**

| SWIE26 - internet orders by booth |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 11/10/2026 08:12. Order desk closed 11/09. WS = wired shared, DP = dedicated private, DS = dedicated with public statics, OFC / SES / WIFI = show management. |   |   |   |   |   |   |   |   |   |   |   |
| Order | Taken | Booth / location | Exhibitor | Service | Drops | Down Mbps | Up Mbps | Static IPs | Status | Amount | Notes |
| SO-7104 | 2026-09-17 | 104 | Casa Grande Drip Supply | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7111 | 2026-09-28 | 115 | Agave Pump &amp; Motor | DP | 1 | 20 | 20 |   | Confirmed | 1350 |   |
| SO-7112 | 2026-09-28 | 122 | Salt Creek Meter Co. | WS | 1 |   |   |   | Confirmed | 495 | Card reader only. |
| SO-7126 | 2026-10-14 | 133 | Dos Cabezas Fertigation | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7138 | 2026-10-28 | 140 | Tonto Rim Excavating | WS | 1 |   |   |   | Confirmed | 495 | Wants the drop at the rear of the booth. |
| SO-7108 | 2026-09-22 | 209 | Hassayampa Pipe &amp; Fitting | WS | 2 |   |   |   | Confirmed | 645 | Two drops, one payment terminal and one laptop. |
| SO-7120 | 2026-10-06 | 215 | Pima Sprinkler Parts | WS | 1 |   |   |   | Confirmed | 495 | Moved from 211 on 10/14. |
| SO-7140 | 2026-10-30 | 226 | Palo Brea Water Analytics | DS | 1 | 25 | 25 | 5 | Confirmed | 1825 |   |
| SO-7132 | 2026-10-21 | 232 | Kingman Poly Tank | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7106 | 2026-09-21 | 301 | Sonoran Flow Controls | DS | 2 | 25 | 25 | 5 | Confirmed | 1825 |   |
| SO-7136 | 2026-10-26 | 309 | Bisbee Brass Nozzle | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7115 | 2026-09-30 | 318 | Tres Alamos Nursery Tech | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7125 | 2026-10-12 | 326 | Rincon Leak Detection | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7142 | 2026-11-02 | 336 | Quartzsite Water Haulers | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7121 | 2026-10-08 | 405 | Canyon Lake Hose &amp; Reel | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7114 | 2026-09-29 | 412 | HydroLogic Telemetry | DS | 2 | 50 | 50 | 10 | Confirmed | 2400 | Second drop feeds a PoE camera at the back wall - PoE ON for drop A-27. First drop goes to their own firewall, no PoE. |
| SO-7123 | 2026-10-12 | 418 + 517 | Verde Valley Irrigation Supply | DP | 2 | 30 | 30 |   | Confirmed | 1550 | Two booths, one network. 30/30 is for both together. Booths must see each other. |
| SO-7134 | 2026-10-23 | 424 | Cottonwood Canal Gates | WS | 1 |   |   |   | CANCELLED | 0 | Cancelled 11/05. |
| SO-7107 | 2026-09-21 | 512 | Ironwood Filtration | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7116 | 2026-10-02 | 524 | Yavapai Ditch Lining | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7127 | 2026-10-15 | 529 | Blue Mesa Greenhouse | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7141 | 2026-11-02 | 538 | Santan Booster Pumps | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7109 | 2026-09-23 | 605 | Catalina Backflow Testing | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7122 | 2026-10-09 | 611 | Arroyo Soil Sensors | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7137 | 2026-10-27 | 620 | Gila Basin Aerial Survey | DP | 1 | 50 | 10 |   | Confirmed | 1950 | Map tiles, mostly download: 50 down / 10 up. |
| SO-7133 | 2026-10-22 | 626 | Agua Dulce Softeners | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7128 | 2026-10-16 | 633 | Mogollon Valve Works | DS | 1 | 20 | 20 | 5 | CANCELLED | 0 | Cancelled 11/06, booth released. |
| SO-7145 | 2026-11-09 | 641 | Vulture Peak Controls | WS | 1 |   |   |   | Confirmed | 495 | Late order, taken 11/09. |
| SO-7131 | 2026-10-20 | 702 | Copper State SCADA | DS | 1 | 10 | 10 | 3 | Confirmed | 1495 | Demo PLC gateway does not autonegotiate. Set port to 100/full. |
| SO-7124 | 2026-10-12 | 708 | Mesquite Trenching | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7113 | 2026-09-28 | 714 | Bajada Solar Pumping | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7135 | 2026-10-26 | 720 | Sunflower Rain Harvesting | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7143 | 2026-11-03 | 731 | Gila Bend Hay Moisture | WS | 1 |   |   |   | Confirmed | 495 | Paid by check. |
| SO-7117 | 2026-10-05 | 803 | White Tank Chemical Feed | WS | 2 |   |   |   | Confirmed | 645 |   |
| SO-7130 | 2026-10-19 | 807 | Sierra Estrella Weirs | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7144 | 2026-11-09 | 815 | Superstition Tank &amp; Liner | DP | 1 | 20 | 20 |   | Confirmed | 1350 | Late order, taken 11/09. |
| SO-7139 | 2026-10-29 | 824 | Painted Rock Geotextile | WS | 1 |   |   |   | Confirmed | 495 |   |
| SO-7119 | 2026-10-05 | Ballroom stage | Show Mgmt - webcast | DP | 1 | 10 | 50 |   | Confirmed | 1950 | General session webcast encoder. Upload heavy: 10 down / 50 up. |
| SO-7105 | 2026-09-18 | F-1 | Arizona Well Drillers Guild | WS | 1 |   |   |   | Confirmed | 495 | Tabletop. |
| SO-7110 | 2026-09-24 | F-2 | Desert Turf Alliance | WS | 1 |   |   |   | Confirmed | 495 | Tabletop. |
| SO-7118 | 2026-10-05 | F-3 | Maricopa Master Growers | WS | 1 |   |   |   | Confirmed | 495 | Tabletop. |
| SO-7129 | 2026-10-19 | F-4 | Phoenix Landscape Trades School | WS | 1 |   |   |   | Confirmed | 495 | Tabletop. |
| SO-7103 | 2026-09-16 | Public areas | Show Mgmt - attendee Wi-Fi | WIFI | 14 | 100 | 100 |   | Confirmed | 7900 | 14 access points. SSID and APs are handled in the AP cloud portal. |
| SO-7101 | 2026-09-14 | Registration / show office | Show Mgmt - office and registration | OFC | 7 | 25 | 25 |   | Confirmed | 1800 | 3 badge printers, 2 registration desks, office desk, copier. Printer addresses must not change, see Fixed devices. |
| SO-7102 | 2026-09-15 | Rooms S101-S104 | Show Mgmt - session rooms | SES | 4 | 25 | 25 |   | Confirmed | 1400 | One lectern drop per room. |

**Sheet: Fixed devices**

| No. | Device | Model | MAC | Drop | Network | Notes |
|---|---|---|---|---|---|---|
| 1 | REG-PRN1 | Zebra ZD621 | 00:07:4D:8E:20:1B | C-01 | OFFICE | Registration |
| 2 | REG-PRN2 | Zebra ZD621 | 00:07:4D:8E:1F:D4 | C-02 | OFFICE | Registration |
| 3 | REG-PRN3 | Zebra ZD621 | 00:07:4D:91:6A:07 | C-03 | OFFICE | Registration |
