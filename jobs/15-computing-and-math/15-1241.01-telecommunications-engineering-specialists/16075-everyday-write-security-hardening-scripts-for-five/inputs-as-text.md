# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ACM-ACC-01\_2026-07-08.txt

[Open the file](inputs/ACM-ACC-01_2026-07-08.txt) · text, 23 KB

```
ACM-ACC-01#terminal length 0
ACM-ACC-01#show clock
09:18:38.329 EDT Wed Jul 8 2026
ACM-ACC-01#show version | include Version|uptime|processor|System image|Configuration register
Cisco IOS XE Software, Version 17.09.06
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.6, RELEASE SOFTWARE (fc2)
ACM-ACC-01 uptime is 2 weeks, 3 days, 10 hours, 8 minutes
System image file is "flash:packages.conf"
cisco C9200L-48P-4X (ARM64) processor with 518473K/6147K bytes of memory.
Processor board ID JAE26410X3K
Configuration register is 0x102
ACM-ACC-01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): SSH-3072
Modulus Size : 3072 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAVukkANSOcX39/j9QalI2Xz6p1mQSmahRx6xv9PxEIFXRd
EU4EQ0zF7y4WdI3+sjYjkb8K1WaqdWyo1IAck5fhxo6Uc0m7cuddBZZETuySR9TTKHGOKauk
fzQTHT/K2xY9YtVztsej8oLb21LZQPDMz8nOomJUbDLOK1gX0UFZ4SgDxJ4ECXb3bOfxBLvV
UYDvncHY+7NAThgk3ro1W85KkrObR7UhStkicD42ng7+tTFBr5wI2LlM6Iqw3vbOjnpGaVqo
OCSH9z/Ii5DtMxPo+uvuFuWnpGC4lSxmcisZguDUDSe2z5VpQjQEzSPwsD0JNR1/dFkz4ON+
wW4qdV4/SEf82HrLavmxG6qtPwOIWbBtqLMUhOlk+0g32crhbPAh8xXTDpaeawzlSAgSKUNK
m13w7O+IAe6vj0HMhhlxQvmecWzYh1W7zERMxvcz8z8SiEf5mqoWojBS4DIf58fjsj9BkIRK
DVXl8DGfQJqCaBa71cOcstLzd96DARRBE/vXt0+MgRwX9jvLplKlTY8
ACM-ACC-01#show snmp user

User name: acm-nms
Engine ID: 8000000903E2E53F0338A3BE
storage-type: nonvolatile	 active
Authentication Protocol: SHA
Privacy Protocol: AES128
Group-name: ACM-NMS

ACM-ACC-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      DSP-POS01 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      DSP-POS02 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      DSP-POS03 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      DSP-POS04 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      DSP-POS05 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      DSP-POS06 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      DSP-POS07 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      DSP-POS08 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      DSP-POS09 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     DSP-POS10 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     DSP-POS11 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     DSP-POS12 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     DSP-POS13 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     DSP-POS14 console  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     RGW-1 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/16     RGW-2 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/17     RGW-3 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/18     RGW-4 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/19     RGW-5 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/20     RGW-6 radio gatewa connected    50         a-full  a-100 10/100/1000BaseTX
Gi1/0/21     DSP-SUP1 desk + ph connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     DSP-SUP2 desk + ph connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     AP-DSP-1           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/24     AP-DSP-2           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/25     Wall display PC 1  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     Wall display PC 2  connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     PRT-DSP printer    connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     DSP-TRN1 console + connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     DSP-TRN2 console + connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/30     DSP-TRN3 console + connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     DSP-OLD1           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/32     DSP-OLD2           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/33     DSP-OLD3           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/34     DSP-OLD4           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/35     DSP-OLD5           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/36     DSP-OLD6           notconnect   30           auto   auto 10/100/1000BaseTX
Gi1/0/37                        disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/38                        disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/39                        disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/40                        disabled     1            auto   auto 10/100/1000BaseTX
Gi1/0/41     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/42     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/43     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/44     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/45     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/46     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Te1/1/1      ACM-CORE-01 Te1/1/ connected    trunk        full    10G SFP-10GBase-SR
Te1/1/2      ACM-CORE-01 Te1/1/ connected    trunk        full    10G SFP-10GBase-SR
Te1/1/3                         notconnect   1            full    10G unknown
Te1/1/4                         notconnect   1            full    10G unknown
Po1          ACM-CORE-01 uplink connected    trunk      a-full  a-10G 

ACM-ACC-01#show running-config
Building configuration...

Current configuration : 16766 bytes
!
! Last configuration change at 11:21:04 EDT Tue Jun 23 2026 by hmyers
! NVRAM config last updated at 11:22:17 EDT Tue Jun 23 2026 by hmyers
!
version 17.9
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname ACM-ACC-01
!
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 64000 informational
aaa new-model
!
!
aaa authentication login default local
aaa authorization exec default local 
!
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-48p-4x
!
no ip source-route
no ip domain lookup
ip domain name alumcreekmobility.com
!
ip dhcp snooping vlan 30
no ip dhcp snooping information option
ip dhcp snooping
login on-success log
vtp mode transparent
!
license boot level network-essentials
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username acmadmin privilege 15 secret 9 $9$LKFriCQFgLrAgF$w7FXaGrplcYZ1Fr.Uu/jWcilwJxHF8yYLGSmd.xZWF2
username hmyers privilege 15 secret 9 $9$ll6cb6t1XT2o6z$QRMjIOMnsK4HxZtROhK3vdPVG9ztCPA.n8Ijj3x0rw8
username warmstrong privilege 15 secret 9 $9$a7wLxETPSCybrK$0o5snGc0ODhUz87benWpHmn2ngh351ll7XJUAOXLcdI
!
redundancy
 mode sso
!
vlan 20
 name OFFICE
!
vlan 30
 name DISPATCH
!
vlan 40
 name VOICE
!
vlan 50
 name RADIO-GW
!
vlan 70
 name WIRELESS-AP
!
vlan 99
 name MGMT
!
vlan 999
 name PARKING
!
interface Port-channel1
 description ACM-CORE-01 uplink
 switchport trunk allowed vlan 10,20,30,40,50,60,70,80,99
 switchport mode trunk
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description DSP-POS01 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/2
 description DSP-POS02 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/3
 description DSP-POS03 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/4
 description DSP-POS04 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/5
 description DSP-POS05 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/6
 description DSP-POS06 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/7
 description DSP-POS07 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/8
 description DSP-POS08 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/9
 description DSP-POS09 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/10
 description DSP-POS10 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/11
 description DSP-POS11 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/12
 description DSP-POS12 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/13
 description DSP-POS13 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/14
 description DSP-POS14 console + phone
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/15
 description RGW-1 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/16
 description RGW-2 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/17
 description RGW-3 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/18
 description RGW-4 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/19
 description RGW-5 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/20
 description RGW-6 radio gateway
 switchport access vlan 50
 switchport mode access
 spanning-tree portfast
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/21
 description DSP-SUP1 desk + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/22
 description DSP-SUP2 desk + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
 ip dhcp snooping limit rate 15
!
interface GigabitEthernet1/0/23
 description AP-DSP-1
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description AP-DSP-2
 switchport access vlan 70
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/25
 description Wall display PC 1
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/26
 description Wall display PC 2
 switchport access vlan 30
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/27
 description PRT-DSP printer
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/28
 description DSP-TRN1 console + phone
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description DSP-TRN2 console + phone
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description DSP-TRN3 console + phone
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description DSP-OLD1
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description DSP-OLD2
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description DSP-OLD3
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description DSP-OLD4
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description DSP-OLD5
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description DSP-OLD6
 switchport access vlan 30
 switchport mode access
 switchport voice vlan 40

… (the rest is in the original file)
```

## ACM-ACC-02\_2026-07-08.txt

[Open the file](inputs/ACM-ACC-02_2026-07-08.txt) · text, 23 KB

