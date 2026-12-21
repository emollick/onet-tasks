# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## GSO-CORE1\_running-config\_2026-07-08.txt

[Open the file](inputs/GSO-CORE1_running-config_2026-07-08.txt) · text, 15 KB

```
GSO-CORE1#show running-config
Building configuration...

Current configuration : 18422 bytes
!
! Last configuration change at 19:42:07 EDT Tue May 5 2026 by jburns
!
version 17.12
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname GSO-CORE1
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
!
no logging console
aaa new-model
aaa authentication login default local
aaa authorization exec default local
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-48uxm
switch 2 provision c9300-48uxm
!
ip routing
!
no ip domain lookup
ip domain name reedyforkbaking.com
!
flow record FR-STD
 match ipv4 protocol
 match ipv4 source address
 match ipv4 destination address
 match transport source-port
 match transport destination-port
 match interface input
 collect interface output
 collect counter bytes long
 collect counter packets long
 collect timestamp absolute first
 collect timestamp absolute last
!
flow exporter FE-SYSLOG
 destination 10.20.20.28
 source Vlan90
 transport udp 2055
!
flow monitor FM-STD
 exporter FE-SYSLOG
 cache timeout active 60
 record FR-STD
!
username jburns privilege 15 secret 9 $9$*****
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
vlan 10
 name OFFICE-1
!
vlan 11
 name OFFICE-2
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
 name ENG-MAINT
!
vlan 60
 name RF-SCAN
!
vlan 70
 name GUEST
!
vlan 80
 name OT-CONTROLS
!
vlan 81
 name OT-REFRIG
!
vlan 90
 name MGMT
!
vlan 254
 name FW-TRANSIT
!
interface TenGigabitEthernet1/0/1
 description GSO-NVR1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/2
 description GSO-DUO phys
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/3
 description GSO-VEEAM
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/4
 shutdown
!
interface TenGigabitEthernet1/0/5
 description GSO-SCADA1
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/6
 description GSO-SCAN1
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/7
 shutdown
!
interface TenGigabitEthernet1/0/8
 shutdown
!
interface TenGigabitEthernet1/0/9
 shutdown
!
interface TenGigabitEthernet1/0/10
 description controls office CTL-WS1
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/11
 description controls office CTL-WS2
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/12
 description controls office CTL-WS3
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/13
 description controls office CTL-WS4
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/14
 description GSO-ENGJ1
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/15
 description maint office MNT-WS1
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/16
 description maint office MNT-WS2
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/17
 shutdown
!
interface TenGigabitEthernet1/0/18
 shutdown
!
interface TenGigabitEthernet1/0/19
 shutdown
!
interface TenGigabitEthernet1/0/20
 description JB desk
 switchport access vlan 90
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/21
 description front office wallplate A-01
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/22
 description front office wallplate A-02
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/23
 description front office wallplate A-03
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/24
 description front office wallplate A-04
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/25
 description front office wallplate A-05
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/26
 description front office wallplate A-06
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/27
 description front office wallplate A-07
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/28
 description front office wallplate A-08
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/29
 description front office wallplate A-09
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/30
 description front office wallplate A-10
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/31
 description front office wallplate A-11
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/32
 description front office wallplate A-12
 switchport access vlan 10
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/0/33
 shutdown
!
interface TenGigabitEthernet1/0/34
 shutdown
!
interface TenGigabitEthernet1/0/35
 shutdown
!
interface TenGigabitEthernet1/0/36
 shutdown
!
interface TenGigabitEthernet1/0/37
 shutdown
!
interface TenGigabitEthernet1/0/38
 shutdown
!
interface TenGigabitEthernet1/0/39
 shutdown
!
interface TenGigabitEthernet1/0/40
 shutdown
!
interface TenGigabitEthernet1/0/41
 description GSO-IDF-A front office uplink A
 switchport trunk allowed vlan 10,11,30,40,60,70,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/42
 description GSO-IDF-B shipping uplink A
 switchport trunk allowed vlan 10,30,40,60,70,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/43
 description GSO-IDF-C mixing / makeup uplink A
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/44
 description GSO-IDF-D ovens / freezer uplink A
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/45
 description GSO-IDF-E packaging uplink A
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/46
 description GSO-IDF-F engine room uplink A
 switchport trunk allowed vlan 30,81,90
 switchport mode trunk
!
interface TenGigabitEthernet1/0/47
 shutdown
!
interface TenGigabitEthernet1/0/48
 shutdown
!
interface TenGigabitEthernet2/0/1
 shutdown
!
interface TenGigabitEthernet2/0/2
 shutdown
!
interface TenGigabitEthernet2/0/3
 description GSO-VEEAM nic2
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/4
 shutdown
!
interface TenGigabitEthernet2/0/5
 description GSO-SCADA2
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/6
 shutdown
!
interface TenGigabitEthernet2/0/7
 shutdown
!
interface TenGigabitEthernet2/0/8
 shutdown
!
interface TenGigabitEthernet2/0/9
 shutdown
!
interface TenGigabitEthernet2/0/10
 shutdown
!
interface TenGigabitEthernet2/0/11
 shutdown
!
interface TenGigabitEthernet2/0/12
 shutdown
!
interface TenGigabitEthernet2/0/13
 shutdown
!
interface TenGigabitEthernet2/0/14
 shutdown
!
interface TenGigabitEthernet2/0/15
 shutdown
!
interface TenGigabitEthernet2/0/16
 shutdown
!
interface TenGigabitEthernet2/0/17
 description front office wallplate B-01
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/18
 description front office wallplate B-02
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/19
 description front office wallplate B-03
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/20
 description front office wallplate B-04
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/21
 description front office wallplate B-05
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/22
 description front office wallplate B-06
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/23
 description front office wallplate B-07
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/24
 description front office wallplate B-08
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/25
 description front office wallplate B-09
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/26
 description front office wallplate B-10
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/27
 description front office wallplate B-11
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/28
 description front office wallplate B-12
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/29
 description front office wallplate B-13
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/30
 description front office wallplate B-14
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/31
 description front office wallplate B-15
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/32
 description front office wallplate B-16
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/33
 description front office wallplate B-17
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/34
 description front office wallplate B-18
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/35
 description front office wallplate B-19
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/36
 description front office wallplate B-20
 switchport access vlan 11
 switchport voice vlan 30
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet2/0/37
 shutdown
!
interface TenGigabitEthernet2/0/38
 shutdown
!
interface TenGigabitEthernet2/0/39
 shutdown
!
interface TenGigabitEthernet2/0/40
 shutdown
!
interface TenGigabitEthernet2/0/41
 description GSO-IDF-A front office uplink B
 switchport trunk allowed vlan 10,11,30,40,60,70,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/42
 description GSO-IDF-B shipping uplink B
 switchport trunk allowed vlan 10,30,40,60,70,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/43
 description GSO-IDF-C mixing / makeup uplink B
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/44
 description GSO-IDF-D ovens / freezer uplink B
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/45
 description GSO-IDF-E packaging uplink B
 switchport trunk allowed vlan 30,60,80,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/46
 description GSO-IDF-F engine room uplink B
 switchport trunk allowed vlan 30,81,90
 switchport mode trunk
!
interface TenGigabitEthernet2/0/47
 shutdown
!
interface TenGigabitEthernet2/0/48
 shutdown
!
interface TenGigabitEthernet1/1/1
 description GSO-FW1 Eth1/2 inside
 switchport access vlan 254
 switchport mode access
 spanning-tree portfast
!
interface TenGigabitEthernet1/1/2
 description GSO-FW1 Eth1/4 trunk
 switchport trunk allowed vlan 70,80,81
 switchport mode trunk
 spanning-tree portfast trunk
!
interface TenGigabitEthernet1/1/3
 description GSO-ESX1 vmnic4
 switchport trunk allowed vlan 20,90
 switchport mode trunk
!
interface TenGigabitEthernet2/1/3
 description GSO-ESX2 vmnic4
 switchport trunk allowed vlan 20,90
 switchport mode trunk
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OFFICE-1
 ip address 10.20.10.1 255.255.255.0
 ip helper-address 10.20.20.11
 ip flow monitor FM-STD input
!
interface Vlan11
 description OFFICE-2
 ip address 10.20.11.1 255.255.255.0
 ip helper-address 10.20.20.11
 ip flow monitor FM-STD input
!
interface Vlan20
 description SERVERS
 ip address 10.20.20.1 255.255.255.0
 ip flow monitor FM-STD input
!
interface Vlan30
 description VOICE
 ip address 10.20.30.1 255.255.255.0
 ip helper-address 10.20.20.11
 ip flow monitor FM-STD input
!
interface Vlan40
 description PRINT
 ip address 10.20.40.1 255.255.255.0
 ip flow monitor FM-STD input
!
interface Vlan50
 description ENG-MAINT
 ip address 10.20.50.1 255.255.255.0
 ip flow monitor FM-STD input
!
interface Vlan60
 description RF-SCAN
 ip address 10.20.60.1 255.255.255.0
 ip helper-address 10.20.20.11
 ip flow monitor FM-STD input
!
interface Vlan80
 description OT-CONTROLS CHG-1187
 ip address 10.20.80.2 255.255.255.0
 ip helper-address 10.20.20.11
 ip flow monitor FM-STD input
!
interface Vlan90
 description MGMT
 ip address 10.20.90.1 255.255.255.0
 ip flow monitor FM-STD input
!
interface Vlan254
 description FW-TRANSIT
 ip address 10.20.254.2 255.255.255.248
 ip flow monitor FM-STD input
!
ip forward-protocol nd
no ip http server
no ip http secure-server
ip route 0.0.0.0 0.0.0.0 10.20.254.1
ip ssh version 2
!
ip access-list standard ACL-VTY
 10 permit 10.20.90.0 0.0.0.255
 20 permit 10.20.50.20
!
logging host 10.20.20.28
snmp-server community ***** RO
!
line con 0
 stopbits 1
line vty 0 4
 access-class ACL-VTY in
 transport input ssh
line vty 5 15
 access-class ACL-VTY in
 transport input ssh
!
ntp source Vlan90
ntp server 10.20.20.11 prefer
ntp server 10.20.20.12
!
end

GSO-CORE1#
```

## GSO-FW1\_running-config\_2026-07-08.txt

[Open the file](inputs/GSO-FW1_running-config_2026-07-08.txt) · text, 23 KB

