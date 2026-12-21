# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## KPC-HNL-VG01\_running-config\_2026-02-11.txt

[Open the file](inputs/KPC-HNL-VG01_running-config_2026-02-11.txt) · text, 32 KB

```
KPC-HNL-VG01#terminal length 0
KPC-HNL-VG01#show running-config
Building configuration...

Current configuration : 32788 bytes
!
! Last configuration change at 16:08:52 HST Fri Jan 23 2026 by fharris
! NVRAM config last updated at 16:09:30 HST Fri Jan 23 2026 by fharris
!
version 16.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
platform qfp utilization monitor load 80
no platform punt-keepalive disable-kernel-core
!
hostname KPC-HNL-VG01
!
boot-start-marker
boot system flash bootflash:isr4300-universalk9.16.12.08.SPA.bin
boot-end-marker
!
!
vrf definition Mgmt-intf
 !
 address-family ipv4
 exit-address-family
!
card type t1 0 1
logging buffered 64000 informational
no logging console
enable secret 9 <removed>
!
no aaa new-model
clock timezone HST -10 0
network-clock synchronization automatic
!
ip name-server 10.20.1.10 10.20.1.11
ip domain name kapalamaprovision.com
ip dhcp excluded-address 10.20.10.1 10.20.10.20
!
ip dhcp pool VOICE-VLAN110
 network 10.20.10.0 255.255.255.0
 default-router 10.20.10.1
 option 150 ip 10.20.10.1
 dns-server 10.20.1.10
 lease 8
!
isdn switch-type primary-ni
!
voice service voip
 ip address trusted list
  ipv4 10.20.10.5
 allow-connections h323 to sip
 allow-connections sip to sip
 no supplementary-service sip moved-temporarily
 no supplementary-service sip refer
 sip
  bind control source-interface GigabitEthernet0/0/0.110
  bind media source-interface GigabitEthernet0/0/0.110
!
voice class codec 1
 codec preference 1 g711ulaw
!
voice translation-rule 10
 rule 1 /^\(4[23]..\)$/ /808555\1/
 rule 2 /^\(4...\)$/ /8085554200/
 rule 3 /^A.*/ /8085554200/
!
voice translation-profile PSTN-OUT
 translate calling 10
!
voice-card 0/1
 dsp services dspfarm
 no watchdog
!
license udi pid ISR4351/K9 sn <removed>
license accept end user agreement
license boot level uck9
no license smart enable
!
username fharris privilege 15 secret 9 <removed>
username sesposito privilege 15 secret 9 <removed>
username eday privilege 7 secret 9 <removed>
!
redundancy
 mode none
!
controller T1 0/1/0
 description LEC PRI 23B+D - DID 808-555-4200 THRU 4399 (4 DIGITS DELIVERED)
 framing esf
 linecode b8zs
 clock source line primary
 cablelength long 0db
 pri-group timeslots 1-24
!
controller T1 0/1/1
 description SPARE
 shutdown
 framing esf
 linecode b8zs
 cablelength long 0db
!
interface GigabitEthernet0/0/0
 description TRUNK TO KPC-HNL-CORE1 Gi1/0/48
 no ip address
 negotiation auto
!
interface GigabitEthernet0/0/0.101
 description DATA / MGMT
 encapsulation dot1Q 101
 ip address 10.20.1.5 255.255.255.0
!
interface GigabitEthernet0/0/0.110
 description VOICE
 encapsulation dot1Q 110
 ip address 10.20.10.1 255.255.255.0
!
interface GigabitEthernet0/0/1
 no ip address
 shutdown
 negotiation auto
!
interface Serial0/1/0:23
 description LEC PRI D-CHANNEL
 encapsulation hdlc
 isdn switch-type primary-ni
 isdn incoming-voice voice
 isdn bchan-number-order descending
 no cdp enable
!
interface GigabitEthernet0
 vrf forwarding Mgmt-intf
 no ip address
 shutdown
 negotiation auto
!
ip forward-protocol nd
no ip http server
ip http authentication local
ip http secure-server
ip http path flash:
ip tftp source-interface GigabitEthernet0/0/0.110
ip route 0.0.0.0 0.0.0.0 10.20.1.1
ip ssh version 2
!
ip access-list standard MGMT-IN
 permit 10.20.1.0 0.0.0.255
!
tftp-server flash:SCCP42.9-4-2SR3-1S.loads
tftp-server flash:apps42.9-4-2ES26.sbn
tftp-server flash:cnu42.9-4-2ES26.sbn
tftp-server flash:cvm42sccp.9-4-2ES26.sbn
tftp-server flash:dsp42.9-4-2ES26.sbn
tftp-server flash:jar42sccp.9-4-2ES26.sbn
tftp-server flash:term42.default.loads
tftp-server flash:term62.default.loads
tftp-server flash:SCCP45.9-4-2SR3-1S.loads
tftp-server flash:apps45.9-4-2ES26.sbn
tftp-server flash:cnu45.9-4-2ES26.sbn
tftp-server flash:cvm45sccp.9-4-2ES26.sbn
tftp-server flash:dsp45.9-4-2ES26.sbn
tftp-server flash:jar45sccp.9-4-2ES26.sbn
tftp-server flash:term65.default.loads
tftp-server flash:B015-1-0-4.SBN
!
control-plane
!
voice-port 0/1/0:23
 translation-profile outgoing PSTN-OUT
 echo-cancel coverage 64
!
mgcp behavior rsip-range tgcp-only
mgcp behavior comedia-role none
mgcp behavior comedia-check-media-src disable
mgcp behavior comedia-sdp-force disable
!
dial-peer cor custom
 name local
 name neighbor
 name longdist
 name intl
!
dial-peer cor list call-local
 member local
!
dial-peer cor list call-neighbor
 member neighbor
!
dial-peer cor list call-ld
 member longdist
!
dial-peer cor list call-intl
 member intl
!
dial-peer cor list user-internal
!
dial-peer cor list user-local
 member local
!
dial-peer cor list user-neighbor
 member local
 member neighbor
!
dial-peer cor list user-ld
 member local
 member neighbor
 member longdist
!
dial-peer cor list user-intl
 member local
 member neighbor
 member longdist
 member intl
!
!
dial-peer voice 1 pots
 description PRI INBOUND DID
 incoming called-number .
 direct-inward-dial
 port 0/1/0:23
!
dial-peer voice 911 pots
 description EMERGENCY
 destination-pattern 911
 port 0/1/0:23
 forward-digits 3
!
dial-peer voice 9911 pots
 description EMERGENCY W/ ACCESS CODE
 destination-pattern 9911
 port 0/1/0:23
 forward-digits 3
!
dial-peer voice 90 pots
 description LOCAL OAHU 10-DIGIT
 corlist outgoing call-local
 destination-pattern 9808[2-9]......
 port 0/1/0:23
 forward-digits 10
!
dial-peer voice 91 pots
 description NEIGHBOR ISLAND 1+808
 corlist outgoing call-neighbor
 destination-pattern 91808[2-9]......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 92 pots
 description DOMESTIC LD
 corlist outgoing call-ld
 destination-pattern 91[2-9]..[2-9]......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 93 pots
 description INTERNATIONAL
 corlist outgoing call-intl
 destination-pattern 9011T
 port 0/1/0:23
 prefix 011
!
dial-peer voice 940 pots
 description TOLL FREE 800
 destination-pattern 91800.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 941 pots
 description TOLL FREE 833
 destination-pattern 91833.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 942 pots
 description TOLL FREE 844
 destination-pattern 91844.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 943 pots
 description TOLL FREE 855
 destination-pattern 91855.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 944 pots
 description TOLL FREE 866
 destination-pattern 91866.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 945 pots
 description TOLL FREE 877
 destination-pattern 91877.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 946 pots
 description TOLL FREE 888
 destination-pattern 91888.......
 port 0/1/0:23
 forward-digits 11
!
dial-peer voice 95 pots
 description N11 SERVICES
 corlist outgoing call-local
 destination-pattern 9[2-8]11
 port 0/1/0:23
 forward-digits 3
!
dial-peer voice 4600 voip
 description UNITY EXPRESS VM PILOT
 destination-pattern 4600
 session protocol sipv2
 session target ipv4:10.20.10.5
 dtmf-relay sip-notify
 codec g711ulaw
 no vad
!
dial-peer voice 8000 voip
 description UNITY EXPRESS MWI INBOUND
 incoming called-number 800[01]....
 session protocol sipv2
 dtmf-relay sip-notify
 codec g711ulaw
 no vad
!
!
telephony-service
 no auto-reg-ephone
 max-ephones 75
 max-dn 500
 ip source-address 10.20.10.1 port 2000
 max-redirect 10
 cnf-file location flash:
 cnf-file perphone
 load 7942 SCCP42.9-4-2SR3-1S
 load 7962 SCCP42.9-4-2SR3-1S
 load 7965 SCCP45.9-4-2SR3-1S
 load 7915-24 B015-1-0-4
 time-zone 3
 voicemail 4600
 max-conferences 8 gain -6
 call-forward pattern .T
 call-forward system redirecting-expanded
 moh flash:music-on-hold.au
 multicast moh 239.20.1.10 port 16384 route 10.20.10.1
 web admin system name kpcadmin secret 5 <removed>
 dn-webedit
 time-webedit
 transfer-system full-consult
 transfer-pattern 4...
 secondary-dialtone 9
 hunt-group logout DND
 night-service code *4868
 night-service day Sun 11:59 05:30
 night-service day Mon 17:00 05:30
 night-service day Tue 17:00 05:30
 night-service day Wed 17:00 05:30
 night-service day Thu 17:00 05:30
 night-service day Fri 17:00 05:30
 night-service day Sat 12:00 11:59
 night-service date Nov 26 00:00 23:59
 night-service date Dec 25 00:00 23:59
 night-service date Jan 1 00:00 23:59
 create cnf-files version-stamp 7960 Jan 14 2026 18:22:41
!
!
ephone-template  1
 softkeys idle  Redial Newcall Cfwdall Pickup Gpickup Dnd
 softkeys seized  Redial Pickup Gpickup Cfwdall Endcall
 softkeys connected  Hold Endcall Trnsfer Park Confrn TrnsfVM
!
!
!
ephone-dn  201  dual-line
 number 4201
 label 4201 Reception
 description 808-555-4201
 name Reception
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
 night-service bell
!
!
ephone-dn  202  dual-line
 number 4202
 label 4202 Nunez
 description 808-555-4202
 name Sharon Nunez
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-intl
!
!
ephone-dn  203  dual-line
 number 4203
 label 4203 Ops Admin
 description 808-555-4203
 name Ops Admin
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  204  dual-line
 number 4204
 label 4204 Conf Makai
 description 808-555-4204
 name Conf Makai
 corlist incoming user-local
!
!
ephone-dn  205
 number 4205
 description 808-555-4205
 name Charlotte Lucas
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  206  dual-line
 number 4206
 label 4206 Perkins
 description 808-555-4206
 name Tiffany Perkins
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  207  dual-line
 number 4207
 label 4207 Sales 1
 description 808-555-4207
 name Sales 1
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  208  dual-line
 number 4208
 label 4208 Sales 2
 description 808-555-4208
 name Sales 2
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  209  dual-line
 number 4209
 label 4209 Sales 3
 description 808-555-4209
 name Sales 3
 pickup-group 20
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  211  dual-line
 number 4211
 label 4211 Order Desk 1
 description 808-555-4211
 name Order Desk 1
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  212  dual-line
 number 4212
 label 4212 Order Desk 2
 description 808-555-4212
 name Order Desk 2
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  213  dual-line
 number 4213
 label 4213 Order Desk 3
 description 808-555-4213
 name Order Desk 3
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  214  dual-line
 number 4214
 label 4214 Order Desk 4
 description 808-555-4214
 name Order Desk 4
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  215  dual-line
 number 4215
 label 4215 Order Desk 5
 description 808-555-4215
 name Order Desk 5
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  219  dual-line
 number 4219
 label 4219 Bryant
 description 808-555-4219
 name Mei Bryant
 pickup-group 21
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  221  dual-line
 number 4221
 label 4221 Harris
 description 808-555-4221
 name Floyd Harris
 pickup-group 22
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-intl
!
!
ephone-dn  222  dual-line
 number 4222
 label 4222 Day
 description 808-555-4222
 name Ebony Day
 pickup-group 22
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  223  dual-line
 number 4223
 label 4223 Esposito
 description 808-555-4223
 name Silvia Esposito
 pickup-group 22
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  230  dual-line
 number 4230
 label 4230 Cust Svc
 description 808-555-4230
 name Customer Service
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 24
 corlist incoming user-neighbor
 call-forward night-service 4690
 night-service bell
!
!
ephone-dn  231  dual-line
 number 4231
 label 4231 Cust Svc 1
 description 808-555-4231
 name Cust Svc 1
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  232  dual-line
 number 4232
 label 4232 Cust Svc 2
 description 808-555-4232
 name Cust Svc 2
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  233  dual-line
 number 4233
 label 4233 Cust Svc 3
 description 808-555-4233
 name Cust Svc 3
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  234  dual-line
 number 4234
 label 4234 Howell
 description 808-555-4234
 name Frank Howell
 pickup-group 23
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  260  dual-line
 number 4260
 label 4260 Credit
 description 808-555-4260
 name Credit
 pickup-group 26
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  261  dual-line
 number 4261
 label 4261 A/P 1
 description 808-555-4261
 name A/P 1
 pickup-group 26
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  262  dual-line
 number 4262
 label 4262 A/P 2
 description 808-555-4262
 name A/P 2
 pickup-group 26
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  263  dual-line
 number 4263
 label 4263 Payroll
 description 808-555-4263
 name Payroll
 pickup-group 26
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  265  dual-line
 number 4265
 label 4265 HR 1
 description 808-555-4265
 name HR 1
 pickup-group 27
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  266  dual-line
 number 4266
 label 4266 HR 2
 description 808-555-4266
 name HR 2
 pickup-group 27
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  267  dual-line
 number 4267
 label 4267 Controller
 description 808-555-4267
 name Controller
 pickup-group 26
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-intl
!
!
ephone-dn  271  dual-line
 number 4271
 label 4271 Purchasing 1
 description 808-555-4271
 name Purchasing 1
 pickup-group 28
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-intl
!
!
ephone-dn  272  dual-line
 number 4272
 label 4272 Purchasing 2
 description 808-555-4272
 name Purchasing 2
 pickup-group 28
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  273  dual-line
 number 4273
 label 4273 Purchasing 3
 description 808-555-4273
 name Purchasing 3
 pickup-group 28
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-ld
!
!
ephone-dn  274  dual-line
 number 4274
 label 4274 Food Safety
 description 808-555-4274
 name Food Safety
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  275  dual-line
 number 4275
 label 4275 Copy Rm 2F
 description 808-555-4275
 name Copy Rm 2F
 corlist incoming user-internal
!
!
ephone-dn  276  dual-line
 number 4276
 label 4276 Test Kitchen
 description 808-555-4276
 name Test Kitchen
 corlist incoming user-local
!
!
ephone-dn  277  dual-line
 number 4277
 label 4277 Conf Mauka
 description 808-555-4277
 name Conf Mauka
 corlist incoming user-local
!
!
ephone-dn  350  dual-line
 number 4350
 label 4350 Dispatch
 description 808-555-4350
 name Dispatch
 pickup-group 35
 call-forward busy 4351
 call-forward noan 4351 timeout 24
 corlist incoming user-local
!
!
ephone-dn  351  dual-line
 number 4351
 label 4351 Dispatch 1
 description 808-555-4351
 name Dispatch 1
 pickup-group 35
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  352  dual-line
 number 4352
 label 4352 Dispatch 2
 description 808-555-4352
 name Dispatch 2
 pickup-group 35
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  355  dual-line
 number 4355
 label 4355 Begay
 description 808-555-4355
 name Ruben Begay
 pickup-group 35
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  361  dual-line
 number 4361
 label 4361 Dock 1
 description 808-555-4361
 name Dock 1
 pickup-group 36
 corlist incoming user-internal
!
!
ephone-dn  362  dual-line
 number 4362
 label 4362 Dock 2
 description 808-555-4362
 name Dock 2
 pickup-group 36
 corlist incoming user-internal
!
!
ephone-dn  363  dual-line
 number 4363
 label 4363 Receiving
 description 808-555-4363
 name Receiving
 pickup-group 36
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  364  dual-line
 number 4364
 label 4364 Freezer Office
 description 808-555-4364
 name Freezer Office
 pickup-group 36
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-internal
!
!
ephone-dn  365  dual-line
 number 4365
 label 4365 Cold Dock
 description 808-555-4365
 name Cold Dock
 pickup-group 36
 corlist incoming user-internal
!
!
ephone-dn  366  dual-line
 number 4366
 label 4366 Whse Office
 description 808-555-4366
 name Whse Office
 pickup-group 36
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-neighbor
!
!
ephone-dn  367  dual-line
 number 4367
 label 4367 Inventory
 description 808-555-4367
 name Inventory
 pickup-group 36
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  371  dual-line
 number 4371
 label 4371 Fleet Shop
 description 808-555-4371
 name Fleet Shop
 pickup-group 37
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  372
 number 4372
 label 4372 Fuel Island
 description 808-555-4372
 name Fuel Island
 corlist incoming user-internal
!
!
ephone-dn  373  dual-line
 number 4373
 label 4373 Guard Shack
 description 808-555-4373
 name Guard Shack
 corlist incoming user-local
!
!
ephone-dn  374  dual-line
 number 4374
 label 4374 Driver Room
 description 808-555-4374
 name Driver Room
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
!
!
ephone-dn  375  dual-line
 number 4375
 label 4375 Break Rm Whse
 description 808-555-4375
 name Break Rm Whse
 corlist incoming user-internal
!
!
ephone-dn  381  dual-line
 number 4381
 label 4381 Will Call 1
 description 808-555-4381
 name Will Call 1
 pickup-group 38
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  382  dual-line
 number 4382
 label 4382 Will Call 2
 description 808-555-4382
 name Will Call 2
 pickup-group 38
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  383  dual-line
 number 4383
 label 4383 Will Call 3
 description 808-555-4383
 name Will Call 3
 pickup-group 38
 call-forward busy 4600
 call-forward noan 4600 timeout 18
 corlist incoming user-local
 huntstop channel
!
!
ephone-dn  410
 number A410
 label Ops Admin
 name Sharon Nunez
 intercom A411 label "Ops Admin"
!
!
ephone-dn  411
 number A411
 label S Nunez
 name Ops Admin
 intercom A410 label "S Nunez"
!
!
ephone-dn  430
 number 4210
 description LANDING - ORDER DESK
 name Order Desk
 call-forward all 4590
 call-forward night-service 4690
 night-service bell
!
!
ephone-dn  431
 number 4200
 description LANDING - COMPANY MAIN
 name KPC Main
 call-forward all 4201
 call-forward night-service 4691
 night-service bell
!
!
ephone-dn  432
 number 4380
 description LANDING - WILL CALL
 name Will Call
 call-forward all 4592
 call-forward night-service 4692
 night-service bell
!
!
ephone-dn  450
 number 4690
 description GDM - ORDER DESK
 name Order Desk VM
 call-forward all 4600
!
!
ephone-dn  451
 number 4691
 description GDM - COMPANY MAIN
 name KPC Main VM
 call-forward all 4600
!
!
ephone-dn  452
 number 4692
 description GDM - WILL CALL
 name Will Call VM
 call-forward all 4600
!
!
ephone-dn  461
 number 4701
 description PARK 1 GENERAL
 name Park 1
 park-slot timeout 45 limit 6 recall
!
!
ephone-dn  462
 number 4702
 description PARK 2 GENERAL
 name Park 2
 park-slot timeout 45 limit 6 recall
!
!
ephone-dn  463
 number 4703
 description PARK 3 GENERAL
 name Park 3
 park-slot timeout 45 limit 6 recall
!
!
ephone-dn  464
 number 4704
 description PARK 4 GENERAL
 name Park 4
 park-slot timeout 45 limit 6 recall
!
!
ephone-dn  480
 number 4800
 description PAGE - ALL CALL
 name Page All
 paging ip 239.20.1.80 port 2000
 paging group 481,482
!
!
ephone-dn  481
 number 4801
 description PAGE - ZONE 1 OFFICE
 name Page Office
 paging ip 239.20.1.81 port 2000
!
!
ephone-dn  482
 number 4802
 description PAGE - ZONE 2 WAREHOUSE
 name Page Whse
 paging ip 239.20.1.82 port 2000
!
!
ephone-dn  498
 number 8000....
 mwi on
!
!
ephone-dn  499
 number 8001....
 mwi off
!
!
!
ephone  1
 device-security-mode none
 description Reception 1F-001
 mac-address 001D.A2CC.C93B
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 paging-dn 481
 type 7965 addon 1 7915-24
 button  1:201 2m461 3m462 4m463 5m464 7m202 8m205 9m207 10m208 11m209 12m230 13m350 14m366 15m363 16m260 17m265 18m271 19m373
!
!
ephone  2
 device-security-mode none
 description Sharon Nunez 2F-201
 mac-address 0C85.2563.5B77
 ephone-template 1
 speed-dial 1 4267 label "Controller"
 speed-dial 2 4366 label "Whse Office"
 paging-dn 481
 type 7965
 button  1:202 2:410
!
!
ephone  3
 device-security-mode none
 description Ops Admin 2F-202
 mac-address 0021.A0E3.CB58
 ephone-template 1
 speed-dial 1 4201 label "Reception"
 paging-dn 481
 type 7962
 button  1:203 2s202 3:411
!
!
ephone  4
 device-security-mode none
 description Conf Makai 2F-203
 mac-address 0021.A001.F982
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:204
!
!
ephone  5
 device-security-mode none
 description Charlotte Lucas 2F-204
 mac-address 0C85.2548.3801
 ephone-template 1
 speed-dial 1 4202 label "S Nunez"
 paging-dn 481
 type 7965
 button  1:205
!
!
ephone  6
 device-security-mode none
 description Tiffany Perkins 2F-205
 mac-address 0C85.2597.0A2D
 ephone-template 1
 speed-dial 1 4202 label "S Nunez"
 paging-dn 481
 type 7962
 button  1:206
!
!
ephone  7
 device-security-mode none
 description Sales 1 2F-206
 mac-address 0C85.2520.E7CC
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 paging-dn 481
 type 7962
 button  1:207
!
!
ephone  8
 device-security-mode none
 description Sales 2 2F-207
 mac-address 1CE6.C7A2.2AD3
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 paging-dn 481
 type 7962
 button  1:208
!
!
ephone  9
 device-security-mode none
 description Sales 3 2F-208
 mac-address 0021.A0A4.B349
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 paging-dn 481
 type 7962
 button  1:209
!
!
ephone  10
 device-security-mode none
 description Floyd Harris 1F-014
 mac-address 1CE6.C7C9.0753
 ephone-template 1
 speed-dial 1 4222 label "E Day"
 speed-dial 2 4223 label "S Esposito"
 paging-dn 481
 type 7965
 button  1:221
!
!
ephone  11
 device-security-mode none
 description Order Desk 1 1F-031
 mac-address 001D.A294.9F34
 ephone-template 1
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:211 2m461 3m462
!
!
ephone  12
 device-security-mode none
 description Order Desk 2 1F-032
 mac-address 0021.A0D1.E16C
 ephone-template 1
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:212 2m461 3m462
!
!
ephone  13
 device-security-mode none
 description Order Desk 3 1F-033
 mac-address 1CE6.C723.8534
 ephone-template 1
 speed-dial 1 4230 label "Cust Svc"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:213 2m461 3m462
!
!
ephone  14
 device-security-mode none
 description Order Desk 4 1F-034
 mac-address 0C85.25BA.7615
 ephone-template 1
 speed-dial 1 4350 label "Dispatch"
 paging-dn 481
 type 7942
 button  1:214
!
!
ephone  15
 device-security-mode none
 description Order Desk 5 1F-035
 mac-address 0024.9792.115D
 ephone-template 1
 speed-dial 1 4350 label "Dispatch"
 paging-dn 481
 type 7942
 button  1:215
!
!
ephone  16
 device-security-mode none
 description Ebony Day 1F-015
 mac-address 001D.A2ED.0F46
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:222
!
!
ephone  17
 device-security-mode none
 description Silvia Esposito 1F-016
 mac-address 0C85.257F.73C2
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:223
!
!
ephone  19
 device-security-mode none
 description Mei Bryant 1F-030
 mac-address 0024.97D9.964E
 ephone-template 1
 speed-dial 1 4234 label "F Howell"
 speed-dial 2 4350 label "Dispatch"
 paging-dn 481
 type 7962
 button  1:219 2m461 3m462
!
!
ephone  20
 device-security-mode none
 description Credit 2F-221
 mac-address 0C85.252D.F490
 ephone-template 1
 speed-dial 1 4230 label "Cust Svc"
 paging-dn 481
 type 7962
 button  1:260
!
!
ephone  21
 device-security-mode none
 description A/P 1 2F-222
 mac-address 1CE6.C78C.257A
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:261
!
!
ephone  22
 device-security-mode none
 description A/P 2 2F-223
 mac-address 001D.A2C7.858E
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:262
!
!
ephone  23
 device-security-mode none
 description Payroll 2F-224
 mac-address 0021.A075.D750
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:263
!
!
ephone  24
 device-security-mode none
 description HR 1 2F-231
 mac-address 1CE6.C79C.2DC0
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:265
!
!
ephone  25
 device-security-mode none
 description HR 2 2F-232
 mac-address 1CE6.C745.D00A
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:266
!
!
ephone  26
 device-security-mode none
 description Controller 2F-225
 mac-address 0C85.2526.D654
 ephone-template 1
 paging-dn 481
 type 7965
 button  1:267
!
!
ephone  27
 device-security-mode none
 description Purchasing 1 2F-241
 mac-address 001D.A2EF.2122
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:271
!
!
ephone  28
 device-security-mode none
 description Purchasing 2 2F-242
 mac-address 1CE6.C75A.8393
 ephone-template 1
 paging-dn 481
 type 7962
 button  1:272
!
!
ephone  29
 device-security-mode none
 description Purchasing 3 2F-243
 mac-address 1CE6.C745.81E5
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:273
!
!
ephone  31
 device-security-mode none
 description Cust Svc 1 1F-041
 mac-address 0024.97C5.03C3
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:231 2:230
!
!
ephone  32
 device-security-mode none
 description Cust Svc 2 1F-042
 mac-address 0021.A01C.8650
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:232 2:230
!
!
ephone  33
 device-security-mode none
 description Cust Svc 3 1F-043
 mac-address 001D.A22A.BE41
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4350 label "Dispatch"
 speed-dial 3 4260 label "Credit"
 paging-dn 481
 type 7962
 button  1:233 2:230
!
!
ephone  34
 device-security-mode none
 description Frank Howell 1F-040
 mac-address 1CE6.C79F.919D
 ephone-template 1
 speed-dial 1 4219 label "M Bryant"
 paging-dn 481
 type 7965
 button  1:234 2s230
!
!
ephone  35
 device-security-mode none
 description Food Safety W-012
 mac-address 0C85.25FF.16AA
 ephone-template 1
 paging-dn 482
 type 7962
 button  1:274
!
!
ephone  36
 device-security-mode none
 description Copy Rm 2F 2F-250
 mac-address 001D.A249.31D4
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:275
!
!
ephone  37
 device-security-mode none
 description Will Call 1 W-001
 mac-address 1CE6.C754.7727
 ephone-template 1
 speed-dial 1 4366 label "Whse Office"
 paging-dn 482
 type 7962
 button  1:381 2m461
!
!
ephone  38
 device-security-mode none
 description Will Call 2 W-002
 mac-address 1CE6.C7CF.7052
 ephone-template 1
 speed-dial 1 4366 label "Whse Office"
 paging-dn 482
 type 7962
 button  1:382 2m461
!
!
ephone  39
 device-security-mode none
 description Will Call 3 W-003
 mac-address 0C85.2587.938C
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:383
!
!
ephone  40
 device-security-mode none
 description Dispatch 1 W-021
 mac-address 001D.A2B3.FB81
 ephone-template 1
 speed-dial 1 4210 label "Order Desk"
 speed-dial 2 4363 label "Receiving"
 paging-dn 482
 type 7962
 button  1:351 2:350
!
!
ephone  41
 device-security-mode none
 description Dispatch 2 W-022
 mac-address 1CE6.C7A7.A996
 ephone-template 1
 speed-dial 1 4350 label "Dispatch Main"
 speed-dial 2 4210 label "Order Desk"
 paging-dn 482
 type 7962
 button  1:352
!
!
ephone  42
 device-security-mode none
 description Ruben Begay W-020
 mac-address 0C85.257C.59F0
 ephone-template 1
 speed-dial 1 4366 label "Whse Office"
 paging-dn 482
 type 7962
 button  1:355
!
!
ephone  43
 device-security-mode none
 description Dock 1 D-101
 mac-address 0C85.2576.F810
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:361
!
!
ephone  44
 device-security-mode none
 description Dock 2 D-108
 mac-address 001D.A253.B42D
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:362
!
!
ephone  45
 device-security-mode none
 description Receiving D-120
 mac-address 1CE6.C7A4.FD66
 ephone-template 1
 speed-dial 1 4271 label "Purchasing"
 paging-dn 482
 type 7962
 button  1:363 2m461
!
!
ephone  46
 device-security-mode none
 description Freezer Office W-030
 mac-address 0C85.254D.DD4B
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:364
!
!
ephone  47
 device-security-mode none
 description Cold Dock D-131
 mac-address 0C85.25DB.8D87
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:365
!
!
ephone  48
 device-security-mode none
 description Whse Office W-010
 mac-address 0C85.2595.DC9C
 ephone-template 1
 speed-dial 1 4350 label "Dispatch"
 paging-dn 482
 type 7962
 button  1:366 2m461 3m462
!
!
ephone  49
 device-security-mode none
 description Inventory W-011
 mac-address 0021.A05B.E23F
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:367
!
!
ephone  50
 device-security-mode none
 description Fleet Shop F-001
 mac-address 0021.A085.5EC4
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:371
!
!
ephone  51
 device-security-mode none
 description Fuel Island F-004
 mac-address 0C85.25B7.27EC
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:372
!
!
ephone  52
 device-security-mode none
 description Guard Shack G-001
 mac-address 0C85.25AB.D90C
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:373
!
!
ephone  53
 device-security-mode none
 description Driver Room W-040
 mac-address 0021.A08E.414C
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:374
!
!
ephone  54
 device-security-mode none
 description Break Rm Whse W-041
 mac-address 0C85.25BE.FE2D
 ephone-template 1
 paging-dn 482
 type 7942
 button  1:375
!
!
ephone  55
 device-security-mode none
 description Test Kitchen 2F-260
 mac-address 0024.97AC.3D0A
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:276
!
!
ephone  56
 device-security-mode none
 description Conf Mauka 2F-251
 mac-address 0024.975D.869F
 ephone-template 1
 paging-dn 481
 type 7942
 button  1:277
!
!
!
ephone-hunt 1 sequential
 pilot 4590
 list 4211, 4212, 4213, 4214, 4215
 final 4690
 timeout 12
 description Order Desk
!
!
ephone-hunt 2 sequential
 pilot 4592
 list 4381, 4382, 4383
 final 4692
 timeout 12
 statistics collect
 description Will Call
!
!
!
alias exec sep show ephone summary brief
alias exec shg show ephone-hunt
!
line con 0
 exec-timeout 10 0
 logging synchronous
 login local
 stopbits 1
line aux 0
 stopbits 1
line vty 0 4
 access-class MGMT-IN in vrf-also
 exec-timeout 15 0
 login local
 transport input ssh
!
ntp server 10.20.1.10 prefer
ntp server 10.20.1.11
!
end
```