```
ACM-ACC-02#terminal length 0
ACM-ACC-02#show clock
09:24:45.928 EDT Wed Jul 8 2026
ACM-ACC-02#show version | include Version|uptime|processor|System image|Configuration register
Cisco IOS XE Software, Version 17.09.06
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.6, RELEASE SOFTWARE (fc2)
ACM-ACC-02 uptime is 2 weeks, 3 days, 9 hours, 45 minutes
System image file is "flash:packages.conf"
cisco C9200L-48P-4X (ARM64) processor with 518473K/6147K bytes of memory.
Processor board ID JAE26410X5R
Configuration register is 0x102
ACM-ACC-02#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Authentication timeout: 120 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): ACM-ACC-02.alumcreekmobility.com
Modulus Size : 2048 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAnL0y43xBVxw5OgQIwlTs+jCE1+VJPHPHasgTDTYSUM5Fy
J5y0j0UwIAPN0SUONrrA0fbnYqfVuhlRpcRPeqCTJ6MlQCVgnoJAoZBv4NyLp4uhQhSyqSG/
EpKanNBP93WnvkS2Ae1K0+X8lNgbtl1mUsbTvK5f0z7gXFUZ9yfD7Uuc/CURe8ATa09ivXaZ
b7C/NzJTFRNP00Xh+lHVvqcntmaTvmDTWztp7DmfwR7vCC4sOilTVBU2ywb+eKlzzYW1NkPl
OHA6yjk5+QZwaE3sz3JUebAFtQ6VGnN6b9Q/h8YuMyFHCNtEIAw+u4OvcL6J3VO10s9i/RDs
QJDMI3Z35QMMjkxcJ7JGhnNVJRRy
ACM-ACC-02#show snmp user

ACM-ACC-02#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      Desk 1-01 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      Desk 1-02 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      Desk 1-03 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      Desk 1-04 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      Desk 1-05 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      Desk 1-06 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      Desk 1-07 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      Desk 1-08 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      Desk 1-09 PC + pho notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/10     Desk 1-10 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     Desk 1-11 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     Desk 1-12 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     Desk 1-13 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     Desk 1-14 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     Desk 1-15 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/16     Desk 1-16 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     Desk 1-17 PC + pho notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/18     Desk 1-18 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     Desk 1-19 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     Desk 1-20 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     Desk 1-21 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     Desk 1-22 PC + pho notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/23     Desk 1-23 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/24     Desk 1-24 PC + pho connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/25     Billing 2-01 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     Billing 2-02 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     Billing 2-03 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     Billing 2-04 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     Billing 2-05 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/30     Billing 2-06 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     Billing 2-07 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/32     Billing 2-08 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/33     Billing 2-09 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/34     Billing 2-10 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/35     Billing 2-11 PC +  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/36     Training rm desk s connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/37     Conf room laptop j notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/38     PRT-1F copier      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/39     PRT-2F copier      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/40     AP-OFC-1           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/41     AP-OFC-2           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/42     CAM-01 lobby       connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/43     DOOR-01 lobby cont connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/44                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/45                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/46     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/47     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/48     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Te1/1/1      ACM-CORE-01 Te1/1/ connected    trunk        full    10G SFP-10GBase-SR
Te1/1/2                         notconnect   1            full    10G unknown
Te1/1/3                         notconnect   1            full    10G unknown
Te1/1/4                         notconnect   1            full    10G unknown

ACM-ACC-02#show running-config
Building configuration...

Current configuration : 17438 bytes
!
! Last configuration change at 12:22:05 EDT Tue Jun 23 2026 by hmyers
! NVRAM config last updated at 12:23:17 EDT Tue Jun 23 2026 by hmyers
!
version 17.9
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname ACM-ACC-02
!
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 64000 informational
aaa new-model
!
!
aaa authentication login default local
aaa authorization exec default local 
!
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-48p-4x
!
no ip domain lookup
ip domain name alumcreekmobility.com
!
ip dhcp snooping vlan 20,40
login block-for 120 attempts 5 within 60
login quiet-mode access-class ACL-MGMT-VTY
login on-failure log
login on-success log
vtp mode transparent
!
license boot level network-essentials
!
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username acmadmin privilege 15 secret 9 $9$LKFriCQFgLrAgF$w7FXaGrplcYZ1Fr.Uu/jWcilwJxHF8yYLGSmd.xZWF2
username hmyers privilege 15 secret 9 $9$ll6cb6t1XT2o6z$QRMjIOMnsK4HxZtROhK3vdPVG9ztCPA.n8Ijj3x0rw8
username warmstrong privilege 15 secret 9 $9$a7wLxETPSCybrK$0o5snGc0ODhUz87benWpHmn2ngh351ll7XJUAOXLcdI
!
redundancy
 mode sso
!
vlan 20
 name OFFICE
!
vlan 40
 name VOICE
!
vlan 60
 name CAMERA-DOOR
!
vlan 70
 name WIRELESS-AP
!
vlan 99
 name MGMT
!
vlan 999
 name PARKING
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Desk 1-01 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description Desk 1-02 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description Desk 1-03 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description Desk 1-04 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description Desk 1-05 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description Desk 1-06 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description Desk 1-07 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description Desk 1-08 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description Desk 1-09 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description Desk 1-10 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description Desk 1-11 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description Desk 1-12 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description Desk 1-13 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description Desk 1-14 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description Desk 1-15 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description Desk 1-16 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description Desk 1-17 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/18
 description Desk 1-18 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/19
 description Desk 1-19 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/20
 description Desk 1-20 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/21
 description Desk 1-21 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/22
 description Desk 1-22 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/23
 description Desk 1-23 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/24
 description Desk 1-24 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport voice vlan 40
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/25
 description Billing 2-01 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/26
 description Billing 2-02 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/27
 description Billing 2-03 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/28
 description Billing 2-04 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/29
 description Billing 2-05 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/30
 description Billing 2-06 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/31
 description Billing 2-07 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/32
 description Billing 2-08 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/33
 description Billing 2-09 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/34
 description Billing 2-10 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/35
 description Billing 2-11 PC + phone
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 40
!
interface GigabitEthernet1/0/36
 description Training rm desk switch
 switchport access vlan 20
 switchport mode access
!
interface GigabitEthernet1/0/37
 description Conf room laptop jack
 switchport access vlan 20
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security

… (the rest is in the original file)
```

## ACM-ACC-03\_2026-07-08.txt

[Open the file](inputs/ACM-ACC-03_2026-07-08.txt) · text, 9 KB

