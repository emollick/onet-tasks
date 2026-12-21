# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CaddoVoice\_trunk-service-sheet\_CVN-88214.pdf

[Open the file](inputs/CaddoVoice_trunk-service-sheet_CVN-88214.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Caddo Voice Networks
Caddo Voice Networks  |  SIP trunk service sheet  |  CVN-88214 rev C  |  12 January 2026
Page 1
Customer: White Rock Medical Exchange, Inc.    Account: CVN-88214    Provisioning: Ebony Vandenberg,
evandenberg@caddovoice.com
1. Trunk group
Trunk group
WRMX-DAL-01
Call paths
64 concurrent, inbound and outbound combined. Call 65 receives 503.
Codec
G.711 mu-law only, 20 ms packets. No transcoding. G.729 and Opus offers are rejected with 488.
DTMF
RFC 2833, payload type 101
Fax
G.711 pass-through
Numbers
412 DIDs (list held separately)
Transport
UDP port 5060. No TLS or SRTP on this product.
2. Our addresses
Function
Address
Ports
Signaling, both active
198.51.100.132 and 198.51.100.133
UDP 5060
Media
198.51.100.136/29
UDP 16384 to 32767 (our side)
3. Your addresses
We identify you by source IP address. There is no registration and no password. A request from any address not
on the trunk group gets 403. A trunk group holds up to three addresses in priority order.
Priority
Now in service
On order CVN-88214-C (entered 12 Jan, not scheduled)
1
203.0.113.179 (Elmwood)
203.0.113.66
2
none
192.0.2.131
3
none
none
Our SBC sends OPTIONS to the address in use every 30 seconds. Three misses in a row and it moves new calls
to the next address in the list. It probes the lower addresses only while the higher one is out. It moves back after
three good replies from the higher address. Calls in progress are not moved between addresses in either
direction; they are lost if their address stops carrying audio.
We reply to the IP address and port we received from, for both signaling and audio, and ignore private addresses
in SDP. Please turn off any SIP ALG, SIP helper or SIP inspection in your router. It is the most common cause of
one-way audio we see.
4. Changing addresses
Address changes are loaded Tuesday, Wednesday or Thursday between 00:00 and 05:00 Central. We need three
full business days between your written confirmation and the night of the change, plus the name and mobile
number of whoever will place test calls. Send it to provisioning, quoting the order number. An order can be
amended, at no charge, up to the confirmation deadline.
5. Audio quality
Our target is a one-way delay under 150 ms, jitter under 30 ms and loss under 1 percent on your access. We mark
audio DSCP EF and signaling CS3. We do not control how your internet providers treat those marks.

--- page 2 of 2 ---
Caddo Voice Networks
Caddo Voice Networks  |  SIP trunk service sheet  |  CVN-88214 rev C  |  12 January 2026
Page 2
6. Contacts
Provisioning: weekdays 08:00 to 17:00, 972-555-0163. Support: any hour, 972-555-0170, option 2. Have a call
example no more than 24 hours old.
```

## CedarElm\_VPN-form\_CHG0091827.docx

[Open the file](inputs/CedarElm_VPN-form_CHG0091827.docx) · Word document, 38 KB

#### Cedar Elm Regional Health

**Third-Party VPN Connection Form (ISD-114, rev. 2025-06)**

##### A. Request

| **Change number**            | CHG0091827                                                                         |
|------------------------------|------------------------------------------------------------------------------------|
| **Type**                     | Replace existing tunnel (vendor changing internet provider)                        |
| **Vendor**                   | White Rock Medical Exchange, Inc. (after-hours answering and on-call dispatch)     |
| **Vendor technical contact** | Zachary Sorensen, zsorensen@wrmx-dallas.com                                        |
| **Cedar Elm contact**        | Leilani Guzman, Third-Party Connectivity, lguzman@cedarelmhealth.org, 469-555-0121 |
| **Submitted / approved**     | 18 Dec 2025 / 9 Jan 2026                                                           |

##### B. Tunnel settings

| **Setting**    | **Cedar Elm**                                         | **Vendor**             |
|----------------|-------------------------------------------------------|------------------------|
| Peer address   | 203.0.113.200                                         | 203.0.113.65           |
| Secondary peer | not offered                                           | none requested         |
| IKE identity   | address (same as peer)                                | address (same as peer) |
| IKE version    | IKEv2 only                                            | IKEv2 only             |
| IKE proposal   | AES-CBC-256, SHA-256 (PRF and integrity), DH group 14 | same                   |
| IKE lifetime   | 86,400 seconds                                        | same                   |
| ESP proposal   | AES-CBC-256, HMAC-SHA-256, tunnel mode                | same                   |
| PFS            | group 14                                              | same                   |
| IPsec lifetime | 28,800 seconds, volume rekey off                      | same                   |
| Authentication | pre-shared key, read over the phone on the night      | same                   |

##### C. Addresses allowed through the tunnel

Cedar Elm uses 10.20.0.0/16 internally (imaging and facilities). The existing tunnel was approved before that range was brought into service. From this change, the vendor appears on our side only at the addresses assigned below.

| **Pair** | **Cedar Elm host** | **Vendor host (as seen by us)** | **Vendor role**         |
|----------|--------------------|---------------------------------|-------------------------|
| 1        | 10.140.22.15       | 10.212.44.17                    | Primary message gateway |
| 2        | 10.140.22.16       | 10.212.44.17                    | Primary message gateway |
| 3        | 10.140.22.15       | 10.212.44.18                    | Standby message gateway |
| 4        | 10.140.22.16       | 10.212.44.18                    | Standby message gateway |

Traffic selectors must match these four host pairs exactly. Our firewall rejects wider ranges and any-to-any proposals.

##### D. Application traffic

| **Flow**                             | **From**  | **To**    | **Port**  |
|--------------------------------------|-----------|-----------|-----------|
| ADT and on-call roster messages      | Cedar Elm | Vendor    | TCP 6661  |
| Acknowledgements and dispatch status | Vendor    | Cedar Elm | TCP 6662  |
| Ping for testing                     | Either    | Either    | ICMP echo |

Messages contain protected health information. Our interface engines hold undelivered messages for 72 hours and send them in order when the connection returns.

##### E. Scheduling

CHG0091827 is approved for Wednesday 28 January 2026, 02:00 to 04:00 Central. Leilani Guzman will be on the conference bridge for the whole window. The old peer (203.0.113.178) is removed at the start. If the vendor calls for it inside the window, the old peer and settings will be restored. After 04:00 restoring them needs a new form.

Third-party VPN changes are made only in scheduled Wednesday windows. The next are 11 February and 25 February 2026, same hours. A new or amended form needs ten business days. This includes requests for a secondary peer.

## DAL-R1\_2911\_running-config\_2026-01-12.txt

[Open the file](inputs/DAL-R1_2911_running-config_2026-01-12.txt) · text, 9 KB

```
DAL-R1#terminal length 0
DAL-R1#show running-config
Building configuration...

Current configuration : 11874 bytes
!
! Last configuration change at 21:14:07 CST Tue Oct 14 2025 by zsorensen
! NVRAM config last updated at 21:15:52 CST Tue Oct 14 2025 by zsorensen
!
version 15.7
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
no service password-encryption
!
hostname DAL-R1
!
boot-start-marker
boot system flash0:c2900-universalk9-mz.SPA.157-3.M4b.bin
boot-end-marker
!
logging buffered 64000
enable secret 5 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
ip dhcp excluded-address 10.20.10.1 10.20.10.99
ip dhcp excluded-address 10.20.10.200 10.20.10.254
ip dhcp excluded-address 10.20.20.1 10.20.20.49
ip dhcp excluded-address 10.20.50.1 10.20.50.19
!
ip dhcp pool OPS
 network 10.20.10.0 255.255.255.0
 default-router 10.20.10.1
 dns-server 10.20.10.5 8.8.8.8
 domain-name wrmx.local
 lease 3
!
ip dhcp pool OPS-LABELPRN
 host 10.20.10.61 255.255.255.0
 client-identifier 0100.26ab.4f19.c2
 client-name lbl-prn-01
!
ip dhcp pool VOICE
 network 10.20.20.0 255.255.255.0
 default-router 10.20.20.1
 dns-server 10.20.10.5
 option 42 ip 10.20.20.1
 option 66 ascii "http://10.20.20.10/prov"
 lease 8
!
ip dhcp pool GUEST
 network 10.20.50.0 255.255.255.0
 default-router 10.20.50.1
 dns-server 8.8.8.8 1.1.1.1
 lease 0 4
!
ip domain name wrmx.local
ip name-server 10.20.10.5
ip inspect name FWOUT tcp
ip inspect name FWOUT udp
ip inspect name FWOUT icmp
ip inspect name FWOUT ftp
ip cef
no ipv6 cef
!
license udi pid CISCO2911/K9 sn FTX1614AKR2
license boot module c2900 technology-package securityk9
!
username zsorensen privilege 15 secret 5 <removed>
username mspadmin privilege 15 password 0 <removed>
!
ip ssh version 2
!
class-map match-any VOICE-RTP
 match ip dscp ef
class-map match-any VOICE-SIG
 match ip dscp cs3
 match ip dscp af31
!
policy-map WAN-CHILD
 class VOICE-RTP
  priority percent 33
 class VOICE-SIG
  bandwidth percent 5
 class class-default
  fair-queue
policy-map WAN-OUT
 class class-default
  shape average 19000000
  service-policy WAN-CHILD
!
crypto isakmp policy 10
 encr 3des
 hash md5
 authentication pre-share
 group 2
crypto isakmp policy 20
 encr aes 256
 authentication pre-share
 group 5
crypto isakmp key <removed> address 203.0.113.200
crypto isakmp key <removed> address 192.0.2.201
crypto isakmp key <removed> address 192.0.2.66
!
crypto ipsec transform-set TS-3DES esp-3des esp-md5-hmac
 mode tunnel
crypto ipsec transform-set TS-AES esp-aes 256 esp-sha-hmac
 mode tunnel
!
crypto map OUTMAP 10 ipsec-isakmp
 description CEDAR ELM ADT FEED
 set peer 203.0.113.200
 set transform-set TS-3DES
 match address VPN-CEDARELM
crypto map OUTMAP 20 ipsec-isakmp
 description LAKEWOOD WOMENS CLINIC
 set peer 192.0.2.201
 set transform-set TS-3DES
 match address VPN-LAKEWOOD
crypto map OUTMAP 30 ipsec-isakmp
 description RICHARDSON
 set peer 192.0.2.66
 set transform-set TS-AES
 match address VPN-RCH
!
interface Embedded-Service-Engine0/0
 no ip address
 shutdown
!
interface GigabitEthernet0/0
 description TRUNK TO DAL-SW1 Gi1/0/48
 no ip address
 duplex auto
 speed auto
!
interface GigabitEthernet0/0.10
 description OPS
 encapsulation dot1Q 10
 ip address 10.20.10.1 255.255.255.0
 ip nat inside
 ip inspect FWOUT in
 ip virtual-reassembly in
!
interface GigabitEthernet0/0.20
 description VOICE
 encapsulation dot1Q 20
 ip address 10.20.20.1 255.255.255.0
 ip nat inside
 ip virtual-reassembly in
!
interface GigabitEthernet0/0.30
 description SERVERS
 encapsulation dot1Q 30
 ip address 10.20.30.1 255.255.255.0
 ip nat inside
 ip inspect FWOUT in
 ip virtual-reassembly in
!
interface GigabitEthernet0/0.40
 description CAMERAS
 encapsulation dot1Q 40
 ip address 10.20.40.1 255.255.255.0
 ip access-group CAMERAS-IN in
 ip nat inside
 ip inspect FWOUT in
 ip virtual-reassembly in
!
interface GigabitEthernet0/0.50
 description GUEST WIFI
 encapsulation dot1Q 50
 ip address 10.20.50.1 255.255.255.0
 ip access-group GUEST-IN in
 ip nat inside
 ip inspect FWOUT in
 ip virtual-reassembly in
!
interface GigabitEthernet0/0.99
 description MGMT
 encapsulation dot1Q 99 native
 ip address 10.20.99.1 255.255.255.0
 ip nat inside
 ip inspect FWOUT in
!
interface GigabitEthernet0/1
 description ELMWOOD TELECOM EOC 20M CKT 41/LXFS/008817
 ip address 203.0.113.178 255.255.255.248
 ip access-group OUTSIDE-IN in
 no ip redirects
 no ip proxy-arp
 ip nat outside
 ip virtual-reassembly in
 duplex auto
 speed auto
 crypto map OUTMAP
 service-policy output WAN-OUT
!
interface GigabitEthernet0/2
 no ip address
 shutdown
 duplex auto
 speed auto
!
ip forward-protocol nd
!
ip http server
no ip http secure-server
!
no ip nat service sip tcp port 5060
no ip nat service sip udp port 5060
ip nat inside source list NAT-OUT interface GigabitEthernet0/1 overload
ip nat inside source static 10.20.20.10 203.0.113.179
ip nat inside source static tcp 10.20.30.20 443 203.0.113.180 443 extendable
ip nat inside source static tcp 10.20.10.77 3389 203.0.113.178 13389 extendable
ip route 0.0.0.0 0.0.0.0 203.0.113.177
ip route 10.20.80.0 255.255.255.0 10.20.10.9 name PAGING-TERMINAL
ip route 10.44.0.0 255.255.0.0 203.0.113.177
!
ip access-list extended CAMERAS-IN
 permit ip host 10.20.40.10 any
 permit udp any host 10.20.40.1 eq ntp
 deny   ip any any
ip access-list extended GUEST-IN
 permit udp any any eq bootps
 deny   ip any 10.0.0.0 0.255.255.255
 deny   ip any 172.16.0.0 0.15.255.255
 deny   ip any 192.168.0.0 0.0.255.255
 permit ip any any
ip access-list extended NAT-OUT
 deny   ip host 10.20.30.12 10.140.22.0 0.0.0.255
 deny   ip host 10.20.30.13 10.140.22.0 0.0.0.255
 deny   ip 10.20.10.0 0.0.0.255 10.44.0.0 0.0.255.255
 deny   ip 10.20.0.0 0.0.255.255 10.20.60.0 0.0.0.255
 permit ip 10.20.10.0 0.0.0.255 any
 permit ip 10.20.20.0 0.0.0.255 any
 permit ip 10.20.30.0 0.0.0.255 any
 permit ip 10.20.40.0 0.0.0.255 any
 permit ip 10.20.50.0 0.0.0.255 any
 permit ip 10.20.80.0 0.0.0.255 any
 permit ip 10.20.99.0 0.0.0.255 any
ip access-list extended OUTSIDE-IN
 permit esp any host 203.0.113.178
 permit udp any host 203.0.113.178 eq isakmp
 permit udp any host 203.0.113.178 eq non500-isakmp
 permit udp 198.51.100.132 0.0.0.1 host 203.0.113.179 eq 5060
 permit udp 198.51.100.136 0.0.0.7 host 203.0.113.179 range 10000 20000
 permit tcp any host 203.0.113.180 eq 443
 remark -- Tri-County Systems remote support, added 3/2019 per mspadmin
 permit tcp any host 203.0.113.178 eq 13389
 permit udp any eq ntp host 203.0.113.178
 permit icmp any any echo
 permit icmp any any echo-reply
 permit icmp any any unreachable
 permit icmp any any time-exceeded
 deny   ip any any log
ip access-list extended VPN-CEDARELM
 permit ip host 10.20.30.12 host 10.140.22.15
 permit ip host 10.20.30.12 host 10.140.22.16
 permit ip host 10.20.30.13 host 10.140.22.15
 permit ip host 10.20.30.13 host 10.140.22.16
ip access-list extended VPN-LAKEWOOD
 permit ip 10.20.10.0 0.0.0.255 10.44.0.0 0.0.255.255
ip access-list extended VPN-RCH
 permit ip 10.20.0.0 0.0.255.255 10.20.60.0 0.0.0.255
!
ip sla 1
 icmp-echo 8.8.8.8 source-interface GigabitEthernet0/1
 frequency 60
ip sla schedule 1 life forever start-time now
logging trap notifications
logging host 10.20.10.6
access-list 10 remark SNMP + SSH SOURCES
access-list 10 permit 10.20.10.6
access-list 10 permit 10.20.99.0 0.0.0.255
access-list 10 permit 10.20.10.40
!
snmp-server community public RO
snmp-server community wrmxmon RO 10
snmp-server location 10120 Garland Rd Ste 210 comms closet
snmp-server contact Z Sorensen x411
!
banner login ^C
White Rock Medical Exchange - authorized use only
^C
!
line con 0
 logging synchronous
line aux 0
line 2
 no activation-character
 no exec
 transport preferred none
 stopbits 1
line vty 0 4
 access-class 10 in
 transport input telnet ssh
line vty 5 15
 access-class 10 in
 transport input ssh
!
scheduler allocate 20000 1000
ntp server 0.pool.ntp.org
ntp server 1.pool.ntp.org
!
end

DAL-R1#show ip sla statistics
IPSLAs Latest Operation Statistics

IPSLA operation id: 1
        Latest RTT: 14 milliseconds
Latest operation start time: 16:21:08 CST Mon Jan 12 2026
Latest operation return code: OK
Number of successes: 59
Number of failures: 0
Operation time to live: Forever

DAL-R1#show crypto session brief
Status: A- Active, U - Up, D - Down, I - Idle, S - Standby, N - Negotiating
        K - No IKE
ivrf = (none)
           Peer      I/F          Username        Group/Phase1_id          Uptime Status
  203.0.113.200      Gi0/1                           203.0.113.200         06:12:44    UA
     192.0.2.66      Gi0/1                              192.0.2.66         11:40:09    UA
    192.0.2.201      Gi0/1                                                             D

DAL-R1#exit
```

## DAL-SW1\_2960X\_show-run\_2026-01-12.txt

[Open the file](inputs/DAL-SW1_2960X_show-run_2026-01-12.txt) · text, 18 KB

```
DAL-SW1#show version | include Model|Version|uptime
Cisco IOS Software, C2960X Software (C2960X-UNIVERSALK9-M), Version 15.2(7)E7, RELEASE SOFTWARE (fc2)
DAL-SW1 uptime is 1 year, 14 weeks, 3 days, 6 hours, 12 minutes
Model number                    : WS-C2960X-48FPS-L

DAL-SW1#show running-config
Building configuration...

Current configuration : 18233 bytes
!
version 15.2
no service pad
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
service password-encryption
!
hostname DAL-SW1
!
enable secret 5 <removed>
!
username zsorensen privilege 15 secret 5 <removed>
aaa new-model
aaa authentication login default local
!
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision ws-c2960x-48fps-l
!
ip domain-name wrmx.local
vtp mode transparent
!
mls qos map cos-dscp 0 8 16 24 32 46 48 56
mls qos srr-queue output cos-map queue 1 threshold 3 4 5
mls qos srr-queue output cos-map queue 2 threshold 1 2
mls qos srr-queue output cos-map queue 2 threshold 2 3
mls qos srr-queue output cos-map queue 2 threshold 3 6 7
mls qos srr-queue output cos-map queue 3 threshold 3 0
mls qos srr-queue output cos-map queue 4 threshold 3 1
mls qos srr-queue output dscp-map queue 1 threshold 3 32 33 40 41 42 43 44 45
mls qos srr-queue output dscp-map queue 1 threshold 3 46 47
mls qos srr-queue output dscp-map queue 2 threshold 1 16 17 18 19 20 21 22 23
mls qos srr-queue output dscp-map queue 2 threshold 1 26 27 28 29 30 31 34 35
mls qos srr-queue output dscp-map queue 2 threshold 2 24
mls qos srr-queue output dscp-map queue 3 threshold 3 0 1 2 3 4 5 6 7
mls qos queue-set output 1 threshold 1 138 138 92 138
mls qos queue-set output 1 threshold 2 138 138 92 400
mls qos queue-set output 1 buffers 10 10 26 54
mls qos
!
spanning-tree mode rapid-pvst
spanning-tree portfast bpduguard default
spanning-tree extend system-id
spanning-tree vlan 10,20,30,40,50,99 priority 4096
!
vlan 10
 name OPS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name CAMERAS
vlan 50
 name GUEST
vlan 99
 name MGMT
vlan 999
 name PARKED
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description DC1 10.20.10.5
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description MON01 10.20.10.6
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description PBX 10.20.20.10
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description MSG-GW1
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description MSG-GW2
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description PORTAL
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description REC01
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description NVR
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description ALARM COMMUNICATOR
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description PAGING TERMINAL RTR 10.20.10.9
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description AP-FLOOR
 switchport trunk allowed vlan 10,50,99
 switchport trunk native vlan 99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/12
 description AP-OFFICE
 switchport trunk allowed vlan 10,50,99
 switchport trunk native vlan 99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/13
 description POS-01
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description POS-02
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description POS-03
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description POS-04
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description POS-05
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description POS-06
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description POS-07
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description POS-08
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description POS-09
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description POS-10
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description POS-11
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description POS-12
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description POS-13
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description POS-14
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description POS-15
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description POS-16
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description POS-17
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description POS-18
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description POS-19
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description POS-20
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description POS-21
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description POS-22
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description POS-23
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description POS-24
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/37
 description POS-25
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/38
 description POS-26
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/39
 description OFFICE JKING
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/40
 description OFFICE PPERRY
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/41
 description OFFICE VOKAFOR
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/42
 description OFFICE ZSORENSEN
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 srr-queue bandwidth share 1 30 35 5
 priority-queue out
 mls qos trust device cisco-phone
 mls qos trust cos
 auto qos voip cisco-phone
 spanning-tree portfast
!
interface GigabitEthernet1/0/43
 description LBL-PRN-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/44
 description CAMERA POE SWITCH
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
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
 description RESERVED - NEW ROUTER (patched to C1121 Gi0/1/0, ZS 1/13)
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description TRUNK TO DAL-R1 2911 Gi0/0
 switchport trunk allowed vlan 10,20,30,40,50,99
 switchport trunk native vlan 99
 switchport mode trunk
 switchport nonegotiate
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/49
 shutdown
!
interface GigabitEthernet1/0/50
 shutdown
!
interface GigabitEthernet1/0/51
 shutdown
!
interface GigabitEthernet1/0/52
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.20.99.2 255.255.255.0
!
ip default-gateway 10.20.99.1
no ip http server
no ip http secure-server
!
logging host 10.20.10.6
access-list 10 permit 10.20.10.6
access-list 10 permit 10.20.10.40
access-list 10 permit 10.20.99.0 0.0.0.255
snmp-server community wrmxmon RO 10
!
line con 0
line vty 0 4
 access-class 10 in
 transport input ssh
line vty 5 15
 transport input none
!
ntp server 10.20.99.1
end

DAL-SW1#show interfaces status
Port      Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1   DC1 10.20.10.5     connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/2   MON01 10.20.10.6   connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/3   PBX 10.20.20.10    connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4   MSG-GW1            connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/5   MSG-GW2            connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/6   PORTAL             connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/7   REC01              connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/8   NVR                connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/9   ALARM COMMUNICATOR connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/10  PAGING TERMINAL RT connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/11  AP-FLOOR           connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/12  AP-OFFICE          connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/13  POS-01             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/14  POS-02             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/15  POS-03             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/16  POS-04             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/17  POS-05             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/18  POS-06             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/19  POS-07             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/20  POS-08             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/21  POS-09             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/22  POS-10             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/23  POS-11             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/24  POS-12             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/25  POS-13             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/26  POS-14             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/27  POS-15             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/28  POS-16             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/29  POS-17             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/30  POS-18             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/31  POS-19             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/32  POS-20             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/33  POS-21             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/34  POS-22             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/35  POS-23             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/36  POS-24             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/37  POS-25             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/38  POS-26             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/39  OFFICE JKING       connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/40  OFFICE PPERRY      connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/41  OFFICE VOKAFOR     connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/42  OFFICE ZSORENSEN   connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/43  LBL-PRN-01         connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/44  CAMERA POE SWITCH  connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/45  SPARE              disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/46  SPARE              disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47  RESERVED - NEW ROU disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48  TRUNK TO DAL-R1 29 connected    trunk      a-full a-1000 10/100/1000BaseTX

DAL-SW1#show cdp neighbors
Capability Codes: R - Router, T - Trans Bridge, B - Source Route Bridge
                  S - Switch, H - Host, I - IGMP, r - Repeater, P - Phone,
                  D - Remote, C - CVTA, M - Two-port Mac Relay

Device ID        Local Intrfce     Holdtme    Capability  Platform  Port ID
DAL-R1.wrmx.local
                 Gig 1/0/48        141             R S I  CISCO2911 Gig 0/0

Total cdp entries displayed : 1
DAL-SW1#
```

## RCH-R1\_1921\_running-config\_2026-01-12.txt

[Open the file](inputs/RCH-R1_1921_running-config_2026-01-12.txt) · text, 3 KB

```
RCH-R1#show running-config
Building configuration...

Current configuration : 4022 bytes
!
! Last configuration change at 10:02:31 CST Thu Mar 7 2024 by zsorensen
!
version 15.7
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
no service password-encryption
!
hostname RCH-R1
!
enable secret 5 <removed>
!
aaa new-model
aaa authentication login default local
aaa authorization exec default local
!
clock timezone CST -6 0
clock summer-time CDT recurring
!
ip dhcp excluded-address 10.20.60.1 10.20.60.49
ip dhcp pool RCH-LAN
 network 10.20.60.0 255.255.255.0
 default-router 10.20.60.1
 dns-server 10.20.10.5 8.8.8.8
 domain-name wrmx.local
 option 42 ip 10.20.60.1
 option 66 ascii "http://10.20.20.10/prov"
 lease 3
!
ip domain name wrmx.local
ip inspect name FWOUT tcp
ip inspect name FWOUT udp
ip inspect name FWOUT icmp
ip cef
!
license udi pid CISCO1921/K9 sn FGL171620QX
!
username zsorensen privilege 15 secret 5 <removed>
!
ip ssh version 2
!
crypto isakmp policy 20
 encr aes 256
 authentication pre-share
 group 5
crypto isakmp key <removed> address 203.0.113.178
crypto ipsec transform-set TS-AES esp-aes 256 esp-sha-hmac
 mode tunnel
crypto map OUTMAP 10 ipsec-isakmp
 set peer 203.0.113.178
 set transform-set TS-AES
 match address VPN-DAL
!
interface GigabitEthernet0/0
 description RCH LAN - NETGEAR GS316PP (unmanaged)
 ip address 10.20.60.1 255.255.255.0
 ip nat inside
 ip inspect FWOUT in
 ip virtual-reassembly in
 ip tcp adjust-mss 1360
 duplex auto
 speed auto
!
interface GigabitEthernet0/1
 description ELMWOOD TELECOM DSL VIA BRIDGED MODEM
 ip address 192.0.2.66 255.255.255.252
 ip access-group OUTSIDE-IN in
 ip nat outside
 ip virtual-reassembly in
 duplex auto
 speed auto
 crypto map OUTMAP
!
ip forward-protocol nd
no ip http server
no ip http secure-server
!
ip nat inside source list NAT-OUT interface GigabitEthernet0/1 overload
ip route 0.0.0.0 0.0.0.0 192.0.2.65
!
ip access-list extended NAT-OUT
 deny   ip 10.20.60.0 0.0.0.255 10.20.0.0 0.0.255.255
 permit ip 10.20.60.0 0.0.0.255 any
ip access-list extended OUTSIDE-IN
 permit esp host 203.0.113.178 any
 permit udp host 203.0.113.178 any eq isakmp
 permit udp any eq ntp any
 permit icmp any any echo-reply
 permit icmp any any unreachable
 permit icmp any any time-exceeded
 deny   ip any any
ip access-list extended VPN-DAL
 permit ip 10.20.60.0 0.0.0.255 10.20.0.0 0.0.255.255
!
access-list 10 permit 10.20.10.6
access-list 10 permit 10.20.10.40
access-list 10 permit 10.20.99.0 0.0.0.255
access-list 10 permit 10.20.60.0 0.0.0.255
snmp-server community wrmxmon RO 10
snmp-server location 1701 N Greenville Ave Ste 118 Richardson
!
line con 0
line vty 0 4
 access-class 10 in
 transport input ssh
!
ntp server 0.pool.ntp.org
!
end

RCH-R1#
```

## TrinityLoop\_turn-up-letter\_TLF-D-20418.pdf

[Open the file](inputs/TrinityLoop_turn-up-letter_TLF-D-20418.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Trinity Loop Fiber
Trinity Loop Fiber, LLC  |  Service Delivery  |  TLF-D-20418  |  14 January 2026
Page 1
14 January 2026
Zachary Sorensen
White Rock Medical Exchange, Inc.
10120 Garland Road, Suite 210, Dallas, TX 75218
Dedicated Internet Access: service acceptance and IP assignment
Zachary, your circuit was tested end to end this morning and is in service. Billing starts today. Keep this letter; the
details below are what our NOC will ask for when you call.
1. Service
Circuit ID
TLF-D-20418 (NID serial ADV-7730-116502)
Service
Dedicated Internet Access, 50 Mbps down / 50 Mbps up
Handoff
NID port 1, 1000BASE-T RJ-45, auto-negotiation on at both ends
Frame format
802.1Q tagged, VLAN 2117. Untagged frames are discarded.
MTU
1500 bytes at the IP layer
Acceptance test
49.6 / 49.7 Mbps, 0.00% loss over 30 min, 3.1 ms to our Infomart router. Run 14 Jan, 09:20 to
09:50, K. Dorsett, from a test set on NID port 1 using 203.0.113.70.
2. Addressing
Interconnect
198.51.100.36/30. Ours is 198.51.100.37, yours is 198.51.100.38.
Customer block
203.0.113.64/29, routed to 198.51.100.38. All eight addresses are yours to use as you see fit.
Resolvers
198.51.100.10 and 198.51.100.11
BGP
Not ordered
The interconnect exists to carry packets between your equipment and ours. It is numbered from infrastructure
space that we do not announce to other networks. The customer block is announced as part of 203.0.113.0/25
from AS 64511.
3. Rate enforcement
The committed rate is enforced by a policer in each direction, counted on the whole Ethernet frame including the
tag and FCS. Burst allowance is 312 KB. Frames over the rate are dropped, not queued. Markings are carried
transparently but all traffic is handled as a single class on our network.
4. Source address filtering
We follow BCP 38. Packets arriving from your port with a source address outside 203.0.113.64/29 or
198.51.100.36/30 are discarded at the access router. This is not adjustable. Please check your own equipment
before opening a ticket for one-way traffic.
5. Port behaviour
The NID is powered at your premises and holds the customer port up whatever the condition of the fiber or the
network behind it. Link loss forwarding is not available on this product.
6. Maintenance and faults
Planned work takes place between 00:00 and 06:00 Central on Sundays, with five days' notice by email to the
technical contact. One notice is currently open for your serving area: MW-2026-0119, Sunday 25 January, 00:00
to 06:00, splice work at White Rock Trail, expected interruption up to 90 minutes.

--- page 2 of 2 ---
Trinity Loop Fiber
Trinity Loop Fiber, LLC  |  Service Delivery  |  TLF-D-20418  |  14 January 2026
Page 2
To report a fault, call the NOC on 214-555-0148 at any hour and quote the circuit ID. Target response is 30
minutes and target repair is four hours. The technical contact on file is zsorensen@wrmx-dallas.com. After-hours
contact is the operator floor, 214-555-0100.
Tyrone Powell
Service Delivery Coordinator
tpowell@trinityloopfiber.com
```

## WRMX\_network-inventory.xlsx

[Open the file](inputs/WRMX_network-inventory.xlsx) · Excel workbook, 44 KB

**Sheet: Sites and VLANs**

| Site | VLAN | Name | Subnet | Gateway | DHCP range | Notes |
|---|---|---|---|---|---|---|
| Dallas | 10 | OPS | 10.20.10.0/24 | 10.20.10.1 | .100-.199 | 26 operator positions, offices |
| Dallas | 20 | VOICE | 10.20.20.0/24 | 10.20.20.1 | .50-.254 | PBX and desk phones. Phones take time from the gateway. |
| Dallas | 30 | SERVERS | 10.20.30.0/24 | 10.20.30.1 | none |   |
| Dallas | 40 | CAMERAS | 10.20.40.0/24 | 10.20.40.1 | none | Only the NVR should reach anything outside the VLAN |
| Dallas | 50 | GUEST | 10.20.50.0/24 | 10.20.50.1 | .20-.254 | Lobby and break room Wi-Fi. Internet only, nothing internal. |
| Dallas | 99 | MGMT | 10.20.99.0/24 | 10.20.99.1 | none | Switch .2, AP-FLOOR .11, AP-OFFICE .12 |
| Dallas |   | PAGING | 10.20.80.0/24 | via 10.20.10.9 | none | Behind the paging terminal router (vendor managed) |
| Richardson | none | RCH-LAN | 10.20.60.0/24 | 10.20.60.1 | .50-.254 | 8 positions, flat network, Netgear unmanaged PoE. Staffed 07:00-22:00. |

**Sheet: Hosts**

| Address | Name | What it is | DNS it uses | Notes |
|---|---|---|---|---|
| 10.20.10.5 | DC1 | Windows server: AD, DNS | forwards to 8.8.8.8, then 1.1.1.1 | DNS for everyone except guests and cameras |
| 10.20.10.6 | MON01 | Monitoring and syslog | DC1 |   |
| 10.20.10.9 | PAGE-RTR | Paging terminal router | vendor | TAP and SNPP pages for 61 physician groups. In daily use. Goes out through our router. |
| 10.20.10.40 | ZS-PC | Zachary workstation | DC1 | Admin access to network gear |
| 10.20.10.61 | LBL-PRN-01 | Label printer | DHCP reservation | MAC 00:26:ab:4f:19:c2 |
| 10.20.10.77 | TCS-JUMP | Tri-County Systems jump PC |   | Vendor contract ended. Powered off Aug 2023, disk wiped. |
| 10.20.20.10 | PBX | Phone system (Dallas and Richardson) | 1.1.1.1 | See PBX sheet |
| 10.20.30.12 | MSG-GW1 | Message gateway, primary | DC1 | Hospital interface. Also sends email, secure text and fax out to the internet all day. |
| 10.20.30.13 | MSG-GW2 | Message gateway, standby | DC1 | Same job when GW1 is down. Pulls its updates from the internet. |
| 10.20.30.20 | PORTAL | On-call portal for client practices | DC1 | https://oncall.wrmx-dallas.com, TCP 443 from anywhere |
| 10.20.30.25 | REC01 | Call recording and archive | DC1 |   |
| 10.20.30.40 | ALARM | Fire and burglar alarm communicator | none | Outbound TCP 7700 to the alarm company. Must not be blocked. |
| 10.20.40.10 | NVR | Camera recorder, 14 cameras | 8.8.4.4 |   |

**Sheet: PBX**

| Item | Setting |
|---|---|
| System | Amtek Horizon 5.2 server, on site at Garland Road |
| Trunks | Caddo Voice WRMX-DAL-01, SIP over UDP, one fixed socket: 10.20.20.10 port 5060 |
| Keepalive | PBX sends OPTIONS to 198.51.100.132 and .133 every 20 seconds, always, from port 5060 |
| Second Caddo address | Nothing to change on the PBX. It does not know or care which public address it leaves from. |
| Audio ports | UDP 10000-20000 |
| Audio path | All audio goes through the PBX. There is no direct phone-to-phone or phone-to-trunk audio, Richardson included. |
| Patching | When an operator patches a caller to a physician, the second leg goes back out on the same trunk group |
| Marking | PBX and phones mark audio EF (46) and signaling CS3 (24) |
| Call limit | Can be set per trunk group. Not set today. |
| Phones | Yealink T54W, 26 Dallas + 4 offices + 8 Richardson. Firmware 96.86. Setup from http://10.20.20.10/prov |
| Phone registration | Every 300 seconds to 10.20.20.10 |
| Hourly peaks | Exported by the PBX (pbx\_hourly\_peaks csv). peak\_trunk\_legs is the highest number of Caddo call paths in use at once in that hour. |

**Sheet: What uses the internet**

| Source | What | Upload, typical | When | Who cares / notes |
|---|---|---|---|---|
| 10.20.20.10 | Calls | see PBX | 24x7 | Everyone. This is the business. |
| 10.20.10.0/24 | Scheduling and scripting web app (operators) | 1.2 Mbps at the busiest | 24x7 | Arjun. Operators cannot look up who is on call without it. |
| 10.20.30.12 | Secure text, email, fax, paging handoff | 0.2 Mbps | 24x7 | Peggy |
| 10.20.30.20 | On-call portal | 0.3 Mbps | mostly 07:00-21:00 | Peggy, client practices |
| 10.20.80.0/24 | Paging terminal | under 0.1 Mbps | 24x7 | Arjun |
| 10.20.30.40 | Alarm communicator | tiny | 24x7 | Fire code |
| 10.20.30.25 | Recording archive to cloud | 3 Mbps | most of the day | Contracts say off site within 24 hours. Holds 5 days locally. |
| 10.20.40.10 | Camera footage to cloud | 4.2 Mbps | constant | Landlord insurance. NVR keeps 30 days on its own disk. |
| 10.20.50.0/24 | Guest Wi-Fi | has hit 6 Mbps | break times | Nobody, officially |
| 10.20.10.0/24 | Office web and email, Windows updates | bursts to whatever is free | office hours |   |

**Sheet: Circuits and VPNs**

| Item | Reference | Status | Notes |
|---|---|---|---|
| Trinity Loop fiber, Dallas | TLF-D-20418 | In service 14 Jan 2026, nothing on it yet | Becomes the main line |
| Metrocrest cable, Dallas | 8260 14 0093317 | In service 15 Dec 2025, nothing on it but the speed test laptop (.134) | Becomes the backup |
| Elmwood EoC, Dallas | 41/LXFS/008817 | Carrying everything today | Disconnect ordered for 31 Jan 2026 |
| Elmwood DSL, Richardson | 972-555-0139 | Carrying Richardson today | Disconnect ordered for 31 Jan 2026 |
| Building internet, Richardson | Suite 118 jack A | Live 12 Jan 2026 | No backup line at Richardson and none planned |
| VPN: Cedar Elm Regional Health | CHG0091827 | In use | Being rebuilt, see their form |
| VPN: Lakewood Women's Clinic |   | Client left 30 Jun 2024 |   |
| VPN: Richardson |   | In use |   |

**Sheet: Public DNS**

| Name | Type | Value | TTL (s) | Notes |
|---|---|---|---|---|
| wrmx-dallas.com | MX | wrmxdallas-com.mail.protection.outlook.com | 3600 |   |
| wrmx-dallas.com | TXT | v=spf1 include:spf.protection.outlook.com ip4:203.0.113.178 -all | 3600 | MSG-GW1 sends client message emails direct |
| oncall.wrmx-dallas.com | A | 203.0.113.180 | 86400 | Portal. About 140 practices have it bookmarked. |
| www.wrmx-dallas.com | CNAME | sites.webhostdfw.net | 14400 | Not ours to host |
|   |   |   |   | Zone is at DomainPost. Edited by hand by Zachary or Victoria. The plan has no health checks or automatic failover. |

## email\_Arapaho-Crossing\_suite-internet.eml

[Open the file](inputs/email_Arapaho-Crossing_suite-internet.eml) · email, 2 KB

```
From: Jennifer Jimenez <jjimenez@arapahocrossing.com>
To: Zachary Sorensen <zsorensen@wrmx-dallas.com>
Cc: Arjun OBrien <aobrien@wrmx-dallas.com>
Date: Mon, 12 Jan 2026 15:47:22 -0600
Subject: RE: Suite 118 internet - tech questions

Hi Zachary,

I got answers from the company that runs the building internet. Pasting what they sent:

> - Suite 118 jack A is live as of today. 25 Mbps down and up, per suite.
> - Address comes by DHCP. You will see something in 100.64.18.0/24. It can
>   change when the lease renews or we reboot the floor switch.
> - No static addresses and no inbound port forwarding for suites, sorry.
>   Suites share a small group of public addresses going out, and which one
>   you get can change.
> - VPN: customers run IPsec fine over UDP 500 and UDP 4500 outbound. We do
>   not pass protocol 50 or GRE.
> - Idle UDP sessions are dropped after 60 seconds.
> - MTU on the suite network is 1492.

It's included in your rent from January, so no extra charge. Jack 118-A is the one behind the break room fridge, the label is on the plate.

The Elmwood DSL line in your suite is still there. Their disconnect order says January 31 so please have your things off it by then. The building is open with your fob 24 hours, but the alarm on the side door is on from 11 pm, so use the front.

Thanks!
Jennifer

Jennifer Jimenez
Property Manager, Arapaho Crossing Office Park
1701 N. Greenville Ave., Richardson, TX 75081


On Fri, Jan 9, 2026 at 11:20 AM Zachary Sorensen <zsorensen@wrmx-dallas.com> wrote:
> Jennifer - before we move our Richardson room onto the building internet I
> need to know: static IP or not, anything blocked (we run a VPN back to
> Garland Road), speed, and whether the jack is live. Staffed 7 am to 10 pm
> every day so I can only swap gear overnight.
> Thanks, Zachary
```

## email\_Metrocrest\_static-ip-details.eml

[Open the file](inputs/email_Metrocrest_static-ip-details.eml) · email, 2 KB

```
From: Metrocrest Business Activations <activations@metrocrestcable.com>
To: Zachary Sorensen <zsorensen@wrmx-dallas.com>
Date: Mon, 15 Dec 2025 16:05:10 -0600
Subject: Your Metrocrest Business Internet is active - acct 8260 14 0093317

Welcome to Metrocrest Business Internet.

Account:         8260 14 0093317
Service address: 10120 Garland Rd Ste 210, Dallas, TX 75218
Plan:            Business 200
Speeds:          up to 200 Mbps download / up to 10 Mbps upload
                 (Upload on the next plan, Business 500, is up to 25 Mbps.
                 Moving between plans takes about 5 business days. Ask for
                 a quote.)
Modem:           Hitron CODA-4589, installed 12/15/2025, LAN ports 1-2 live

STATIC IP BLOCK
  Network:       192.0.2.128/29
  Gateway:       192.0.2.129   (this is the modem)
  Usable:        192.0.2.130 - 192.0.2.134
  Subnet mask:   255.255.255.248
  Handoff:       untagged Ethernet, auto-negotiate, MTU 1500
  Modem firewall is OFF for the static block. NAT is OFF for the static block.

The addresses above are the only source addresses the modem accepts on LAN
ports 1-2. The modem learns each address from the first device that answers
for it. If you replace the device on an address, restart the modem.

DNS: 192.0.2.10, 192.0.2.11

Support is available 24/7 at 972-555-0188. Business Internet is a best-effort
service and does not include a repair-time commitment.

Please do not reply to this message. This mailbox is not monitored.
```

## metrocrest\_speedtests\_2025-12-16\_to\_2026-01-11.csv

[Open the file](inputs/metrocrest_speedtests_2025-12-16_to_2026-01-11.csv) · CSV table, 16 KB

| time\_local | laptop\_ip | down\_mbps | up\_mbps | latency\_ms | jitter\_ms |
|---|---|---|---|---|---|
| 2025-12-16 00:10 | 192.0.2.134 | 217.8 | 10.7 | 8.4 | 2.0 |
| 2025-12-16 02:10 | 192.0.2.134 | 200.9 | 10.13 | 12.9 | 0.1 |
| 2025-12-16 04:10 | 192.0.2.134 | 200.6 | 10.2 | 13.4 | 1.5 |
| 2025-12-16 06:10 | 192.0.2.134 | 213.8 | 10.5 | 12.4 | 1.8 |
| 2025-12-16 08:10 | 192.0.2.134 | 207.0 | 10.94 | 18.0 | 0.1 |
| 2025-12-16 10:10 | 192.0.2.134 | 195.8 | 10.27 | 14.9 | 2.3 |
| 2025-12-16 12:10 | 192.0.2.134 | 205.2 | 9.9 | 12.3 | 1.8 |
| 2025-12-16 14:10 | 192.0.2.134 | 201.7 | 10.67 | 12.6 | 0.7 |
| 2025-12-16 16:10 | 192.0.2.134 | 199.3 | 11.1 | 11.8 | 1.7 |
| 2025-12-16 18:10 | 192.0.2.134 | 184.0 | 10.01 | 13.6 | 2.6 |
| 2025-12-16 20:10 | 192.0.2.134 | 166.3 | 9.27 | 14.9 | 2.1 |
| 2025-12-16 22:10 | 192.0.2.134 | 164.9 | 9.59 | 15.7 | 1.9 |
| 2025-12-17 00:10 | 192.0.2.134 | 198.4 | 10.82 | 14.6 | 1.8 |
| 2025-12-17 02:10 | 192.0.2.134 | 198.9 | 10.82 | 12.5 | 1.3 |
| 2025-12-17 04:10 | 192.0.2.134 | 204.2 | 10.63 | 11.4 | 0.3 |
| 2025-12-17 06:10 | 192.0.2.134 | 199.0 | 10.63 | 12.9 | 1.3 |
| 2025-12-17 08:10 | 192.0.2.134 | 206.0 | 10.65 | 12.3 | 1.8 |
| 2025-12-17 10:10 | 192.0.2.134 | 205.5 | 10.44 | 10.8 | 2.6 |
| 2025-12-17 12:10 | 192.0.2.134 | 206.0 | 11.04 | 13.3 | 2.2 |
| 2025-12-17 14:10 | 192.0.2.134 | 208.2 | 10.82 | 12.6 | 0.3 |
| 2025-12-17 16:10 | 192.0.2.134 | 204.1 | 10.54 | 12.4 | 1.9 |
| 2025-12-17 18:10 | 192.0.2.134 | 175.2 | 9.28 | 14.8 | 2.9 |
| 2025-12-17 20:10 | 192.0.2.134 | 168.4 | 9.28 | 18.7 | 3.3 |
| 2025-12-17 22:10 | 192.0.2.134 | 172.0 | 9.47 | 17.6 | 3.9 |
| 2025-12-18 00:10 | 192.0.2.134 | 204.3 | 10.26 | 10.6 | 1.4 |
| 2025-12-18 02:10 | 192.0.2.134 | 212.5 | 10.84 | 14.1 | 0.5 |
| 2025-12-18 04:10 | 192.0.2.134 | 210.4 | 10.68 | 12.5 | 0.9 |
| 2025-12-18 06:10 | 192.0.2.134 | 197.7 | 10.65 | 14.3 | 2.7 |
| 2025-12-18 08:10 | 192.0.2.134 | 203.6 | 10.45 | 14.6 | 0.4 |
| 2025-12-18 10:10 | 192.0.2.134 | 200.5 | 10.56 | 15.0 | 0.7 |
| 2025-12-18 12:10 | 192.0.2.134 | 204.6 | 10.16 | 12.7 | 0.9 |
| 2025-12-18 14:10 | 192.0.2.134 | 194.1 | 11.4 | 14.2 | 0.2 |
| 2025-12-18 16:10 | 192.0.2.134 | 204.5 | 11.02 | 11.6 | 0.7 |
| 2025-12-18 18:10 | 192.0.2.134 | 177.9 | 10.12 | 15.9 | 2.1 |
| 2025-12-18 20:10 | 192.0.2.134 | 181.2 | 9.43 | 17.6 | 0.8 |
| 2025-12-18 22:10 | 192.0.2.134 | 181.5 | 9.29 | 16.4 | 2.8 |
| 2025-12-19 00:10 | 192.0.2.134 | 208.7 | 10.81 | 12.6 | 2.4 |
| 2025-12-19 02:10 | 192.0.2.134 | 210.8 | 10.45 | 13.5 | 2.0 |
| 2025-12-19 04:10 | 192.0.2.134 | 203.8 | 10.81 | 12.3 | 1.9 |
| 2025-12-19 06:10 | 192.0.2.134 | 196.1 | 10.6 | 15.6 | 1.9 |
| 2025-12-19 08:10 | 192.0.2.134 | 214.6 | 10.24 | 16.5 | 2.5 |
| 2025-12-19 10:10 | 192.0.2.134 | 202.6 | 10.41 | 13.7 | 0.2 |
| 2025-12-19 12:10 | 192.0.2.134 | 199.9 | 10.9 | 9.8 | 1.4 |
| 2025-12-19 14:10 | 192.0.2.134 | 201.6 | 10.36 | 12.1 | 1.1 |
| 2025-12-19 16:10 | 192.0.2.134 | 205.9 | 10.67 | 14.3 | 1.3 |
| 2025-12-19 18:10 | 192.0.2.134 | 173.6 | 9.59 | 17.2 | 3.0 |
| 2025-12-19 20:10 | 192.0.2.134 | 172.3 | 10.01 | 17.2 | 3.9 |
| 2025-12-19 22:10 | 192.0.2.134 | 172.1 | 9.62 | 17.5 | 4.2 |
| 2025-12-20 00:10 | 192.0.2.134 | 202.1 | 10.74 | 11.5 | 0.8 |
| 2025-12-20 02:10 | 192.0.2.134 | 217.5 | 10.62 | 14.5 | 1.1 |
| 2025-12-20 04:10 | 192.0.2.134 | 205.2 | 10.81 | 14.4 | 0.3 |
| 2025-12-20 06:10 | 192.0.2.134 | 205.5 | 10.85 | 12.8 | 0.9 |
| 2025-12-20 08:10 | 192.0.2.134 | 209.4 | 10.73 | 13.2 | 2.0 |
| 2025-12-20 10:10 | 192.0.2.134 | 212.4 | 10.31 | 16.0 | 1.3 |
| 2025-12-20 12:10 | 192.0.2.134 | 198.8 | 10.13 | 11.8 | 0.6 |
| 2025-12-20 14:10 | 192.0.2.134 | 215.0 | 10.64 | 14.7 | 0.6 |
| 2025-12-20 16:10 | 192.0.2.134 | 205.2 | 10.44 | 10.6 | 0.5 |
| 2025-12-20 18:10 | 192.0.2.134 | 169.7 | 9.47 | 17.6 | 3.2 |
| 2025-12-20 20:10 | 192.0.2.134 | 185.6 | 9.37 | 17.2 | 2.5 |

… (265 more rows in the original file)

## new-routers\_bench-capture\_2026-01-13.txt

[Open the file](inputs/new-routers_bench-capture_2026-01-13.txt) · text, 4 KB

```
=== DALLAS UNIT - bench console capture, Z Sorensen, Tue 13 Jan 2026 ===

Router#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9-M), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.

ROM: 17.6(1r)

Router uptime is 22 minutes
Uptime for this control processor is 24 minutes
System returned to ROM by Reload Command
System image file is "bootflash:c1100-universalk9.17.09.04a.SPA.bin"
Last reload reason: Reload Command

Technology Package License Information:

------------------------------------------------------------------
Technology    Technology-package           Technology-package
              Current       Type           Next reboot
------------------------------------------------------------------
appxk9        None          None           None
securityk9    securityk9    Smart License  securityk9
ipbase        ipbasek9      Smart License  ipbasek9

cisco C1121-8P (1RU) processor with 1378520K/6147K bytes of memory.
Processor board ID FGL2741L0VC
Router operating mode: Autonomous
1 Virtual Ethernet interface
10 Gigabit Ethernet interfaces
32768K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.
2863103K bytes of flash memory at bootflash:.

Configuration register is 0x2102

Router#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   unassigned      YES unset  administratively down down
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
GigabitEthernet0/1/4   unassigned      YES unset  down                  down
GigabitEthernet0/1/5   unassigned      YES unset  down                  down
GigabitEthernet0/1/6   unassigned      YES unset  down                  down
GigabitEthernet0/1/7   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down

Router#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Gi0/1/0, Gi0/1/1, Gi0/1/2
                                                Gi0/1/3, Gi0/1/4, Gi0/1/5
                                                Gi0/1/6, Gi0/1/7
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup

Router#

Cabling done 13 Jan:
  Gi0/0/0  (RJ-45 side of the combo port)  -> Trinity Loop NID port 1
  Gi0/0/1                                  -> Metrocrest modem LAN 1
  Gi0/1/0                                  -> DAL-SW1 Gi1/0/47


=== RICHARDSON UNIT - same bench, same day ===

Router#show version | include Version|processor|image|operating
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], ISR Software (ARMV8EL_LINUX_IOSD-UNIVERSALK9-M), Version 17.9.4a, RELEASE SOFTWARE (fc3)
System image file is "bootflash:c1100-universalk9.17.09.04a.SPA.bin"
cisco C1111-4P (1RU) processor with 1411288K/6147K bytes of memory.
Router operating mode: Autonomous

Router#show version | include securityk9
securityk9    securityk9    Smart License  securityk9

Router#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   unassigned      YES unset  administratively down down
GigabitEthernet0/0/1   unassigned      YES unset  administratively down down
GigabitEthernet0/1/0   unassigned      YES unset  down                  down
GigabitEthernet0/1/1   unassigned      YES unset  down                  down
GigabitEthernet0/1/2   unassigned      YES unset  down                  down
GigabitEthernet0/1/3   unassigned      YES unset  down                  down
Vlan1                  unassigned      YES unset  up                    down

Cabling when it goes in:
  Gi0/0/0  -> suite wall jack 118-A (landlord internet)
  Gi0/1/0  -> Netgear GS316PP port 16
```

## pbx\_hourly\_peaks\_2025-12-08\_to\_2026-01-11.csv

[Open the file](inputs/pbx_hourly_peaks_2025-12-08_to_2026-01-11.csv) · CSV table, 29 KB

| date | day | hour\_start | calls\_offered | peak\_operators\_talking | peak\_calls\_patched\_out | peak\_callers\_holding | peak\_trunk\_legs |
|---|---|---|---|---|---|---|---|
| 2025-12-08 | Mon | 00:00 | 109 | 8 | 4 | 0 | 12 |
| 2025-12-08 | Mon | 01:00 | 71 | 5 | 3 | 0 | 8 |
| 2025-12-08 | Mon | 02:00 | 50 | 3 | 1 | 0 | 4 |
| 2025-12-08 | Mon | 03:00 | 40 | 3 | 2 | 0 | 5 |
| 2025-12-08 | Mon | 04:00 | 41 | 3 | 1 | 0 | 4 |
| 2025-12-08 | Mon | 05:00 | 73 | 5 | 2 | 0 | 7 |
| 2025-12-08 | Mon | 06:00 | 166 | 10 | 6 | 0 | 16 |
| 2025-12-08 | Mon | 07:00 | 229 | 16 | 7 | 2 | 25 |
| 2025-12-08 | Mon | 08:00 | 227 | 16 | 7 | 1 | 24 |
| 2025-12-08 | Mon | 09:00 | 222 | 16 | 7 | 2 | 25 |
| 2025-12-08 | Mon | 10:00 | 222 | 14 | 7 | 0 | 21 |
| 2025-12-08 | Mon | 11:00 | 250 | 18 | 10 | 2 | 30 |
| 2025-12-08 | Mon | 12:00 | 422 | 25 | 12 | 5 | 42 |
| 2025-12-08 | Mon | 13:00 | 308 | 20 | 9 | 3 | 32 |
| 2025-12-08 | Mon | 14:00 | 202 | 15 | 9 | 1 | 25 |
| 2025-12-08 | Mon | 15:00 | 234 | 18 | 8 | 3 | 29 |
| 2025-12-08 | Mon | 16:00 | 282 | 19 | 9 | 3 | 31 |
| 2025-12-08 | Mon | 17:00 | 405 | 30 | 16 | 5 | 51 |
| 2025-12-08 | Mon | 18:00 | 471 | 29 | 16 | 8 | 53 |
| 2025-12-08 | Mon | 19:00 | 316 | 23 | 10 | 3 | 36 |
| 2025-12-08 | Mon | 20:00 | 259 | 18 | 8 | 3 | 29 |
| 2025-12-08 | Mon | 21:00 | 223 | 16 | 9 | 1 | 26 |
| 2025-12-08 | Mon | 22:00 | 212 | 15 | 8 | 1 | 24 |
| 2025-12-08 | Mon | 23:00 | 139 | 10 | 5 | 0 | 15 |
| 2025-12-09 | Tue | 00:00 | 115 | 8 | 4 | 0 | 12 |
| 2025-12-09 | Tue | 01:00 | 78 | 5 | 2 | 0 | 7 |
| 2025-12-09 | Tue | 02:00 | 44 | 3 | 1 | 0 | 4 |
| 2025-12-09 | Tue | 03:00 | 44 | 3 | 1 | 0 | 4 |
| 2025-12-09 | Tue | 04:00 | 50 | 3 | 2 | 0 | 5 |
| 2025-12-09 | Tue | 05:00 | 77 | 5 | 3 | 0 | 8 |
| 2025-12-09 | Tue | 06:00 | 155 | 10 | 5 | 0 | 15 |
| 2025-12-09 | Tue | 07:00 | 186 | 14 | 8 | 1 | 23 |
| 2025-12-09 | Tue | 08:00 | 260 | 17 | 10 | 2 | 29 |
| 2025-12-09 | Tue | 09:00 | 210 | 13 | 8 | 0 | 21 |
| 2025-12-09 | Tue | 10:00 | 220 | 14 | 7 | 1 | 22 |
| 2025-12-09 | Tue | 11:00 | 273 | 17 | 9 | 1 | 27 |
| 2025-12-09 | Tue | 12:00 | 327 | 22 | 13 | 4 | 39 |
| 2025-12-09 | Tue | 13:00 | 262 | 17 | 7 | 2 | 26 |
| 2025-12-09 | Tue | 14:00 | 226 | 14 | 7 | 1 | 22 |
| 2025-12-09 | Tue | 15:00 | 198 | 15 | 7 | 1 | 23 |
| 2025-12-09 | Tue | 16:00 | 322 | 20 | 11 | 2 | 33 |
| 2025-12-09 | Tue | 17:00 | 418 | 27 | 14 | 5 | 46 |
| 2025-12-09 | Tue | 18:00 | 403 | 25 | 14 | 5 | 44 |
| 2025-12-09 | Tue | 19:00 | 319 | 23 | 11 | 3 | 37 |
| 2025-12-09 | Tue | 20:00 | 305 | 19 | 11 | 3 | 33 |
| 2025-12-09 | Tue | 21:00 | 246 | 17 | 7 | 2 | 26 |
| 2025-12-09 | Tue | 22:00 | 209 | 13 | 6 | 0 | 19 |
| 2025-12-09 | Tue | 23:00 | 185 | 11 | 5 | 0 | 16 |
| 2025-12-10 | Wed | 00:00 | 96 | 7 | 3 | 0 | 10 |
| 2025-12-10 | Wed | 01:00 | 85 | 5 | 2 | 0 | 7 |
| 2025-12-10 | Wed | 02:00 | 40 | 3 | 2 | 0 | 5 |
| 2025-12-10 | Wed | 03:00 | 48 | 3 | 1 | 0 | 4 |
| 2025-12-10 | Wed | 04:00 | 41 | 3 | 1 | 0 | 4 |
| 2025-12-10 | Wed | 05:00 | 73 | 5 | 2 | 0 | 7 |
| 2025-12-10 | Wed | 06:00 | 118 | 9 | 5 | 0 | 14 |
| 2025-12-10 | Wed | 07:00 | 183 | 13 | 6 | 0 | 19 |
| 2025-12-10 | Wed | 08:00 | 232 | 14 | 7 | 1 | 22 |
| 2025-12-10 | Wed | 09:00 | 200 | 15 | 8 | 1 | 24 |
| 2025-12-10 | Wed | 10:00 | 246 | 15 | 7 | 1 | 23 |

… (781 more rows in the original file)