```
GSO-FW1# show running-config
: Saved
:
: Serial Number: JAD2541KX0R
: Hardware:   FPR-1120, 13914 MB RAM, CPU Atom C3000 series 2000 MHz, 1 CPU (12 cores)
:
ASA Version 9.20(4)10
!
hostname GSO-FW1
domain-name reedyforkbaking.com
enable password ***** pbkdf2
service-module 0 keepalive-timeout 4
names
no mac-address auto
ip local pool POOL-STAFF 10.20.200.10-10.20.200.199 mask 255.255.255.0
ip local pool POOL-VENDOR 10.20.201.10-10.20.201.50 mask 255.255.255.0
!
interface Ethernet1/1
 description ISP handoff - ckt 71/L1XN/204417
 nameif outside
 security-level 0
 ip address 203.0.113.2 255.255.255.224
!
interface Ethernet1/2
 description to GSO-CORE1 Te1/1/1 (routed transit, Vlan254)
 nameif inside
 security-level 100
 ip address 10.20.254.1 255.255.255.248
!
interface Ethernet1/3
 description DMZ switch
 nameif dmz
 security-level 50
 ip address 172.20.10.1 255.255.255.0
!
interface Ethernet1/4
 description trunk to GSO-CORE1 Te1/1/2
 no nameif
 no security-level
 no ip address
!
interface Ethernet1/4.70
 description guest wifi
 vlan 70
 nameif guest
 security-level 10
 ip address 10.20.70.1 255.255.255.0
!
interface Ethernet1/4.80
 description plant floor controls
 vlan 80
 nameif ot
 security-level 60
 ip address 10.20.80.1 255.255.255.0
!
interface Ethernet1/4.81
 description engine room / refrigeration
 vlan 81
 nameif refrig
 security-level 60
 ip address 10.20.81.1 255.255.255.0
!
interface Ethernet1/5
 shutdown
 no nameif
 no security-level
 no ip address
!
interface Management1/1
 management-only
 shutdown
 no nameif
 no security-level
 no ip address
!
boot system disk0:/cisco-asa-fp1k.9.20.4.10.SPA
ftp mode passive
clock timezone EST -5
clock summer-time EDT recurring
dns domain-lookup inside
dns server-group DefaultDNS
 name-server 10.20.20.11
 name-server 10.20.20.12
 domain-name reedyforkbaking.com
same-security-traffic permit inter-interface
same-security-traffic permit intra-interface
!
object network NET-GSO
 subnet 10.20.0.0 255.255.0.0
object network NET-MEBANE
 subnet 10.21.0.0 255.255.0.0
object network NET-TRIAD
 subnet 192.168.44.0 255.255.255.0
object network NET-RA-STAFF
 subnet 10.20.200.0 255.255.255.0
object network NET-RA-VENDOR
 subnet 10.20.201.0 255.255.255.0
object network NAT-EDI1
 host 172.20.10.15
object network NAT-PORTAL1
 host 172.20.10.20
object network NAT-PORTALT
 host 172.20.10.22
object network NAT-MXGW1
 host 172.20.10.40
object network NAT-NVR1
 host 10.20.20.46
object network NAT-INSIDE-PAT
 subnet 10.20.0.0 255.255.0.0
object network NAT-DMZ-PAT
 subnet 172.20.10.0 255.255.255.0
object network NAT-OT-PAT
 subnet 10.20.80.0 255.255.255.0
object network NAT-REFRIG-PAT
 subnet 10.20.81.0 255.255.255.0
object network NAT-GUEST-PAT
 subnet 10.20.70.0 255.255.255.0
!
object-group network OG-OFFICE
 network-object 10.20.10.0 255.255.255.0
 network-object 10.20.11.0 255.255.255.0
object-group network OG-DC
 network-object host 10.20.20.11
 network-object host 10.20.20.12
object-group network OG-ENG-WS
 network-object host 10.20.50.11
 network-object host 10.20.50.12
 network-object host 10.20.50.13
 network-object host 10.20.50.14
object-group network OG-MAINT
 network-object host 10.20.50.31
 network-object host 10.20.50.32
object-group network OG-PLC
 network-object host 10.20.80.21
 network-object host 10.20.80.22
 network-object host 10.20.80.23
 network-object host 10.20.80.24
 network-object host 10.20.80.25
 network-object host 10.20.80.26
 network-object host 10.20.80.31
 network-object host 10.20.80.32
 network-object host 10.20.80.33
 network-object host 10.20.80.35
 network-object host 10.20.80.36
object-group network OG-LABEL
 network-object host 10.20.80.60
 network-object host 10.20.80.61
 network-object host 10.20.80.62
 network-object host 10.20.80.63
object-group network OG-OT-WIN
 network-object host 10.20.80.10
 network-object host 10.20.80.11
 network-object host 10.20.80.30
 network-object host 10.20.80.41
 network-object host 10.20.80.42
 network-object host 10.20.80.43
 network-object host 10.20.80.44
object-group network OG-AS2-PARTNERS
 network-object host 192.0.2.21
 network-object host 192.0.2.34
 network-object host 198.51.100.93
object-group network OG-EOP
 network-object 192.0.2.128 255.255.255.224
object-group network OG-EDR-CLOUD
 network-object 198.51.100.64 255.255.255.240
object-group service OG-AD-TCP tcp
 port-object eq domain
 port-object eq 88
 port-object eq ldap
 port-object eq 445
access-list outside_in remark === ICMP ===
access-list outside_in extended permit icmp any any echo-reply
access-list outside_in extended permit icmp any any unreachable
access-list outside_in extended permit icmp any any time-exceeded
access-list outside_in remark === EDI server - Tuan G ===
access-list outside_in extended permit tcp any host 172.20.10.15 eq ftp
access-list outside_in extended permit tcp any host 172.20.10.15 eq 990
access-list outside_in remark FTPS data channel
access-list outside_in extended permit tcp any host 172.20.10.15 gt 1023
access-list outside_in remark AS2 trading partners
access-list outside_in extended permit tcp object-group OG-AS2-PARTNERS host 172.20.10.15 eq 4080
access-list outside_in remark TEMP - RDP for Tuan WFH 3/2020
access-list outside_in extended permit tcp any host 172.20.10.15 eq 3389
access-list outside_in remark === Customer portal ===
access-list outside_in extended permit tcp any host 172.20.10.20 eq https
access-list outside_in extended permit tcp any host 172.20.10.20 eq www
access-list outside_in extended permit tcp any host 203.0.113.20 eq https
access-list outside_in extended permit tcp any host 172.20.10.22 eq 8080
access-list outside_in remark === old OWA ===
access-list outside_in extended permit tcp any host 172.20.10.25 eq https
access-list outside_in extended permit tcp any host 172.20.10.25 eq smtp
access-list outside_in remark === mail gateway ===
access-list outside_in extended permit tcp object-group OG-EOP host 172.20.10.40 eq smtp
access-list outside_in remark cameras - Juan C phone app
access-list outside_in extended permit tcp any host 10.20.20.46 eq 8000
access-list outside_in extended permit tcp any host 10.20.20.46 eq rtsp
access-list outside_in remark === Triad Ammonia site-to-site - refrigeration HMI and PLC only, CHG-0914 ===
access-list outside_in extended permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.10 eq 3389
access-list outside_in extended permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.11 eq 44818
access-list outside_in extended deny ip 192.168.44.0 255.255.255.0 any log
access-list outside_in remark === Mebane and staff VPN ===
access-list outside_in extended permit ip 10.21.0.0 255.255.0.0 10.20.0.0 255.255.0.0
access-list outside_in extended permit ip 10.20.200.0 255.255.255.0 10.20.0.0 255.255.0.0
access-list outside_in remark === VPN to firewall / lock down management ===
access-list outside_in extended permit udp any host 203.0.113.2 eq isakmp
access-list outside_in extended permit udp any host 203.0.113.2 eq 4500
access-list outside_in extended permit esp any host 203.0.113.2
access-list outside_in extended deny tcp any host 203.0.113.2 eq ssh log
access-list outside_in extended deny tcp any host 203.0.113.2 eq 8443 log
access-list outside_in remark ERP consultant - old server
access-list outside_in extended permit tcp host 198.51.100.17 host 10.20.20.90 eq 3389
access-list outside_in extended deny ip any any log
access-list inside_in remark 2023 audit item 7 - no office access to plant floor
access-list inside_in extended deny ip object-group OG-OFFICE 10.20.80.0 255.255.255.0 log
access-list inside_in remark === Plant floor ===
access-list inside_in extended permit tcp host 10.20.20.35 object-group OG-PLC eq 44818
access-list inside_in extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 44818
access-list inside_in extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 3389
access-list inside_in extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 5900
access-list inside_in extended permit tcp host 10.20.20.36 object-group OG-LABEL eq 9100
access-list inside_in extended permit tcp host 10.20.20.37 10.20.80.0 255.255.255.0 eq 502
access-list inside_in extended permit tcp host 10.20.20.45 host 10.20.80.10 eq 445
access-list inside_in remark === Engine room ===
access-list inside_in extended permit tcp host 10.20.20.35 host 10.20.81.11 eq 44818
access-list inside_in extended permit tcp host 10.20.20.35 host 10.20.81.12 eq 44818
access-list inside_in extended permit tcp object-group OG-MAINT host 10.20.81.10 eq 3389
access-list inside_in remark === Mebane ===
access-list inside_in extended permit tcp host 10.20.20.35 host 10.21.81.11 eq 44818
access-list inside_in extended permit ip object-group OG-DC host 10.21.20.11
access-list inside_in remark === IT ===
access-list inside_in extended permit ip 10.20.90.0 255.255.255.0 any
access-list inside_in remark vulnerability scanner
access-list inside_in extended permit ip host 10.20.20.60 any
access-list inside_in extended permit udp object-group OG-DC any eq domain
access-list inside_in extended permit tcp object-group OG-DC any eq domain
access-list inside_in extended permit udp object-group OG-DC any eq ntp
access-list inside_in extended permit tcp host 10.20.20.40 object-group OG-EOP eq smtp
access-list inside_in extended permit tcp any any eq www
access-list inside_in extended permit tcp any any eq https
access-list inside_in remark phones
access-list inside_in extended permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 eq sip
access-list inside_in extended permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 range 16384 32767
access-list inside_in remark Teams media
access-list inside_in extended permit udp any any range 3478 3481
access-list inside_in remark Nicole - bank positive pay SFTP
access-list inside_in extended permit tcp host 10.20.20.31 host 192.0.2.66 eq ssh
access-list inside_in remark old ERP
access-list inside_in extended permit ip host 10.20.20.90 any
access-list inside_in remark DMZ admin
access-list inside_in extended permit tcp object-group OG-OFFICE host 172.20.10.20 eq https
access-list inside_in extended permit tcp host 10.20.20.32 host 172.20.10.15 eq 8443
access-list inside_in extended permit tcp object-group OG-OFFICE host 172.20.10.15 eq 3389
access-list inside_in remark HR webinar 4/2021
access-list inside_in extended permit tcp any host 198.51.100.200 eq 1935
access-list inside_in extended deny tcp any any eq smtp log
access-list inside_in extended permit ip any any
access-list dmz_in remark === EDI ===
access-list dmz_in remark EDI archive to file server
access-list dmz_in extended permit tcp host 172.20.10.15 host 10.20.20.22 eq 445
access-list dmz_in extended permit ip host 172.20.10.15 10.20.20.0 255.255.255.0
access-list dmz_in extended permit tcp host 172.20.10.15 host 10.20.20.31 eq 8443
access-list dmz_in extended permit tcp host 172.20.10.15 host 10.20.20.30 eq 1433
access-list dmz_in extended permit tcp host 172.20.10.15 object-group OG-AS2-PARTNERS eq 4080
access-list dmz_in extended permit ip host 172.20.10.15 any
access-list dmz_in remark === Portal ===
access-list dmz_in extended permit tcp host 172.20.10.20 host 10.20.20.30 eq 1433
access-list dmz_in extended permit tcp host 172.20.10.20 object-group OG-DC eq ldaps
access-list dmz_in remark TEMP go-live 2/2024
access-list dmz_in extended permit ip host 172.20.10.20 any
access-list dmz_in extended permit tcp host 172.20.10.22 host 10.20.20.30 eq 1433
access-list dmz_in remark === Mail ===
access-list dmz_in extended permit tcp host 172.20.10.40 host 10.20.20.40 eq smtp
access-list dmz_in extended permit tcp host 172.20.10.40 object-group OG-EOP eq smtp
access-list dmz_in extended permit ip host 172.20.10.25 any
access-list dmz_in remark === Common ===
access-list dmz_in extended permit udp 172.20.10.0 255.255.255.0 object-group OG-DC eq domain
access-list dmz_in extended permit tcp 172.20.10.0 255.255.255.0 host 10.20.20.25 eq 8530
access-list dmz_in extended deny ip 172.20.10.0 255.255.255.0 10.20.0.0 255.255.0.0 log
access-list dmz_in extended permit tcp 172.20.10.0 255.255.255.0 any eq https
access-list dmz_in extended deny ip any any log
access-list ot_in remark CHG-1187 HMI replies to office/servers
access-list ot_in extended permit ip 10.20.80.0 255.255.255.0 10.20.0.0 255.255.0.0
access-list ot_in remark === SCADA / HMI ===
access-list ot_in extended permit tcp host 10.20.80.10 host 10.20.20.30 eq 1433
access-list ot_in extended permit tcp object-group OG-OT-WIN object-group OG-DC object-group OG-AD-TCP
access-list ot_in extended permit udp object-group OG-OT-WIN object-group OG-DC eq domain
access-list ot_in extended permit udp object-group OG-OT-WIN object-group OG-DC eq 88
access-list ot_in extended permit tcp object-group OG-OT-WIN host 10.20.20.25 eq 8530
access-list ot_in extended permit tcp host 10.20.80.30 host 10.20.20.22 eq 445
access-list ot_in extended permit tcp host 10.20.80.10 host 10.20.20.40 eq smtp
access-list ot_in remark thermal validation dock - Keoni
access-list ot_in extended permit tcp host 10.20.80.95 host 10.20.20.37 eq 8089
access-list ot_in remark === Internet ===
access-list ot_in extended permit tcp 10.20.80.0 255.255.255.0 object-group OG-EDR-CLOUD eq https
access-list ot_in remark time and name lookups
access-list ot_in extended permit udp 10.20.80.0 255.255.255.0 any
access-list ot_in remark panel firmware downloads 8/2022
access-list ot_in extended permit tcp 10.20.80.0 255.255.255.0 any eq https
access-list ot_in extended permit icmp 10.20.80.0 255.255.255.0 any
access-list ot_in extended deny ip any any log
access-list refrig_in remark === NH3 panel ===
access-list refrig_in extended permit tcp host 10.20.81.20 host 192.168.44.30 eq 9443
access-list refrig_in extended permit tcp host 10.20.81.20 host 192.0.2.77 eq 9443
access-list refrig_in remark === HMI ===
access-list refrig_in extended permit tcp host 10.20.81.10 host 10.20.20.40 eq smtp
access-list refrig_in extended permit udp host 10.20.81.10 object-group OG-DC eq ntp
access-list refrig_in extended permit udp 10.20.81.0 255.255.255.0 object-group OG-DC eq domain
access-list refrig_in extended permit tcp 10.20.81.0 255.255.255.0 host 10.20.20.35 eq 44818
access-list refrig_in remark TEMP vendor updates
access-list refrig_in extended permit ip host 10.20.81.10 any
access-list refrig_in extended permit icmp 10.20.81.0 255.255.255.0 any
access-list refrig_in extended deny ip any any log
access-list guest_in extended permit udp 10.20.70.0 255.255.255.0 host 10.20.20.11 eq domain
access-list guest_in extended deny ip 10.20.70.0 255.255.255.0 10.0.0.0 255.0.0.0
access-list guest_in extended deny ip 10.20.70.0 255.255.255.0 172.16.0.0 255.240.0.0
access-list guest_in extended deny ip 10.20.70.0 255.255.255.0 192.168.0.0 255.255.0.0
access-list guest_in extended permit tcp 10.20.70.0 255.255.255.0 any eq www
access-list guest_in extended permit tcp 10.20.70.0 255.255.255.0 any eq https
access-list guest_in extended permit ip 10.20.70.0 255.255.255.0 any
access-list guest_in extended deny ip any any
access-list SPLIT-GSO standard permit 10.20.0.0 255.255.0.0
access-list SPLIT-GSO standard permit 10.21.0.0 255.255.0.0
access-list SPLIT-GSO standard permit 172.20.10.0 255.255.255.0
access-list CRYPTO-MEBANE extended permit ip object NET-GSO object NET-MEBANE
access-list CRYPTO-TRIAD extended permit ip object NET-GSO object NET-TRIAD
access-list CM-1187 extended permit tcp 10.20.80.0 255.255.255.0 10.20.0.0 255.255.0.0
access-list CM-1187 extended permit tcp 10.20.0.0 255.255.0.0 10.20.80.0 255.255.255.0
!
pager lines 24
logging enable
logging timestamp
logging buffer-size 65536
logging buffered warnings
logging trap informational
logging asdm informational
logging host inside 10.20.20.28
mtu outside 1500
mtu inside 1500
mtu dmz 1500
mtu guest 1500
mtu ot 1500
mtu refrig 1500
ip verify reverse-path interface outside
no failover
icmp unreachable rate-limit 1 burst-size 1
asdm image disk0:/asdm-7203.bin
no asdm history enable
arp timeout 14400
no arp permit-nonconnected
!
nat (any,outside) source static NET-GSO NET-GSO destination static NET-MEBANE NET-MEBANE no-proxy-arp
nat (any,outside) source static NET-GSO NET-GSO destination static NET-TRIAD NET-TRIAD no-proxy-arp
nat (any,outside) source static NET-GSO NET-GSO destination static NET-RA-STAFF NET-RA-STAFF no-proxy-arp
nat (any,outside) source static NET-GSO NET-GSO destination static NET-RA-VENDOR NET-RA-VENDOR no-proxy-arp
!
object network NAT-EDI1
 nat (dmz,outside) static 203.0.113.15
object network NAT-PORTAL1
 nat (dmz,outside) static 203.0.113.20
object network NAT-PORTALT
 nat (dmz,outside) static 203.0.113.22
object network NAT-MXGW1
 nat (dmz,outside) static 203.0.113.16
object network NAT-NVR1
 nat (inside,outside) static 203.0.113.21
object network NAT-INSIDE-PAT
 nat (inside,outside) dynamic interface
object network NAT-DMZ-PAT
 nat (dmz,outside) dynamic interface
object network NAT-OT-PAT
 nat (ot,outside) dynamic interface
object network NAT-REFRIG-PAT
 nat (refrig,outside) dynamic interface
object network NAT-GUEST-PAT
 nat (guest,outside) dynamic interface
!
access-group outside_in in interface outside
access-group inside_in in interface inside
access-group dmz_in in interface dmz
access-group guest_in in interface guest
access-group ot_in in interface ot
access-group refrig_in in interface refrig
route outside 0.0.0.0 0.0.0.0 203.0.113.1 1
route inside 10.20.0.0 255.255.0.0 10.20.254.2 1
timeout xlate 3:00:00
timeout pat-xlate 0:00:30
timeout conn 1:00:00 half-closed 0:10:00 udp 0:02:00 sctp 0:02:00 icmp 0:00:02
timeout uauth 0:05:00 absolute
timeout tcp-proxy-reassembly 0:01:00
timeout conn-holddown 0:00:15
!
aaa-server DUO-RAD protocol radius
aaa-server DUO-RAD (inside) host 10.20.20.15
 key *****
 timeout 60
 authentication-port 1812
user-identity default-domain LOCAL
aaa authentication ssh console LOCAL
aaa authentication http console LOCAL
aaa authentication enable console LOCAL
aaa authentication login-history
http server enable 8443
http 10.20.90.0 255.255.255.0 inside
http 0.0.0.0 0.0.0.0 outside
snmp-server host inside 10.20.20.28 community ***** version 2c
no snmp-server location
no snmp-server contact
crypto ipsec ikev2 ipsec-proposal AES256-SHA256
 protocol esp encryption aes-256
 protocol esp integrity sha-256
crypto ipsec security-association pmtu-aging infinite
crypto map OUTSIDE-MAP 10 match address CRYPTO-MEBANE
crypto map OUTSIDE-MAP 10 set pfs group19
crypto map OUTSIDE-MAP 10 set peer 198.51.100.130
crypto map OUTSIDE-MAP 10 set ikev2 ipsec-proposal AES256-SHA256
crypto map OUTSIDE-MAP 20 match address CRYPTO-TRIAD
crypto map OUTSIDE-MAP 20 set pfs group19
crypto map OUTSIDE-MAP 20 set peer 198.51.100.40
crypto map OUTSIDE-MAP 20 set ikev2 ipsec-proposal AES256-SHA256
crypto map OUTSIDE-MAP interface outside
crypto ca trustpoint TP-VPN-2026
 enrollment terminal
 fqdn vpn.reedyforkbaking.com
 subject-name CN=vpn.reedyforkbaking.com,O=Reedy Fork Baking Company
 keypair VPN-2026
 crl configure
crypto ca trustpool policy
crypto ikev2 policy 10
 encryption aes-256
 integrity sha256
 group 19
 prf sha256
 lifetime seconds 86400
crypto ikev2 enable outside
telnet timeout 5
ssh stack ciscossh
ssh stricthostkeycheck
ssh timeout 15
ssh version 2
ssh key-exchange group dh-group14-sha256
ssh 10.20.90.0 255.255.255.0 inside
ssh 0.0.0.0 0.0.0.0 outside
console timeout 0
management-access inside
dhcprelay server 10.20.20.11 inside
dhcprelay enable guest
dhcprelay setroute guest
dhcprelay timeout 60
!
threat-detection basic-threat
threat-detection statistics access-list
no threat-detection statistics tcp-intercept
ntp server 10.20.20.11 source inside prefer
ssl trust-point TP-VPN-2026 outside
webvpn
 enable outside
 anyconnect image disk0:/cisco-secure-client-win-5.1.8.105-webdeploy-k9.pkg 1
 anyconnect enable
 tunnel-group-list enable
 cache
  disable
 error-recovery disable
group-policy GP-STAFF internal

… (the rest is in the original file)
```