```
ACM-ACC-03#terminal length 0
ACM-ACC-03#show clock
09:30:22.432 EDT Wed Jul 8 2026
ACM-ACC-03#show version | include Version|uptime|processor|System image|Configuration register
Cisco IOS XE Software, Version 17.09.06
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.6, RELEASE SOFTWARE (fc2)
ACM-ACC-03 uptime is 2 weeks, 3 days, 10 hours, 49 minutes
System image file is "flash:packages.conf"
cisco C9200L-24P-4X (ARM64) processor with 518473K/6147K bytes of memory.
Processor board ID JAE24190P7D
Configuration register is 0x102
ACM-ACC-03#show ip ssh
SSH Enabled - version 1.99
Authentication methods:publickey,keyboard-interactive,password
Authentication timeout: 120 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): ACM-ACC-03.alumcreekmobility.com
Modulus Size : 2048 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAdUtgh7d0Eyl4nO2UKwbXoN3vnXwIuCL7ZFFE2UXFUmDtH
oqKd6b+FzDSQ4lJ4cfbGEEFx6gUGoDz5wRRFebpDrvXYmZvYkYqHz5KVaPSvsZCXACSSpdTQ
xxHBYZReEAISzJIquhNz1bEnlhczVY8o0Aw5LjJo0cFr6EEST785EecoWUAK5qdf12611Vgk
Hr+c6o9VkUquQxJWH4uHbBeDo/VGqMZi+1N+/gLSYtqJUeeiaajYjGm6S/5QNhoVk2Os+Mla
+O7cc6nb+24GkKCwqSSV4d+zrMYTiGk7Gc2+FGbztt8z2ii7ZyUjh8yg7hao/0fYfovgfrxy
A3ZybcDTCPpbytAfUzLYaXSwPCj4
ACM-ACC-03#show snmp user

ACM-ACC-03#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      Shop desk 1 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      Shop desk 2 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      Shop desk 3 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      Shop desk 4 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      Shop desk 5 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      Shop desk 6 PC + p connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      Diag bench 1       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      Diag bench 2       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      Diag bench 3       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     Diag bench 4       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     Diag bench 5       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     Diag bench 6       connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     Parts counter PC + connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     Diag bench 7 hub   connected    80         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     AP-GAR-1           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/16     AP-GAR-2           connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     CAM-02 garage      connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     CAM-03 garage      connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/19     CAM-04 garage      connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     CAM-05 garage      connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     DOOR-02 garage con connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/22     DOOR-03 yard gate  connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/23                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/24                        notconnect   1            auto   auto 10/100/1000BaseTX
Te1/1/1      ACM-CORE-01 Te1/1/ connected    trunk        full    10G SFP-10GBase-SR
Te1/1/2                         notconnect   1            full    10G unknown
Te1/1/3                         notconnect   1            full    10G unknown
Te1/1/4                         notconnect   1            full    10G unknown

ACM-ACC-03#show running-config
Building configuration...

Current configuration : 4748 bytes
!
! Last configuration change at 13:23:06 EDT Tue Jun 23 2026 by hmyers
! NVRAM config last updated at 13:24:17 EDT Tue Jun 23 2026 by hmyers
!
version 17.9
service timestamps debug datetime msec
service timestamps log datetime msec
platform punt-keepalive disable-kernel-core
!
hostname ACM-ACC-03
!
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
aaa new-model
!
!
aaa authentication login default local
aaa authorization exec default local 
!
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-24p-4x
!
no ip domain lookup
ip domain name alumcreekmobility.com
!
login on-success log
vtp mode transparent
!
license boot level network-essentials
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username acmadmin privilege 15 secret 9 $9$LKFriCQFgLrAgF$w7FXaGrplcYZ1Fr.Uu/jWcilwJxHF8yYLGSmd.xZWF2
username hmyers privilege 15 secret 9 $9$ll6cb6t1XT2o6z$QRMjIOMnsK4HxZtROhK3vdPVG9ztCPA.n8Ijj3x0rw8
username warmstrong privilege 15 secret 9 $9$a7wLxETPSCybrK$0o5snGc0ODhUz87benWpHmn2ngh351ll7XJUAOXLcdI
!
redundancy
 mode sso
!
vlan 20
 name OFFICE
!
vlan 40
 name VOICE
!
vlan 60
 name CAMERA-DOOR
!
vlan 70
 name WIRELESS-AP
!
vlan 80
 name SHOP-DIAG
!
vlan 99
 name MGMT
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Shop desk 1 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description Shop desk 2 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description Shop desk 3 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description Shop desk 4 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description Shop desk 5 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description Shop desk 6 PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description Diag bench 1
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description Diag bench 2
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description Diag bench 3
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description Diag bench 4
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description Diag bench 5
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description Diag bench 6
 switchport access vlan 80
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description Parts counter PC + phone
 switchport access vlan 20
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description Diag bench 7 hub
 switchport access vlan 80
!
interface GigabitEthernet1/0/15
 description AP-GAR-1
 switchport access vlan 70
!
interface GigabitEthernet1/0/16
 description AP-GAR-2
 switchport access vlan 70
!
interface GigabitEthernet1/0/17
 description CAM-02 garage
 switchport access vlan 60
!
interface GigabitEthernet1/0/18
 description CAM-03 garage
 switchport access vlan 60
!
interface GigabitEthernet1/0/19
 description CAM-04 garage
 switchport access vlan 60
!
interface GigabitEthernet1/0/20
 description CAM-05 garage
 switchport access vlan 60
!
interface GigabitEthernet1/0/21
 description DOOR-02 garage controller
 switchport access vlan 60
!
interface GigabitEthernet1/0/22
 description DOOR-03 yard gate controller
 switchport access vlan 60
!
interface GigabitEthernet1/0/23
!
interface GigabitEthernet1/0/24
!
interface TenGigabitEthernet1/1/1
 description ACM-CORE-01 Te1/1/4
 switchport mode trunk
!
interface TenGigabitEthernet1/1/2
!
interface TenGigabitEthernet1/1/3
!
interface TenGigabitEthernet1/1/4
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 description MGMT
 ip address 10.20.99.13 255.255.255.0
!
ip default-gateway 10.20.99.1
no ip http server
no ip http secure-server
ip forward-protocol nd
!
!
!
snmp-server community public RO
snmp-server community acmwrite RW
snmp-server location IDF-3, garage
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server host 10.20.99.20 version 2c public 
!
control-plane
!
!
line con 0
 stopbits 1
line vty 0 4
 transport input telnet ssh
line vty 5 15
 transport input telnet ssh
!
ntp server 10.20.10.9
!
!
end

ACM-ACC-03#exit
```

## ACM-CORE-01\_2026-07-08.txt

[Open the file](inputs/ACM-CORE-01_2026-07-08.txt) · text, 12 KB

```
ACM-CORE-01#terminal length 0
ACM-CORE-01#show clock
09:12:18.885 EDT Wed Jul 8 2026
ACM-CORE-01#show version | include Version|uptime|processor|System image|Configuration register
Cisco IOS XE Software, Version 17.09.06
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.9.6, RELEASE SOFTWARE (fc2)
ACM-CORE-01 uptime is 2 weeks, 3 days, 9 hours, 10 minutes
System image file is "flash:packages.conf"
cisco C9300-24T (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FJC2638L0QT
Configuration register is 0x102
ACM-CORE-01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): ACM-CORE-01.alumcreekmobility.com
Modulus Size : 2048 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAApPYCrmil8AgJ8eYjDm6IA64E1n9E9TMXfgw5BqXsuFMwG
XkvGgRnn9DxuDM+1Gmu6UCJPCjnKHSDCEFrPw6+WhTa1+8o78vNj1jzaddpub07DIFx7KHRO
Vs9PEiX4TqDgEvF5nbj8bmevJAKFuoBxHwZojx5VKeQ3CeLNNFgO4tVUsOfxl+uULjsL5WLc
z7PAyhjaiGQHGRuUJoTsNODamKrgg+Z10/E0OgshKmdyVKqRG4RA0ZssHyk8YcXzvL/F0cS7
hJ/lOp9IsO6Ek64f297KDIab0aWamvIhoIBNsEMZPV0XnpX00HW+r/2IhiqBL7Jiak6mAV3m
qTJLA/tQlm1t2Az+7XLFiTLfJ6eh
ACM-CORE-01#show snmp user

ACM-CORE-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      HV-01 hypervisor   connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/2      HV-02 hypervisor   connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/3      CALLSRV-A          connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      CALLSRV-B          connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      RECORDER-01        connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      NVR-01             connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      DOORSRV-01         connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      TIME-01            connected    99         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      TIME-02            connected    99         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     WLC-01             connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     DHCP-DNS-01        connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     NAS-BACKUP         connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     FAXSRV             notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/14     LOG-OLD            notconnect   10           auto   auto 10/100/1000BaseTX
Gi1/0/15                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/16                        notconnect   1            auto   auto 10/100/1000BaseTX
Gi1/0/17     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/18     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/19     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/20     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/21     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/22     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/23     FW-01 inside       connected    routed     a-full a-1000 10/100/1000BaseTX
Gi1/0/24     ACM-VGW-01 Gi0/0/1 connected    routed     a-full a-1000 10/100/1000BaseTX
Te1/1/1      ACM-ACC-01 Te1/1/1 connected    trunk        full    10G SFP-10GBase-SR
Te1/1/2      ACM-ACC-01 Te1/1/2 connected    trunk        full    10G SFP-10GBase-SR
Te1/1/3      ACM-ACC-02 Te1/1/1 connected    trunk        full    10G SFP-10GBase-SR
Te1/1/4      ACM-ACC-03 Te1/1/1 connected    trunk        full    10G SFP-10GBase-SR
Te1/1/5                         notconnect   1            full    10G unknown
Te1/1/6                         notconnect   1            full    10G unknown
Te1/1/7                         notconnect   1            full    10G unknown
Te1/1/8                         notconnect   1            full    10G unknown
Po1          ACM-ACC-01 uplink  connected    trunk      a-full  a-10G 

ACM-CORE-01#show running-config
Building configuration...

Current configuration : 7466 bytes
!
! Last configuration change at 10:20:03 EDT Tue Jun 23 2026 by hmyers
! NVRAM config last updated at 10:21:17 EDT Tue Jun 23 2026 by hmyers
!
version 17.9
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname ACM-CORE-01
!
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
 !
 address-family ipv6
 exit-address-family
!
logging buffered 64000 informational
aaa new-model
!
!
aaa authentication login default local
aaa authorization exec default local 
!
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9300-24t
!
ip routing
!
no ip source-route
no ip domain lookup
ip domain name alumcreekmobility.com
!
login block-for 120 attempts 5 within 60
login quiet-mode access-class ACL-MGMT-VTY
login on-failure log
login on-success log
vtp mode transparent
!
license boot level network-advantage
!
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
username acmadmin privilege 15 secret 9 $9$LKFriCQFgLrAgF$w7FXaGrplcYZ1Fr.Uu/jWcilwJxHF8yYLGSmd.xZWF2
username hmyers privilege 15 secret 9 $9$ll6cb6t1XT2o6z$QRMjIOMnsK4HxZtROhK3vdPVG9ztCPA.n8Ijj3x0rw8
username warmstrong privilege 15 secret 9 $9$a7wLxETPSCybrK$0o5snGc0ODhUz87benWpHmn2ngh351ll7XJUAOXLcdI
!
redundancy
 mode sso
!
vlan 10
 name SERVERS
!
vlan 20
 name OFFICE
!
vlan 30
 name DISPATCH
!
vlan 40
 name VOICE
!
vlan 50
 name RADIO-GW
!
vlan 60
 name CAMERA-DOOR
!
vlan 70
 name WIRELESS-AP
!
vlan 80
 name SHOP-DIAG
!
vlan 99
 name MGMT
!
vlan 999
 name PARKING
!
interface Port-channel1
 description ACM-ACC-01 uplink
 switchport mode trunk
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description HV-01 hypervisor
 switchport mode trunk
!
interface GigabitEthernet1/0/2
 description HV-02 hypervisor
 switchport mode trunk
!
interface GigabitEthernet1/0/3
 description CALLSRV-A
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description CALLSRV-B
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description RECORDER-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description NVR-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description DOORSRV-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description TIME-01
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description TIME-02
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description WLC-01
 switchport access vlan 70
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description DHCP-DNS-01
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description NAS-BACKUP
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description FAXSRV
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description LOG-OLD
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
!
interface GigabitEthernet1/0/16
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description FW-01 inside
 no switchport
 ip address 10.20.254.5 255.255.255.252
!
interface GigabitEthernet1/0/24
 description ACM-VGW-01 Gi0/0/1
 no switchport
 ip address 10.20.254.1 255.255.255.252
!
interface TenGigabitEthernet1/1/1
 description ACM-ACC-01 Te1/1/1
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/2
 description ACM-ACC-01 Te1/1/2
 switchport mode trunk
 channel-group 1 mode active
!
interface TenGigabitEthernet1/1/3
 description ACM-ACC-02 Te1/1/1
 switchport mode trunk
!
interface TenGigabitEthernet1/1/4
 description ACM-ACC-03 Te1/1/1
 switchport mode trunk
!
interface TenGigabitEthernet1/1/5
!
interface TenGigabitEthernet1/1/6
!
interface TenGigabitEthernet1/1/7
!
interface TenGigabitEthernet1/1/8
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description SERVERS
 ip address 10.20.10.1 255.255.255.0
!
interface Vlan20
 description OFFICE
 ip address 10.20.20.1 255.255.255.0
 ip helper-address 10.20.10.11
!
interface Vlan30
 description DISPATCH
 ip address 10.20.30.1 255.255.255.0
 ip helper-address 10.20.10.11
!
interface Vlan40
 description VOICE
 ip address 10.20.40.1 255.255.255.0
 ip helper-address 10.20.10.11
!
interface Vlan50
 description RADIO-GW
 ip address 10.20.50.1 255.255.255.0
!
interface Vlan60
 description CAMERA-DOOR
 ip address 10.20.60.1 255.255.255.0
!
interface Vlan70
 description WIRELESS-AP
 ip address 10.20.70.1 255.255.255.0
 ip helper-address 10.20.10.11
!
interface Vlan80
 description SHOP-DIAG
 ip address 10.20.80.1 255.255.255.0
 ip helper-address 10.20.10.11
!
interface Vlan99
 description MGMT
 ip address 10.20.99.1 255.255.255.0
!
no ip http server
ip http authentication local
ip http secure-server
ip forward-protocol nd
ip route 0.0.0.0 0.0.0.0 10.20.254.6
ip route 10.20.255.1 255.255.255.255 10.20.254.2
ip ssh time-out 60
ip ssh version 2
!
ip access-list standard ACL-MGMT-VTY
 10 permit 10.20.99.10
 15 permit 10.20.20.0 0.0.0.255
 20 permit 10.20.99.20
 30 permit 10.20.250.0 0.0.0.15
 90 deny   any log
!
logging source-interface Vlan99
logging host 10.20.99.21
!
snmp-server community acmread RO
snmp-server community acmwrite RW
snmp-server location MDF, 1st floor
snmp-server contact IT desk x4100
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server host 10.20.99.20 version 2c acmread 
!
control-plane
!
banner login ^C
This system is the property of Alum Creek Mobility, Inc.
Authorized use only. Activity on this system is logged and reviewed.
Unauthorized access is prohibited and may be prosecuted.
If you are not an authorized user, disconnect now.
^C
!
line con 0
 exec-timeout 5 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class ACL-MGMT-VTY in
 exec-timeout 5 0
 transport input ssh
line vty 5 15
 exec-timeout 0 0
 transport input telnet ssh
!
ntp source Vlan99
ntp server 10.20.99.30
ntp server 10.20.99.31
!
!
end

ACM-CORE-01#exit
```