## VS-04\_voice\_programming\_standard\_rev7.pdf

[Open the file](inputs/VS-04_voice_programming_standard_rev7.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
VS-04 Rev 7  Voice Switch Programming Standard
Page 1
VS-04 Voice Switch Programming Standard
Kapalama Provision Company, Ltd. - Telecommunications
Applies to KPC-HNL-VG01 (ISR 4351, IOS XE 16.12, Unified CME 12.6, SCCP phones). Revision 7, 09/22/2025.
Owner: F. Harris
1. Numbering and entry tags
The carrier delivers four digits for 808-555-4200 through 4399. Everything from 4400 up is internal only. Directory
number tags on the switch follow the extension so an entry can be found without a list.
Use
Extensions
Tag rule
Example
Stations and shared lines
4200-4399
Last three digits of the extension
4211 is tag 211
Intercom
A410-A429
Same digits as the number, used in even/odd
pairs, next free pair
A410 is tag 410
Landing numbers
In the DID range
430-449, next free tag, lowest number first
4210 is tag 430
General mailbox forwards
4690-4699
450-459
4690 is tag 450
Park slots
4701-4719
460 plus the last two digits
4702 is tag 462
Paging
4800-4809
480 plus the last digit
4801 is tag 481
Message lamp on/off
8000.... / 8001....
498 / 499
Hunt group entries are numbered in the order they were created, next free number. A phone keeps its phone tag
when its user, jack, extension or hardware changes. An added phone takes the next tag above the highest in use.
Gaps are not refilled.
2. Line entries
2.1  Station lines are dual-line. Single-line entries left from the 2014 cutover are converted when an order touches
them.
2.2  Name is the caller ID name. Label is extension, space, short name. Description on a DID station or shared line is
the full number, written 808-555-4211. Description on any other entry says what it is in capitals, such as
LANDING - WILL CALL, PARK 1 GENERAL, GDM - COMPANY MAIN.
2.3  Coverage is busy and no answer to voicemail pilot 4600, no answer at 18 seconds, unless the order says
otherwise.
2.4  A hunt group member's line takes one call at a time. The second channel is kept for transfers, so a rep who is
talking is never offered another call.
2.5  Every station and shared line carries a calling class. Landing, park, paging and intercom entries do not.
Class
Switch list
Allows (911 and toll free are open to all)
A
user-internal
Extensions only
B
user-local
Oahu, 9 + 808 + 7 digits
C
user-neighbor
B, plus neighbor islands, 9 + 1 + 808 + 7 digits
D
user-ld
C, plus mainland, Canada and other domestic long distance
E
user-intl
D, plus international, 9 + 011
3. Phones
3.1  Description is the caller ID name, space, jack number, such as Receiving D-120.
3.2  Every phone has a softkey template and one paging zone. Template 1 is standard. New templates take the next
number.

--- page 2 of 2 ---
VS-04 Rev 7  Voice Switch Programming Standard
Page 2
3.3  Paging groups use multicast 239.20.1.x port 2000, where x is the tag less 400 (tag 481 is 239.20.1.81).
4. Groups
4.1  A public number never goes straight to a hunt pilot. It goes to a landing number, which forwards to the pilot by
day and to the general mailbox in night service.
4.2  The night service schedule is system-wide. The toggle code is in the configuration and is dialed at Reception,
x4201.
5. Change files
5.1  Three files per order, named for the order: WO-yy-nnnn_change.txt, WO-yy-nnnn_backout.txt,
WO-yy-nnnn_test.xlsx.
5.2  The change and backout files are plain ASCII command files, pasted into an SSH session from the enable
prompt with no editing. Each opens with a comment block: order number, device, baseline configuration file it
was written against, prepared date, purpose.
5.3  Break the file into numbered, commented steps. Work in an order the switch will accept on one pass: take keys
and groups off first, then remove entries, then build, then assign. A rejected line on site stops the job.
5.4  Only what the order changes. Do not restate settings that already stand, and do not touch phones or entries
outside the order.
5.5  Reset or restart the affected phones by phone tag. Never reset all. Warehouse phones are in use on Saturdays.
5.6  Do not save to startup in the change file. The installer saves by hand once the test sheet passes. Put that on the
test sheet.
5.7  The backout file returns every affected item to the baseline exactly, starting from the fully changed switch.
6. Test sheet
6.1  One workbook, one sheet, prints landscape on letter paper. Columns: No., Feature, From, Do this, Expected
result, Pass/Fail, Initials, Notes. The installer works straight down it with no other paper.
6.2  Every feature on the order is tested at least once, with actual numbers to dial. Outside calls come in from the
installer's cell phone.
6.3  Landing numbers are tested in both day and night condition. Weekend loads fall inside night service, so the sheet
says when to toggle, and leaves the switch in the condition the schedule calls for.
6.4  Include a block at the top for order number, date, installer and result, and a line at the bottom for the go or
back-out decision.
Rev
Date
Change
5
03/14/2023
Paging moved to multicast 239.20.1.x
6
08/02/2024
10-digit local dialing in class table
7
09/22/2025
Landing numbers required for all public group numbers; backout file required
```

## WO-26-0187\_feature\_request.xlsx

[Open the file](inputs/WO-26-0187_feature_request.xlsx) · Excel workbook, 14 KB

**Sheet: Request**

| WO-26-0187  Customer Care / Dispatch feature request |   |
|---|---|
| Field | Entry |
| Requested by | Floyd Harris, Telecommunications Supervisor, x4221 |
| Approved | Sharon Nunez, VP Operations, 02/10/2026 |
| System | KPC-HNL-VG01 (CME 12.6) |
| Load window | Saturday 02/21/2026, 13:00-16:00 HST. In service Monday 02/23/2026, 05:30. |
| Loaded by | Silvia Esposito, on site |
| Voicemail | Ebony Day has built boxes for 4216, 4217, 4218 and 4353, and renamed the 4690 box to Customer Care. Nothing to do on the voicemail side. |
| Wiring | All 2F-C jacks and the W-023 jack are live on VLAN 110. Phones are moved by the desk crew that morning, before the load. |
| What changes |   |
| Item | Feature |
| 1 | Order Desk and Customer Service become one group, Customer Care, eight positions on the second floor. Group ringing per the Groups tab. |
| 2 | New overflow group, Care Leads (Mei Bryant, Frank Howell). |
| 3 | Customer Service numbers 4230, 4231, 4232 and 4233 stop being phones and become landing numbers for the Customer Care group. They are on invoices and truck signage and must keep working. |
| 4 | Care and leads get a separate group log-out key (HLog). DND stays, but must no longer log anyone out of a group. The setting is system-wide, so the three Will Call phones get the same key set. |
| 5 | Dispatch 4350 becomes a shared multi-call line on all four Dispatch phones. |
| 6 | Charlotte Lucas and Tiffany Perkins: intercom pair, and 4205 appearing on Tiffany's phone. |
| 7 | Three park slots for Care and Dispatch. |
| 8 | New paging zone, Dispatch &amp; Dock, also reached by All Call. |
| 9 | Calling class changes per the Stations tab. |
| 10 | Phone swaps and one added phone per the Stations tab. MACs are in the stock list by asset tag. |

**Sheet: Stations**

| Stations: every phone touched by this order, as it should be when finished |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Line | Phone tag | Position / user | Ext now | Ext after | Phone now | Phone after | Asset tag (if swapped or added) | Jack after | Caller ID name | Line label | Calling class | Pickup group | Busy | No answer | No-answer secs |
| 1 | 11 | Care 1 (was Order Desk 1) | 4211 | 4211 | 7962 | 7962 |   | 2F-C01 | Care 1 | 4211 Care 1 | C | 21 | Voicemail | Voicemail | 18 |
| 2 | 12 | Care 2 (was Order Desk 2) | 4212 | 4212 | 7962 | 7962 |   | 2F-C02 | Care 2 | 4212 Care 2 | C | 21 | Voicemail | Voicemail | 18 |
| 3 | 13 | Care 3 (was Order Desk 3) | 4213 | 4213 | 7962 | 7962 |   | 2F-C03 | Care 3 | 4213 Care 3 | C | 21 | Voicemail | Voicemail | 18 |
| 4 | 14 | Care 4 (was Order Desk 4) | 4214 | 4214 | 7942 | 7962 | KPC-T0412 | 2F-C04 | Care 4 | 4214 Care 4 | C | 21 | Voicemail | Voicemail | 18 |
| 5 | 15 | Care 5 (was Order Desk 5) | 4215 | 4215 | 7942 | 7962 | KPC-T0413 | 2F-C05 | Care 5 | 4215 Care 5 | C | 21 | Voicemail | Voicemail | 18 |
| 6 | 31 | Care 6 (was Cust Svc 1) | 4231 | 4216 | 7962 | 7962 |   | 2F-C06 | Care 6 | 4216 Care 6 | C | 21 | Voicemail | Voicemail | 18 |
| 7 | 32 | Care 7 (was Cust Svc 2) | 4232 | 4217 | 7962 | 7962 |   | 2F-C07 | Care 7 | 4217 Care 7 | C | 21 | Voicemail | Voicemail | 18 |
| 8 | new | Care 8 |   | 4218 |   | 7962 | KPC-T0417 | 2F-C08 | Care 8 | 4218 Care 8 | C | 21 | Voicemail | Voicemail | 18 |
| 9 | 19 | Mei Bryant, Care Lead | 4219 | 4219 | 7962 | 7965 + 7915-24 | KPC-T0391 / KPC-X0031 | 2F-C10 | Mei Bryant | 4219 Bryant | D | 21 | Voicemail | Voicemail | 18 |
| 10 | 34 | Frank Howell, Care Lead | 4234 | 4234 | 7965 | 7965 + 7915-24 | KPC-X0032 (sidecar only) | 2F-C11 | Frank Howell | 4234 Howell | D | 21 | Voicemail | Voicemail | 18 |
| 11 | 42 | Ruben Begay, Dispatch | 4355 | 4355 | 7962 | 7962 |   | W-020 | Ruben Begay | 4355 Begay | D | 35 | Voicemail | Voicemail | 18 |
| 12 | 40 | Dispatch 1 | 4351 | 4351 | 7962 | 7962 |   | W-021 | Dispatch 1 | 4351 Dispatch 1 | C | 35 | Voicemail | Voicemail | 18 |
| 13 | 41 | Dispatch 2 | 4352 | 4352 | 7962 | 7962 |   | W-022 | Dispatch 2 | 4352 Dispatch 2 | C | 35 | Voicemail | Voicemail | 18 |
| 14 | 33 | Dispatch 3 (was Cust Svc 3) | 4233 | 4353 | 7962 | 7962 |   | W-023 | Dispatch 3 | 4353 Dispatch 3 | C | 35 | Voicemail | Voicemail | 18 |
| 15 | 5 | Charlotte Lucas, Director of Sales | 4205 | 4205 | 7965 | 7965 |   | 2F-204 | Charlotte Lucas | 4205 Lucas | E | 20 | Voicemail | Voicemail | 24 |
| 16 | 6 | Tiffany Perkins, Sales Assistant | 4206 | 4206 | 7962 | 7962 |   | 2F-205 | Tiffany Perkins | 4206 Perkins | D | 20 | Voicemail | Voicemail | 18 |
| 17 | 1 | Reception | 4201 | 4201 | 7965 + 7915-24 | 7965 + 7915-24 |   | 1F-001 | no change | no change | no change | no change | Voicemail | Voicemail | 18 |
| 18 | 37 | Will Call 1 | 4381 | 4381 | 7962 | 7962 |   | W-001 | no change | no change | no change | no change | Voicemail | Voicemail | 18 |
| 19 | 38 | Will Call 2 | 4382 | 4382 | 7962 | 7962 |   | W-002 | no change | no change | no change | no change | Voicemail | Voicemail | 18 |
| 20 | 39 | Will Call 3 | 4383 | 4383 | 7942 | 7942 |   | W-003 | no change | no change | no change | no change | Voicemail | Voicemail | 18 |
| 21 | 43 | Dock 1 | 4361 | 4361 | 7942 | 7942 |   | D-101 | no change | no change | no change | no change | none | none |   |
| 22 | 44 | Dock 2 | 4362 | 4362 | 7942 | 7942 |   | D-108 | no change | no change | no change | no change | none | none |   |

… (more columns in the original file)

**Sheet: Key layouts**

| Key layouts |   |   |
|---|---|---|
| Keys run top to bottom on the phone, then on into the sidecar (7 is the first sidecar key). These are complete layouts. Keys not listed are blank, so anything else on the phone today comes off. |   |   |
| Care rep (Care 1-8) |   |   |
| Key | Key is | How it works |
| 1 | Own extension | Normal ring |
| 2 | Park 4711 | Lamp, press to pick up |
| 3 | Park 4712 | Lamp, press to pick up |
| 4 | Park 4713 | Lamp, press to pick up |
| 5 | Dispatch 4350 | Speed dial, label Dispatch |
| 6 | Credit 4260 | Speed dial, label Credit |
| Care lead (Bryant, Howell) |   |   |
| Key | Key is | How it works |
| 1 | Own extension | Normal ring |
| 2 | Park 4711 | Lamp, press to pick up |
| 3 | Park 4712 | Lamp, press to pick up |
| 4 | Park 4713 | Lamp, press to pick up |
| 5 | Dispatch 4350 | Speed dial, label Dispatch |
| 6 | Credit 4260 | Speed dial, label Credit |
| 7 | Care 1, 4211 | In-use lamp, press to call |
| 8 | Care 2, 4212 | In-use lamp, press to call |
| 9 | Care 3, 4213 | In-use lamp, press to call |
| 10 | Care 4, 4214 | In-use lamp, press to call |
| 11 | Care 5, 4215 | In-use lamp, press to call |
| 12 | Care 6, 4216 | In-use lamp, press to call |
| 13 | Care 7, 4217 | In-use lamp, press to call |
| 14 | Care 8, 4218 | In-use lamp, press to call |
| Dispatch (Begay, Dispatch 1-3) |   |   |
| Key | Key is | How it works |
| 1 | Own extension | Normal ring |
| 2 | Dispatch 4350 | Shared line, triple-pulse ring so it stands out from the own line |
| 3 | Park 4711 | Lamp, press to pick up |
| 4 | Park 4712 | Lamp, press to pick up |
| 5 | Park 4713 | Lamp, press to pick up |
| 6 | Customer Care 4210 | Speed dial, label Cust Care |
| C. Lucas |   |   |
| Key | Key is | How it works |
| 1 | 4205 | Normal ring |
| 2 | Intercom to Tiffany Perkins | Label T Perkins |
| 3 | Sharon Nunez 4202 | Speed dial, as today |
| 4 | Customer Care 4210 | Speed dial, label Cust Care |
| T. Perkins |   |   |
| Key | Key is | How it works |
| 1 | 4206 | Normal ring |
| 2 | 4205 (Charlotte's line) | Shared, lamp flashes but does not ring |
| 3 | Intercom to Charlotte Lucas | Label C Lucas |
| 4 | Sharon Nunez 4202 | Speed dial, as today |
| 5 | Customer Care 4210 | Speed dial, label Cust Care |
| Reception |   |   |
| Key | Key is | How it works |
| 1 | 4201 | Normal ring, as today |
| 2-5 | Park 4701-4704 | As today |
| 6 | Customer Care 4210 | Speed dial, was labelled Order Desk, now Cust Care |
| 7, 9-11 | Nunez, Sales 1-3 | As today |
| 8 | Charlotte Lucas 4205 | In-use lamp, as today |
| 12 | Mei Bryant 4219 | In-use lamp. Replaces Cust Svc 4230. |
| 13 | Dispatch 4350 | In-use lamp, as today |
| 14-19 | Whse Office, Receiving, Credit, HR 1, Purchasing 1, Guard Shack | As today |

**Sheet: Groups and lines**

| Groups and lines |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hunt groups |   |   |   |   |   |   |   |   |
| Group | Ringing | Pilot (internal) | Members | Seconds per phone | Phones tried per call | Then to | Auto log-out | Statistics |
| Customer Care | Longest idle first | 4590 (keep) | Care 1-8: 4211, 4212, 4213, 4214, 4215, 4216, 4217, 4218 | 15 | 4 | Care Leads | After 2 group calls missed in a row | On |
| Care Leads | In order, Mei then Frank | 4591 (new) | 4219, 4234 | 15 | 2 | Customer Care general box 4690 | None | On |
| Will Call | No change | 4592 | 4381, 4382, 4383 | 12 | 3 | 4692 | None | On |
| Landing numbers |   |   |   |   |   |   |   |   |
| Night service hours do not change. The 4690 box entry on the switch is renamed Customer Care VM. |   |   |   |   |   |   |   |   |
| Number | Name | By day | Night service | Now |   |   |   |   |
| 4210 | Customer Care | Customer Care group | 4690 | Landing number, Order Desk |   |   |   |   |
| 4230 | Care 4230 | Customer Care group | 4690 | Shared line on the Cust Svc phones |   |   |   |   |
| 4231 | Care 4231 | Customer Care group | 4690 | Cust Svc 1 |   |   |   |   |
| 4232 | Care 4232 | Customer Care group | 4690 | Cust Svc 2 |   |   |   |   |
| 4233 | Care 4233 | Customer Care group | 4690 | Cust Svc 3 |   |   |   |   |
| Dispatch shared line |   |   |   |   |   |   |   |   |
| Number | Name | Label | Calls at once | Busy | No answer | Calling class | Pickup group |   |
| 4350 | Dispatch | 4350 Dispatch | 8: up to 6 incoming, 2 kept back for outgoing and transfers | 4210 | 4210 after 24 seconds | C | 35 |   |
| Intercom |   |   |   |   |   |   |   |   |
| Between | And | Works like |   |   |   |   |   |   |
| Charlotte Lucas | Tiffany Perkins | Sharon Nunez / Ops Admin pair: one press, answers on speaker, both directions |   |   |   |   |   |   |
| Park slots |   |   |   |   |   |   |   |   |
| Slot | Name | Recall |   |   |   |   |   |   |
| 4711 | Park Care 1 | Same timers and recall as 4701-4704 |   |   |   |   |   |   |
| 4712 | Park Care 2 | Same |   |   |   |   |   |   |
| 4713 | Park Care 3 | Same |   |   |   |   |   |   |
| Paging |   |   |   |   |   |   |   |   |
| Number | Name | Reaches |   |   |   |   |   |   |
| 4803 | Page Dispatch | Zone 3: Begay, Dispatch 1-3, Dock 1, Dock 2 |   |   |   |   |   |   |
| 4800 | Page All | Zones 1, 2 and 3 |   |   |   |   |   |   |
| Group softkeys |   |   |   |   |   |   |   |   |
| Phone state | Keys, left to right |   |   |   |   |   |   |   |
| Idle | HLog, Redial, Newcall, Pickup, Gpickup, Dnd, Cfwdall |   |   |   |   |   |   |   |
| Seized | Same as standard |   |   |   |   |   |   |   |
| Connected | Same as standard |   |   |   |   |   |   |   |

## phone\_stock\_2026-02-10.csv

[Open the file](inputs/phone_stock_2026-02-10.csv) · CSV table, 2 KB

| asset\_tag | part\_no | serial | mac | shelf | bench\_tested | status | reserved\_for |
|---|---|---|---|---|---|---|---|
| KPC-T0376 | CP-7942G | FCH1608NMRS | 1CE6C7CED636 | 1B | 2025-06-12 | AVAILABLE |   |
| KPC-T0377 | CP-7942G | FCH15338N3P | 0C85252DFF05 | 2B | 2025-09-03 | AVAILABLE |   |
| KPC-T0380 | CP-7962G | FCH1608MYFF | 0021A04DF730 | 2A | 2026-01-27 | BAD HOOKSWITCH |   |
| KPC-T0388 | CP-7965G | FCH1608P0F6 | 0C852503E6BD | 1B | 2025-11-18 | BAD HOOKSWITCH |   |
| KPC-T0391 | CP-7965G | FCH1502PL5M | 0021A0B70D81 | 3A | 2025-11-18 | RESERVED | WO-26-0187 M Bryant |
| KPC-T0392 | CP-7965G | FCH1437L73F | 0C85253836B6 | 3A | 2025-09-03 | AVAILABLE |   |
| KPC-T0402 | CP-7942G | FCH1533A1YJ | 1CE6C79E9F03 | 1A | 2025-09-03 | BAD HOOKSWITCH |   |
| KPC-T0405 | CP-7942G | FCH15192JZ7 | 001DA2E2CD53 | 1A | 2025-06-12 | AVAILABLE |   |
| KPC-T0409 | CP-7962G | FCH1437HKVM | 1CE6C73FAD06 | 2A | 2025-09-03 | AVAILABLE |   |
| KPC-T0411 | CP-7962G | FCH1608RTH0 | 001DA2A361EC | 1B | 2025-11-18 | AVAILABLE |   |
| KPC-T0412 | CP-7962G | FCH1519P12Y | 0C8525186934 | 2B | 2025-06-12 | RESERVED | WO-26-0187 Care 4 |
| KPC-T0413 | CP-7962G | FCH1533FMC0 | 1CE6C7BDF0A5 | 3B | 2025-06-12 | RESERVED | WO-26-0187 Care 5 |
| KPC-T0414 | CP-7962G | FCH1519RWGX | 0021A075DE0F | 3A | 2025-06-12 | BAD DISPLAY |   |
| KPC-T0415 | CP-7962G | FCH1608F53T | 1CE6C797BEB1 | 2B | 2025-06-12 | AVAILABLE |   |
| KPC-T0417 | CP-7962G | FCH15194V3L | 0021A0412AE6 | 2B | 2025-06-12 | RESERVED | WO-26-0187 Care 8 |
| KPC-T0418 | CP-7962G | FCH1608YNZA | 0021A06391D2 | 3B | 2025-09-03 | AVAILABLE |   |
| KPC-T0419 | CP-7942G | FCH15193R3Z | 001DA257E3AA | 1A | 2025-09-03 | AVAILABLE |   |
| KPC-T0420 | CP-7942G | FCH1533WL95 | 0021A000A967 | 2B | 2025-06-12 | AVAILABLE |   |
| KPC-T0422 | CP-7962G | FCH1502BGWE | 1CE6C79333AD | 1B | 2026-01-27 | BAD HOOKSWITCH |   |
| KPC-X0029 | CP-7915-24 | FCH1533VNG2 |   | 1B | 2025-06-12 | BAD DISPLAY |   |
| KPC-X0031 | CP-7915-24 | FCH1502J513 |   | 3A | 2026-01-27 | RESERVED | WO-26-0187 M Bryant |
| KPC-X0032 | CP-7915-24 | FCH1502U61M |   | 2B | 2025-09-03 | RESERVED | WO-26-0187 F Howell |
| KPC-X0033 | CP-7915-24 | FCH1533S6AH |   | 2A | 2026-01-27 | BAD DISPLAY |   |