## GSO-FW1\_show-access-list\_2026-07-08.txt

[Open the file](inputs/GSO-FW1_show-access-list_2026-07-08.txt) · text, 32 KB

```
GSO-FW1# show clock
16:20:41.118 EDT Wed Jul 8 2026
GSO-FW1# show version | include up
GSO-FW1 up 45 days 11 hours
GSO-FW1# show access-list
access-list cached ACL log flows: total 41, denied 41 (deny-flow-max 4096)
            alert-interval 300
access-list outside_in; 31 elements; name hash: 0xecae6401
access-list outside_in line 1 remark === ICMP ===
access-list outside_in line 2 extended permit icmp any any echo-reply (hitcnt=0) 0xd4a4c329
access-list outside_in line 3 extended permit icmp any any unreachable (hitcnt=18822) 0xd5c573ac
access-list outside_in line 4 extended permit icmp any any time-exceeded (hitcnt=2207) 0xe0632c69
access-list outside_in line 5 remark === EDI server - Tuan G ===
access-list outside_in line 6 extended permit tcp any host 172.20.10.15 eq ftp (hitcnt=5130) 0x9c50d9c9
access-list outside_in line 7 extended permit tcp any host 172.20.10.15 eq 990 (hitcnt=0) 0x23dd88bb
access-list outside_in line 8 remark FTPS data channel
access-list outside_in line 9 extended permit tcp any host 172.20.10.15 gt 1023 (hitcnt=28011) 0xfd245def
access-list outside_in line 10 remark AS2 trading partners
access-list outside_in line 11 extended permit tcp object-group OG-AS2-PARTNERS host 172.20.10.15 eq 4080 0x92e21f01
  access-list outside_in line 11 extended permit tcp host 192.0.2.21 host 172.20.10.15 eq 4080 (hitcnt=0) 0x1adce4ee
  access-list outside_in line 11 extended permit tcp host 192.0.2.34 host 172.20.10.15 eq 4080 (hitcnt=0) 0x04330a07
  access-list outside_in line 11 extended permit tcp host 198.51.100.93 host 172.20.10.15 eq 4080 (hitcnt=0) 0xc0de2571
access-list outside_in line 12 remark TEMP - RDP for Tuan WFH 3/2020
access-list outside_in line 13 extended permit tcp any host 172.20.10.15 eq 3389 (hitcnt=0) 0x18987f66
access-list outside_in line 14 remark === Customer portal ===
access-list outside_in line 15 extended permit tcp any host 172.20.10.20 eq https (hitcnt=41421) 0xcd9acc0d
access-list outside_in line 16 extended permit tcp any host 172.20.10.20 eq www (hitcnt=5102) 0x7a42a035
access-list outside_in line 17 extended permit tcp any host 203.0.113.20 eq https (hitcnt=0) 0x12b6e7e2
access-list outside_in line 18 extended permit tcp any host 172.20.10.22 eq 8080 (hitcnt=0) 0x64423b5a
access-list outside_in line 19 remark === old OWA ===
access-list outside_in line 20 extended permit tcp any host 172.20.10.25 eq https (hitcnt=0) 0x735ed3b6
access-list outside_in line 21 extended permit tcp any host 172.20.10.25 eq smtp (hitcnt=0) 0x26b7f235
access-list outside_in line 22 remark === mail gateway ===
access-list outside_in line 23 extended permit tcp object-group OG-EOP host 172.20.10.40 eq smtp 0x0619fdcf
  access-list outside_in line 23 extended permit tcp 192.0.2.128 255.255.255.224 host 172.20.10.40 eq smtp (hitcnt=11854) 0xd1184fd7
access-list outside_in line 24 remark cameras - Juan C phone app
access-list outside_in line 25 extended permit tcp any host 10.20.20.46 eq 8000 (hitcnt=1358) 0x5bdcbbb4
access-list outside_in line 26 extended permit tcp any host 10.20.20.46 eq rtsp (hitcnt=576) 0x820f07fb
access-list outside_in line 27 remark === Triad Ammonia site-to-site - refrigeration HMI and PLC only, CHG-0914 ===
access-list outside_in line 28 extended permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.10 eq 3389 (hitcnt=0) 0x2115e958
access-list outside_in line 29 extended permit tcp 192.168.44.0 255.255.255.0 host 10.20.81.11 eq 44818 (hitcnt=0) 0x1caf230f
access-list outside_in line 30 extended deny ip 192.168.44.0 255.255.255.0 any log informational interval 300 (hitcnt=0) 0x86ba041f
access-list outside_in line 31 remark === Mebane and staff VPN ===
access-list outside_in line 32 extended permit ip 10.21.0.0 255.255.0.0 10.20.0.0 255.255.0.0 (hitcnt=0) 0x4b8aebc5
access-list outside_in line 33 extended permit ip 10.20.200.0 255.255.255.0 10.20.0.0 255.255.0.0 (hitcnt=0) 0x9be8ce68
access-list outside_in line 34 remark === VPN to firewall / lock down management ===
access-list outside_in line 35 extended permit udp any host 203.0.113.2 eq isakmp (hitcnt=0) 0x4171b7b5
access-list outside_in line 36 extended permit udp any host 203.0.113.2 eq 4500 (hitcnt=0) 0xeb78f67d
access-list outside_in line 37 extended permit esp any host 203.0.113.2 (hitcnt=0) 0xad013c73
access-list outside_in line 38 extended deny tcp any host 203.0.113.2 eq ssh log informational interval 300 (hitcnt=0) 0x330498f1
access-list outside_in line 39 extended deny tcp any host 203.0.113.2 eq 8443 log informational interval 300 (hitcnt=0) 0xd28e8910
access-list outside_in line 40 remark ERP consultant - old server
access-list outside_in line 41 extended permit tcp host 198.51.100.17 host 10.20.20.90 eq 3389 (hitcnt=0) 0x7bd1e8db
access-list outside_in line 42 extended deny ip any any log informational interval 300 (hitcnt=4188306) 0x5e71374e
access-list inside_in; 62 elements; name hash: 0x6eaf34da
access-list inside_in line 1 remark 2023 audit item 7 - no office access to plant floor
access-list inside_in line 2 extended deny ip object-group OG-OFFICE 10.20.80.0 255.255.255.0 log informational interval 300 0x542fc29f
  access-list inside_in line 2 extended deny ip 10.20.10.0 255.255.255.0 10.20.80.0 255.255.255.0 log informational interval 300 (hitcnt=0) 0x4cc3cea5
  access-list inside_in line 2 extended deny ip 10.20.11.0 255.255.255.0 10.20.80.0 255.255.255.0 log informational interval 300 (hitcnt=0) 0x4f401aa7
access-list inside_in line 3 remark === Plant floor ===
access-list inside_in line 4 extended permit tcp host 10.20.20.35 object-group OG-PLC eq 44818 0xeb497427
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.21 eq 44818 (hitcnt=0) 0xf56b4878
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.22 eq 44818 (hitcnt=0) 0x9b30691c
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.23 eq 44818 (hitcnt=0) 0x39fdfd04
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.24 eq 44818 (hitcnt=0) 0xdcb9a50a
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.25 eq 44818 (hitcnt=0) 0x61cd650c
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.26 eq 44818 (hitcnt=0) 0x00995e07
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.31 eq 44818 (hitcnt=0) 0x619ae611
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.32 eq 44818 (hitcnt=0) 0xe3d398d4
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.33 eq 44818 (hitcnt=0) 0xa940d151
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.35 eq 44818 (hitcnt=0) 0xd2d33d8a
  access-list inside_in line 4 extended permit tcp host 10.20.20.35 host 10.20.80.36 eq 44818 (hitcnt=0) 0x98a82ac7
access-list inside_in line 5 extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 44818 0xaef36d76
  access-list inside_in line 5 extended permit tcp host 10.20.50.11 10.20.80.0 255.255.255.0 eq 44818 (hitcnt=0) 0x8e08f755
  access-list inside_in line 5 extended permit tcp host 10.20.50.12 10.20.80.0 255.255.255.0 eq 44818 (hitcnt=0) 0x8c2df38a
  access-list inside_in line 5 extended permit tcp host 10.20.50.13 10.20.80.0 255.255.255.0 eq 44818 (hitcnt=0) 0x7de79772
  access-list inside_in line 5 extended permit tcp host 10.20.50.14 10.20.80.0 255.255.255.0 eq 44818 (hitcnt=0) 0x23ecfe66
access-list inside_in line 6 extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 3389 0x6df5e5ff
  access-list inside_in line 6 extended permit tcp host 10.20.50.11 10.20.80.0 255.255.255.0 eq 3389 (hitcnt=0) 0xdfb80e26
  access-list inside_in line 6 extended permit tcp host 10.20.50.12 10.20.80.0 255.255.255.0 eq 3389 (hitcnt=0) 0xf1ca90a3
  access-list inside_in line 6 extended permit tcp host 10.20.50.13 10.20.80.0 255.255.255.0 eq 3389 (hitcnt=0) 0x175a9ed0
  access-list inside_in line 6 extended permit tcp host 10.20.50.14 10.20.80.0 255.255.255.0 eq 3389 (hitcnt=0) 0x05ccbda1
access-list inside_in line 7 extended permit tcp object-group OG-ENG-WS 10.20.80.0 255.255.255.0 eq 5900 0x59f95b9f
  access-list inside_in line 7 extended permit tcp host 10.20.50.11 10.20.80.0 255.255.255.0 eq 5900 (hitcnt=0) 0x8c6877d8
  access-list inside_in line 7 extended permit tcp host 10.20.50.12 10.20.80.0 255.255.255.0 eq 5900 (hitcnt=0) 0x9105a156
  access-list inside_in line 7 extended permit tcp host 10.20.50.13 10.20.80.0 255.255.255.0 eq 5900 (hitcnt=0) 0xf6fa75d3
  access-list inside_in line 7 extended permit tcp host 10.20.50.14 10.20.80.0 255.255.255.0 eq 5900 (hitcnt=0) 0x5c6b87ae
access-list inside_in line 8 extended permit tcp host 10.20.20.36 object-group OG-LABEL eq 9100 0x2c126724
  access-list inside_in line 8 extended permit tcp host 10.20.20.36 host 10.20.80.60 eq 9100 (hitcnt=0) 0x47a05b12
  access-list inside_in line 8 extended permit tcp host 10.20.20.36 host 10.20.80.61 eq 9100 (hitcnt=0) 0x80b84adc
  access-list inside_in line 8 extended permit tcp host 10.20.20.36 host 10.20.80.62 eq 9100 (hitcnt=0) 0xd863c12a
  access-list inside_in line 8 extended permit tcp host 10.20.20.36 host 10.20.80.63 eq 9100 (hitcnt=0) 0x75347052
access-list inside_in line 9 extended permit tcp host 10.20.20.37 10.20.80.0 255.255.255.0 eq 502 (hitcnt=0) 0x0faf633f
access-list inside_in line 10 extended permit tcp host 10.20.20.45 host 10.20.80.10 eq 445 (hitcnt=0) 0x97c1e77c
access-list inside_in line 11 remark === Engine room ===
access-list inside_in line 12 extended permit tcp host 10.20.20.35 host 10.20.81.11 eq 44818 (hitcnt=1025) 0x6789fd67
access-list inside_in line 13 extended permit tcp host 10.20.20.35 host 10.20.81.12 eq 44818 (hitcnt=1068) 0xe7ff6ac3
access-list inside_in line 14 extended permit tcp object-group OG-MAINT host 10.20.81.10 eq 3389 0xcc91d6bd
  access-list inside_in line 14 extended permit tcp host 10.20.50.31 host 10.20.81.10 eq 3389 (hitcnt=98) 0xe6715ab6
  access-list inside_in line 14 extended permit tcp host 10.20.50.32 host 10.20.81.10 eq 3389 (hitcnt=101) 0x0cdf73d3
access-list inside_in line 15 remark === Mebane ===
access-list inside_in line 16 extended permit tcp host 10.20.20.35 host 10.21.81.11 eq 44818 (hitcnt=1033) 0x4d4c9151
access-list inside_in line 17 extended permit ip object-group OG-DC host 10.21.20.11 0x5cbd1d62
  access-list inside_in line 17 extended permit ip host 10.20.20.11 host 10.21.20.11 (hitcnt=4524) 0x44af93ba
  access-list inside_in line 17 extended permit ip host 10.20.20.12 host 10.21.20.11 (hitcnt=4470) 0x44d113ec
access-list inside_in line 18 remark === IT ===
access-list inside_in line 19 extended permit ip 10.20.90.0 255.255.255.0 any (hitcnt=6120) 0x7e075473
access-list inside_in line 20 remark vulnerability scanner
access-list inside_in line 21 extended permit ip host 10.20.20.60 any (hitcnt=0) 0xa9121bd8
access-list inside_in line 22 extended permit udp object-group OG-DC any eq domain 0xf0173e73
  access-list inside_in line 22 extended permit udp host 10.20.20.11 any eq domain (hitcnt=400222) 0xf2ff387b
  access-list inside_in line 22 extended permit udp host 10.20.20.12 any eq domain (hitcnt=387295) 0x174ae066
access-list inside_in line 23 extended permit tcp object-group OG-DC any eq domain 0x5e486fb7
  access-list inside_in line 23 extended permit tcp host 10.20.20.11 any eq domain (hitcnt=0) 0x448e31ac
  access-list inside_in line 23 extended permit tcp host 10.20.20.12 any eq domain (hitcnt=0) 0xb2d61bb4
access-list inside_in line 24 extended permit udp object-group OG-DC any eq ntp 0x09bf3f8a
  access-list inside_in line 24 extended permit udp host 10.20.20.11 any eq ntp (hitcnt=1128) 0x5c93de6c
  access-list inside_in line 24 extended permit udp host 10.20.20.12 any eq ntp (hitcnt=1134) 0xe35ddaec
access-list inside_in line 25 extended permit tcp host 10.20.20.40 object-group OG-EOP eq smtp 0x00a6e60a
  access-list inside_in line 25 extended permit tcp host 10.20.20.40 192.0.2.128 255.255.255.224 eq smtp (hitcnt=4800) 0xb82de82d
access-list inside_in line 26 extended permit tcp any any eq www (hitcnt=58761) 0x9fc5205a
access-list inside_in line 27 extended permit tcp any any eq https (hitcnt=2078938) 0xfa8f218d
access-list inside_in line 28 remark phones
access-list inside_in line 29 extended permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 eq sip (hitcnt=27036) 0x73983cd8
access-list inside_in line 30 extended permit udp 10.20.30.0 255.255.255.0 host 192.0.2.200 range 16384 32767 (hitcnt=5831) 0x736412eb
access-list inside_in line 31 remark Teams media
access-list inside_in line 32 extended permit udp any any range 3478 3481 (hitcnt=7928) 0x31332b6a
access-list inside_in line 33 remark Nicole - bank positive pay SFTP
access-list inside_in line 34 extended permit tcp host 10.20.20.31 host 192.0.2.66 eq ssh (hitcnt=33) 0x2be8cf63
access-list inside_in line 35 remark old ERP
access-list inside_in line 36 extended permit ip host 10.20.20.90 any (hitcnt=0) 0x1ac9dc37
access-list inside_in line 37 remark DMZ admin
access-list inside_in line 38 extended permit tcp object-group OG-OFFICE host 172.20.10.20 eq https 0x37c74ba3
  access-list inside_in line 38 extended permit tcp 10.20.10.0 255.255.255.0 host 172.20.10.20 eq https (hitcnt=0) 0xe7b27846
  access-list inside_in line 38 extended permit tcp 10.20.11.0 255.255.255.0 host 172.20.10.20 eq https (hitcnt=0) 0xe92fb757
access-list inside_in line 39 extended permit tcp host 10.20.20.32 host 172.20.10.15 eq 8443 (hitcnt=62) 0x15ff2ca3
access-list inside_in line 40 extended permit tcp object-group OG-OFFICE host 172.20.10.15 eq 3389 0xc0f33d94
  access-list inside_in line 40 extended permit tcp 10.20.10.0 255.255.255.0 host 172.20.10.15 eq 3389 (hitcnt=68) 0x77359b82
  access-list inside_in line 40 extended permit tcp 10.20.11.0 255.255.255.0 host 172.20.10.15 eq 3389 (hitcnt=0) 0xfe4e64f0
access-list inside_in line 41 remark HR webinar 4/2021
access-list inside_in line 42 extended permit tcp any host 198.51.100.200 eq 1935 (hitcnt=0) 0x94c78809
access-list inside_in line 43 extended deny tcp any any eq smtp log informational interval 300 (hitcnt=37) 0x803104c5
access-list inside_in line 44 extended permit ip any any (hitcnt=497704) 0x46747240
access-list dmz_in; 22 elements; name hash: 0x86b67869
access-list dmz_in line 1 remark === EDI ===
access-list dmz_in line 2 remark EDI archive to file server
access-list dmz_in line 3 extended permit tcp host 172.20.10.15 host 10.20.20.22 eq 445 (hitcnt=46) 0xc405c9fa
access-list dmz_in line 4 extended permit ip host 172.20.10.15 10.20.20.0 255.255.255.0 (hitcnt=31273) 0xe7c18525
access-list dmz_in line 5 extended permit tcp host 172.20.10.15 host 10.20.20.31 eq 8443 (hitcnt=0) 0x1d984ccc
access-list dmz_in line 6 extended permit tcp host 172.20.10.15 host 10.20.20.30 eq 1433 (hitcnt=0) 0x3ec7f352
access-list dmz_in line 7 extended permit tcp host 172.20.10.15 object-group OG-AS2-PARTNERS eq 4080 0x8198d1fb
  access-list dmz_in line 7 extended permit tcp host 172.20.10.15 host 192.0.2.21 eq 4080 (hitcnt=1815) 0xac96eab2
  access-list dmz_in line 7 extended permit tcp host 172.20.10.15 host 192.0.2.34 eq 4080 (hitcnt=1723) 0xa29a8f14
  access-list dmz_in line 7 extended permit tcp host 172.20.10.15 host 198.51.100.93 eq 4080 (hitcnt=1801) 0xaf7ac557
access-list dmz_in line 8 extended permit ip host 172.20.10.15 any (hitcnt=346) 0x6a4a3b4f
access-list dmz_in line 9 remark === Portal ===
access-list dmz_in line 10 extended permit tcp host 172.20.10.20 host 10.20.20.30 eq 1433 (hitcnt=17184) 0xb84c765e
access-list dmz_in line 11 extended permit tcp host 172.20.10.20 object-group OG-DC eq ldaps 0x321199b1
  access-list dmz_in line 11 extended permit tcp host 172.20.10.20 host 10.20.20.11 eq ldaps (hitcnt=2559) 0xacc903f8
  access-list dmz_in line 11 extended permit tcp host 172.20.10.20 host 10.20.20.12 eq ldaps (hitcnt=2725) 0xa9a4fb06
access-list dmz_in line 12 remark TEMP go-live 2/2024
access-list dmz_in line 13 extended permit ip host 172.20.10.20 any (hitcnt=13916) 0xd1bfdbc7
access-list dmz_in line 14 extended permit tcp host 172.20.10.22 host 10.20.20.30 eq 1433 (hitcnt=0) 0xe091a560
access-list dmz_in line 15 remark === Mail ===
access-list dmz_in line 16 extended permit tcp host 172.20.10.40 host 10.20.20.40 eq smtp (hitcnt=11361) 0x28a01a7c
access-list dmz_in line 17 extended permit tcp host 172.20.10.40 object-group OG-EOP eq smtp 0xed4ab5e5
  access-list dmz_in line 17 extended permit tcp host 172.20.10.40 192.0.2.128 255.255.255.224 eq smtp (hitcnt=3666) 0x75c47952
access-list dmz_in line 18 extended permit ip host 172.20.10.25 any (hitcnt=0) 0xae406fc1
access-list dmz_in line 19 remark === Common ===
access-list dmz_in line 20 extended permit udp 172.20.10.0 255.255.255.0 object-group OG-DC eq domain 0xe98d27b6
  access-list dmz_in line 20 extended permit udp 172.20.10.0 255.255.255.0 host 10.20.20.11 eq domain (hitcnt=6380) 0xd50d300b
  access-list dmz_in line 20 extended permit udp 172.20.10.0 255.255.255.0 host 10.20.20.12 eq domain (hitcnt=6775) 0x558deda6
access-list dmz_in line 21 extended permit tcp 172.20.10.0 255.255.255.0 host 10.20.20.25 eq 8530 (hitcnt=0) 0x99226c99
access-list dmz_in line 22 extended deny ip 172.20.10.0 255.255.255.0 10.20.0.0 255.255.0.0 log informational interval 300 (hitcnt=61) 0xeaaf44ac
access-list dmz_in line 23 extended permit tcp 172.20.10.0 255.255.255.0 any eq https (hitcnt=363) 0xf8615c2e
access-list dmz_in line 24 extended deny ip any any log informational interval 300 (hitcnt=418) 0x30cf3bd6
access-list ot_in; 101 elements; name hash: 0x4d5a13c3
access-list ot_in line 1 remark CHG-1187 HMI replies to office/servers
access-list ot_in line 2 extended permit ip 10.20.80.0 255.255.255.0 10.20.0.0 255.255.0.0 (hitcnt=138964) 0xd85d13dd
access-list ot_in line 3 remark === SCADA / HMI ===
access-list ot_in line 4 extended permit tcp host 10.20.80.10 host 10.20.20.30 eq 1433 (hitcnt=0) 0x971a9c7e
access-list ot_in line 5 extended permit tcp object-group OG-OT-WIN object-group OG-DC object-group OG-AD-TCP 0x74f4e3d2
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.11 eq domain (hitcnt=0) 0x72b017fa
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.11 eq 88 (hitcnt=0) 0x400a064b
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.11 eq ldap (hitcnt=0) 0xf2d26bbe
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.11 eq 445 (hitcnt=0) 0x67f7f61d
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.12 eq domain (hitcnt=0) 0x9e2bac9e
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.12 eq 88 (hitcnt=0) 0xc63a77e2
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.12 eq ldap (hitcnt=0) 0xff3ec20b
  access-list ot_in line 5 extended permit tcp host 10.20.80.10 host 10.20.20.12 eq 445 (hitcnt=0) 0x7c9330d7
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.11 eq domain (hitcnt=0) 0xf5bd6bfa
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.11 eq 88 (hitcnt=0) 0x13558414
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.11 eq ldap (hitcnt=0) 0xaf8fcf8b
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.11 eq 445 (hitcnt=0) 0x8d2c0a51
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.12 eq domain (hitcnt=0) 0x0fc23f59
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.12 eq 88 (hitcnt=0) 0x6f648bd7
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.12 eq ldap (hitcnt=0) 0x423a0530
  access-list ot_in line 5 extended permit tcp host 10.20.80.11 host 10.20.20.12 eq 445 (hitcnt=0) 0xaadf7020
  access-list ot_in line 5 extended permit tcp host 10.20.80.30 host 10.20.20.11 eq domain (hitcnt=0) 0x39dbfa7f

… (the rest is in the original file)
```