## ACM-VGW-01\_2026-07-08.txt

[Open the file](inputs/ACM-VGW-01_2026-07-08.txt) · text, 10 KB

```
ACM-VGW-01#terminal length 0
ACM-VGW-01#show clock
09:36:15.962 EDT Wed Jul 8 2026
ACM-VGW-01#show version | include Version|uptime|processor|System image|Configuration register
Cisco IOS XE Software, Version 17.09.06
Cisco IOS Software [Cupertino], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.9.6, RELEASE SOFTWARE (fc2)
ACM-VGW-01 uptime is 2 weeks, 3 days, 9 hours, 32 minutes
System image file is "bootflash:isr4300-universalk9.17.09.06.SPA.bin"
cisco ISR4331/K9 (1RU) processor with 1687137K/3071K bytes of memory.
Processor board ID FLM2512W0HB
Configuration register is 0x2102
ACM-VGW-01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): ACM-VGW-01.alumcreekmobility.com
Modulus Size : 2048 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAVNrHjD66O2yFYyAh+nTs11KdDIg8ZpLASw42qR0OXgQkM
g05c002sXpwI57Oex3f9YKttM0Sa6ncXRBlCvvm7ebJ/sJ0xJ4+rA7pYRCKv2w2jqHgYknSn
mC8z3UdPi0J92WHz+EgRN95NCFUxdK5m6+y1SzRXDbbw/TmuBCaE3P6ywUy9lRuaTom99cJY
CBbZRnGxJHd69lzmqSw/0/hUTLDc3p4NVzzYQ+Mo/L/exCVF+SL9aCUppNfq8c2ZSzJZFAud
XKCo26BO4cBm+Er95sG+y6hIiBYA+x//EGNVlFyXudHc+GUxD5B6/y/feAwW47tZ6+welCNU
Si5P6XuUzo7F81QECkPCKtMxmPtY
ACM-VGW-01#show snmp user

User name: acm-nms
Engine ID: 8000000903730A706C1B9CC5
storage-type: nonvolatile	 active
Authentication Protocol: SHA
Privacy Protocol: AES128
Group-name: ACM-NMS

ACM-VGW-01#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   198.51.100.34   YES NVRAM  up                    up
GigabitEthernet0/0/1   10.20.254.2     YES NVRAM  up                    up
GigabitEthernet0/0/2   unassigned      YES NVRAM  administratively down down
GigabitEthernet0       unassigned      YES NVRAM  administratively down down
Loopback0              10.20.255.1     YES NVRAM  up                    up
ACM-VGW-01#show running-config
Building configuration...

Current configuration : 8485 bytes
!
! Last configuration change at 14:24:07 EDT Tue Jun 23 2026 by hmyers
! NVRAM config last updated at 14:25:17 EDT Tue Jun 23 2026 by hmyers
!
version 17.9
service tcp-keepalives-in
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform punt-keepalive disable-kernel-core
!
hostname ACM-VGW-01
!
boot-start-marker
boot system bootflash:isr4300-universalk9.17.09.06.SPA.bin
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
logging buffered 64000 informational
aaa new-model
!
!
aaa authentication login default local
aaa authorization exec default local 
!
!
aaa session-id common
clock timezone EST -5 0
clock summer-time EDT recurring
!
no ip source-route
no ip domain lookup
ip domain name alumcreekmobility.com
!
login block-for 120 attempts 5 within 60
login quiet-mode access-class ACL-MGMT-VTY
login on-failure log
login on-success log
!
voice service voip
 ip address trusted list
  ipv4 0.0.0.0 0.0.0.0
 rtp-port range 16384 32766
 address-hiding
 mode border-element license capacity 46
 allow-connections sip to sip
 no supplementary-service sip moved-temporarily
 no supplementary-service sip refer
 sip
  early-offer forced
  midcall-signaling passthru
!
voice class uri CARRIER sip
 host ipv4:203.0.113.10
 host ipv4:203.0.113.11
!
voice class uri CALLSRV sip
 host ipv4:10.20.10.15
 host ipv4:10.20.10.16
!
voice class codec 1
 codec preference 1 g711ulaw
 codec preference 2 g729r8
!
voice class sip-options-keepalive 1
 description SBC monitor
 down-interval 30
 up-interval 60
 retry 3
!
voice class server-group 1
 description Midland Crossing SBCs
 ipv4 203.0.113.10 preference 1
 ipv4 203.0.113.11 preference 2
!
voice class server-group 2
 description Call servers
 ipv4 10.20.10.15 preference 1
 ipv4 10.20.10.16 preference 2
!
voice translation-rule 9
 rule 1 /^9\(911\)$/ /\1/
 rule 2 /^9\(.*\)/ /\1/
!
voice translation-profile STRIP9
 translate called 9
!
license udi pid ISR4331/K9 sn FLM2512W0HB
license boot level appxk9
license boot level uck9
license boot level securityk9
!
spanning-tree extend system-id
!
username acmadmin privilege 15 secret 9 $9$LKFriCQFgLrAgF$w7FXaGrplcYZ1Fr.Uu/jWcilwJxHF8yYLGSmd.xZWF2
username hmyers privilege 15 secret 9 $9$ll6cb6t1XT2o6z$QRMjIOMnsK4HxZtROhK3vdPVG9ztCPA.n8Ijj3x0rw8
username warmstrong privilege 15 secret 9 $9$a7wLxETPSCybrK$0o5snGc0ODhUz87benWpHmn2ngh351ll7XJUAOXLcdI
!
redundancy
 mode none
!
interface Loopback0
 description MGMT
 ip address 10.20.255.1 255.255.255.255
!
interface GigabitEthernet0/0/0
 description Midland Crossing SIP trunk MCC-CMH-20418
 ip address 198.51.100.34 255.255.255.252
 negotiation auto
!
interface GigabitEthernet0/0/1
 description ACM-CORE-01 Gi1/0/24
 ip address 10.20.254.2 255.255.255.252
 negotiation auto
!
interface GigabitEthernet0/0/2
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
ip route 10.20.0.0 255.255.0.0 10.20.254.1
ip route 203.0.113.0 255.255.255.0 198.51.100.33
ip ssh time-out 60
ip ssh version 2
!
ip access-list standard ACL-MGMT-VTY
 10 permit 10.20.99.10
 20 permit 10.20.99.20
 30 permit 10.20.250.0 0.0.0.15
 90 deny   any log
ip access-list standard ACL-MGMT-SNMP
 10 permit 10.20.99.20
 90 deny   any log
!
logging trap warnings
logging source-interface Loopback0
logging host 10.20.99.21
!
snmp-server group ACM-NMS v3 priv read ACM-RO access ACL-MGMT-SNMP
snmp-server view ACM-RO iso included
snmp-server location MDF, 1st floor
snmp-server contact IT desk x4100
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server host 10.20.99.20 version 3 priv acm-nms 
!
control-plane
!
dial-peer voice 100 voip
 description Inbound leg from carrier
 session protocol sipv2
 incoming uri via CARRIER
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 101 voip
 description Inbound leg from call servers
 session protocol sipv2
 incoming uri via CALLSRV
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/1
 voice-class sip bind media source-interface GigabitEthernet0/0/1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 110 voip
 description DIDs to call servers
 destination-pattern 61455501..
 session protocol sipv2
 session server-group 2
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/1
 voice-class sip bind media source-interface GigabitEthernet0/0/1
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 200 voip
 description Outbound 614 local
 translation-profile outgoing STRIP9
 destination-pattern 9614[2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 201 voip
 description Outbound 380 local
 translation-profile outgoing STRIP9
 destination-pattern 9380[2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 202 voip
 description Outbound 740 local
 translation-profile outgoing STRIP9
 destination-pattern 9740[2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 210 voip
 description Outbound long distance and toll free
 translation-profile outgoing STRIP9
 destination-pattern 91[2-9]..[2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 220 voip
 description Outbound international
 translation-profile outgoing STRIP9
 destination-pattern 9011T
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 911 voip
 description Emergency
 destination-pattern 911
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 933 voip
 description 911 address read-back test
 destination-pattern 933
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 dtmf-relay rtp-nte
 no vad
!
dial-peer voice 9911 voip
 description Emergency with access code
 translation-profile outgoing STRIP9
 destination-pattern 9911
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 dtmf-relay rtp-nte
 no vad
!
sip-ua
 retry invite 2
 timers trying 150
!
banner login ^C
This system is the property of Alum Creek Mobility, Inc.
Authorized use only. Activity on this system is logged and reviewed.
Unauthorized access is prohibited and may be prosecuted.
If you are not an authorized user, disconnect now.
^C
!
line con 0
 exec-timeout 5 0
 logging synchronous
 stopbits 1
line vty 0 4
 exec-timeout 5 0
 transport input ssh
line vty 5 15
 exec-timeout 5 0
 transport input ssh
!
ntp source Loopback0
ntp server 10.20.99.30
ntp server 10.20.99.31
!
!
end

ACM-VGW-01#exit
```

