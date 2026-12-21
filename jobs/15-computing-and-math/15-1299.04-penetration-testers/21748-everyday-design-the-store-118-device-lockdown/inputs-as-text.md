# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-STD-014\_store\_network\_standard.pdf

[Open the file](inputs/NET-STD-014_store_network_standard.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
NET-STD-014 rev 3.2   Internal
Page 1
Store Network Standard
NET-STD-014, rev 3.2, 14 November 2025. Owner: Sergio Matthews, Network Engineering. Larkspur Markets,
Denver, CO
1. Scope
Applies to the switch, VLANs and addressing in all 41 stores. Anything different at a store needs an approved
change.
2. VLANs and addressing
Each store has one /16, 10.store.0.0/16, so store 118 is 10.118.0.0/16. The third octet is the VLAN ID. Subnets are
/24 and the gateway is .1 on the store switch. Static hosts start at .10. PCs, phones and APs use DHCP from HQ.
VLAN 20 devices are static.
VLAN
Name
Subnet
Use
10
STORE-OFFICE
10.store.10.0/24
Office, pricing and receiving PCs
20
STORE-DEVICES
10.store.20.0/24
Everything that is not a PC, phone, AP or
register
30
POS
10.store.30.0/24
Registers and self checkout. PCI, change
control PCI-07
40
VOICE
10.store.40.0/24
Phones
60
AP
10.store.60.0/24
Access points, tunneled to the HQ controller
99
MGMT
10.store.99.0/24
Switch management
210-219
Not assigned
10.store.210.0/24 to .219.0/24
Held for device segments
999
PARKING
None
Unused ports, shut down
3. HQ services
Service
Address
Notes
DNS
10.10.5.10, 10.10.6.10
NTP
10.10.5.11
DHCP
10.10.5.12
TACACS+
10.10.5.15
Switch logins
Mail relay
10.10.5.25
relay.larkspurmarkets.com, tcp/25 from inside, no login
PRTG monitoring
10.10.5.40
SNMP polling, traps and ping
Switch config backup
10.10.5.41
Nightly, SSH
Syslog and flow collector
10.10.5.42
udp/514, udp/2055
Jump host
10.10.5.60
All admin access to stores starts here
Nessus
10.10.5.70
Monthly scan, first Sunday
Print server
10.10.6.20
UltraSite (refrigeration)
10.10.40.21
Scale server
10.10.40.35
Label server
10.10.40.36
Access control server
10.10.40.50
POS servers
10.10.30.0/24
PCI

--- page 2 of 2 ---
NET-STD-014 rev 3.2   Internal
Page 2
Service
Address
Notes
Loss Prevention desks
10.10.22.0/24
Contractor VPN pool
10.60.8.0/28
Frostline Refrigeration only
4. Access lists
• Extended, named ACL-VLAN NAME-IN and ACL-VLAN NAME-OUT. IN is traffic coming from the VLAN into the
switch. OUT is traffic going from the switch to the VLAN.
• One remark per block that says what the lines are for and who asked.
• Name single hosts and servers. Use a whole subnet only when the whole subnet needs it.
• End with an explicit deny ip any any log.
5. Switch ports
• Every used port has a description that matches the asset name.
• Access ports are fixed as access, with portfast and BPDU guard.
• Unused ports go in VLAN 999 and are shut down.
6. Switch administration
• SSH only, from the jump host and the config backup server. Logins go through TACACS+, with one local account
(netadmin) for when it is down.
• No web interface. No Smart Install.
• SNMPv3 with authentication and encryption, from PRTG only.
7. Change files
• Plain text in IOS syntax, in the order it gets pasted. Notes to the person pasting go on lines starting with an
exclamation mark.
• The back-out goes in the same file, at the end, under its own heading.
• No passwords, keys or community strings. Put a marker such as <<SNMP-AUTH>> and the engineer fills it in from
the vault.
• Save to startup only after the checks pass.
Revision history
Rev
Date
Change
3.2
14 Nov 2025
Held VLANs 210-219. Added contractor VPN pool
3.1
3 Mar 2025
SNMPv3 required for new stores
3.0
19 Aug 2024
Web interface and Smart Install not allowed. Existing stores to follow at refresh
```

## RE\_Store\_118\_what\_do\_your\_devices\_talk\_to.eml

[Open the file](inputs/RE_Store_118_what_do_your_devices_talk_to.eml) · email, 6 KB

```
From: Sergio Matthews <smatthews@larkspurmarkets.com>
To: Emily Mills <emills@larkspurmarkets.com>
Cc: Samuel Reyes <sreyes@larkspurmarkets.com>, Keisha Martinez <kmartinez@larkspurmarkets.com>, Janet Taylor <jtaylor@larkspurmarkets.com>, Thomas Shaw <tshaw@larkspurmarkets.com>
Date: Fri, 10 Apr 2026 10:31:44 -0600
Subject: RE: Store 118 - what do your devices talk to?

Last one in, sorry. Two files attached, the switch capture from this morning and the flow export. I blanked the password hashes but left the SNMP strings in since they have to come out anyway.

About the flow export. It's collected where traffic gets routed on the switch, so anything between two boxes inside VLAN 20 won't show up. Replies are folded in, each line is whoever started the conversation and what they hit. "multi" in the port column means more than 50 ports, which is the scanner or your test laptop.

For the new segments:
- VLANs 210 to 219 are free in every store, see NET-STD-014 for the numbering. Use as many as you need.
- The WAN and the HQ firewall both treat the store as 10.118.0.0/16, so nothing to change on that side.
- The 3850 won't do reflexive ACLs, so plan on plain stateless ones. Private VLANs, protected ports and port ACLs all work on it.
- Don't touch the POS VLAN or its ACLs. That's under PCI-07 and needs its own change.
- Everything in VLAN 20 has a static address. Give me an old to new list and each owner will re-address their stuff and fix their server on the night.
- I can load 16.12.10a in the same window. Figure 20 minutes with the whole store offline.

Sergio

On Thu, Apr 9, 2026 at 3:48 PM, Samuel Reyes wrote:
> UPS cards: PRTG polls them over SNMP and they send traps back to it. They take time from the HQ NTP server. I log in from the jump host, and once the new firmware is on I only need HTTPS and SSH. I'll set up SNMPv3 users in PRTG for the cards and for the switch, just tell me what names you want. The switch is still on "public" today. Nobody has used the RW string since we retired Prime.
>
> One that's easy to miss: the NVR runs PowerChute and shuts itself down off UPS-118-02. The NVR logs in to the card's web port (80 today, it can be flipped to 443) and the card sends its status to the NVR on udp/3052. If those two end up in different segments that still has to work.
>
> PRTG also pings every device in the store, please keep that.
>
> Nessus (10.10.5.70) does its monthly run on the first Sunday. It should still be able to reach everything on all ports, except the scales and the E2, which we skip because they fall over.
>
> Samuel
>
> On Wed, Apr 8, 2026 at 4:20 PM, Keisha Martinez wrote:
>> Scales: the scale server pushes prices during the day (5001) and the scales send their totals back to it (5002). At 2 AM it copies the ad images and that day's price file to each scale over the Windows share, so I do need 445 from that one server. That job can't be missed, if it fails the store opens with yesterday's prices. The five scales also sync with each other on tcp/5010, any one to any other. Nothing else. The remote desktop session on 13 March was me being lazy, we can do that at the scale.
>>
>> Label printers: jobs only come from the label server. I get into the web page from the jump host, HTTPS is fine.
>>
>> Laser printers: jobs and toner status go through the print server. Scan to email goes out through the mail relay, and they look the relay up by name. Web page from the jump host. The pricing and receiving PCs were printing direct but I moved both to the print server on 2 April. They've been calling something at HP too, nobody here asked for that.
>>
>> I can do all of my re-addressing from the jump host except the scales, those are done at the scale, about 5 minutes each. I'll be in the store that night.
>>
>> Keisha
>>
>> On Wed, Apr 8, 2026 at 9:05 AM, Janet Taylor wrote:
>>> Cameras only ever talk to the NVR. It pulls video on 554 and settings on 443, and it can hand them the time as well (they're set to some internet clock right now, no reason for it). My team watches from our desks at HQ through the NVR client. At the store only Janice Vargas's office PC, 10.118.10.21, should have the client. Somebody over there has been opening cameras straight from another PC and that can stop.
>>>
>>> The NVR emails us when a camera drops and gets its time from HQ. We manage it and the cameras from the jump host over HTTPS.
>>>
>>> Door controller: the access control server at HQ connects to it, it doesn't start anything itself. Doors keep working on their own if it loses the server for a while, so a short cut is fine. We use its web page from the jump host maybe twice a year. The integrator is booked for 5 May for firmware and can't come sooner.
>>>
>>> The old DVR is gone, you can have the port back.
>>>
>>> Janet
>>>
>>> On Tue, Apr 7, 2026 at 1:37 PM, Thomas Shaw wrote:
>>>> The E2 gets polled all day by the UltraSite server, and it emails alarms out through the mail relay. Frostline are our refrigeration contractor and they dial in over the contractor VPN when they're on call. They use the same UltraSite software so it's the same port. My team doesn't connect to it from the store, they use the panel on the front.
>>>>
>>>> Please leave its address alone. Changing it means a Frostline visit and a re-setup on the alarm side, and we're swapping the thing in October anyway.
>>>>
>>>> If UltraSite can't see it for 30 minutes, Frostline gets called out. I can put it on hold for the night if I know when, but I'd still like it kept short.
>>>>
>>>> Thomas
>>>>
>>>> On Tue, Apr 7, 2026 at 10:12 AM, Emily Mills wrote:
>>>>> Hi all,
>>>>>
>>>>> We're going to fence off the devices at store 118 based on what Mason found in March. Before we do, can each of you tell me what your gear really needs to talk to? Who connects to it, what it connects to, and anything you'd get a 3 AM call about.
>>>>>
>>>>> Thomas - refrigeration controller
>>>>> Janet - cameras, NVR, door controller
>>>>> Keisha - scales, label printers, laser printers
>>>>> Samuel - UPS cards, monitoring, scanning
>>>>> Sergio - the switch, and a month of flow data if you have it
>>>>>
>>>>> Thanks,
>>>>> Emily
```

## SW-118-01\_capture\_2026-04-10.txt

[Open the file](inputs/SW-118-01_capture_2026-04-10.txt) · text, 19 KB

```
SW-118-01#terminal length 0
SW-118-01#show clock
09:42:17.318 MDT Fri Apr 10 2026
SW-118-01#show version | include Version|uptime|image|Model|Processor
Cisco IOS XE Software, Version 16.12.05b
Cisco IOS Software [Gibraltar], Catalyst L3 Switch Software (CAT3K_CAA-UNIVERSALK9-M), Version 16.12.5b, RELEASE SOFTWARE (fc3)
SW-118-01 uptime is 1 year, 11 weeks, 2 days, 6 hours, 51 minutes
System image file is "flash:packages.conf"
Model Number                       : WS-C3850-48P
SW-118-01#show license right-to-use | include ipservices|ipbase
 1       ipbase       permanent    Lifetime
SW-118-01#show running-config
Building configuration...

Current configuration : 11767 bytes
!
! Last configuration change at 14:06:51 MST Tue Jan 20 2026 by smatthews
!
version 16.12
no service pad
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
no platform punt-keepalive disable-kernel-core
!
hostname SW-118-01
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
!
logging buffered 64000
enable secret 5 <removed>
!
aaa new-model
!
aaa group server tacacs+ LM-TAC
 server name TAC-HQ1
 ip tacacs source-interface Vlan99
!
aaa authentication login default group LM-TAC local
aaa authentication enable default group LM-TAC enable
aaa authorization exec default group LM-TAC local
aaa accounting commands 15 default start-stop group LM-TAC
!
aaa session-id common
clock timezone MST -7 0
clock summer-time MDT recurring
switch 1 provision ws-c3850-48p
!
vtp domain LARKSPUR
vtp mode transparent
!
ip routing
!
ip name-server 10.10.5.10 10.10.6.10
ip domain name larkspurmarkets.com
!
flow record FR-STORE
 match ipv4 protocol
 match ipv4 source address
 match ipv4 destination address
 match transport source-port
 match transport destination-port
 match interface input
 collect counter bytes long
 collect counter packets long
 collect timestamp absolute first
 collect timestamp absolute last
!
flow exporter FE-HQ
 destination 10.10.5.42
 source Vlan99
 transport udp 2055
!
flow monitor FM-STORE
 exporter FE-HQ
 cache timeout active 60
 record FR-STORE
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 24576
!
username netadmin privilege 15 password 7 <removed>
username lm-store privilege 15 password 7 <removed>
!
redundancy
 mode sso
!
vlan 10
 name STORE-OFFICE
!
vlan 20
 name STORE-DEVICES
!
vlan 30
 name POS
!
vlan 40
 name VOICE
!
vlan 60
 name AP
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
 negotiation auto
!
interface GigabitEthernet1/0/1
 description OFFICE PC / PHONE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description OFFICE PC / PHONE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description PRICING PC / PHONE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description RECV DESK PC / PHONE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 40
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description PRN-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description PRN-118-02
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description POS LANE 1
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description POS LANE 2
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description POS LANE 3
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description POS LANE 4
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description POS LANE 5
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description POS LANE 6
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description SCO 1
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description SCO 2
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description SCO 3
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description SCO 4
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 1
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/17
 description UPS-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description UPS-118-02
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description AP-118-01
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description AP-118-02
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description AP-118-03
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description AP-118-04
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description DOOR-118-01 LENEL
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description REFR-118-01 E2 - DO NOT BOUNCE
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description CAM-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description CAM-118-02
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description CAM-118-03
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description CAM-118-04
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description CAM-118-05
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description CAM-118-06
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description CAM-118-07
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description CAM-118-08
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description CAM-118-09
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description CAM-118-10
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description CAM-118-11
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description CAM-118-12
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/37
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/38
 description DVR-118-OLD
 switchport access vlan 20
 switchport mode access
!
interface GigabitEthernet1/0/39
 description NVR-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/40
 description SC-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/41
 description SC-118-02
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/42
 description SC-118-03
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/43
 description SC-118-04
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/44
 description SC-118-05
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/45
 description LBL-118-01
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/46
 description LBL-118-02
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/47
 description LBL-118-03
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/48
 switchport access vlan 20
 switchport mode access
!
interface GigabitEthernet1/1/1
 description UPLINK SDWAN-118-01 ge0/0
 no switchport
 ip address 10.118.255.2 255.255.255.252
!
interface GigabitEthernet1/1/2
 shutdown
!
interface GigabitEthernet1/1/3
 shutdown
!
interface GigabitEthernet1/1/4
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description STORE-OFFICE
 ip address 10.118.10.1 255.255.255.0
 ip helper-address 10.10.5.12
!
interface Vlan20
 description STORE-DEVICES
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.20.1 255.255.255.0
!
interface Vlan30
 description POS - PCI
 ip address 10.118.30.1 255.255.255.0
 ip access-group ACL-POS-IN in
 ip access-group ACL-POS-OUT out
!
interface Vlan40
 description VOICE
 ip address 10.118.40.1 255.255.255.0
 ip helper-address 10.10.5.12
!
interface Vlan60
 description AP
 ip address 10.118.60.1 255.255.255.0
 ip helper-address 10.10.5.12
!
interface Vlan99
 description MGMT
 ip address 10.118.99.1 255.255.255.0
!
ip forward-protocol nd
ip http server
ip http authentication local
ip http secure-server
ip route 0.0.0.0 0.0.0.0 10.118.255.1
!
ip access-list extended ACL-POS-IN
 remark --- PCI. change control PCI-07. NET-STD-014 ---
 permit tcp 10.118.30.0 0.0.0.255 10.10.30.0 0.0.0.255 eq 443
 permit udp 10.118.30.0 0.0.0.255 host 10.10.5.10 eq domain
 permit udp 10.118.30.0 0.0.0.255 host 10.10.5.11 eq ntp
 permit tcp 10.118.30.0 0.0.0.255 eq 22 host 10.10.5.60 established
 deny   ip any any log
ip access-list extended ACL-POS-OUT
 remark --- PCI. change control PCI-07. NET-STD-014 ---
 permit tcp 10.10.30.0 0.0.0.255 eq 443 10.118.30.0 0.0.0.255 established
 permit udp host 10.10.5.10 eq domain 10.118.30.0 0.0.0.255
 permit udp host 10.10.5.11 eq ntp 10.118.30.0 0.0.0.255
 permit tcp host 10.10.5.60 10.118.30.0 0.0.0.255 eq 22
 deny   ip any any log
!
logging source-interface Vlan99
logging host 10.10.5.42
!
snmp-server community public RO
snmp-server community lkspr-cfg RW
snmp-server location Store 118 Arvada MDF
snmp-server contact netops@larkspurmarkets.com
!
tacacs server TAC-HQ1
 address ipv4 10.10.5.15
 key 7 <removed>
!
control-plane
 service-policy input system-cpp-policy
!
line con 0
 stopbits 1
line aux 0
 stopbits 1
line vty 0 4
 exec-timeout 60 0
 transport input telnet ssh
line vty 5 15
 exec-timeout 60 0
 transport input telnet ssh
!
ntp source Vlan99
ntp server 10.10.5.11
!
end

SW-118-01#show vstack config
 Role: Client (SmartInstall enabled)
 Vstack Director IP address: 0.0.0.0

SW-118-01#show ip ssh | include version|size
SSH Enabled - version 2.0
Minimum expected Diffie Hellman key size : 2048 bits
SW-118-01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      OFFICE PC / PHONE  connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      OFFICE PC / PHONE  connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      PRICING PC / PHONE connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      RECV DESK PC / PHO connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      PRN-118-01         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      PRN-118-02         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      POS LANE 1         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      POS LANE 2         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      POS LANE 3         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/10     POS LANE 4         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     POS LANE 5         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     POS LANE 6         connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     SCO 1              connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     SCO 2              connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     SCO 3              connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/16     SCO 4              connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/17     UPS-118-01         connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/18     UPS-118-02         connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/19     AP-118-01          connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     AP-118-02          connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     AP-118-03          connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     AP-118-04          connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     DOOR-118-01 LENEL  connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/24     REFR-118-01 E2 - D connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/25     CAM-118-01         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     CAM-118-02         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     CAM-118-03         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     CAM-118-04         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     CAM-118-05         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/30     CAM-118-06         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     CAM-118-07         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/32     CAM-118-08         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/33     CAM-118-09         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/34     CAM-118-10         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/35     CAM-118-11         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/36     CAM-118-12         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/37                        disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/38     DVR-118-OLD        notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/39     NVR-118-01         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/40     SC-118-01          connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/41     SC-118-02          connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/42     SC-118-03          connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/43     SC-118-04          connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/44     SC-118-05          connected    20         a-full  a-100 10/100/1000BaseTX
Gi1/0/45     LBL-118-01         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/46     LBL-118-02         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/47     LBL-118-03         connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/48                        notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/1/1      UPLINK SDWAN-118-0 connected    routed     a-full a-1000 1000BaseSX SFP
Gi1/1/2                         disabled     1            auto   auto unknown
Gi1/1/3                         disabled     1            auto   auto unknown
Gi1/1/4                         disabled     1            auto   auto unknown
SW-118-01#show ip arp vlan 20
Protocol  Address          Age (min)  Hardware Addr   Type   Interface
Internet  10.118.20.1             -   70db.98c1.5a47  ARPA   Vlan20
Internet  10.118.20.5             0   ac1f.6b92.0e14  ARPA   Vlan20
Internet  10.118.20.10            0   0014.2d4a.71c8  ARPA   Vlan20
Internet  10.118.20.31            2   0030.d60b.41a2  ARPA   Vlan20
Internet  10.118.20.32            4   0030.d60b.41a9  ARPA   Vlan20
Internet  10.118.20.33            1   0030.d60b.41b0  ARPA   Vlan20
Internet  10.118.20.34            3   0030.d60b.5c72  ARPA   Vlan20
Internet  10.118.20.35            0   0030.d60b.41bd  ARPA   Vlan20
Internet  10.118.20.41            2   0007.4d7e.10f3  ARPA   Vlan20
Internet  10.118.20.42            4   0007.4d7e.10fa  ARPA   Vlan20
Internet  10.118.20.43            1   0007.4d7e.2286  ARPA   Vlan20
Internet  10.118.20.51            2   84a9.3e0c.6b11  ARPA   Vlan20
Internet  10.118.20.52            4   84a9.3e0c.6c80  ARPA   Vlan20
Internet  10.118.20.61            2   00c0.b7d4.19e0  ARPA   Vlan20
Internet  10.118.20.62            4   00c0.b7d4.1a35  ARPA   Vlan20
Internet  10.118.20.71            2   000f.e508.c3d7  ARPA   Vlan20
Internet  10.118.20.101           2   accc.8e4a.1b02  ARPA   Vlan20
Internet  10.118.20.102           4   accc.8e4a.1b3f  ARPA   Vlan20
Internet  10.118.20.103           1   accc.8e4a.1b40  ARPA   Vlan20
Internet  10.118.20.104           3   accc.8e4b.2c17  ARPA   Vlan20
Internet  10.118.20.105           0   accc.8e4b.2c19  ARPA   Vlan20
Internet  10.118.20.106           2   accc.8e4b.2c5e  ARPA   Vlan20
Internet  10.118.20.107           4   accc.8e4b.2d08  ARPA   Vlan20
Internet  10.118.20.108           1   accc.8e51.77a1  ARPA   Vlan20
Internet  10.118.20.109           3   accc.8e51.77b6  ARPA   Vlan20
Internet  10.118.20.110           0   accc.8e51.77be  ARPA   Vlan20
Internet  10.118.20.111           2   accc.8e51.90d3  ARPA   Vlan20
Internet  10.118.20.112           4   accc.8e6d.e41c  ARPA   Vlan20
SW-118-01#exit
```

## netflow\_store118\_vlan20\_10mar-09apr.csv

[Open the file](inputs/netflow_store118_vlan20_10mar-09apr.csv) · CSV table, 16 KB

| initiator\_ip | responder\_ip | protocol | responder\_port | flows | packets | bytes | first\_seen | last\_seen |
|---|---|---|---|---|---|---|---|---|
| 10.118.20.51 | 10.10.5.10 | udp | 53 | 174 | 354 | 33283 | 2026-03-10 09:03:01 | 2026-04-09 15:49:26 |
| 10.118.20.52 | 10.10.5.10 | udp | 53 | 46 | 85 | 7844 | 2026-03-10 09:03:01 | 2026-04-09 15:49:03 |
| 10.118.20.5 | 10.10.5.11 | udp | 123 | 2969 | 6248 | 449462 | 2026-03-10 00:24:02 | 2026-04-09 23:39:38 |
| 10.118.20.61 | 10.10.5.11 | udp | 123 | 733 | 1366 | 107944 | 2026-03-10 00:51:28 | 2026-04-09 23:03:04 |
| 10.118.20.62 | 10.10.5.11 | udp | 123 | 738 | 1516 | 116924 | 2026-03-10 00:27:22 | 2026-04-09 23:14:53 |
| 10.118.20.5 | 10.10.5.25 | tcp | 25 | 6 | 140 | 57045 | 2026-03-14 03:20:46 | 2026-04-06 11:05:40 |
| 10.118.20.10 | 10.10.5.25 | tcp | 25 | 37 | 709 | 172864 | 2026-03-11 05:12:37 | 2026-04-08 16:41:40 |
| 10.118.20.51 | 10.10.5.25 | tcp | 25 | 87 | 28126 | 32354331 | 2026-03-10 09:03:02 | 2026-04-09 15:50:19 |
| 10.118.20.52 | 10.10.5.25 | tcp | 25 | 23 | 7222 | 8873463 | 2026-03-10 09:03:02 | 2026-04-09 15:50:40 |
| 10.118.20.61 | 10.10.5.40 | udp | 162 | 4 | 4 | 556 | 2026-03-14 03:19:52 | 2026-04-06 11:04:53 |
| 10.118.20.62 | 10.10.5.40 | udp | 162 | 7 | 7 | 1327 | 2026-03-14 03:19:16 | 2026-04-06 11:04:53 |
| 10.118.20.104 | 10.10.40.21 | tcp | 443 | 1 | 31 | 12565 | 2026-03-18 11:57:32 | 2026-03-18 11:58:55 |
| 10.118.20.31 | 10.10.40.35 | tcp | 5002 | 2947 | 74457 | 24361182 | 2026-03-10 00:45:15 | 2026-04-09 23:29:48 |
| 10.118.20.32 | 10.10.40.35 | tcp | 5002 | 2967 | 74691 | 24146939 | 2026-03-10 00:39:08 | 2026-04-09 23:47:08 |
| 10.118.20.33 | 10.10.40.35 | tcp | 5002 | 2937 | 73257 | 25187173 | 2026-03-10 00:51:47 | 2026-04-09 23:50:27 |
| 10.118.20.34 | 10.10.40.35 | tcp | 5002 | 2938 | 70025 | 22994553 | 2026-03-10 00:32:37 | 2026-04-09 23:14:39 |
| 10.118.20.35 | 10.10.40.35 | tcp | 5002 | 2925 | 65737 | 21275930 | 2026-03-10 00:18:26 | 2026-04-09 23:35:53 |
| 10.118.20.104 | 10.10.40.35 | tcp | 445 | 2 | 23 | 1952 | 2026-03-18 11:52:19 | 2026-03-18 11:55:59 |
| 10.118.20.33 | 10.118.10.250 | tcp | 4444 | 1 | 2164 | 896573 | 2026-03-19 09:44:29 | 2026-03-19 10:30:20 |
| 10.118.20.104 | 10.118.10.250 | tcp | 4444 | 3 | 2263 | 716544 | 2026-03-18 11:20:24 | 2026-03-18 15:02:10 |
| 10.10.5.40 | 10.118.20.5 | icmp | echo | 8834 | 74489 | 5583499 | 2026-03-10 00:52:30 | 2026-04-09 23:57:42 |
| 10.10.5.60 | 10.118.20.5 | tcp | 443 | 5 | 1179 | 735851 | 2026-03-12 10:31:16 | 2026-04-02 14:09:58 |
| 10.10.5.70 | 10.118.20.5 | tcp | multi | 4677 | 7199 | 482812 | 2026-04-05 01:05:39 | 2026-04-05 03:40:51 |
| 10.10.5.70 | 10.118.20.5 | udp | multi | 188 | 266 | 20863 | 2026-04-05 01:05:25 | 2026-04-05 03:40:59 |
| 10.10.22.14 | 10.118.20.5 | tcp | 22609 | 209 | 8333115 | 9023534846 | 2026-03-10 08:10:06 | 2026-04-09 16:20:18 |
| 10.10.22.15 | 10.118.20.5 | tcp | 22609 | 187 | 7617522 | 9229971956 | 2026-03-10 08:10:40 | 2026-04-09 16:20:06 |
| 10.10.22.19 | 10.118.20.5 | tcp | 22609 | 41 | 1756627 | 2094774632 | 2026-03-13 08:10:01 | 2026-04-09 16:20:09 |
| 10.10.22.31 | 10.118.20.5 | tcp | 22609 | 9 | 391983 | 446964616 | 2026-03-13 08:10:30 | 2026-04-09 16:20:39 |
| 10.118.10.21 | 10.118.20.5 | tcp | 22609 | 93 | 2031468 | 2395184859 | 2026-03-10 07:55:42 | 2026-04-09 20:12:49 |
| 10.118.10.250 | 10.118.20.5 | tcp | multi | 1017 | 1555 | 96192 | 2026-03-16 10:05:34 | 2026-03-19 16:50:21 |
| 10.10.5.40 | 10.118.20.6 | icmp | echo | 8839 | 35944 | 2812293 | 2026-03-10 00:21:37 | 2026-04-09 23:51:21 |
| 10.10.5.40 | 10.118.20.10 | icmp | echo | 8818 | 66583 | 4845710 | 2026-03-10 00:48:37 | 2026-04-09 23:15:47 |
| 10.10.40.21 | 10.118.20.10 | tcp | 1025 | 8810 | 407515 | 131022455 | 2026-03-10 00:00:26 | 2026-04-09 23:57:31 |
| 10.60.8.5 | 10.118.20.10 | tcp | 1025 | 3 | 2827 | 769087 | 2026-03-22 01:14:07 | 2026-03-22 02:02:55 |
| 10.60.8.11 | 10.118.20.10 | tcp | 1025 | 2 | 1176 | 329561 | 2026-04-04 19:37:54 | 2026-04-04 20:20:37 |
| 10.118.10.250 | 10.118.20.10 | tcp | multi | 1016 | 1523 | 96021 | 2026-03-16 10:05:46 | 2026-03-19 16:50:17 |
| 10.10.5.40 | 10.118.20.31 | icmp | echo | 8910 | 67879 | 5068939 | 2026-03-10 00:51:32 | 2026-04-09 23:21:39 |
| 10.10.40.35 | 10.118.20.31 | tcp | 445 | 31 | 159902 | 184681510 | 2026-03-10 02:00:31 | 2026-04-09 02:07:11 |
| 10.10.40.35 | 10.118.20.31 | tcp | 5001 | 429 | 25052 | 9883830 | 2026-03-10 00:42:40 | 2026-04-09 23:29:46 |
| 10.118.10.250 | 10.118.20.31 | tcp | multi | 1018 | 1524 | 93240 | 2026-03-16 10:05:50 | 2026-03-19 16:50:10 |
| 10.10.5.40 | 10.118.20.32 | icmp | echo | 8916 | 74031 | 5658705 | 2026-03-10 00:31:27 | 2026-04-09 23:50:06 |
| 10.10.40.35 | 10.118.20.32 | tcp | 445 | 31 | 152888 | 174801410 | 2026-03-10 02:00:56 | 2026-04-09 02:07:18 |
| 10.10.40.35 | 10.118.20.32 | tcp | 5001 | 434 | 26440 | 11212097 | 2026-03-10 00:47:17 | 2026-04-09 23:03:39 |
| 10.118.10.23 | 10.118.20.32 | tcp | 3389 | 1 | 3920 | 1193752 | 2026-03-13 14:21:28 | 2026-03-13 14:38:07 |
| 10.118.10.250 | 10.118.20.32 | tcp | multi | 1018 | 1565 | 102845 | 2026-03-16 10:05:26 | 2026-03-19 16:50:37 |
| 10.10.5.40 | 10.118.20.33 | icmp | echo | 8899 | 74711 | 5288502 | 2026-03-10 00:55:57 | 2026-04-09 23:52:11 |
| 10.10.40.35 | 10.118.20.33 | tcp | 445 | 31 | 171945 | 203800847 | 2026-03-10 02:00:54 | 2026-04-09 02:07:28 |
| 10.10.40.35 | 10.118.20.33 | tcp | 5001 | 435 | 27315 | 11713023 | 2026-03-10 00:06:23 | 2026-04-09 23:05:46 |
| 10.118.10.250 | 10.118.20.33 | tcp | multi | 1020 | 1593 | 97173 | 2026-03-16 10:05:16 | 2026-03-19 16:50:58 |
| 10.10.5.40 | 10.118.20.34 | icmp | echo | 8898 | 73529 | 5612395 | 2026-03-10 00:10:21 | 2026-04-09 23:02:25 |
| 10.10.40.35 | 10.118.20.34 | tcp | 445 | 31 | 170612 | 204587971 | 2026-03-10 02:00:23 | 2026-04-09 02:07:51 |
| 10.10.40.35 | 10.118.20.34 | tcp | 5001 | 432 | 27238 | 10751551 | 2026-03-10 00:39:51 | 2026-04-09 23:18:43 |
| 10.118.10.250 | 10.118.20.34 | tcp | multi | 1027 | 1555 | 99421 | 2026-03-16 10:05:59 | 2026-03-19 16:50:41 |
| 10.10.5.40 | 10.118.20.35 | icmp | echo | 8798 | 72739 | 5189596 | 2026-03-10 00:46:24 | 2026-04-09 23:47:48 |
| 10.10.40.35 | 10.118.20.35 | tcp | 445 | 31 | 158002 | 186589529 | 2026-03-10 02:00:33 | 2026-04-09 02:07:49 |
| 10.10.40.35 | 10.118.20.35 | tcp | 5001 | 435 | 27063 | 11702496 | 2026-03-10 00:37:33 | 2026-04-09 23:02:21 |
| 10.118.10.250 | 10.118.20.35 | tcp | multi | 1016 | 1618 | 103420 | 2026-03-16 10:05:51 | 2026-03-19 16:50:06 |
| 10.10.5.40 | 10.118.20.41 | icmp | echo | 8821 | 72563 | 5260746 | 2026-03-10 00:31:11 | 2026-04-09 23:16:15 |
| 10.10.5.60 | 10.118.20.41 | tcp | 443 | 1 | 124 | 61505 | 2026-03-25 09:15:34 | 2026-03-25 09:22:06 |

… (114 more rows in the original file)

## store118\_device\_findings.xlsx

[Open the file](inputs/store118_device_findings.xlsx) · Excel workbook, 11 KB

**Sheet: Findings**

| Store 118 device findings |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Internal test 16-19 Mar 2026. Test laptop was 10.118.10.250. Findings log v1.1, M. Romero |   |   |   |   |   |   |
| ID | Device(s) | Rating | CVE / weakness | What we saw | Vendor fix | Device future |
| D-01 | REFR-118-01 | Critical | CVE-2025-52551 | E2 takes file read/write/delete on tcp/1025 with no login. Pulled the config and wrote a test file from an office PC address. Setpoints live in those files. | None. E2 line is out of support, vendor answer is move to E3. | Replacement E3 budgeted, install Oct 2026 |
| D-02 | CAM-118-01 to -12 | Critical | CVE-2018-10660, -10661, -10662 | Chain gives root with no login through the camera web server (80/443). Root shell on CAM-118-04. | Fixed firmware in repo: M3045-V 6.50.5.21 | Stay in service |
| D-03 | CAM-118-01 to -12 | High | Shared root password | Same root password on all 12 cameras, found in the NVR export. HTTP and HTTPS both on. | Setting | Stay in service |
| D-04 | SC-118-01 to -05 | Critical | CVE-2017-0144 (MS17-010), CVE-2019-0708 | SMBv1 and RDP both listening. SYSTEM on SC-118-03 over 445. RDP checked as vulnerable, not exploited. | None we can use. Image is locked by a write filter and Bizerba won't support a patched one. | New scales in FY27 budget, Feb 2027 |
| D-05 | LBL-118-01 to -03 | Medium | CVE-2019-10960, default PIN | Front panel passcode can be read back over the network, and the PIN was still 1234 anyway. Raw 9100 takes jobs and config commands from anyone. | Fixed firmware in repo: ZT410 V75.20.21Z | Stay in service |
| D-06 | PRN-118-01, -02 | High | CVE-2021-39238, no admin password | Firmware level is in the affected range for the font parser overflow (reachable over 9100). Not exploited. Admin page opens with no password. | Fixed firmware in repo: M608 FutureSmart 5.7.1.1 | Stay in service |
| D-07 | UPS-118-01, -02 | Critical | CVE-2020-11896 (Ripple20), default login | Card runs the old Treck IP stack. apc/apc works on telnet and web, and outlets can be switched off from there. SNMP v1 with public. | Fixed firmware in repo: AP9630 AOS 7.0.8 (SNMPv3, HTTPS, SSH all supported) | Stay in service |
| D-08 | DOOR-118-01 | Critical | CVE-2022-31479, -31481, -31483 | Firmware in affected range. Unauthenticated path is through the controller web page on 443. Not exploited, live doors. | Firmware 1.297 fixes it. Only the integrator can load it, booked Tue 5 May. | Stay in service |
| D-09 | SW-118-01 | Critical | CVE-2023-20198, CVE-2023-20273 | Web UI on (80 and 443) and reachable from every VLAN we tried except POS. Checked version and exposure only, did not create an account. | 16.12.10a in repo: cat3k\_caa-universalk9.16.12.10a.SPA.bin | Stay in service, refresh 2027 |
| D-10 | SW-118-01 | High | Smart Install left on, telnet, SNMP v2c | Pulled the running config through Smart Install (tcp/4786) with no login. That gave us both SNMP strings and the type 7 passwords, which decode. Telnet open from VLAN 10 and 20. | Setting | Stay in service, refresh 2027 |
| D-11 | VLAN 20 | High | Flat device network | Any office PC can reach any port on any device. From the CAM-118-04 shell on 18 Mar we got to every scale, the E2, and HQ servers 10.10.40.35 (445) and 10.10.40.21 (443). POS was blocked by its own ACLs. | Design | - |

**Sheet: Devices**

| Store 118 device list |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Asset system export 2026-04-08, checked against the switch by S. Matthews |   |   |   |   |   |   |   |   |   |   |   |
| Asset tag | Name | Type | IP | MAC | Switch port | Model | Firmware / OS | Owner | Location | Findings | Notes |
| LM-40218 | REFR-118-01 | Refrigeration controller | 10.118.20.10 | 0014.2d4a.71c8 | Gi1/0/24 | Emerson (Copeland) E2 RX-400 | 4.08F01 | Thomas Shaw | Motor room | D-01, D-11 | Runs all walk-ins and cases |
| LM-51106 | NVR-118-01 | NVR | 10.118.20.5 | ac1f.6b92.0e14 | Gi1/0/39 | exacqVision A-Series | 23.06.5 | Janet Taylor | Mgr office closet | D-11 |   |
| LM-48801 | CAM-118-01 | IP camera | 10.118.20.101 | accc.8e4a.1b02 | Gi1/0/25 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Entrance E | D-02, D-03, D-11 |   |
| LM-48802 | CAM-118-02 | IP camera | 10.118.20.102 | accc.8e4a.1b3f | Gi1/0/26 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Entrance W | D-02, D-03, D-11 |   |
| LM-48803 | CAM-118-03 | IP camera | 10.118.20.103 | accc.8e4a.1b40 | Gi1/0/27 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Lanes 1-3 | D-02, D-03, D-11 |   |
| LM-48804 | CAM-118-04 | IP camera | 10.118.20.104 | accc.8e4b.2c17 | Gi1/0/28 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Lanes 4-6 | D-02, D-03, D-11 |   |
| LM-48805 | CAM-118-05 | IP camera | 10.118.20.105 | accc.8e4b.2c19 | Gi1/0/29 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Self checkout | D-02, D-03, D-11 |   |
| LM-48806 | CAM-118-06 | IP camera | 10.118.20.106 | accc.8e4b.2c5e | Gi1/0/30 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Produce | D-02, D-03, D-11 |   |
| LM-48807 | CAM-118-07 | IP camera | 10.118.20.107 | accc.8e4b.2d08 | Gi1/0/31 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Wine &amp; beer | D-02, D-03, D-11 |   |
| LM-48808 | CAM-118-08 | IP camera | 10.118.20.108 | accc.8e51.77a1 | Gi1/0/32 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Vitamins | D-02, D-03, D-11 |   |
| LM-48809 | CAM-118-09 | IP camera | 10.118.20.109 | accc.8e51.77b6 | Gi1/0/33 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Deli counter | D-02, D-03, D-11 |   |
| LM-48810 | CAM-118-10 | IP camera | 10.118.20.110 | accc.8e51.77be | Gi1/0/34 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Receiving door | D-02, D-03, D-11 |   |
| LM-48811 | CAM-118-11 | IP camera | 10.118.20.111 | accc.8e51.90d3 | Gi1/0/35 | AXIS M3045-V | 6.50.1.2 | Janet Taylor | Cash office hall | D-02, D-03, D-11 |   |
| LM-48812 | CAM-118-12 | IP camera | 10.118.20.112 | accc.8e6d.e41c | Gi1/0/36 | AXIS M3045-V | 6.50.2.1 | Janet Taylor | Vestibule N | D-02, D-03, D-11 | Replaced Aug 2024, roof leak |
| LM-44370 | SC-118-01 | Service counter scale | 10.118.20.31 | 0030.d60b.41a2 | Gi1/0/40 | Bizerba KH II 800 | Win Embedded Std 2009 SP3, vendor image 7.4 | Keisha Martinez | Deli 1 | D-04, D-11 |   |
| LM-44371 | SC-118-02 | Service counter scale | 10.118.20.32 | 0030.d60b.41a9 | Gi1/0/41 | Bizerba KH II 800 | Win Embedded Std 2009 SP3, vendor image 7.4 | Keisha Martinez | Deli 2 | D-04, D-11 |   |
| LM-44372 | SC-118-03 | Service counter scale | 10.118.20.33 | 0030.d60b.41b0 | Gi1/0/42 | Bizerba KH II 800 | Win Embedded Std 2009 SP3, vendor image 7.4 | Keisha Martinez | Meat | D-04, D-11 |   |
| LM-44373 | SC-118-04 | Service counter scale | 10.118.20.34 | 0030.d60b.5c72 | Gi1/0/43 | Bizerba KH II 800 | Win Embedded Std 2009 SP3, vendor image 7.4 | Keisha Martinez | Seafood | D-04, D-11 | Swapped from store 106 in 2023 |
| LM-44374 | SC-118-05 | Service counter scale | 10.118.20.35 | 0030.d60b.41bd | Gi1/0/44 | Bizerba KH II 800 | Win Embedded Std 2009 SP3, vendor image 7.4 | Keisha Martinez | Cheese | D-04, D-11 |   |
| LM-50412 | LBL-118-01 | Label printer | 10.118.20.41 | 0007.4d7e.10f3 | Gi1/0/45 | Zebra ZT410 | V75.20.01Z | Keisha Martinez | Pricing office | D-05, D-11 |   |
| LM-50413 | LBL-118-02 | Label printer | 10.118.20.42 | 0007.4d7e.10fa | Gi1/0/46 | Zebra ZT410 | V75.20.01Z | Keisha Martinez | Receiving | D-05, D-11 |   |
| LM-50414 | LBL-118-03 | Label printer | 10.118.20.43 | 0007.4d7e.2286 | Gi1/0/47 | Zebra ZT410 | V75.20.01Z | Keisha Martinez | Deli back room | D-05, D-11 |   |
| LM-49950 | PRN-118-01 | Laser printer | 10.118.20.51 | 84a9.3e0c.6b11 | Gi1/0/5 | HP LaserJet Enterprise M608 | FutureSmart 4.8.0.1 | Keisha Martinez | Mgr office | D-06, D-11 |   |
| LM-49951 | PRN-118-02 | Laser printer | 10.118.20.52 | 84a9.3e0c.6c80 | Gi1/0/6 | HP LaserJet Enterprise M608 | FutureSmart 4.8.0.1 | Keisha Martinez | Receiving desk | D-06, D-11 |   |
| LM-47723 | UPS-118-01 | UPS network card | 10.118.20.61 | 00c0.b7d4.19e0 | Gi1/0/17 | APC Smart-UPS 3000 / AP9630 (NMC2) | AOS 6.4.6 | Samuel Reyes | MDF rack | D-07, D-11 | Feeds the switch |
| LM-47724 | UPS-118-02 | UPS network card | 10.118.20.62 | 00c0.b7d4.1a35 | Gi1/0/18 | APC Smart-UPS 3000 / AP9630 (NMC2) | AOS 6.4.6 | Samuel Reyes | Mgr office closet | D-07, D-11 | Feeds the NVR |
| LM-46015 | DOOR-118-01 | Door controller | 10.118.20.71 | 000f.e508.c3d7 | Gi1/0/23 | LenelS2 LNL-4420 | 1.27.1 | Janet Taylor | MDF | D-08, D-11 | 4 doors: receiving, cash office, pharmacy cage, employee ent. |
| LM-31877 | DVR-118-OLD | DVR (analog) | 10.118.20.6 | 0012.1280.44ef | Gi1/0/38 | Pelco DX4100 | - | Janet Taylor | Mgr office closet | - | Pulled Jan 2026, cable still patched at the switch end |
| LM-45200 | SW-118-01 | Store switch | 10.118.99.1 | 70db.98c1.5a00 | - | Cisco WS-C3850-48P | IOS XE 16.12.5b | Sergio Matthews | MDF | D-09, D-10 | Only switch in the store |