## GSO\_asset\_inventory\_2026-07-01.xlsx

[Open the file](inputs/GSO_asset_inventory_2026-07-01.xlsx) · Excel workbook, 14 KB

**Sheet: Plant floor**

| Tag | Name | IP | Mask | Gateway | Addressing | MAC | Make / model | OS / firmware | Location | Domain joined | Time source | Last walked | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC-01 | GSO-SCADA1 | 10.20.80.10 | 255.255.255.0 | 10.20.80.1 | static | D0:8E:79:82:B7:0E | Dell R450 | Server 2019 | Server room | Y | 10.20.80.2 | 6/30/2026 | Primary. Feeds time to the line PLCs. Web screens on 443 |
| SC-02 | GSO-SCADA2 | 10.20.80.11 | 255.255.255.0 | 10.20.80.1 | static | D0:8E:79:7F:1A:50 | Dell R450 | Server 2019 | Server room | Y | 10.20.80.10 | 6/29/2026 | Hot standby |
| MX-01 | PLC-MIX1 | 10.20.80.21 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:BE:F0:7E | 1756-L83E | 33.011 | Mixing, cab 1 | N | 10.20.80.10 | 6/30/2026 |   |
| MX-02 | PLC-MIX2 | 10.20.80.22 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:34:7F:06 | 1756-L83E | 33.011 | Mixing, cab 1 | N | 10.20.80.10 | 7/1/2026 |   |
| MX-03 | PLC-MIX3 | 10.20.80.23 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:6E:D0:8F | 1756-L83E | 33.011 | Mixing, cab 2 | N | 10.20.80.10 | 6/29/2026 | Added w/ third Halvorsen mixer 10/2025 |
| MU-01 | PLC-DIV1 | 10.20.80.24 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:C7:51:24 | 1769-L33ER | 32.013 | Makeup | N | 10.20.80.10 | 6/29/2026 | Divider / rounder |
| MU-02 | PLC-PRF1 | 10.20.80.25 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:E3:40:43 | 1769-L33ER | 32.013 | Makeup | N | 10.20.80.10 | 6/29/2026 | Proofer |
| FZ-01 | PLC-FRZ1 | 10.20.80.26 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:02:6B:6E | 1756-L73 | 31.011 | Spiral freezer | N | 10.20.80.10 | 6/29/2026 | Suction demand msg to REF1 |
| BA-01 | GSO-BATCH1 | 10.20.80.30 | 255.255.255.0 | 10.20.80.1 | static | D0:8E:79:55:94:A0 | Dell XR12 | Server 2019 | Mixing MCC | Y | Domain | 6/29/2026 | Batch / recipe controller |
| OV-01 | PLC-OV1 | 10.20.80.31 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:68:5D:64 | 1756-L72S | 24.013 | Oven 1 panel | N | 10.20.80.10 | 6/30/2026 | Burner safety interlocked |
| OV-02 | PLC-OV2 | 10.20.80.32 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:98:0B:B8 | 1756-L72S | 24.013 | Oven 2 panel | N | 10.20.80.10 | 6/30/2026 | Burner safety interlocked |
| OV-03 | PLC-OV3 | 10.20.80.33 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:54:4A:87 | 1756-L72S | 24.013 | Oven 3 panel | N | 10.20.80.10 | 6/29/2026 | Burner safety interlocked |
| PK-01 | PLC-PKG1 | 10.20.80.35 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:A9:9A:01 | 1769-L33ER | 32.013 | Pkg line 1 | N | 10.20.80.10 | 7/1/2026 |   |
| PK-02 | PLC-PKG2 | 10.20.80.36 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:AD:21:9E | 1769-L33ER | 32.013 | Pkg line 2 | N | 10.20.80.10 | 6/30/2026 | Web page enabled |
| PK-03 | PLC-PKG3 | 10.20.80.37 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:9C:F6:A1 | 1769-L32E | 16.023 | Pkg line 3 | N | 10.20.80.10 | 6/29/2026 | Came with the used bagger |
| PK-04 | PLC-PKG4 | 10.20.80.38 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:F6:F1:5A | 1769-L33ER | 32.013 | Pkg line 4 | N | 10.20.80.10 | 6/29/2026 |   |
| HM-01 | HMI-MIX | 10.20.80.41 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:83:0B:B7 | Panel PC 15in | Win 10 IoT LTSC 2021 | Mixing | Y | Domain | 6/30/2026 |   |
| HM-02 | HMI-MKUP | 10.20.80.42 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:09:D6:BB | Panel PC 15in | Win 10 IoT LTSC 2021 | Makeup | Y | Domain | 6/30/2026 |   |
| HM-03 | HMI-FRZ | 10.20.80.43 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:04:E7:17 | Panel PC 15in | Win 10 IoT LTSC 2021 | Spiral freezer | Y | Domain | 7/1/2026 |   |
| HM-04 | HMI-PKG12 | 10.20.80.44 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:5C:64:3C | Panel PC 15in | Win 10 IoT LTSC 2021 | Pkg 1/2 | Y | Domain | 6/29/2026 |   |
| HM-05 | HMI-PKG3 | 10.20.80.45 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:EC:B0:B5 | PanelView Plus 7 | 12.0 | Pkg 3 | N | - | 7/1/2026 | VNC |
| HM-06 | HMI-PKG4 | 10.20.80.46 | 255.255.255.0 | 10.20.80.1 | static | 5C:88:16:80:EC:37 | Panel PC 15in | Win 10 IoT LTSC 2021 | Pkg 4 | Y | Domain | 7/1/2026 | Added 9/2024 |
| HM-07 | HMI-OVEN | 10.20.80.47 | 255.255.255.0 | 10.20.80.2 | static | 5C:88:16:BC:97:12 | Panel PC 15in | Win 10 IoT LTSC 2021 | Oven control rm | Y | Domain | 6/30/2026 | EDR agent not reporting |
| LB-01 | LBL-1A | 10.20.80.60 | 255.255.255.0 | 10.20.80.1 | static | 00:07:4D:2E:6A:AE | Zebra ZT411 | V92.21 | Pkg 1 | N | - | 7/1/2026 |   |
| LB-02 | LBL-1B | 10.20.80.61 | 255.255.255.0 | 10.20.80.1 | static | 00:07:4D:B9:4B:AE | Zebra ZT411 | V92.21 | Pkg 1 | N | - | 6/30/2026 |   |
| LB-03 | LBL-2A | 10.20.80.62 | 255.255.255.0 | 10.20.80.1 | static | 00:07:4D:2F:9F:A2 | Zebra ZT411 | V92.21 | Pkg 2 | N | - | 6/30/2026 |   |
| LB-04 | LBL-2B | 10.20.80.63 | 255.255.255.0 | 10.20.80.1 | static | 00:07:4D:5A:28:4C | Zebra ZT411 | V92.21 | Pkg 2 | N | - | 7/1/2026 |   |
| LB-05 | LBL-3A | 10.20.80.64 | 255.255.255.0 | 10.20.80.2 | static | 00:07:4D:9E:F7:52 | Zebra ZT411 | V92.21 | Pkg 3 | N | - | 7/1/2026 |   |
| LB-06 | LBL-3B | 10.20.80.65 | 255.255.255.0 | 10.20.80.2 | static | 00:07:4D:18:29:CF | Zebra ZT411 | V92.21 | Pkg 3 | N | - | 6/29/2026 |   |
| LB-07 | LBL-4A | 10.20.80.66 | 255.255.255.0 | 10.20.80.2 | static | 00:07:4D:79:B0:80 | Zebra ZT411 | V92.21 | Pkg 4 | N | - | 6/30/2026 |   |
| LB-08 | LBL-4B | 10.20.80.67 | 255.255.255.0 | 10.20.80.2 | static | 00:07:4D:D7:4A:1C | Zebra ZT411 | V92.21 | Pkg 4 | N | - | 7/1/2026 |   |
| MD-01 | MD-PKG1 | 10.20.80.70 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:10:FC:AB | Metal detector | 5.8 | Pkg 1 | N | - | 6/29/2026 | Reject log on web page |
| MD-02 | MD-PKG2 | 10.20.80.71 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:42:43:D3 | Metal detector | 5.8 | Pkg 2 | N | - | 6/29/2026 | Reject log on web page |
| MD-03 | MD-PKG3 | 10.20.80.72 | 255.255.255.0 | 10.20.80.2 | static | 00:30:DE:56:DE:BE | Metal detector | 5.8 | Pkg 3 | N | - | 6/29/2026 | Reject log on web page |
| MD-04 | MD-PKG4 | 10.20.80.73 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:1E:D7:96 | Metal detector | 6.1 | Pkg 4 | N | - | 6/29/2026 | Reject log on web page |
| TL-01 | LOG-PROOF | 10.20.80.91 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:E8:56:E8 | Modbus TCP gateway | 2.4 | Proofer | N | - | 6/30/2026 | Temp/RH loggers |
| TL-02 | LOG-OVEN | 10.20.80.92 | 255.255.255.0 | 10.20.80.2 | static | 00:30:DE:A2:F5:8C | Modbus TCP gateway | 2.4 | Oven exit | N | - | 6/30/2026 | Core temp, CCP-1 |
| TL-03 | LOG-FRZ | 10.20.80.93 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:F0:CE:4B | Modbus TCP gateway | 2.4 | Freezer exit | N | - | 6/29/2026 | CCP-2 |
| TV-01 | LOG-DOCK | 10.20.80.95 | 255.255.255.0 | 10.20.80.1 | static | 00:30:DE:C1:5B:FF | Validation logger dock | 3.02 | QA lab cart | N | - | 6/30/2026 | Stored in QA lab, plugged in for validations |
| TC-xx | OT-TC01 to TC14 | 10.20.80.120-150 | 255.255.255.0 | 10.20.80.2 | DHCP | (various) | Thin client | 8.6 | Operator stations | N | - | 6/29/2026 | Scope GSO-OT on DC1. Boot to SCADA1 screens |