## ACM\_network\_record.xlsx

[Open the file](inputs/ACM_network_record.xlsx) · Excel workbook, 21 KB

**Sheet: Ports**

| Switch | Port | Use | Type | Connected device | Data VLAN | Voice VLAN | Addressing | Static IP | Room | Jack | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ACM-CORE-01 | Gi1/0/1 | In use | Trunk | HV-01 hypervisor |   |   |   |   | MDF |   | Trunk T4 |
| ACM-CORE-01 | Gi1/0/2 | In use | Trunk | HV-02 hypervisor |   |   |   |   | MDF |   | Trunk T5 |
| ACM-CORE-01 | Gi1/0/3 | In use | Access | CALLSRV-A | 10 |   | Static | 10.20.10.15 | MDF | Rack 2 |   |
| ACM-CORE-01 | Gi1/0/4 | In use | Access | CALLSRV-B | 10 |   | Static | 10.20.10.16 | MDF | Rack 1 |   |
| ACM-CORE-01 | Gi1/0/5 | In use | Access | RECORDER-01 | 10 |   | Static | 10.20.10.18 | MDF | Rack 2 |   |
| ACM-CORE-01 | Gi1/0/6 | In use | Access | NVR-01 | 10 |   | Static | 10.20.10.22 | MDF | Rack 1 |   |
| ACM-CORE-01 | Gi1/0/7 | In use | Access | DOORSRV-01 | 10 |   | Static | 10.20.10.23 | MDF | Rack 2 |   |
| ACM-CORE-01 | Gi1/0/8 | In use | Access | TIME-01 | 99 |   | Static | 10.20.99.30 | MDF | Rack 1 |   |
| ACM-CORE-01 | Gi1/0/9 | In use | Access | TIME-02 | 99 |   | Static | 10.20.99.31 | MDF | Rack 2 |   |
| ACM-CORE-01 | Gi1/0/10 | In use | Access | WLC-01 | 70 |   | Static | 10.20.70.5 | MDF | Rack 1 |   |
| ACM-CORE-01 | Gi1/0/11 | In use | Access | DHCP-DNS-01 | 10 |   | Static | 10.20.10.11 | MDF | Rack 2 |   |
| ACM-CORE-01 | Gi1/0/12 | In use | Access | NAS-BACKUP | 10 |   | Static | 10.20.10.30 | MDF | Rack 1 |   |
| ACM-CORE-01 | Gi1/0/13 | Unused |   |   |   |   |   |   | MDF |   | Old fax server, pulled Feb 2026 |
| ACM-CORE-01 | Gi1/0/14 | Unused |   |   |   |   |   |   | MDF |   | LOG-OLD, retired Mar 2026 |
| ACM-CORE-01 | Gi1/0/15 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/16 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/17 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/18 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/19 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/20 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/21 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/22 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Gi1/0/23 | In use | Routed | FW-01 inside |   |   |   |   | MDF |   | Routed port, 10.20.254.4/30 |
| ACM-CORE-01 | Gi1/0/24 | In use | Routed | ACM-VGW-01 Gi0/0/1 |   |   |   |   | MDF |   | Routed port, 10.20.254.0/30 |
| ACM-CORE-01 | Te1/1/1 | In use | Trunk | ACM-ACC-01 Te1/1/1 |   |   |   |   | MDF |   | Trunk T1, Po1 member |
| ACM-CORE-01 | Te1/1/2 | In use | Trunk | ACM-ACC-01 Te1/1/2 |   |   |   |   | MDF |   | Trunk T1, Po1 member |
| ACM-CORE-01 | Te1/1/3 | In use | Trunk | ACM-ACC-02 Te1/1/1 |   |   |   |   | MDF |   | Trunk T2 |
| ACM-CORE-01 | Te1/1/4 | In use | Trunk | ACM-ACC-03 Te1/1/1 |   |   |   |   | MDF |   | Trunk T3 |
| ACM-CORE-01 | Te1/1/5 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Te1/1/6 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Te1/1/7 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-CORE-01 | Te1/1/8 | Unused |   |   |   |   |   |   | MDF |   |   |
| ACM-ACC-01 | Gi1/0/1 | In use | Access | DSP-POS01 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-01 |   |
| ACM-ACC-01 | Gi1/0/2 | In use | Access | DSP-POS02 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-02 |   |
| ACM-ACC-01 | Gi1/0/3 | In use | Access | DSP-POS03 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-03 |   |
| ACM-ACC-01 | Gi1/0/4 | In use | Access | DSP-POS04 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-04 |   |
| ACM-ACC-01 | Gi1/0/5 | In use | Access | DSP-POS05 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-05 |   |
| ACM-ACC-01 | Gi1/0/6 | In use | Access | DSP-POS06 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-06 |   |
| ACM-ACC-01 | Gi1/0/7 | In use | Access | DSP-POS07 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-07 |   |
| ACM-ACC-01 | Gi1/0/8 | In use | Access | DSP-POS08 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-08 |   |
| ACM-ACC-01 | Gi1/0/9 | In use | Access | DSP-POS09 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-09 |   |
| ACM-ACC-01 | Gi1/0/10 | In use | Access | DSP-POS10 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-10 |   |
| ACM-ACC-01 | Gi1/0/11 | In use | Access | DSP-POS11 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-11 |   |
| ACM-ACC-01 | Gi1/0/12 | In use | Access | DSP-POS12 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-12 |   |
| ACM-ACC-01 | Gi1/0/13 | In use | Access | DSP-POS13 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-13 |   |
| ACM-ACC-01 | Gi1/0/14 | In use | Access | DSP-POS14 console + phone | 30 | 40 | DHCP |   | Dispatch floor | D-14 |   |
| ACM-ACC-01 | Gi1/0/15 | In use | Access | RGW-1 radio gateway | 50 |   | Static | 10.20.50.11 | Radio closet | R-01 |   |
| ACM-ACC-01 | Gi1/0/16 | In use | Access | RGW-2 radio gateway | 50 |   | Static | 10.20.50.12 | Radio closet | R-02 |   |
| ACM-ACC-01 | Gi1/0/17 | In use | Access | RGW-3 radio gateway | 50 |   | Static | 10.20.50.13 | Radio closet | R-03 |   |
| ACM-ACC-01 | Gi1/0/18 | In use | Access | RGW-4 radio gateway | 50 |   | Static | 10.20.50.14 | Radio closet | R-04 |   |
| ACM-ACC-01 | Gi1/0/19 | In use | Access | RGW-5 radio gateway | 50 |   | Static | 10.20.50.15 | Radio closet | R-05 |   |
| ACM-ACC-01 | Gi1/0/20 | In use | Access | RGW-6 radio gateway | 50 |   | Static | 10.20.50.16 | Radio closet | R-06 |   |
| ACM-ACC-01 | Gi1/0/21 | In use | Access | DSP-SUP1 desk + phone | 20 | 40 | DHCP |   | Dispatch supervisors | D-21 |   |
| ACM-ACC-01 | Gi1/0/22 | In use | Access | DSP-SUP2 desk + phone | 20 | 40 | DHCP |   | Dispatch supervisors | D-22 |   |
| ACM-ACC-01 | Gi1/0/23 | In use | Access | AP-DSP-1 | 70 |   | DHCP |   | Dispatch ceiling | C-01 |   |
| ACM-ACC-01 | Gi1/0/24 | In use | Access | AP-DSP-2 | 70 |   | DHCP |   | Dispatch ceiling | C-02 |   |
| ACM-ACC-01 | Gi1/0/25 | In use | Access | Wall display PC 1 | 30 |   | DHCP |   | Dispatch floor | D-25 |   |
| ACM-ACC-01 | Gi1/0/26 | In use | Access | Wall display PC 2 | 30 |   | DHCP |   | Dispatch floor | D-26 |   |
| ACM-ACC-01 | Gi1/0/27 | In use | Access | PRT-DSP printer | 20 |   | Static | 10.20.20.61 | Dispatch floor | D-27 |   |