**Sheet: Engine room**

| Tag | Name | IP | Mask | Gateway | Addressing | MAC | Make / model | OS / firmware | Location | Domain joined | Time source | Last walked | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RF-01 | GSO-RHMI1 | 10.20.81.10 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:2D:FB:8B | Panel PC 19in | Win 10 IoT LTSC 2021 | Engine room | N | 10.20.20.11 | 7/1/2026 | Workgroup. Shared login triadsvc |
| RF-02 | PLC-REF1 | 10.20.81.11 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:B8:20:B6 | 1756-L73 | 31.011 | Engine room | N | 10.20.81.10 | 7/1/2026 | Compressors 1-3 |
| RF-03 | PLC-REF2 | 10.20.81.12 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:11:9C:BA | 1769-L33ER | 32.013 | Engine room | N | 10.20.81.10 | 7/1/2026 | Condensers / cold dock |
| RF-04 | NH3-PNL1 | 10.20.81.20 | 255.255.255.0 | 10.20.81.1 | static | 00:30:DE:8F:F8:87 | Gas detection panel | 4.7 | Engine room vestibule | N | - | 7/1/2026 | Ammonia. 12 sensors |
| RF-05 | CMP-VFD1 | 10.20.81.21 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:96:AE:5B | VFD | 9.003 | Engine room | N | - | 7/1/2026 |   |
| RF-06 | CMP-VFD2 | 10.20.81.22 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:05:F2:80 | VFD | 9.003 | Engine room | N | - | 6/30/2026 |   |
| RF-07 | CMP-VFD3 | 10.20.81.23 | 255.255.255.0 | 10.20.81.1 | static | 5C:88:16:8C:ED:93 | VFD | 9.003 | Engine room | N | - | 7/1/2026 |   |

**Sheet: IT and DMZ**

| Name | IP | OS / model | Purpose | Owner | Status | Notes |
|---|---|---|---|---|---|---|
| GSO-DC1 | 10.20.20.11 | Server 2022 | AD, DNS, DHCP, time | Jeremy B | In service |   |
| GSO-DC2 | 10.20.20.12 | Server 2022 | AD, DNS | Jeremy B | In service |   |
| GSO-DUO | 10.20.20.15 | Ubuntu 22.04 | Duo auth proxy (RADIUS) | Jeremy B | In service | 58 of 75 licences used |
| GSO-FS1 | 10.20.20.22 | Server 2019 | File shares, recipe share, drawings | Jeremy B | In service |   |
| GSO-WSUS | 10.20.20.25 | Server 2019 | Patching | Jeremy B | In service |   |
| GSO-SYSLOG | 10.20.20.28 | Ubuntu 22.04 | Syslog, NetFlow, SNMP | Jeremy B | In service |   |
| GSO-SQL1 | 10.20.20.30 | Server 2022 | SQL for ERP, SCADA archive, portal | Tuan G | In service |   |
| GSO-ERP1 | 10.20.20.31 | Server 2022 | ERP app | Tuan G | In service |   |
| GSO-ERP2 | 10.20.20.32 | Server 2022 | ERP web client | Tuan G | In service |   |
| GSO-HIST1 | 10.20.20.35 | Server 2019 | Process historian. Has web viewer, not rolled out | Kwame H | In service |   |
| GSO-MES1 | 10.20.20.36 | Server 2019 | Line counts, label printing | Kwame H | In service |   |
| GSO-QA1 | 10.20.20.37 | Server 2019 | Food safety records | Keoni F | In service |   |
| GSO-MAIL | 10.20.20.40 | Ubuntu 22.04 | Internal mail relay | Jeremy B | In service |   |
| GSO-VEEAM | 10.20.20.45 | Server 2022 | Backup | Jeremy B | In service |   |
| GSO-NVR1 | 10.20.20.46 | Appliance | Cameras | Juan C | In service | Firmware 2021 |
| GSO-PRT1 | 10.20.20.50 | Server 2019 | Print server | Jeremy B | In service |   |
| GSO-SCAN1 | 10.20.20.60 | Appliance | Vulnerability scanner, monthly job 2nd Tuesday 22:00 | Jeremy B | In service | Subnet list edited 5/11, 5/29 |
| GSO-ERP0 | 10.20.20.90 | Server 2008 R2 | Old ERP | Tuan G | Retired 8/2024 | VM deleted |
| GSO-ENGJ1 | 10.20.50.20 | Server 2022 | Jump host, controls software + RDP/VNC clients | Kwame H | In service | Duo at logon |
| CTL-WS1 | 10.20.50.11 | Win 11 | Controls workstation | Kwame H | In service |   |
| CTL-WS2 | 10.20.50.12 | Win 11 | Controls workstation | Kwame H | In service |   |
| CTL-WS3 | 10.20.50.13 | Win 11 | Controls workstation | Kwame H | In service |   |
| CTL-WS4 | 10.20.50.14 | Win 11 | Controls workstation | Kwame H | In service |   |
| MNT-WS1 | 10.20.50.31 | Win 11 | Maintenance office | Juan C | In service |   |
| MNT-WS2 | 10.20.50.32 | Win 11 | Maintenance office | Juan C | In service |   |
| JB-ADM | 10.20.90.10 | Win 11 | Firewall/switch admin PC | Jeremy B | In service |   |
| GSO-EDI1 | 172.20.10.15 | Server 2019 | EDI: FTPS, AS2, admin console 8443 | Tuan G | In service |   |
| GSO-PORTAL1 | 172.20.10.20 | Ubuntu 22.04 | Customer order portal | Tuan G | In service |   |
| GSO-PORTALT | 172.20.10.22 | Ubuntu 18.04 | Portal test | Tuan G | Powered off |   |
| GSO-OWA | 172.20.10.25 | Server 2012 | Old webmail | Jeremy B | Retired 11/2021 | VM deleted |
| GSO-MXGW1 | 172.20.10.40 | Ubuntu 22.04 | Mail gateway | Jeremy B | In service |   |
| MEB-DC1 | 10.21.20.11 | Server 2022 | Mebane AD, DNS | Jeremy B | In service |   |
| MEB-MNT1 | 10.21.50.11 | Win 11 | Mebane maintenance PC | Juan C | In service |   |
| MEB-PLC-REF | 10.21.81.11 | 1769-L33ER | Mebane cold store refrigeration | Juan C | In service |   |

**Sheet: Networks**

| Where | VLAN | Network | Used for | Addressing |
|---|---|---|---|---|
| Greensboro | 10 | 10.20.10.0/24 | Front office | DHCP |
| Greensboro | 11 | 10.20.11.0/24 | Front office | DHCP |
| Greensboro | 20 | 10.20.20.0/24 | Servers | Static |
| Greensboro | 30 | 10.20.30.0/24 | Phones | DHCP |
| Greensboro | 40 | 10.20.40.0/24 | Office printers | Static |
| Greensboro | 50 | 10.20.50.0/24 | Controls and maintenance PCs | Static |
| Greensboro | 60 | 10.20.60.0/24 | RF scanners | DHCP |
| Greensboro | 70 | 10.20.70.0/24 | Guest wifi | DHCP |
| Greensboro | 80 | 10.20.80.0/24 | Plant floor controls | Static, some DHCP |
| Greensboro | 81 | 10.20.81.0/24 | Engine room / refrigeration | Static |
| Greensboro | 90 | 10.20.90.0/24 | Network management | Static |
| Greensboro | 254 | 10.20.254.0/29 | Core to firewall | Static |
| Greensboro | - | 172.20.10.0/24 | DMZ | Static |
| Remote | - | 10.20.200.0/24 | Staff VPN clients | Pool |
| Remote | - | 10.20.201.0/24 | Vendor VPN clients | Pool |
| Mebane cold store | - | 10.21.0.0/16 | All Mebane networks (own firewall, site-to-site to GSO) | Mixed |
| Triad Ammonia | - | 192.168.44.0/24 | Triad service desk (site-to-site to GSO) | Theirs |

## Gatewood\_penetration\_test\_report\_GSA-26-0517.pdf