… (105 more rows in the original file)

**Sheet: VLANs**

| VLAN | Name | Subnet | Gateway (CORE-01) | Addressing | Present on | Use |
|---|---|---|---|---|---|---|
| 10 | SERVERS | 10.20.10.0/24 | 10.20.10.1 | Static | CORE | Servers and appliances in the MDF |
| 20 | OFFICE | 10.20.20.0/24 | 10.20.20.1 | DHCP | CORE, ACC-01, ACC-02, ACC-03 | Office, billing and shop desk PCs, printers |
| 30 | DISPATCH | 10.20.30.0/24 | 10.20.30.1 | DHCP | CORE, ACC-01 | Dispatch consoles and wall displays |
| 40 | VOICE | 10.20.40.0/24 | 10.20.40.1 | DHCP | CORE, ACC-01, ACC-02, ACC-03 | Desk and console phones |
| 50 | RADIO-GW | 10.20.50.0/24 | 10.20.50.1 | Static | CORE, ACC-01 | Radio-over-IP gateways to the two-way base stations |
| 60 | CAMERA-DOOR | 10.20.60.0/24 | 10.20.60.1 | Static | CORE, ACC-02, ACC-03 | Cameras and door controllers |
| 70 | WIRELESS-AP | 10.20.70.0/24 | 10.20.70.1 | DHCP | CORE, ACC-01, ACC-02, ACC-03 | Access points and wireless controller |
| 80 | SHOP-DIAG | 10.20.80.0/24 | 10.20.80.1 | DHCP | CORE, ACC-03 | Vehicle diagnostic benches |
| 99 | MGMT | 10.20.99.0/24 | 10.20.99.1 | Static | All switches | Switch management, time servers, management VMs |
| 998 | NATIVE | none | none | none | All switches | Native VLAN on trunks, no devices. New, not yet created. |
| 999 | PARKING | none | none | none | All switches | Unused ports. Missing on ACC-03. |

**Sheet: Trunks**

| Trunk | End A | End B | VLANs to carry (tagged) | Notes |
|---|---|---|---|---|
| T1 | ACM-CORE-01 Po1 (Te1/1/1-2) | ACM-ACC-01 Po1 (Te1/1/1-2) | 20,30,40,50,70,99 | LACP |
| T2 | ACM-CORE-01 Te1/1/3 | ACM-ACC-02 Te1/1/1 | 20,40,60,70,99 |   |
| T3 | ACM-CORE-01 Te1/1/4 | ACM-ACC-03 Te1/1/1 | 20,40,60,70,80,99 |   |
| T4 | ACM-CORE-01 Gi1/0/1 | HV-01 | 10,99 | All port groups on HV-01 are tagged |
| T5 | ACM-CORE-01 Gi1/0/2 | HV-02 | 10,99 | All port groups on HV-02 are tagged |

**Sheet: Hosts**

| Name | Address | Role |
|---|---|---|
| ACM-CORE-01 | 10.20.99.1 | C9300-24T, core switch, MDF |
| ACM-ACC-01 | 10.20.99.11 | C9200L-48P-4X, dispatch, IDF-1 |
| ACM-ACC-02 | 10.20.99.12 | C9200L-48P-4X, offices and billing, IDF-2 |
| ACM-ACC-03 | 10.20.99.13 | C9200L-24P-4X, garage, IDF-3 |
| ACM-VGW-01 | 10.20.255.1 | ISR4331, SIP voice gateway (CUBE), MDF. Managed on Loopback0 |
| ACM-JUMP-01 | 10.20.99.10 | Jump host, VM. All change work is done from here |
| ACM-NMS-01 | 10.20.99.20 | Network monitoring and nightly config backup, VM |
| ACM-LOG-01 | 10.20.99.21 | Syslog server, VM |
| TIME-01 | 10.20.99.30 | Time server. Key 10 loaded |
| TIME-02 | 10.20.99.31 | Time server. Key 10 loaded |
| On-call VPN pool | 10.20.250.0/28 | On-call staff, arrives through FW-01 |
| DHCP-DNS-01 | 10.20.10.11 | DHCP and DNS for all VLANs |
| CALLSRV-A | 10.20.10.15 | Call server, primary |
| CALLSRV-B | 10.20.10.16 | Call server, secondary |
| RECORDER-01 | 10.20.10.18 | Dispatch voice and radio recorder |
| NVR-01 | 10.20.10.22 | Camera recorder |
| DOORSRV-01 | 10.20.10.23 | Door access server |
| NAS-BACKUP | 10.20.10.30 | Backup storage |
| LOG-OLD | 10.20.10.9 | Old log and time server. Retired March 2026, powered off |
| FW-01 | 10.20.254.6 | Firewall, inside address |

**Sheet: Restricted VLAN flows**

| Flow | VLAN | Started by | To | Service | Notes |
|---|---|---|---|---|---|
| 50-1 | 50 | Dispatch consoles 10.20.30.0/24 | Radio gateways 10.20.50.0/24 | TCP 5060 on the gateway | SIP, consoles open the session |
| 50-2 | 50 | Dispatch consoles 10.20.30.0/24 | Radio gateways 10.20.50.0/24 | UDP 10000-10999 at both ends | Radio audio, both directions |
| 50-3 | 50 | Radio gateways 10.20.50.0/24 | RECORDER-01 | UDP 9000-9099 on the recorder | Audio copy, one way |
| 50-4 | 50 | Radio gateways 10.20.50.0/24 | TIME-01, TIME-02 | UDP 123 | Time |
| 50-5 | 50 | Radio gateways 10.20.50.0/24 | ACM-LOG-01 | UDP 514 | Syslog, one way |
| 50-6 | 50 | ACM-NMS-01 | Radio gateways 10.20.50.0/24 | UDP 161 on the gateway | SNMP polling |
| 50-7 | 50 | ACM-NMS-01 | Radio gateways 10.20.50.0/24 | ICMP echo | Up/down check |
| 50-8 | 50 | ACM-JUMP-01 | Radio gateways 10.20.50.0/24 | TCP 443 on the gateway | Gateway admin page |
| 60-1 | 60 | NVR-01 | Cameras and door controllers 10.20.60.0/24 | TCP 554 on the camera | RTSP, video comes back inside the same session |
| 60-2 | 60 | NVR-01 | Cameras and door controllers 10.20.60.0/24 | TCP 443 on the camera | Camera control |
| 60-3 | 60 | Door controllers 10.20.60.41, .42, .43 | DOORSRV-01 | TCP 4070 on the server | Controllers open the session |
| 60-4 | 60 | Cameras and door controllers 10.20.60.0/24 | TIME-01, TIME-02 | UDP 123 | Time |
| 60-5 | 60 | ACM-NMS-01 | Cameras and door controllers 10.20.60.0/24 | UDP 161 on the device | SNMP polling |
| 60-6 | 60 | ACM-NMS-01 | Cameras and door controllers 10.20.60.0/24 | ICMP echo | Up/down check |
| 60-7 | 60 | ACM-JUMP-01 | Cameras and door controllers 10.20.60.0/24 | TCP 443 on the device | Device admin page |

**Sheet: SIP trunk**

| Item | Value |
|---|---|
| Carrier | Midland Crossing Communications, Columbus, OH |
| Circuit | MCC-CMH-20418, 46 call paths, G.711 and G.729 |
| Carrier SBC, primary | 203.0.113.10, SIP over UDP, port 5060 at both ends |
| Carrier SBC, secondary | 203.0.113.11, SIP over UDP, port 5060 at both ends |
| Carrier media | 203.0.113.64/27, UDP, any source port |
| Customer address | 198.51.100.34/30 on ACM-VGW-01 Gi0/0/0, carrier side is 198.51.100.33 |
| Customer media ports | UDP 16384-32766 |
| Carrier monitoring | 203.0.113.5 pings the customer address every minute |
| Numbers | 614-555-0100 through 0199 |
| Dialing | Users dial 9, then 10 digits local or 1+10 long distance. The gateway strips the 9 |
| 911 test | 933 reads back the registered address |
| From the carrier turn-up sheet dated 11/18/2024 |   |

## NDS-03\_Network\_Device\_Security\_Standard\_r4.docx

[Open the file](inputs/NDS-03_Network_Device_Security_Standard_r4.docx) · Word document, 40 KB

| **Document**   | NDS-03, revision 4                                                 |
|----------------|--------------------------------------------------------------------|
| **Effective**  | June 1, 2026                                                       |
| **Owner**      | Angela Crawford, Communications and IT Manager                     |
| **Applies to** | All switches and voice gateways at 2260 Refugee Road, Columbus, OH |

#### 1. Scope

These controls apply to every Cisco switch and voice gateway Alum Creek Mobility runs. Addresses, VLANs, ports and trunks are kept in the ACM network record, which is the authority on what each port is for. User accounts and passwords are covered by NDS-02. Wired 802.1X and dynamic ARP inspection are not part of this revision.

#### 2. Management access (all devices)

| **No.** | **Control**                     | **Requirement**                                                                                                                                                                                                                                                                  |
|---------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2.1     | **SSH only**                    | SSH version 2. SSH is the only inbound transport on every VTY line, 0 through 15. Telnet is off.                                                                                                                                                                                 |
| 2.2     | **SSH host key**                | RSA, 3072 bits or longer, in a key pair named SSH-3072 that is assigned to SSH.                                                                                                                                                                                                  |
| 2.3     | **Session timeouts**            | Console and all VTY lines disconnect after 5 minutes idle. SSH negotiation timeout is 60 seconds with 3 retries.                                                                                                                                                                 |
| 2.4     | **Management source addresses** | Standard access list ACL-MGMT-VTY, applied inbound on every VTY line. It permits ACM-JUMP-01, ACM-NMS-01 and the on-call VPN pool. Everything else is denied and logged.                                                                                                         |
| 2.5     | **Web server off**              | HTTP and HTTPS servers are both disabled.                                                                                                                                                                                                                                        |
| 2.6     | **SNMPv3 only**                 | Group ACM-NMS at authPriv, user acm-nms, SHA authentication, AES-128 privacy, read view ACM-RO (iso), no write view. The group is limited to ACM-NMS-01 by access list ACL-MGMT-SNMP. Traps go to ACM-NMS-01 as version 3 authPriv. No v1 or v2c community or trap host remains. |
| 2.7     | **Failed-login throttle**       | Logins are blocked for 120 seconds after 5 failures within 60 seconds. Sources in ACL-MGMT-VTY stay allowed during the block. Failures are logged.                                                                                                                               |
| 2.8     | **Login banner**                | The text in section 9 as the login banner, word for word. No other banner.                                                                                                                                                                                                       |
| 2.9     | **General services**            | IP source routing off. Password encryption service on. TCP keepalives on for inbound sessions.                                                                                                                                                                                   |

#### 3. Logging and time (all devices)

| **No.** | **Control**                  | **Requirement**                                                                                                                                                                                                                                                |
|---------|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.1     | **Central logging**          | Syslog to ACM-LOG-01 at informational level, sourced from the management interface (VLAN 99 on switches, Loopback0 on the voice gateway). Local buffer 64000 bytes at informational. Log timestamps show date, time, milliseconds and time zone in local time. |
| 3.2     | **Authenticated time**       | NTP from TIME-01 and TIME-02 only, authenticated with key 10, HMAC-SHA2-256, sourced from the management interface.                                                                                                                                            |
| 3.3     | **Configuration change log** | Every configuration command is logged with the user who entered it, kept for 500 entries, sent to syslog, with passwords and keys hidden.                                                                                                                      |

#### 4. Switch ports (all switches)

| **No.** | **Control**             | **Requirement**                                                                                                                                                                                                   |
|---------|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.1     | **Access ports in use** | Static access mode with DTP negotiation off. PortFast and BPDU guard on. Port security on: 3 addresses, violation mode restrict, 5-minute inactivity aging. VLANs as in the network record.                       |
| 4.2     | **Unused ports**        | Every port the network record lists as unused, including unused uplink ports: described UNUSED, static access mode in VLAN 999, no voice VLAN, shut down.                                                         |
| 4.3     | **Trunks**              | Static trunk mode with DTP negotiation off. Native VLAN 998. Allowed VLANs are exactly those listed for the trunk in the network record. VLANs 998 and 999 exist on every switch.                                 |
| 4.4     | **DHCP snooping**       | Access switches only, not the core. On for every DHCP VLAN present on the switch. Option 82 insertion off. Only the uplink to the core is trusted. Access ports in use are limited to 15 DHCP packets per second. |

#### 5. Restricted VLANs (core switch)

Extended access lists on the VLAN interfaces, one inbound and one outbound for each VLAN. They permit the flows in the network record and their return traffic. Everything else is denied and logged.

| **No.** | **Control**                 | **Requirement**                                 |
|---------|-----------------------------|-------------------------------------------------|
| 5.1     | **Radio gateway VLAN 50**   | ACL-V50-IN and ACL-V50-OUT on interface Vlan50. |
| 5.2     | **Camera and door VLAN 60** | ACL-V60-IN and ACL-V60-OUT on interface Vlan60. |

#### 6. Voice gateway

| **No.** | **Control**                | **Requirement**                                                                                                                                                                                                                                      |
|---------|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6.1     | **SIP trusted list**       | Only the two carrier SBCs and the two call servers. Calls from any other address are dropped without a reply.                                                                                                                                        |
| 6.2     | **Carrier-side filter**    | Extended access list ACL-CARRIER-IN, inbound on the carrier interface. It permits SIP from the carrier SBCs, media from the carrier media range to the customer media ports, and ping from carrier monitoring. Everything else is denied and logged. |
| 6.3     | **Carrier-side interface** | CDP, ICMP redirects, ICMP unreachables and proxy ARP are off on the carrier interface.                                                                                                                                                               |
| 6.4     | **Blocked destinations**   | No outbound dial peer matches international (011) or 900 numbers. Local, other long distance and toll-free calls are unaffected. 911, 9911 and 933 are never altered or blocked.                                                                     |