[Open the file](inputs/Gatewood_penetration_test_report_GSA-26-0517.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
GSA-26-0517 Confidential
Page 1
Gatewood Security Assessments
External and Internal Penetration Test
Reedy Fork Baking Company, Greensboro plant
Report GSA-26-0517, final, June 5, 2026
Fieldwork May 18 to 22, 2026
1. Scope and method
External testing covered 203.0.113.0/27 from our own network. Internal testing was done on site on May 19
from a laptop on the front office network, address 10.20.10.241, with no credentials supplied. At the request
of the controls team we limited plant floor testing to single connection attempts on a few named hosts and
did not run scanning tools against that network. We also read the firewall configuration supplied by IT on
May 18. Mebane was out of scope. Denial of service and social engineering were out of scope.
2. Summary of findings
Ref
Rating
Finding
G-01
High
Remote desktop on the EDI server open to the internet
G-02
High
Camera recorder open to the internet
G-03
High
Firewall management reachable from the internet
G-04
High
Plant floor reachable from the office network
G-05
Medium
Vendor VPN logins have no second factor
G-06
Medium
EDI administration ports open to the internet
G-07
Low
TLS 1.0 and 1.1 accepted on FTPS
G-08
Low
Leftover rules and translations
3. External results
Address
System
Open TCP ports
203.0.113.2
Firewall
22, 443 (VPN), 8443
203.0.113.15
EDI server
21, 3389, 4080, 5985, 8443. Passive FTP data ports opened as
negotiated
203.0.113.16
Mail gateway
None from our addresses
203.0.113.20
Customer portal
80, 443
203.0.113.21
Camera recorder
554, 8000
203.0.113.22
Test portal
No response

--- page 2 of 3 ---
GSA-26-0517 Confidential
Page 2
4. Findings in detail
G-01 Remote desktop on the EDI server open to the internet (High)
203.0.113.15:3389 presents a Windows logon to any source. We saw continuous password guessing in the
server event log.
Recommendation. Remove public RDP. Use the staff VPN, which has MFA.
G-02 Camera recorder open to the internet (High)
203.0.113.21:8000 and :554. The recorder runs 2021 firmware and accepted a default viewer account. It sits
on the server network, not in the DMZ.
Recommendation. Remove the public address. View cameras over the VPN.
G-03 Firewall management reachable from the internet (High)
203.0.113.2:22 (SSH) and :8443 (ASDM) answer from any source.
Recommendation. Restrict management to the inside management network.
G-04 Plant floor reachable from the office network (High)
From 10.20.10.241 we opened the SCADA1 logon screen over RDP and its web page, the PLC-PKG2 web
page, the Pkg 3 operator screen over VNC and a label printer. No credentials were needed for the last three.
Recommendation. Add or correct the firewall rule denying office networks to 10.20.80.0/24.
G-05 Vendor VPN logins have no second factor (Medium)
The RFB-Vendor connection profile authenticates against local accounts on the firewall. Staff VPN uses
Duo.
Recommendation. Move vendors to Duo.
G-06 EDI administration ports open to the internet (Medium)
203.0.113.15:8443 (admin console) and :5985 (Windows remote management).
Recommendation. Close from outside.
G-07 TLS 1.0 and 1.1 accepted on FTPS (Low)
203.0.113.15:21 after AUTH TLS.
Recommendation. Disable old protocol versions after checking with partners.
G-08 Leftover rules and translations (Low)
Rules remain for a retired webmail server, a retired ERP server and a test portal.
Recommendation. Remove at next rule review.

--- page 3 of 3 ---
GSA-26-0517 Confidential
Page 3
5. Configuration review notes
Outbound rules. The inside interface ends in a general permit. This is common in organizations of this size.
We suggest moving to named services over time.
Site-to-site VPN. Two tunnels. Mebane is a company site and is trusted in full. The Triad Ammonia tunnel
is limited by rule on the outside interface to the refrigeration HMI and one PLC, with everything else from
Triad denied and logged. No finding.
Encryption. IKEv2, AES-256, SHA-256 and group 19 on both tunnels. No finding.
Guest wireless. Kept away from internal networks. Confirmed by test.
Logging. Firewall logs go to the internal syslog server. Retention was not tested.
6. Limits of this report
This was a point-in-time test over five days. Absence of a finding is not evidence that a weakness does not
exist. Rule numbers and hit counts were not part of the review.
```

## Old\_Salem\_Specialty\_renewal\_conditions\_2026-07-07.pdf

[Open the file](inputs/Old_Salem_Specialty_renewal_conditions_2026-07-07.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
OSC-CY-0048812
Page 1
OLD SALEM SPECIALTY CASUALTY COMPANY
Cyber and Technology Lines, Winston-Salem, North Carolina
July 7, 2026
Nicole Lewis, Chief Financial Officer
Reedy Fork Baking Company
Greensboro, North Carolina
Re: Cyber policy OSC-CY-0048812, renewal effective August 1, 2026. Conditions of renewal.
Dear Ms. Lewis,
Thank you for the renewal submission of June 12. We are able to offer renewal at the quoted premium with
limits of $5,000,000 per event, including business interruption and contingent bodily injury, subject to the
attached Controls Attestation. It must be signed by an officer of the company and received here by 5:00 pm
on Friday, July 31, 2026.
Please read each statement as written. The attestation forms part of the application and we rely on it in
issuing the policy. Each statement speaks as of the date it is signed. It is not a statement of plans.
Where a control cannot be met as written, do not alter the form. You may mark the statement "No" and
propose a compensating control in writing. Proposals should say what is not met, why, what is done instead,
who owns it and until when. I answer within five business days. An accepted proposal is added to the policy
by endorsement. A "No" without a proposal will be rated as an open condition and the ransomware sublimit
reduced to $500,000.
We ask for a copy of the rule review supporting statement 5 and may request evidence for any of the others
during the policy period.
Sincerely,
Martha Edwards
Senior Underwriter, Cyber
medwards@oldsalemspecialty.com

--- page 2 of 2 ---
OSC-CY-0048812
Page 2
CONTROLS ATTESTATION
Form OSC-CY-210 (Rev. 01/26). Policy OSC-CY-0048812. Insured: Reedy Fork Baking
Company
No.
Statement
Yes / No
1
Multi-factor authentication is enforced for every person who connects to the
insured's network from outside it, including vendors, contractors and other third
parties, by any method of connection.
2
Operational technology (production, process control, refrigeration and building
systems) is separated from the business network by a stateful firewall with a
default-deny policy, and traffic between them is limited to documented business
need.
3
No remote desktop service, device management interface or administrative
console is reachable from the public internet.
4
All networked assets, including operational technology, receive an authenticated
vulnerability scan at least once every calendar month, and results are kept for
twelve months.
5
The firewall rule set has been reviewed line by line within the last twelve months,
each rule has a named owner, and rules without a current business need have been
removed.
I have authority to sign for the insured and have made reasonable inquiry into each statement above. I
understand that the company relies on these statements and that a material misstatement may void coverage.
Signature ______________________________    Date ______________
Name and title ______________________________
```

## RE\_firewall\_needs\_Juan.eml

[Open the file](inputs/RE_firewall_needs_Juan.eml) · email, 3 KB

```
From: Juan Chapman <jchapman@reedyforkbaking.com>
To: Jeremy Burns <jburns@reedyforkbaking.com>
Cc: Nancy Whitfield <nwhitfield@reedyforkbaking.com>
Date: Tue, 07 Jul 2026 16:05:02 -0400
Subject: FW: RE: what do you need through the firewall?

Jeremy, asked Triad to answer for themselves, see below.

Our side: the two PCs in the maintenance office RDP to the refrigeration HMI, and
my night guy at Mebane opens that same HMI from the maintenance PC over there,
every night. Historian reads the engine room and the Mebane system. The HMI emails
alarms. I also look at the yard cameras from an app on my phone, which is handy
but I'd live.

Engine room doesn't get shut down for sanitation. Compressors run through.

Juan

-----Original Message-----
From: Benjamin Elliott <belliott@triadammonia.com>
Sent: Tuesday, July 7, 2026 11:37 AM
To: Juan Chapman
Subject: RE: what do you need through the firewall?

Juan,

Happy to help. From our service desk into your engine room:

- Four techs, desk PCs 192.168.44.50 to .53. Remote desktop to the HMI, and Studio
  to the two refrigeration PLCs (44818). We all use the one triadsvc login on the HMI.
- Now and then we pull P&IDs off the "refrig" share on your file server.

From your engine room to us:

- The ammonia panel opens a connection to our alarm receiver, 192.168.44.30 on
  TCP 9443, every 5 minutes and any time a sensor goes over. The desk is staffed
  24/7. If the panel misses three check-ins we treat it as a live call and roll a
  tech, and your local fire department gets a heads up.
- If the panel itself can't reach that receiver it switches to our hosted backup
  at 192.0.2.77, same port, over your regular internet. That's your only second path,
  there is no phone dialer on that panel anymore.

We can do a test alarm any time, call the desk first and we'll put the site on test
for up to 2 hours at a stretch.

Any of our techs can use a VPN client instead if you ever want that, we do it for
other plants.

Ben Elliott
Service Desk Manager, Triad Ammonia & Compressor Co.

-----Original Message-----
From: Jeremy Burns
Sent: Thursday, July 2, 2026 9:20 AM
To: Kwame Hunter; Tuan Goldberg; Juan Chapman; Keoni Fowler
Cc: Nancy Whitfield
Subject: what do you need through the firewall?

All, we are redoing the Greensboro firewall rules on Sunday July 26, 4 to 8 am
while the plant is down for sanitation. Please send me (1) what your systems
talk to, (2) who gets in from outside, and (3) anything on your side that can't
be touched that weekend. Doesn't have to be pretty.

Jeremy
```

## RE\_firewall\_needs\_Keoni.eml

[Open the file](inputs/RE_firewall_needs_Keoni.eml) · email, 2 KB

```
From: Keoni Fowler <kfowler@reedyforkbaking.com>
To: Jeremy Burns <jburns@reedyforkbaking.com>
Cc: Nancy Whitfield <nwhitfield@reedyforkbaking.com>
Date: Wed, 08 Jul 2026 08:31:55 -0400
Subject: RE: what do you need through the firewall?

Hi Jeremy!

Food safety side:

1. The QA server reads the three temperature loggers (proofer, oven exit, freezer
   exit) every 15 minutes. Oven and freezer are our CCPs.
2. First working day of the month I pull the metal detector reject logs to the QA
   server, all four lines. That's the auditor's favorite question so it can't break.
3. Six of us in the QA office keep the SCADA web screens up at our desks to watch
   bake and freezer temps. Any read-only view of those trends is fine, it doesn't
   have to be that page, but we can't be without it on a production day.
4. Thermal validation is January and August. We wheel the logger dock out, plug it
   in on the floor and it uploads to the QA server on port 8089. Next one is the
   week of August 10.

Nobody from outside gets into our things. Nothing to avoid on the 26th, but I'm in
at 7 that morning for pre-op so I can check screens.

Thanks!
Keoni

-----Original Message-----
From: Jeremy Burns
Sent: Thursday, July 2, 2026 9:20 AM
To: Kwame Hunter; Tuan Goldberg; Juan Chapman; Keoni Fowler
Cc: Nancy Whitfield
Subject: what do you need through the firewall?

All, we are redoing the Greensboro firewall rules on Sunday July 26, 4 to 8 am
while the plant is down for sanitation. Please send me (1) what your systems
talk to, (2) who gets in from outside, and (3) anything on your side that can't
be touched that weekend. Doesn't have to be pretty.

Jeremy
```

## RE\_firewall\_needs\_Kwame.eml

[Open the file](inputs/RE_firewall_needs_Kwame.eml) · email, 3 KB

```
From: Kwame Hunter <khunter@reedyforkbaking.com>
To: Jeremy Burns <jburns@reedyforkbaking.com>
Cc: Nancy Whitfield <nwhitfield@reedyforkbaking.com>
Date: Mon, 06 Jul 2026 06:48:13 -0400
Subject: RE: what do you need through the firewall?

Jeremy,

From the floor:

- Historian has to keep polling every PLC on the floor, all day every day. Bake
  and freeze trends go in the batch record, so a gap of more than a few minutes
  during production is a hold on product. Same historian reads the engine room.
- MES gets line counts from the four packaging PLCs and prints to the label
  printers on all four lines.
- Me and the three controls techs work from our PCs in the controls office, or
  from the jump box when we're somewhere else. Studio to the PLCs, RDP to the
  Windows screens, VNC to the one that isn't Windows.
- The two planners up front RDP into SCADA1 from their laptops to look at the
  schedule board. I don't love it. They do need to see the board.
- SCADA writes to SQL and emails alarms. Batch controller pulls recipes off the
  file server. The Windows boxes are on the domain, so whatever that needs.
- SCADA gets backed up by Veeam overnight.

Outside people: Kessler (ovens) only ever comes on site. Halvorsen look after
the mixers remotely themselves, they set that up when the third mixer went in
and have never needed an account from us. Labelpro gets in to MES now and then,
Tuan made them a login.

Can't touch: the three oven PLCs. Any change to the settings on those, network
included, and the burner safeties have to be re-verified by Kessler before we
can light the ovens. They're booked for the Labor Day shutdown, Sept 5 to 7, and
not before. Anything else on the floor I can change the network settings on
during a Sunday sanitation, figure 10 minutes a box, a bit less for printers.
I'm in on the 19th and on the 26th from 4.

The inventory you have is from our walk last week. We did it off the panel
drawings plus whatever was in the cabinets we had open.

Different subject, but does your syslog thing keep history? Line 3 bagger PLC
went to major fault Tuesday May 12 at about 10:40 pm, second shift lost two
hours, and the metal detector on that line dropped out maybe ten minutes after.
Nobody was in the program. PLC support had nothing. I'd love to close that one out.

Kwame

-----Original Message-----
From: Jeremy Burns
Sent: Thursday, July 2, 2026 9:20 AM
To: Kwame Hunter; Tuan Goldberg; Juan Chapman; Keoni Fowler
Cc: Nancy Whitfield
Subject: what do you need through the firewall?

All, we are redoing the Greensboro firewall rules on Sunday July 26, 4 to 8 am
while the plant is down for sanitation. Please send me (1) what your systems
talk to, (2) who gets in from outside, and (3) anything on your side that can't
be touched that weekend. Doesn't have to be pretty.

Jeremy
```

## RE\_firewall\_needs\_Tuan.eml

[Open the file](inputs/RE_firewall_needs_Tuan.eml) · email, 2 KB

```
From: Tuan Goldberg <tgoldberg@reedyforkbaking.com>
To: Jeremy Burns <jburns@reedyforkbaking.com>
Cc: Nancy Whitfield <nwhitfield@reedyforkbaking.com>
Date: Mon, 06 Jul 2026 14:22:40 -0400
Subject: RE: what do you need through the firewall?

Hi Jeremy,

EDI server (172.20.10.15):
  * FTPS - four grocery accounts drop orders here. Explicit TLS on 21, encryption
    is forced on, passive range on the server is 50000-50100. They move IPs on us
    without telling anybody so please leave the source open.
  * AS2 - three partners, both directions, 4080. Those IPs are fixed and they're
    in your partner group already.
  * Talks to ERP1 on 8443 and SQL. Orders come in around the clock and the
    chains fine us if we're down more than an hour without notice.
  * The nightly archive copy to the file server moved to SharePoint in May, so
    that one can go.
  * I RDP to it from my desk, and from home when something's stuck. There's the
    admin web page too, I open that from ERP2.

Portal (172.20.10.20): customers on 443, 80 just redirects. Needs SQL and the AD
login (LDAPS). During go-live we opened it up wider, don't think it uses that.
The test portal is powered off. Old ERP box is long gone.

ERP1 sends the positive pay file to the bank by SFTP every weekday about 5:30.

VPN logins I set up: erpconsult (their contract finished in March, I was keeping
it in case) and labelpro (active, needs RDP to MES1, nothing else).

Nothing on my side that can't move on a Sunday as long as orders flow by 8.

Tuan

-----Original Message-----
From: Jeremy Burns
Sent: Thursday, July 2, 2026 9:20 AM
To: Kwame Hunter; Tuan Goldberg; Juan Chapman; Keoni Fowler
Cc: Nancy Whitfield
Subject: what do you need through the firewall?

All, we are redoing the Greensboro firewall rules on Sunday July 26, 4 to 8 am
while the plant is down for sanitation. Please send me (1) what your systems
talk to, (2) who gets in from outside, and (3) anything on your side that can't
be touched that weekend. Doesn't have to be pretty.

Jeremy
```

## core1\_netflow\_2026-04-09\_to\_2026-07-08.csv

[Open the file](inputs/core1_netflow_2026-04-09_to_2026-07-08.csv) · CSV table, 176 KB

| client\_ip | server\_ip | proto | server\_port | sessions | bytes | first\_seen | last\_seen | in\_if | out\_if |
|---|---|---|---|---|---|---|---|---|---|
| 10.20.10.22 | INTERNET (rolled up) | udp | 3480 | 600 | 22862820120 | 2026-04-09 09:45 | 2026-07-08 12:46 | Vlan10 | Vlan254 |
| 10.20.10.22 | INTERNET (rolled up) | udp | 443 | 10145 | 1579774423 | 2026-04-09 15:19 | 2026-07-08 08:18 | Vlan10 | Vlan254 |
| 10.20.10.22 | 10.20.20.50 | tcp | 445 | 167 | 112072290 | 2026-04-09 09:50 | 2026-07-08 15:27 | Vlan10 | Vlan20 |
| 10.20.10.22 | 10.20.20.11 | udp | 53 | 14359 | 16483345 | 2026-04-09 17:54 | 2026-07-08 10:00 | Vlan10 | Vlan20 |
| 10.20.10.22 | INTERNET (rolled up) | tcp | 443 | 19770 | 4083202160 | 2026-04-09 06:13 | 2026-07-08 12:14 | Vlan10 | Vlan254 |
| 10.20.10.22 | 10.20.20.11 | tcp | 389 | 673 | 10669572 | 2026-04-09 07:57 | 2026-07-08 06:28 | Vlan10 | Vlan20 |
| 10.20.10.22 | INTERNET (rolled up) | tcp | 80 | 1268 | 38825815 | 2026-04-09 06:15 | 2026-07-08 12:24 | Vlan10 | Vlan254 |
| 10.20.10.22 | 10.20.20.11 | tcp | 88 | 371 | 2001485 | 2026-04-09 06:12 | 2026-07-08 12:11 | Vlan10 | Vlan20 |
| 10.20.10.22 | 10.20.20.32 | tcp | 443 | 1434 | 1500622942 | 2026-04-09 15:42 | 2026-07-08 11:37 | Vlan10 | Vlan20 |
| 10.20.10.24 | INTERNET (rolled up) | tcp | 443 | 22134 | 4567187046 | 2026-04-09 12:01 | 2026-07-08 07:47 | Vlan10 | Vlan254 |
| 10.20.10.24 | 10.20.20.50 | tcp | 445 | 146 | 107179998 | 2026-04-09 15:46 | 2026-07-08 06:25 | Vlan10 | Vlan20 |
| 10.20.10.24 | 10.20.20.11 | udp | 53 | 17412 | 15836831 | 2026-04-09 08:03 | 2026-07-08 08:39 | Vlan10 | Vlan20 |
| 10.20.10.24 | 10.20.20.11 | tcp | 389 | 713 | 11760102 | 2026-04-09 17:45 | 2026-07-08 08:54 | Vlan10 | Vlan20 |
| 10.20.10.24 | INTERNET (rolled up) | udp | 443 | 12432 | 1651452019 | 2026-04-09 06:54 | 2026-07-08 10:43 | Vlan10 | Vlan254 |
| 10.20.10.24 | 10.20.20.32 | tcp | 443 | 576 | 458451025 | 2026-04-09 09:39 | 2026-07-08 16:12 | Vlan10 | Vlan20 |
| 10.20.10.24 | 10.20.20.22 | tcp | 445 | 484 | 1920588088 | 2026-04-09 07:25 | 2026-07-08 09:51 | Vlan10 | Vlan20 |
| 10.20.10.24 | INTERNET (rolled up) | tcp | 80 | 786 | 23665143 | 2026-04-09 17:43 | 2026-07-08 09:57 | Vlan10 | Vlan254 |
| 10.20.10.31 | INTERNET (rolled up) | tcp | 443 | 52534 | 10048656608 | 2026-04-09 13:53 | 2026-07-08 14:49 | Vlan10 | Vlan254 |
| 10.20.10.31 | INTERNET (rolled up) | udp | 3480 | 187 | 7182936168 | 2026-04-09 14:51 | 2026-07-08 11:47 | Vlan10 | Vlan254 |
| 10.20.10.31 | INTERNET (rolled up) | tcp | 80 | 915 | 25494963 | 2026-04-09 14:08 | 2026-07-08 09:02 | Vlan10 | Vlan254 |
| 10.20.10.31 | INTERNET (rolled up) | udp | 443 | 15480 | 2446728193 | 2026-04-09 14:23 | 2026-07-08 13:13 | Vlan10 | Vlan254 |
| 10.20.10.31 | 10.20.20.11 | tcp | 389 | 812 | 11896331 | 2026-04-09 16:38 | 2026-07-08 09:19 | Vlan10 | Vlan20 |
| 10.20.10.31 | 10.20.20.50 | tcp | 445 | 258 | 168352030 | 2026-04-09 12:03 | 2026-07-08 13:53 | Vlan10 | Vlan20 |
| 10.20.10.31 | 10.20.20.11 | tcp | 88 | 403 | 2690933 | 2026-04-09 12:31 | 2026-07-08 10:50 | Vlan10 | Vlan20 |
| 10.20.10.31 | 10.20.20.32 | tcp | 443 | 677 | 661711199 | 2026-04-09 16:38 | 2026-07-08 12:39 | Vlan10 | Vlan20 |
| 10.20.10.31 | 10.20.20.22 | tcp | 445 | 437 | 1705422877 | 2026-04-09 07:24 | 2026-07-08 16:01 | Vlan10 | Vlan20 |
| 10.20.10.33 | 10.20.20.11 | tcp | 389 | 561 | 8484043 | 2026-04-09 06:45 | 2026-07-08 15:43 | Vlan10 | Vlan20 |
| 10.20.10.33 | INTERNET (rolled up) | udp | 443 | 15481 | 2703934170 | 2026-04-09 16:37 | 2026-07-08 08:01 | Vlan10 | Vlan254 |
| 10.20.10.33 | 10.20.20.32 | tcp | 443 | 946 | 895126928 | 2026-04-09 06:36 | 2026-07-08 07:14 | Vlan10 | Vlan20 |
| 10.20.10.33 | INTERNET (rolled up) | tcp | 443 | 56208 | 10351924357 | 2026-04-09 11:03 | 2026-07-08 10:25 | Vlan10 | Vlan254 |
| 10.20.10.33 | 10.20.20.22 | tcp | 445 | 713 | 2972302450 | 2026-04-09 15:52 | 2026-07-08 15:40 | Vlan10 | Vlan20 |
| 10.20.10.33 | 10.20.20.11 | tcp | 88 | 414 | 2863221 | 2026-04-09 12:14 | 2026-07-08 15:15 | Vlan10 | Vlan20 |
| 10.20.10.33 | 10.20.20.11 | udp | 53 | 6479 | 6672479 | 2026-04-09 15:08 | 2026-07-08 07:00 | Vlan10 | Vlan20 |
| 10.20.10.37 | INTERNET (rolled up) | tcp | 443 | 37957 | 6748598526 | 2026-04-09 06:27 | 2026-07-08 13:26 | Vlan10 | Vlan254 |
| 10.20.10.37 | 10.20.20.50 | tcp | 445 | 257 | 198213007 | 2026-04-09 18:09 | 2026-07-08 13:55 | Vlan10 | Vlan20 |
| 10.20.10.37 | 10.20.20.32 | tcp | 443 | 911 | 770617453 | 2026-04-09 18:09 | 2026-07-08 10:03 | Vlan10 | Vlan20 |
| 10.20.10.37 | 10.20.20.11 | tcp | 389 | 307 | 5264207 | 2026-04-09 17:17 | 2026-07-08 11:30 | Vlan10 | Vlan20 |
| 10.20.10.37 | 10.20.20.11 | udp | 53 | 10208 | 9652671 | 2026-04-09 06:37 | 2026-07-08 07:29 | Vlan10 | Vlan20 |
| 10.20.10.39 | 10.20.20.11 | udp | 53 | 9012 | 8706317 | 2026-04-09 17:19 | 2026-07-08 15:44 | Vlan10 | Vlan20 |
| 10.20.10.39 | INTERNET (rolled up) | tcp | 80 | 316 | 9607558 | 2026-04-09 06:18 | 2026-07-08 14:15 | Vlan10 | Vlan254 |
| 10.20.10.39 | INTERNET (rolled up) | tcp | 443 | 43787 | 8693684462 | 2026-04-09 11:05 | 2026-07-08 15:33 | Vlan10 | Vlan254 |
| 10.20.10.39 | INTERNET (rolled up) | udp | 3480 | 432 | 17090352735 | 2026-04-09 10:54 | 2026-07-08 14:35 | Vlan10 | Vlan254 |
| 10.20.10.39 | 10.20.20.11 | tcp | 88 | 280 | 1552666 | 2026-04-09 06:10 | 2026-07-08 09:04 | Vlan10 | Vlan20 |
| 10.20.10.39 | INTERNET (rolled up) | udp | 443 | 12242 | 2067784802 | 2026-04-09 08:18 | 2026-07-08 08:19 | Vlan10 | Vlan254 |
| 10.20.10.39 | 10.20.20.50 | tcp | 445 | 126 | 94060513 | 2026-04-09 17:51 | 2026-07-08 14:07 | Vlan10 | Vlan20 |
| 10.20.10.40 | INTERNET (rolled up) | tcp | 80 | 697 | 22582484 | 2026-04-09 16:11 | 2026-07-08 15:20 | Vlan10 | Vlan254 |
| 10.20.10.40 | 10.20.20.50 | tcp | 445 | 149 | 99245712 | 2026-04-09 09:37 | 2026-07-08 11:28 | Vlan10 | Vlan20 |
| 10.20.10.40 | 10.20.20.11 | tcp | 389 | 511 | 8595595 | 2026-04-09 13:45 | 2026-07-08 14:29 | Vlan10 | Vlan20 |
| 10.20.10.40 | 10.20.20.22 | tcp | 445 | 643 | 2334852092 | 2026-04-09 15:16 | 2026-07-08 12:53 | Vlan10 | Vlan20 |
| 10.20.10.40 | INTERNET (rolled up) | udp | 443 | 6684 | 990125059 | 2026-04-09 06:29 | 2026-07-08 09:32 | Vlan10 | Vlan254 |
| 10.20.10.40 | 10.20.20.11 | tcp | 88 | 610 | 3803339 | 2026-04-09 17:09 | 2026-07-08 09:44 | Vlan10 | Vlan20 |
| 10.20.10.40 | 10.20.20.32 | tcp | 443 | 916 | 848679325 | 2026-04-09 10:16 | 2026-07-08 10:23 | Vlan10 | Vlan20 |
| 10.20.10.40 | 10.20.20.11 | udp | 53 | 16815 | 16253911 | 2026-04-09 10:56 | 2026-07-08 13:06 | Vlan10 | Vlan20 |
| 10.20.10.40 | INTERNET (rolled up) | tcp | 443 | 14263 | 2527013048 | 2026-04-09 16:59 | 2026-07-08 12:24 | Vlan10 | Vlan254 |
| 10.20.10.44 | 10.20.20.22 | tcp | 445 | 649 | 2583431774 | 2026-04-09 08:08 | 2026-07-08 11:43 | Vlan10 | Vlan20 |
| 10.20.10.44 | INTERNET (rolled up) | tcp | 443 | 23430 | 4133393695 | 2026-04-09 16:02 | 2026-07-08 11:14 | Vlan10 | Vlan254 |
| 10.20.10.44 | 10.20.20.50 | tcp | 445 | 251 | 170157799 | 2026-04-09 16:27 | 2026-07-08 11:39 | Vlan10 | Vlan20 |
| 10.20.10.44 | 10.20.20.11 | udp | 53 | 16553 | 14573076 | 2026-04-09 06:01 | 2026-07-08 08:25 | Vlan10 | Vlan20 |
| 10.20.10.44 | INTERNET (rolled up) | udp | 443 | 4529 | 635847599 | 2026-04-09 15:24 | 2026-07-08 08:51 | Vlan10 | Vlan254 |

… (1,808 more rows in the original file)

## fw1\_built\_connections\_2026-05-24\_to\_2026-07-08.csv

[Open the file](inputs/fw1_built_connections_2026-05-24_to_2026-07-08.csv) · CSV table, 92 KB

| src\_if | src\_ip | src\_port | dst\_if | dst\_ip | dst\_port | proto | conns\_built | bytes | first\_seen | last\_seen |
|---|---|---|---|---|---|---|---|---|---|---|
| dmz | 172.20.10.20 | high | inside | 10.20.20.12 | 53 | udp | 6621 | 7039415 | 2026-05-24 05:13 | 2026-07-08 16:15 |
| dmz | 172.20.10.20 | high | inside | 10.20.20.11 | 53 | udp | 6933 | 7916103 | 2026-05-24 05:13 | 2026-07-08 16:18 |
| dmz | 172.20.10.15 | high | outside | INTERNET (rolled up) | 443 | tcp | 346 | 189720378 | 2026-05-24 07:01 | 2026-07-08 15:46 |
| dmz | 172.20.10.20 | high | inside | 10.20.20.12 | 636 | tcp | 2725 | 25563070 | 2026-05-24 05:18 | 2026-07-08 16:13 |
| dmz | 172.20.10.15 | high | outside | 192.0.2.21 | 4080 | tcp | 1815 | 111492459 | 2026-05-24 05:47 | 2026-07-08 16:09 |
| dmz | 172.20.10.15 | high | outside | 198.51.100.93 | 4080 | tcp | 1801 | 101107011 | 2026-05-24 05:23 | 2026-07-08 16:13 |
| dmz | 172.20.10.40 | high | inside | 10.20.20.12 | 53 | udp | 6775 | 6360763 | 2026-05-24 05:20 | 2026-07-08 16:19 |
| dmz | 172.20.10.40 | high | inside | 10.20.20.11 | 53 | udp | 6380 | 7231936 | 2026-05-24 05:19 | 2026-07-08 16:12 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.11 | 53 | udp | 6417 | 7257489 | 2026-05-24 05:17 | 2026-07-08 16:15 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.12 | 53 | udp | 6942 | 6244407 | 2026-05-24 05:14 | 2026-07-08 16:13 |
| dmz | 172.20.10.20 | high | inside | 10.20.20.30 | 1433 | tcp | 17184 | 1246548039 | 2026-05-24 05:15 | 2026-07-08 16:19 |
| dmz | 172.20.10.20 | high | inside | 10.20.20.11 | 636 | tcp | 2559 | 20139709 | 2026-05-24 05:32 | 2026-07-08 15:58 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.31 | 8443 | tcp | 12121 | 358822372 | 2026-05-24 05:16 | 2026-07-08 16:17 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.25 | 8530 | tcp | 64 | 672830742 | 2026-05-24 09:18 | 2026-07-08 11:26 |
| dmz | 172.20.10.15 | high | outside | 192.0.2.34 | 4080 | tcp | 1723 | 85594261 | 2026-05-24 05:36 | 2026-07-08 16:03 |
| dmz | 172.20.10.40 | high | inside | 10.20.20.40 | 25 | tcp | 11361 | 1142163616 | 2026-05-24 05:16 | 2026-07-08 16:15 |
| dmz | 172.20.10.20 | high | outside | INTERNET (rolled up) | 443 | tcp | 362 | 188571152 | 2026-05-24 06:04 | 2026-07-08 14:06 |
| dmz | 172.20.10.40 | high | outside | INTERNET (rolled up) | 443 | tcp | 363 | 169177760 | 2026-05-24 06:30 | 2026-07-08 13:50 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.22 | 445 | tcp | 46 | 61287322600 | 2026-05-25 02:08 | 2026-07-08 02:10 |
| dmz | 172.20.10.15 | high | inside | 10.20.20.30 | 1433 | tcp | 5729 | 1165285529 | 2026-05-24 05:18 | 2026-07-08 16:16 |
| dmz | 172.20.10.40 | high | outside | 192.0.2.131 | 25 | tcp | 3666 | 309314831 | 2026-05-24 05:14 | 2026-07-08 16:06 |
| guest | 10.20.70.22 | high | outside | INTERNET (rolled up) | 80 | tcp | 1367 | 23854247 | 2026-05-24 05:37 | 2026-07-08 15:48 |
| guest | 10.20.70.22 | high | outside | INTERNET (rolled up) | 443 | tcp | 17792 | 3769658472 | 2026-05-24 05:15 | 2026-07-08 16:18 |
| guest | 10.20.70.21 | high | outside | INTERNET (rolled up) | 443 | tcp | 18906 | 3417636772 | 2026-05-24 05:12 | 2026-07-08 16:17 |
| guest | 10.20.70.23 | high | outside | INTERNET (rolled up) | 80 | tcp | 1439 | 27496225 | 2026-05-24 05:36 | 2026-07-08 15:44 |
| guest | 10.20.70.21 | high | outside | INTERNET (rolled up) | 80 | tcp | 1401 | 27736317 | 2026-05-24 05:24 | 2026-07-08 16:16 |
| guest | 10.20.70.23 | high | outside | INTERNET (rolled up) | 443 | tcp | 18696 | 4389775647 | 2026-05-24 05:13 | 2026-07-08 16:18 |
| inside | 10.20.11.78 | high | outside | INTERNET (rolled up) | 443 | tcp | 28267 | 5662864648 | 2026-05-25 18:24 | 2026-07-08 15:13 |
| inside | 10.20.10.64 | high | outside | INTERNET (rolled up) | 993 | tcp | 879 | 46781684 | 2026-05-25 10:19 | 2026-07-08 10:42 |
| inside | 10.20.50.20 | high | outside | INTERNET (rolled up) | 443 | tcp | 2799 | 568610375 | 2026-05-25 05:25 | 2026-07-08 16:12 |
| inside | 10.20.11.45 | high | outside | INTERNET (rolled up) | 443 | udp | 1820 | 255818400 | 2026-05-25 13:14 | 2026-07-08 13:07 |
| inside | 10.20.11.69 | high | outside | INTERNET (rolled up) | 443 | udp | 9247 | 1263671062 | 2026-05-25 08:28 | 2026-07-08 13:18 |
| inside | 10.20.11.43 | high | outside | INTERNET (rolled up) | 443 | tcp | 25054 | 4223146544 | 2026-05-25 12:46 | 2026-07-08 10:39 |
| inside | 10.20.10.93 | high | outside | INTERNET (rolled up) | 443 | tcp | 13266 | 2489416878 | 2026-05-25 15:36 | 2026-07-08 12:15 |
| inside | 10.20.11.130 | high | outside | INTERNET (rolled up) | 443 | tcp | 12802 | 2037328159 | 2026-05-25 08:51 | 2026-07-08 13:53 |
| inside | 10.20.30.159 | high | outside | 192.0.2.200 | 5060 | udp | 936 | 2807481 | 2026-05-24 05:35 | 2026-07-08 15:36 |
| inside | 10.20.10.167 | high | outside | INTERNET (rolled up) | 443 | tcp | 29820 | 5406978649 | 2026-05-25 11:50 | 2026-07-08 10:59 |
| inside | 10.20.11.151 | high | outside | INTERNET (rolled up) | 8801 | udp | 66 | 1780564137 | 2026-05-25 15:50 | 2026-07-08 12:19 |
| inside | 10.20.10.104 | high | outside | INTERNET (rolled up) | 80 | tcp | 1187 | 37973878 | 2026-05-25 06:29 | 2026-07-08 06:20 |
| inside | 10.20.10.22 | high | outside | INTERNET (rolled up) | 443 | tcp | 10543 | 1945133530 | 2026-05-25 17:14 | 2026-07-08 09:47 |
| inside | 10.20.30.56 | high | outside | 192.0.2.200 | 30838 | udp | 196 | 322451953 | 2026-05-25 07:38 | 2026-07-08 12:50 |
| inside | 10.20.30.21 | high | outside | 192.0.2.200 | 5060 | udp | 847 | 2375192 | 2026-05-24 05:43 | 2026-07-08 16:08 |
| inside | 10.20.11.148 | high | outside | INTERNET (rolled up) | 993 | tcp | 131 | 7724670 | 2026-05-25 12:28 | 2026-07-08 14:26 |
| inside | 10.20.10.186 | high | outside | INTERNET (rolled up) | 443 | tcp | 7715 | 1332568666 | 2026-05-25 07:25 | 2026-07-08 12:47 |
| inside | 10.20.30.128 | high | outside | 192.0.2.200 | 24550 | udp | 181 | 333062149 | 2026-05-25 07:53 | 2026-07-08 13:51 |
| inside | 10.20.10.79 | high | outside | INTERNET (rolled up) | 443 | udp | 4714 | 638210195 | 2026-05-25 08:22 | 2026-07-08 10:31 |
| inside | 10.20.30.61 | high | outside | 192.0.2.200 | 18456 | udp | 186 | 375176306 | 2026-05-25 06:49 | 2026-07-08 12:45 |
| inside | 10.20.10.57 | high | outside | INTERNET (rolled up) | 993 | tcp | 825 | 53024002 | 2026-05-25 12:02 | 2026-07-08 06:23 |
| inside | 10.20.10.90 | high | outside | INTERNET (rolled up) | 3480 | udp | 31 | 1355093169 | 2026-05-25 17:13 | 2026-07-07 15:25 |
| inside | 10.20.11.112 | high | outside | INTERNET (rolled up) | 443 | tcp | 8134 | 1689496587 | 2026-05-25 13:05 | 2026-07-08 11:16 |
| inside | 10.20.10.57 | high | outside | INTERNET (rolled up) | 3480 | udp | 231 | 9624121968 | 2026-05-25 13:46 | 2026-07-08 09:22 |
| inside | 10.20.20.11 | high | outside | 10.21.20.11 | 389 | tcp | 880 | 37365980 | 2026-05-24 05:45 | 2026-07-08 15:40 |
| inside | 10.20.10.68 | high | outside | INTERNET (rolled up) | 3480 | udp | 300 | 11888641813 | 2026-05-25 09:33 | 2026-07-08 12:28 |
| inside | 10.20.10.74 | high | outside | INTERNET (rolled up) | 8801 | udp | 122 | 3703875713 | 2026-05-25 08:57 | 2026-07-08 15:42 |
| inside | 10.20.10.89 | high | outside | INTERNET (rolled up) | 443 | udp | 4898 | 734585631 | 2026-05-25 06:26 | 2026-07-08 07:05 |
| inside | 10.20.30.25 | high | outside | 192.0.2.200 | 18512 | udp | 192 | 385815178 | 2026-05-25 06:35 | 2026-07-08 15:09 |
| inside | 10.20.10.172 | high | outside | INTERNET (rolled up) | 443 | udp | 9499 | 1607262332 | 2026-05-25 18:30 | 2026-07-08 14:12 |
| inside | 10.20.10.128 | high | outside | INTERNET (rolled up) | 80 | tcp | 133 | 3909940 | 2026-05-25 18:17 | 2026-07-08 14:19 |
| inside | 10.20.10.79 | high | outside | INTERNET (rolled up) | 443 | tcp | 24005 | 4306106842 | 2026-05-25 16:58 | 2026-07-08 14:04 |

… (845 more rows in the original file)