#### 7. Approved exceptions

| **Number** | **Where**           | **Exception**                                                                                   | **Expires** |
|------------|---------------------|-------------------------------------------------------------------------------------------------|-------------|
| EX-2026-03 | ACM-ACC-02 Gi1/0/36 | Training room 8-port desk switch. Port security limit is 10 addresses. The rest of 4.1 applies. | 12/31/2026  |
| EX-2026-04 | ACM-ACC-03 Gi1/0/14 | Diagnostic bench hub. Port security limit is 6 addresses. The rest of 4.1 applies.              | 12/31/2026  |

#### 8. Change scripts

1.  One plain-text file per device, named with the change number and the device, for example CHG-2026-0000_ACM-XXX-01.txt.

2.  Parts, in order: header, pre-checks, changes, checks after the change, backout. Notes are IOS comment lines starting with an exclamation mark, so each part can be pasted as it stands.

3.  Changes are labeled with the control number they close. A script holds only what that device needs. Settings that already meet the standard are left alone.

4.  Commands are ordered so that the SSH session from ACM-JUMP-01 stays up throughout.

5.  Keys and passwords never appear in a script. Use the placeholders \<\<SNMP_AUTH\>\>, \<\<SNMP_PRIV\>\> and \<\<NTP_KEY_10\>\>. They are filled from the vault during the window.

6.  The configuration is saved to startup only after the checks pass.

7.  Backout returns the device to the configuration it had before the change.

#### 9. Login banner text

> This system is the property of Alum Creek Mobility, Inc.
>
> Authorized use only. Activity on this system is logged and reviewed.
>
> Unauthorized access is prohibited and may be prosecuted.
>
> If you are not an authorized user, disconnect now.

#### Revision history

| **Rev.** | **Date**          | **Change**                                              |
|----------|-------------------|---------------------------------------------------------|
| 1        | March 4, 2022     | First issue                                             |
| 2        | February 13, 2024 | Added section 6 for the SIP gateway                     |
| 3        | May 19, 2025      | SNMPv3 and authenticated NTP required                   |
| 4        | June 1, 2026      | RSA 3072, restricted VLANs (section 5), exception table |

## NDS-03\_checklist\_CHG-2026-0147.xlsx

[Open the file](inputs/NDS-03_checklist_CHG-2026-0147.xlsx) · Excel workbook, 9 KB

**Sheet: Checklist**

| NDS-03 device checklist |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change number |   | CHG-2026-0147 |   |   |   |   |   |
| Standard |   | NDS-03 revision 4 |   |   |   |   |   |
| Devices |   | ACM-CORE-01, ACM-ACC-01, ACM-ACC-02, ACM-ACC-03, ACM-VGW-01 |   |   |   |   |   |
| Captures reviewed |   | July 8, 2026 |   |   |   |   |   |
| Completed by |   |   |   |   |   |   |   |
| Date completed |   |   |   |   |   |   |   |
| Device | Control | Requirement | As found | What was found | Ports or lines affected | Expected after change | Checked in window (HM) |
| ACM-CORE-01 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet |   |   |   |   |   |
| ACM-CORE-01 | 2.2 | SSH host key. RSA host key, 3072 bits or longer |   |   |   |   |   |
| ACM-CORE-01 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout |   |   |   |   |   |
| ACM-CORE-01 | 2.4 | Management source addresses. VTY lines limited to approved management sources |   |   |   |   |   |
| ACM-CORE-01 | 2.5 | Web server off. HTTP and HTTPS servers off |   |   |   |   |   |
| ACM-CORE-01 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities |   |   |   |   |   |
| ACM-CORE-01 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds |   |   |   |   |   |
| ACM-CORE-01 | 2.8 | Login banner. Approved login banner, no other banner |   |   |   |   |   |
| ACM-CORE-01 | 2.9 | General services. Source routing off, password encryption and keepalives on |   |   |   |   |   |
| ACM-CORE-01 | 3.1 | Central logging. Syslog to ACM-LOG-01 |   |   |   |   |   |
| ACM-CORE-01 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 |   |   |   |   |   |
| ACM-CORE-01 | 3.3 | Configuration change log. Configuration changes logged to syslog |   |   |   |   |   |
| ACM-CORE-01 | 4.1 | Access ports in use. In-use access ports hardened |   |   |   |   |   |
| ACM-CORE-01 | 4.2 | Unused ports. Unused ports shut and parked |   |   |   |   |   |
| ACM-CORE-01 | 4.3 | Trunks. Trunks limited, native VLAN 998 |   |   |   |   |   |
| ACM-CORE-01 | 5.1 | Radio gateway VLAN 50. VLAN 50 limited to approved flows |   |   |   |   |   |
| ACM-CORE-01 | 5.2 | Camera and door VLAN 60. VLAN 60 limited to approved flows |   |   |   |   |   |
| ACM-ACC-01 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet |   |   |   |   |   |
| ACM-ACC-01 | 2.2 | SSH host key. RSA host key, 3072 bits or longer |   |   |   |   |   |
| ACM-ACC-01 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout |   |   |   |   |   |
| ACM-ACC-01 | 2.4 | Management source addresses. VTY lines limited to approved management sources |   |   |   |   |   |
| ACM-ACC-01 | 2.5 | Web server off. HTTP and HTTPS servers off |   |   |   |   |   |
| ACM-ACC-01 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities |   |   |   |   |   |
| ACM-ACC-01 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds |   |   |   |   |   |
| ACM-ACC-01 | 2.8 | Login banner. Approved login banner, no other banner |   |   |   |   |   |
| ACM-ACC-01 | 2.9 | General services. Source routing off, password encryption and keepalives on |   |   |   |   |   |
| ACM-ACC-01 | 3.1 | Central logging. Syslog to ACM-LOG-01 |   |   |   |   |   |
| ACM-ACC-01 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 |   |   |   |   |   |
| ACM-ACC-01 | 3.3 | Configuration change log. Configuration changes logged to syslog |   |   |   |   |   |
| ACM-ACC-01 | 4.1 | Access ports in use. In-use access ports hardened |   |   |   |   |   |
| ACM-ACC-01 | 4.2 | Unused ports. Unused ports shut and parked |   |   |   |   |   |
| ACM-ACC-01 | 4.3 | Trunks. Trunks limited, native VLAN 998 |   |   |   |   |   |
| ACM-ACC-01 | 4.4 | DHCP snooping. DHCP snooping on DHCP VLANs |   |   |   |   |   |
| ACM-ACC-02 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet |   |   |   |   |   |
| ACM-ACC-02 | 2.2 | SSH host key. RSA host key, 3072 bits or longer |   |   |   |   |   |
| ACM-ACC-02 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout |   |   |   |   |   |
| ACM-ACC-02 | 2.4 | Management source addresses. VTY lines limited to approved management sources |   |   |   |   |   |
| ACM-ACC-02 | 2.5 | Web server off. HTTP and HTTPS servers off |   |   |   |   |   |
| ACM-ACC-02 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities |   |   |   |   |   |
| ACM-ACC-02 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds |   |   |   |   |   |
| ACM-ACC-02 | 2.8 | Login banner. Approved login banner, no other banner |   |   |   |   |   |
| ACM-ACC-02 | 2.9 | General services. Source routing off, password encryption and keepalives on |   |   |   |   |   |
| ACM-ACC-02 | 3.1 | Central logging. Syslog to ACM-LOG-01 |   |   |   |   |   |
| ACM-ACC-02 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 |   |   |   |   |   |
| ACM-ACC-02 | 3.3 | Configuration change log. Configuration changes logged to syslog |   |   |   |   |   |
| ACM-ACC-02 | 4.1 | Access ports in use. In-use access ports hardened |   |   |   |   |   |
| ACM-ACC-02 | 4.2 | Unused ports. Unused ports shut and parked |   |   |   |   |   |
| ACM-ACC-02 | 4.3 | Trunks. Trunks limited, native VLAN 998 |   |   |   |   |   |
| ACM-ACC-02 | 4.4 | DHCP snooping. DHCP snooping on DHCP VLANs |   |   |   |   |   |
| ACM-ACC-03 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet |   |   |   |   |   |
| ACM-ACC-03 | 2.2 | SSH host key. RSA host key, 3072 bits or longer |   |   |   |   |   |
| ACM-ACC-03 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout |   |   |   |   |   |

… (29 more rows in the original file)
