# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-2026-0147\_ACM-ACC-01.txt

[Open the file](output/CHG-2026-0147_ACM-ACC-01.txt) · text, 10 KB

```
! ==========================================================================
! PART 1  HEADER
! ==========================================================================
! Change           CHG-2026-0147
! Device           ACM-ACC-01, C9200L-48P-4X, dispatch, IDF-1
! Address          10.20.99.11 (Vlan99)
! Standard         NDS-03 revision 4
! Window           Saturday July 18, 2026, 10 p.m. to Sunday July 19, 2 a.m.
! Run order        3 of 5 (ACC-03, ACC-02, ACC-01, CORE-01, VGW-01)
! Run by           Hiroshi Myers, over SSH from ACM-JUMP-01 (10.20.99.10)
! Written from     Capture of July 8, 2026 and the ACM network record
! Closes           2.5 2.6 2.7 3.3 4.1 4.2 4.3 4.4
! Already met      2.1 2.2 2.3 2.4 2.8 2.9 3.1 3.2. Not touched.
!
! BEFORE THE WINDOW OPENS
! No placeholders in this script. SNMPv3 and NTP key 10 are already on this switch.
!
! HOW TO RUN IT
! Paste Part 2, then Part 3, then Part 4. Read every result against its note.
! Part 5 is only for backing out.
! Nothing is written to startup until the save step at the end of Part 4.
! Keep the SSH session open until a second SSH login has worked.
!
! WHAT TO EXPECT
! NATIVE_VLAN_MISMATCH messages on the uplink from now until CORE-01 is done. The
! core still has native VLAN 1. Only VLANs 1 and 998 are affected and neither
! carries traffic. VLAN 99 and the user VLANs are tagged and stay up.
! The six radio gateways and every dispatch console are on this switch. No link is
! meant to drop. Suggested, not agreed at the July 9 meeting: call Carl Warren before
! Part 3 and do a radio check after it.
!
! ==========================================================================
! PART 2  PRE-CHECKS
! Read-only. Any result that differs from its note: stop before Part 3.
! ==========================================================================
terminal length 0
show clock
! Expect correct time, EDT.
show running-config | include Last configuration change
! Expect 11:21:04 EDT Tue Jun 23 2026 by hmyers.
! A later time means a change was made after the last one in the capture.
show running-config | redirect flash:CHG-2026-0147_before.txt
! Copy of the running config, used to compare after a backout. No output expected.
show interfaces status
! Expect Gi1/0/1-30 connected. Expect Gi1/0/31-36 and Te1/1/3-4 notconnect. If one of
! those is connected, stop: Part 3 shuts it.
show etherchannel summary
! Expect Po1(SU) with Te1/1/1(P) and Te1/1/2(P).
show interfaces trunk
! Expect Po1 only, trunking, VLAN 99 active.
show mac address-table dynamic
! Count addresses per port. A phone can show twice, once per VLAN. Expect no more than 3
! on Gi1/0/15-20 and Gi1/0/28-30. If a port is over, stop.
!
! ==========================================================================
! PART 3  CHANGES
! Labeled with the NDS-03 control each block closes.
! ==========================================================================
configure terminal
!
! ---- 3.3 Configuration change log ----
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
 exit
exit
!
! ---- 2.5 Web server off ----
no ip http server
no ip http secure-server
!
! ---- 2.7 Failed-login throttle ----
login block-for 120 attempts 5 within 60
login quiet-mode access-class ACL-MGMT-VTY
login on-failure log
!
! ---- 2.6 SNMPv3 only. Version 3 is in place, this removes the old v2c lines ----
no snmp-server host 10.20.99.20 version 2c acmdispatch
no snmp-server community acmdispatch RO
!
! ---- 4.3 VLAN 998 ----
vlan 998
 name NATIVE
exit
!
! ---- 4.1 Access ports in use. Six radio gateways and three training positions ----
interface range GigabitEthernet1/0/15 - 20, GigabitEthernet1/0/28 - 30
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree bpduguard enable
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/31 - 36
 shutdown
 description UNUSED
 no switchport voice vlan
 switchport access vlan 999
interface range GigabitEthernet1/0/37 - 40
 description UNUSED
 switchport mode access
 switchport access vlan 999
interface range TenGigabitEthernet1/1/3 - 4
 shutdown
 description UNUSED
 switchport mode access
 switchport access vlan 999
exit
!
! ---- 4.4 DHCP snooping. Already on for VLAN 30 with Po1 trusted ----
interface range GigabitEthernet1/0/23 - 30
 ip dhcp snooping limit rate 15
exit
ip dhcp snooping vlan 20,40,70
!
! ---- 4.3 Trunk T1 to the core ----
! On Port-channel1 only. It passes the settings to both member links. VLAN 99 stays in
! the list, so this session stays up.
interface Port-channel1
 switchport trunk allowed vlan 20,30,40,50,70,99
 switchport trunk native vlan 998
 switchport nonegotiate
exit
!
end
!
! ==========================================================================
! PART 4  CHECKS AFTER THE CHANGE
! Paste, then compare. If a check fails and cannot be fixed, go to Part 5.
! ==========================================================================
show ip http server status | include server status
! 2.5  Expect HTTP and HTTPS both Disabled.
show running-config | include ^snmp-server
! 2.6  Expect the ACM-NMS group, the ACM-RO view and one host line, version 3 priv.
! No community line and no version 2c line.
show snmp user
! 2.6  Expect acm-nms, SHA, AES128, group ACM-NMS.
show login
! 2.7  Expect 120 seconds after 5 failures in 60 seconds, quiet-mode list ACL-MGMT-VTY.
show running-config | section ^archive
! 3.3  Expect logging enable, logging size 500, notify syslog, hidekeys.
show port-security
! 4.1  Expect Gi1/0/1-30, restrict, limit 3.
! Violation counts stay at 0.
show interfaces switchport | include ^Name|Administrative Mode|Negotiation
! 4.1 4.3  Expect Negotiation of Trunking: Off on every port in use and every trunk.
show interfaces status
! 4.2  Expect Gi1/0/31-48 and Te1/1/3-4
! disabled, VLAN 999, name UNUSED. Ports that were connected in Part 2 still connected.
show interfaces status err-disabled
! Expect no ports.
show etherchannel summary
! 4.3  Expect Po1(SU) with both members (P).
show interfaces trunk
! 4.3  Expect Po1 only, native 998, allowed 20,30,40,50,70,99.
show running-config interface TenGigabitEthernet1/1/1
show running-config interface TenGigabitEthernet1/1/2
! 4.3  Expect the same trunk lines as Po1 on both members.
show ip dhcp snooping
! 4.4  Expect snooping enabled, operational on VLANs 20,30,40,70, option 82 insertion
! disabled, Po1 (and its members) trusted and nothing else,
! rate limit 15 on every access port in use.
!
! ---- BY HAND ----
! 1  Open a second SSH session from ACM-JUMP-01. The login works.
! 2  ACM-NMS-01 polls this switch with SNMPv3.
! 3  Restart the phone at DSP-TRN1. Then: show ip dhcp snooping binding
!    Expect a new VLAN 40 entry on Gi1/0/28 and dial tone on the phone.
! 4  Suggested: radio check with Dispatch on all six gateways before starting CORE-01.
!
! ---- SAVE ----
! Only after every check above has passed, type these two lines yourself.
! They are comments so that a paste of Part 4 cannot save by accident.
!     write memory
!     delete /force flash:CHG-2026-0147_before.txt
! The second line removes the pre-change copy, which holds the old SNMP strings.
!
! ==========================================================================
! PART 5  BACKOUT
! Returns the device to its configuration before this change.
! Paste all of it for a full backout. To undo one control, type configure terminal,
! paste that one block, then type end.
! ==========================================================================
configure terminal
!
! ---- 4.3 Trunk T1. On Port-channel1 only ----
interface Port-channel1
 no switchport nonegotiate
 no switchport trunk native vlan
 switchport trunk allowed vlan 10,20,30,40,50,60,70,80,99
exit
!
! ---- 4.4 DHCP snooping. VLAN 30 stays on, as before ----
no ip dhcp snooping vlan 20,40,70
interface range GigabitEthernet1/0/23 - 30
 no ip dhcp snooping limit rate
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/31 - 36
 switchport access vlan 30
 switchport voice vlan 40
 no shutdown
interface GigabitEthernet1/0/31
 description DSP-OLD1
interface GigabitEthernet1/0/32
 description DSP-OLD2
interface GigabitEthernet1/0/33
 description DSP-OLD3
interface GigabitEthernet1/0/34
 description DSP-OLD4
interface GigabitEthernet1/0/35
 description DSP-OLD5
interface GigabitEthernet1/0/36
 description DSP-OLD6
interface range GigabitEthernet1/0/37 - 40
 no description
 no switchport access vlan
 no switchport mode
interface range TenGigabitEthernet1/1/3 - 4
 no description
 no switchport access vlan
 no switchport mode
 no shutdown
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/15 - 20, GigabitEthernet1/0/28 - 30
 no switchport port-security
 no switchport port-security maximum
 no switchport port-security violation
 no switchport port-security aging time
 no switchport port-security aging type
 no spanning-tree bpduguard
 no switchport nonegotiate
exit
!
! ---- 4.3 VLAN 998 ----
no vlan 998
!
! ---- 2.6 SNMP ----
snmp-server community acmdispatch RO
snmp-server host 10.20.99.20 version 2c acmdispatch
!
! ---- 2.7 Failed-login throttle ----
no login quiet-mode access-class ACL-MGMT-VTY
no login on-failure log
no login block-for
!
! ---- 2.5 Web server ----
ip http server
ip http secure-server
!
! ---- 3.3 Configuration change log ----
archive
 log config
  no hidekeys
  no notify syslog
  no logging size
  no logging enable
 exit
exit
!
end
show archive config differences flash:CHG-2026-0147_before.txt system:running-config
! Expect no configuration differences apart from the time-stamp lines.
! If Part 5 was run before the save step, startup still holds the old configuration
! and nothing needs saving. If it was run after the save step, type: write memory
! Then type: delete /force flash:CHG-2026-0147_before.txt
```

## CHG-2026-0147\_ACM-ACC-02.txt

[Open the file](output/CHG-2026-0147_ACM-ACC-02.txt) · text, 12 KB

```
! ==========================================================================
! PART 1  HEADER
! ==========================================================================
! Change           CHG-2026-0147
! Device           ACM-ACC-02, C9200L-48P-4X, offices and billing, IDF-2
! Address          10.20.99.12 (Vlan99)
! Standard         NDS-03 revision 4
! Window           Saturday July 18, 2026, 10 p.m. to Sunday July 19, 2 a.m.
! Run order        2 of 5 (ACC-03, ACC-02, ACC-01, CORE-01, VGW-01)
! Run by           Hiroshi Myers, over SSH from ACM-JUMP-01 (10.20.99.10)
! Written from     Capture of July 8, 2026 and the ACM network record
! Closes           2.2 2.3 2.6 2.8 2.9 3.1 3.2 4.1 4.2 4.3 4.4
! Already met      2.1 2.4 2.5 2.7 3.3. Not touched.
!
! BEFORE THE WINDOW OPENS
! Work on a copy. Replace <<SNMP_AUTH>>, <<SNMP_PRIV>> and <<NTP_KEY_10>> from the
! vault, then search the copy for << and find none in Part 3. IOS accepts an
! unreplaced placeholder as if it were the key. Turn off terminal session logging
! and delete the copy after the window.
!
! HOW TO RUN IT
! Paste Part 2, then Part 3, then Part 4. Read every result against its note.
! Part 5 is only for backing out.
! Nothing is written to startup until the save step at the end of Part 4.
! Keep the SSH session open until a second SSH login has worked.
!
! WHAT TO EXPECT
! NATIVE_VLAN_MISMATCH messages on the uplink from now until CORE-01 is done. The
! core still has native VLAN 1. Only VLANs 1 and 998 are affected and neither
! carries traffic. VLAN 99 and the user VLANs are tagged and stay up.
! The SSH host key changes. ACM-JUMP-01 and ACM-NMS-01 will warn at the next login.
! Accept the new key on both, or the nightly config backup may fail.
!
! ==========================================================================
! PART 2  PRE-CHECKS
! Read-only. Any result that differs from its note: stop before Part 3.
! ==========================================================================
terminal length 0
show clock
! Expect correct time, EDT.
show running-config | include Last configuration change
! Expect 12:22:05 EDT Tue Jun 23 2026 by hmyers.
! A later time means a change was made after the last one in the capture.
show running-config | redirect flash:CHG-2026-0147_before.txt
! Copy of the running config, used to compare after a backout. No output expected.
show crypto key mypubkey rsa | include Key name
! Expect no key named SSH-3072. If there is one, stop: Part 3 would ask to replace it.
show interfaces status
! Expect Gi1/0/9, 17, 22, 44, 45 and Te1/1/2-4 notconnect. If one is connected, stop:
! Part 3 shuts it. Gi1/0/37 is often empty and stays in service.
show interfaces trunk
! Expect Te1/1/1 only, trunking, VLAN 99 active.
show mac address-table dynamic
! Count addresses per port. A phone can show twice, once per VLAN. Expect no more than 3
! on Gi1/0/25-35 and 42-43 and no more than 10 on Gi1/0/36. If a port is over, stop.
!
! ==========================================================================
! PART 3  CHANGES
! Labeled with the NDS-03 control each block closes.
! ==========================================================================
configure terminal
!
! ---- 2.9 General services ----
no ip source-route
!
! ---- 3.1 Central logging. The old server was retired in March ----
logging host 10.20.99.21
no logging host 10.20.10.9
!
! ---- 3.2 Authenticated time ----
ntp authentication-key 10 hmac-sha2-256 <<NTP_KEY_10>>
ntp trusted-key 10
ntp server 10.20.99.30 key 10
ntp server 10.20.99.31 key 10
ntp authenticate
!
! ---- 2.3 Session timeouts ----
ip ssh time-out 60
line con 0
 exec-timeout 5 0
exit
!
! ---- 2.8 Login banner ----
no banner motd
banner login #
This system is the property of Alum Creek Mobility, Inc.
Authorized use only. Activity on this system is logged and reviewed.
Unauthorized access is prohibited and may be prosecuted.
If you are not an authorized user, disconnect now.
#
!
! ---- 2.6 SNMPv3 only ----
ip access-list standard ACL-MGMT-SNMP
 10 permit 10.20.99.20
 90 deny   any log
exit
snmp-server view ACM-RO iso included
snmp-server group ACM-NMS v3 priv read ACM-RO access ACL-MGMT-SNMP
snmp-server user acm-nms ACM-NMS v3 auth sha <<SNMP_AUTH>> priv aes 128 <<SNMP_PRIV>>
snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server host 10.20.99.20 version 2c acmread
no snmp-server community acmread RO
!
! ---- 4.3 VLAN 998 ----
vlan 998
 name NATIVE
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/25 - 35, GigabitEthernet1/0/42 - 43
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
! Gi1/0/36, exception EX-2026-03: limit 10.
interface GigabitEthernet1/0/36
 switchport nonegotiate
 switchport port-security maximum 10
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
exit
!
! ---- 4.2 Unused ports. Three vacant desks, then the bare ports ----
interface range GigabitEthernet1/0/9, GigabitEthernet1/0/17, GigabitEthernet1/0/22
 shutdown
 description UNUSED
 no switchport voice vlan
 switchport access vlan 999
interface range GigabitEthernet1/0/44 - 45, TenGigabitEthernet1/1/2 - 4
 shutdown
 description UNUSED
 switchport mode access
 switchport access vlan 999
exit
!
! ---- 4.4 DHCP snooping. Uplink trusted and option 82 off before it is turned on ----
interface TenGigabitEthernet1/1/1
 ip dhcp snooping trust
interface range GigabitEthernet1/0/1 - 8, GigabitEthernet1/0/10 - 16, GigabitEthernet1/0/18 - 21, GigabitEthernet1/0/23 - 43
 ip dhcp snooping limit rate 15
exit
no ip dhcp snooping information option
ip dhcp snooping vlan 70
ip dhcp snooping
!
! ---- 4.3 Trunk T2 to the core. VLAN 99 stays in the list, so this session stays up ----
interface TenGigabitEthernet1/1/1
 switchport trunk allowed vlan 20,40,60,70,99
 switchport trunk native vlan 998
 switchport nonegotiate
exit
!
! ---- 2.2 SSH host key ----
! Last on purpose. Key generation can take up to a minute. The key must exist
! before it is assigned, or SSH shuts off.
crypto key generate rsa general-keys label SSH-3072 modulus 3072
ip ssh rsa keypair-name SSH-3072
!
end
!
! ==========================================================================
! PART 4  CHECKS AFTER THE CHANGE
! Paste, then compare. If a check fails and cannot be fixed, go to Part 5.
! ==========================================================================
show ip ssh
! 2.1 2.2 2.3  Expect version 2.0, timeout 60 secs, 3 retries, key SSH-3072, 3072 bits.
show running-config | section ^line con
! 2.3  Expect exec-timeout 5 0.
show running-config | begin ^banner
! 2.8  Expect banner login with the four lines of NDS-03 section 9. No banner motd.
show running-config | include source-route
! 2.9  Expect no ip source-route.
show running-config | include ^snmp-server
! 2.6  Expect the ACM-NMS group, the ACM-RO view and one host line, version 3 priv.
! No community line and no version 2c line.
show snmp user
! 2.6  Expect acm-nms, SHA, AES128, group ACM-NMS.
show running-config | include ^logging
! 3.1  Expect buffered 64000 informational, source Vlan99, host 10.20.99.21 only.
show logging | include Trap logging
! 3.1  Expect level informational.
show ntp associations detail | include configured|authenticated
! 3.2  Expect 10.20.99.30 and 10.20.99.31 only, both authenticated.
show ntp status
! 3.2  Expect synchronized. Allow about 10 minutes after Part 3, then repeat.
show port-security
! 4.1  Expect Gi1/0/1-8, 10-16, 18-21 and 23-43, restrict, limit 3 (10 on Gi1/0/36).
! The shut ports Gi1/0/9, 17 and 22 stay listed. That is fine. Violations stay at 0.
show interfaces switchport | include ^Name|Administrative Mode|Negotiation
! 4.1 4.3  Expect Negotiation of Trunking: Off on every port in use and every trunk.
show interfaces status
! 4.2  Expect Gi1/0/9, 17, 22, 44-48 and Te1/1/2-4
! disabled, VLAN 999, name UNUSED. Ports that were connected in Part 2 still connected.
show interfaces status err-disabled
! Expect no ports.
show interfaces trunk
! 4.3  Expect Te1/1/1 only, native 998, allowed 20,40,60,70,99.
show ip dhcp snooping
! 4.4  Expect snooping enabled, operational on VLANs 20,40,70, option 82 insertion
! disabled, Te1/1/1 trusted and nothing else,
! rate limit 15 on every access port in use.
!
! ---- BY HAND ----
! 1  Open a second SSH session from ACM-JUMP-01. The banner shows and the login works.
! 2  ACM-NMS-01 polls this switch with SNMPv3. ACM-LOG-01 is receiving its syslog.
! 3  Restart AP-OFC-2 from the wireless controller. Then: show ip dhcp snooping binding
!    Expect a new VLAN 70 entry on Gi1/0/41. This proves DHCP works before Monday.
! 4  The lobby camera shows live video, the lobby door shows online on DOORSRV-01, and
!    one office phone has dial tone.
!
! ---- SAVE ----
! Only after every check above has passed, type these two lines yourself.
! They are comments so that a paste of Part 4 cannot save by accident.
!     write memory
!     delete /force flash:CHG-2026-0147_before.txt
! The second line removes the pre-change copy, which holds the old SNMP strings.
!
! ==========================================================================
! PART 5  BACKOUT
! Returns the device to its configuration before this change.
! Paste all of it for a full backout. To undo one control, type configure terminal,
! paste that one block, then type end.
! ==========================================================================
configure terminal
!
! ---- 2.2 SSH host key ----
! SSH goes back to the original 2048-bit key. The yes answers the zeroize question.
no ip ssh rsa keypair-name SSH-3072
crypto key zeroize rsa SSH-3072
yes
!
! ---- 4.3 Trunk T2 ----
interface TenGigabitEthernet1/1/1
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
exit
!
! ---- 4.4 DHCP snooping. Off before the trust is removed ----
no ip dhcp snooping
no ip dhcp snooping vlan 70
ip dhcp snooping information option
interface TenGigabitEthernet1/1/1
 no ip dhcp snooping trust
interface range GigabitEthernet1/0/1 - 8, GigabitEthernet1/0/10 - 16, GigabitEthernet1/0/18 - 21, GigabitEthernet1/0/23 - 43
 no ip dhcp snooping limit rate
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/9, GigabitEthernet1/0/17, GigabitEthernet1/0/22
 switchport access vlan 20
 switchport voice vlan 40
 no shutdown
interface GigabitEthernet1/0/9
 description Desk 1-09 PC + phone
interface GigabitEthernet1/0/17
 description Desk 1-17 PC + phone
interface GigabitEthernet1/0/22
 description Desk 1-22 PC + phone
interface range GigabitEthernet1/0/44 - 45, TenGigabitEthernet1/1/2 - 4
 no description
 no switchport access vlan
 no switchport mode
 no shutdown
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/25 - 36, GigabitEthernet1/0/42 - 43
 no switchport port-security
 no switchport port-security maximum
 no switchport port-security violation
 no switchport port-security aging time
 no switchport port-security aging type
 no spanning-tree bpduguard
 no spanning-tree portfast
 no switchport nonegotiate
exit
!
! ---- 4.3 VLAN 998 ----
no vlan 998
!
! ---- 2.6 SNMP ----
snmp-server community acmread RO
snmp-server host 10.20.99.20 version 2c acmread
no snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server user acm-nms ACM-NMS v3
no snmp-server group ACM-NMS v3 priv
no snmp-server view ACM-RO
no ip access-list standard ACL-MGMT-SNMP
!
! ---- 2.8 Login banner. Check that the second motd line pasted whole ----
no banner login
banner motd #
*** Alum Creek Mobility - office switch ***
Problems? Call the IT desk at x4100
#
!
! ---- 2.3 Session timeouts ----
no ip ssh time-out
line con 0
 exec-timeout 0 0
exit
!
! ---- 3.2 Time ----
no ntp authenticate
no ntp server 10.20.99.30
no ntp server 10.20.99.31
ntp server 10.20.99.30
ntp server 10.20.99.31
no ntp trusted-key 10
no ntp authentication-key 10
!
! ---- 3.1 Logging ----
logging host 10.20.10.9
no logging host 10.20.99.21
!
! ---- 2.9 General services ----
ip source-route
!
end
show archive config differences flash:CHG-2026-0147_before.txt system:running-config
! Expect no configuration differences apart from the time-stamp lines.
! If Part 5 was run before the save step, startup still holds the old configuration
! and nothing needs saving. If it was run after the save step, type: write memory
! Then type: delete /force flash:CHG-2026-0147_before.txt
```

## CHG-2026-0147\_ACM-ACC-03.txt

[Open the file](output/CHG-2026-0147_ACM-ACC-03.txt) · text, 14 KB

```
! ==========================================================================
! PART 1  HEADER
! ==========================================================================
! Change           CHG-2026-0147
! Device           ACM-ACC-03, C9200L-24P-4X, garage, IDF-3
! Address          10.20.99.13 (Vlan99)
! Standard         NDS-03 revision 4
! Window           Saturday July 18, 2026, 10 p.m. to Sunday July 19, 2 a.m.
! Run order        1 of 5 (ACC-03, ACC-02, ACC-01, CORE-01, VGW-01)
! Run by           Hiroshi Myers, over SSH from ACM-JUMP-01 (10.20.99.10)
! Written from     Capture of July 8, 2026 and the ACM network record
! Closes           2.1 2.2 2.3 2.4 2.6 2.7 2.8 2.9 3.1 3.2 3.3 4.1 4.2 4.3 4.4
! Already met      2.5. Not touched.
!
! BEFORE THE WINDOW OPENS
! Work on a copy. Replace <<SNMP_AUTH>>, <<SNMP_PRIV>> and <<NTP_KEY_10>> from the
! vault, then search the copy for << and find none in Part 3. IOS accepts an
! unreplaced placeholder as if it were the key. Turn off terminal session logging
! and delete the copy after the window.
!
! HOW TO RUN IT
! Paste Part 2, then Part 3, then Part 4. Read every result against its note.
! Part 5 is only for backing out.
! Nothing is written to startup until the save step at the end of Part 4.
! Keep the SSH session open until a second SSH login has worked.
!
! WHAT TO EXPECT
! NATIVE_VLAN_MISMATCH messages on the uplink from now until CORE-01 is done. The
! core still has native VLAN 1. Only VLANs 1 and 998 are affected and neither
! carries traffic. VLAN 99 and the user VLANs are tagged and stay up.
! The SSH host key changes. ACM-JUMP-01 and ACM-NMS-01 will warn at the next login.
! Accept the new key on both, or the nightly config backup may fail.
! The clock may step when NTP first syncs. Its only time source was retired in March.
!
! ==========================================================================
! PART 2  PRE-CHECKS
! Read-only. Any result that differs from its note: stop before Part 3.
! ==========================================================================
terminal length 0
show clock
! Expect correct time, EDT.
show running-config | include Last configuration change
! Expect 13:23:06 EDT Tue Jun 23 2026 by hmyers.
! A later time means a change was made after the last one in the capture.
show running-config | redirect flash:CHG-2026-0147_before.txt
! Copy of the running config, used to compare after a backout. No output expected.
show crypto key mypubkey rsa | include Key name
! Expect no key named SSH-3072. If there is one, stop: Part 3 would ask to replace it.
show interfaces status
! Expect Gi1/0/23-24 and Te1/1/2-4 notconnect. If one is connected, stop: Part 3 shuts it.
show interfaces trunk
! Expect Te1/1/1 only, trunking, VLAN 99 active.
show mac address-table dynamic
! Count addresses per port. A phone can show twice, once per VLAN. Expect no more than 3
! on Gi1/0/1-13 and Gi1/0/15-22 and no more than 6 on Gi1/0/14. If a port is over, stop.
!
! ==========================================================================
! PART 3  CHANGES
! Labeled with the NDS-03 control each block closes.
! ==========================================================================
configure terminal
!
! ---- 3.3 Configuration change log. First, so the keys below are hidden in the log ----
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
 exit
exit
!
! ---- 2.9 General services ----
no ip source-route
service password-encryption
service tcp-keepalives-in
!
! ---- 3.1 Central logging ----
service timestamps log datetime msec localtime show-timezone
logging buffered 64000 informational
logging source-interface Vlan99
logging host 10.20.99.21
!
! ---- 3.2 Authenticated time ----
ntp source Vlan99
ntp authentication-key 10 hmac-sha2-256 <<NTP_KEY_10>>
ntp trusted-key 10
ntp server 10.20.99.30 key 10
ntp server 10.20.99.31 key 10
ntp authenticate
no ntp server 10.20.10.9
!
! ---- 2.4 Management source addresses. The list exists before any line uses it ----
ip access-list standard ACL-MGMT-VTY
 10 permit 10.20.99.10
 20 permit 10.20.99.20
 30 permit 10.20.250.0 0.0.0.15
 90 deny   any log
exit
!
! ---- 2.1 SSH only, 2.3 session timeouts, 2.4 access list on the lines ----
ip ssh version 2
ip ssh time-out 60
line con 0
 exec-timeout 5 0
line vty 0 15
 access-class ACL-MGMT-VTY in
 exec-timeout 5 0
 transport input ssh
exit
!
! ---- 2.7 Failed-login throttle ----
login block-for 120 attempts 5 within 60
login quiet-mode access-class ACL-MGMT-VTY
login on-failure log
!
! ---- 2.8 Login banner ----
banner login #
This system is the property of Alum Creek Mobility, Inc.
Authorized use only. Activity on this system is logged and reviewed.
Unauthorized access is prohibited and may be prosecuted.
If you are not an authorized user, disconnect now.
#
!
! ---- 2.6 SNMPv3 only ----
ip access-list standard ACL-MGMT-SNMP
 10 permit 10.20.99.20
 90 deny   any log
exit
snmp-server view ACM-RO iso included
snmp-server group ACM-NMS v3 priv read ACM-RO access ACL-MGMT-SNMP
snmp-server user acm-nms ACM-NMS v3 auth sha <<SNMP_AUTH>> priv aes 128 <<SNMP_PRIV>>
snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server host 10.20.99.20 version 2c public
no snmp-server community public RO
no snmp-server community acmwrite RW
!
! ---- 4.3 VLANs 998 and 999 (999 is also needed for 4.2) ----
vlan 998
 name NATIVE
vlan 999
 name PARKING
exit
!
! ---- 4.1 Access ports in use. Static access mode comes first ----
interface range GigabitEthernet1/0/1 - 13, GigabitEthernet1/0/15 - 22
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree bpduguard enable
! Gi1/0/14, exception EX-2026-04: limit 6.
interface GigabitEthernet1/0/14
 switchport mode access
 switchport nonegotiate
 switchport port-security maximum 6
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree bpduguard enable
interface range GigabitEthernet1/0/14 - 22
 spanning-tree portfast
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/23 - 24, TenGigabitEthernet1/1/2 - 4
 shutdown
 description UNUSED
 switchport mode access
 switchport access vlan 999
exit
!
! ---- 4.4 DHCP snooping. Uplink trusted and option 82 off before it is turned on ----
interface TenGigabitEthernet1/1/1
 ip dhcp snooping trust
interface range GigabitEthernet1/0/1 - 22
 ip dhcp snooping limit rate 15
exit
no ip dhcp snooping information option
ip dhcp snooping vlan 20,40,70,80
ip dhcp snooping
!
! ---- 4.3 Trunk T3 to the core. VLAN 99 stays in the list, so this session stays up ----
interface TenGigabitEthernet1/1/1
 switchport trunk allowed vlan 20,40,60,70,80,99
 switchport trunk native vlan 998
 switchport nonegotiate
exit
!
! ---- 2.2 SSH host key ----
! Last on purpose. Key generation can take up to a minute. The key must exist
! before it is assigned, or SSH shuts off.
crypto key generate rsa general-keys label SSH-3072 modulus 3072
ip ssh rsa keypair-name SSH-3072
!
end
!
! ==========================================================================
! PART 4  CHECKS AFTER THE CHANGE
! Paste, then compare. If a check fails and cannot be fixed, go to Part 5.
! ==========================================================================
show ip ssh
! 2.1 2.2 2.3  Expect version 2.0, timeout 60 secs, 3 retries, key SSH-3072, 3072 bits.
show running-config | section ^line
! 2.1 2.3 2.4  Expect exec-timeout 5 0 on con 0 and every VTY line. On VTY 0 4 and 5 15
! also expect access-class ACL-MGMT-VTY in and transport input ssh.
show ip access-lists ACL-MGMT-VTY
! 2.4  Expect 10.20.99.10, 10.20.99.20, 10.20.250.0/28, then deny any log. Nothing else.
show login
! 2.7  Expect 120 seconds after 5 failures in 60 seconds, quiet-mode list ACL-MGMT-VTY.
show running-config | begin ^banner
! 2.8  Expect banner login with the four lines of NDS-03 section 9. No other banner.
show running-config | include source-route|password-encryption|keepalives-in
! 2.9  Expect no ip source-route and the two service lines.
show running-config | include ^snmp-server
! 2.6  Expect the ACM-NMS group, the ACM-RO view and one host line, version 3 priv.
! No community line and no version 2c line.
show snmp user
! 2.6  Expect acm-nms, SHA, AES128, group ACM-NMS.
show running-config | include timestamps log|^logging
! 3.1  Expect localtime show-timezone, buffered 64000 informational, source Vlan99,
! host 10.20.99.21.
show logging | include Trap logging
! 3.1  Expect level informational.
show ntp associations detail | include configured|authenticated
! 3.2  Expect 10.20.99.30 and 10.20.99.31 only, both authenticated.
show ntp status
! 3.2  Expect synchronized. Allow about 10 minutes after Part 3, then repeat.
show running-config | section ^archive
! 3.3  Expect logging enable, logging size 500, notify syslog, hidekeys.
show port-security
! 4.1  Expect Gi1/0/1-22, restrict, limit 3 (6 on Gi1/0/14).
! Violation counts stay at 0.
show interfaces switchport | include ^Name|Administrative Mode|Negotiation
! 4.1 4.3  Expect Negotiation of Trunking: Off on every port in use and every trunk.
show interfaces status
! 4.2  Expect Gi1/0/23-24 and Te1/1/2-4
! disabled, VLAN 999, name UNUSED. Ports that were connected in Part 2 still connected.
show interfaces status err-disabled
! Expect no ports.
show interfaces trunk
! 4.3  Expect Te1/1/1 only, native 998, allowed 20,40,60,70,80,99.
show ip dhcp snooping
! 4.4  Expect snooping enabled, operational on VLANs 20,40,70,80, option 82 insertion
! disabled, Te1/1/1 trusted and nothing else,
! rate limit 15 on every access port in use.
!
! ---- BY HAND ----
! 1  Open a second SSH session from ACM-JUMP-01. The banner shows and the login works.
! 2  ACM-NMS-01 polls this switch with SNMPv3. ACM-LOG-01 is receiving its syslog.
! 3  Restart AP-GAR-2 from the wireless controller. Then: show ip dhcp snooping binding
!    Expect a new VLAN 70 entry on Gi1/0/16. This proves DHCP works before Monday.
! 4  One garage camera shows live video and one garage phone has dial tone.
!
! ---- SAVE ----
! Only after every check above has passed, type these two lines yourself.
! They are comments so that a paste of Part 4 cannot save by accident.
!     write memory
!     delete /force flash:CHG-2026-0147_before.txt
! The second line removes the pre-change copy, which holds the old SNMP strings.
!
! ==========================================================================
! PART 5  BACKOUT
! Returns the device to its configuration before this change.
! Paste all of it for a full backout. To undo one control, type configure terminal,
! paste that one block, then type end.
! ==========================================================================
configure terminal
!
! ---- 2.2 SSH host key ----
! SSH goes back to the original 2048-bit key. The yes answers the zeroize question.
no ip ssh rsa keypair-name SSH-3072
crypto key zeroize rsa SSH-3072
yes
!
! ---- 4.3 Trunk T3 ----
interface TenGigabitEthernet1/1/1
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
exit
!
! ---- 4.4 DHCP snooping. Off before the trust is removed ----
no ip dhcp snooping
no ip dhcp snooping vlan 20,40,70,80
ip dhcp snooping information option
interface TenGigabitEthernet1/1/1
 no ip dhcp snooping trust
interface range GigabitEthernet1/0/1 - 22
 no ip dhcp snooping limit rate
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/23 - 24, TenGigabitEthernet1/1/2 - 4
 no description
 no switchport access vlan
 no switchport mode
 no shutdown
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/1 - 22
 no switchport port-security
 no switchport port-security maximum
 no switchport port-security violation
 no switchport port-security aging time
 no switchport port-security aging type
 no spanning-tree bpduguard
 no switchport nonegotiate
 no switchport mode
interface range GigabitEthernet1/0/14 - 22
 no spanning-tree portfast
exit
!
! ---- 4.3 VLANs 998 and 999 ----
no vlan 998
no vlan 999
!
! ---- 2.6 SNMP ----
snmp-server community public RO
snmp-server community acmwrite RW
snmp-server host 10.20.99.20 version 2c public
no snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server user acm-nms ACM-NMS v3
no snmp-server group ACM-NMS v3 priv
no snmp-server view ACM-RO
no ip access-list standard ACL-MGMT-SNMP
!
! ---- 2.8 Login banner ----
no banner login
!
! ---- 2.7 Failed-login throttle ----
no login quiet-mode access-class ACL-MGMT-VTY
no login on-failure log
no login block-for
!
! ---- 2.1, 2.3, 2.4 Lines and SSH ----
line con 0
 exec-timeout 10 0
line vty 0 15
 no access-class ACL-MGMT-VTY in
 exec-timeout 10 0
 transport input telnet ssh
exit
no ip access-list standard ACL-MGMT-VTY
no ip ssh time-out
no ip ssh version 2
!
! ---- 3.2 Time ----
ntp server 10.20.10.9
no ntp authenticate
no ntp server 10.20.99.30
no ntp server 10.20.99.31
no ntp source Vlan99
no ntp trusted-key 10
no ntp authentication-key 10
!
! ---- 3.1 Logging ----
no logging host 10.20.99.21
no logging source-interface Vlan99
default logging buffered
service timestamps log datetime msec
!
! ---- 2.9 General services ----
no service tcp-keepalives-in
no service password-encryption
ip source-route
!
! ---- 3.3 Configuration change log ----
archive
 log config
  no hidekeys
  no notify syslog
  no logging size
  no logging enable
 exit
exit
!
end
show archive config differences flash:CHG-2026-0147_before.txt system:running-config
! Expect no configuration differences apart from the time-stamp lines.
! If Part 5 was run before the save step, startup still holds the old configuration
! and nothing needs saving. If it was run after the save step, type: write memory
! Then type: delete /force flash:CHG-2026-0147_before.txt
```

## CHG-2026-0147\_ACM-CORE-01.txt

[Open the file](output/CHG-2026-0147_ACM-CORE-01.txt) · text, 17 KB

```
! ==========================================================================
! PART 1  HEADER
! ==========================================================================
! Change           CHG-2026-0147
! Device           ACM-CORE-01, C9300-24T, core switch, MDF
! Address          10.20.99.1 (Vlan99)
! Standard         NDS-03 revision 4
! Window           Saturday July 18, 2026, 10 p.m. to Sunday July 19, 2 a.m.
! Run order        4 of 5 (ACC-03, ACC-02, ACC-01, CORE-01, VGW-01)
! Run by           Hiroshi Myers, over SSH from ACM-JUMP-01 (10.20.99.10)
! Written from     Capture of July 8, 2026 and the ACM network record
! Closes           2.1 2.2 2.3 2.4 2.5 2.6 3.2 4.1 4.2 4.3 5.1 5.2
! Already met      2.7 2.8 2.9 3.1 3.3. Not touched.
!
! BEFORE THE WINDOW OPENS
! Work on a copy. Replace <<SNMP_AUTH>>, <<SNMP_PRIV>> and <<NTP_KEY_10>> from the
! vault, then search the copy for << and find none in Part 3. IOS accepts an
! unreplaced placeholder as if it were the key. Turn off terminal session logging
! and delete the copy after the window.
!
! HOW TO RUN IT
! Paste Part 2, then Part 3, then Part 4. Read every result against its note.
! Part 5 is only for backing out.
! Nothing is written to startup until the save step at the end of Part 4.
! Keep the SSH session open until a second SSH login has worked.
!
! WHAT TO EXPECT
! CALL CARL WARREN (DISPATCH) BEFORE PART 3. Radio check and phone test after it.
! NATIVE_VLAN_MISMATCH messages from the three access switches stop once the trunks are
! done. Office PCs on VLAN 20 lose SSH to this switch. They are not an approved source.
! The SSH host key changes. ACM-JUMP-01 and ACM-NMS-01 will warn at the next login.
! Accept the new key on both, or the nightly config backup may fail.
!
! ==========================================================================
! PART 2  PRE-CHECKS
! Read-only. Any result that differs from its note: stop before Part 3.
! ==========================================================================
terminal length 0
show clock
! Expect correct time, EDT.
show running-config | include Last configuration change
! Expect 10:20:03 EDT Tue Jun 23 2026 by hmyers.
! A later time means a change was made after the last one in the capture.
show running-config | redirect flash:CHG-2026-0147_before.txt
! Copy of the running config, used to compare after a backout. No output expected.
show crypto key mypubkey rsa | include Key name
! Expect no key named SSH-3072. If there is one, stop: Part 3 would ask to replace it.
show interfaces status
! Expect Gi1/0/13-16 and Te1/1/5-8 notconnect. If one is connected, stop: Part 3 shuts it.
show etherchannel summary
! Expect Po1(SU) with Te1/1/1(P) and Te1/1/2(P).
show interfaces trunk
! Expect Po1, Te1/1/3, Te1/1/4, Gi1/0/1 and Gi1/0/2.
show mac address-table interface GigabitEthernet1/0/1
show mac address-table interface GigabitEthernet1/0/2
! Expect VLANs 10 and 99 only. An address in VLAN 1 means a hypervisor sends untagged
! frames, which native VLAN 998 would cut off. ACM-JUMP-01 is on one of them. Stop.
show mac address-table interface GigabitEthernet1/0/10
! WLC-01. Expect 3 addresses or fewer. If there are more, Wi-Fi clients are coming through
! this port. Leave out its five port-security lines in 4.1 and see the note there.
show mac address-table dynamic
! Expect no more than 3 addresses on each of Gi1/0/3-9 and Gi1/0/11-12.
!
! ---- BY HAND ----
! Dispatch has been called and Carl Warren has said to go ahead.
! All six radio gateways, all cameras and all door controllers are up on ACM-NMS-01.
!
! ==========================================================================
! PART 3  CHANGES
! Labeled with the NDS-03 control each block closes.
! ==========================================================================
configure terminal
!
! ---- 2.5 Web server off ----
no ip http secure-server
!
! ---- 3.2 Authenticated time ----
ntp authentication-key 10 hmac-sha2-256 <<NTP_KEY_10>>
ntp trusted-key 10
ntp server 10.20.99.30 key 10
ntp server 10.20.99.31 key 10
ntp authenticate
!
! ---- 2.4 Management source addresses. Takes the office VLAN out of the list ----
ip access-list standard ACL-MGMT-VTY
 no 15
exit
!
! ---- 2.1 SSH only, 2.3 session timeouts, 2.4 access list, all on VTY 5 to 15 ----
line vty 5 15
 access-class ACL-MGMT-VTY in
 exec-timeout 5 0
 transport input ssh
exit
!
! ---- 2.6 SNMPv3 only ----
ip access-list standard ACL-MGMT-SNMP
 10 permit 10.20.99.20
 90 deny   any log
exit
snmp-server view ACM-RO iso included
snmp-server group ACM-NMS v3 priv read ACM-RO access ACL-MGMT-SNMP
snmp-server user acm-nms ACM-NMS v3 auth sha <<SNMP_AUTH>> priv aes 128 <<SNMP_PRIV>>
snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server host 10.20.99.20 version 2c acmread
no snmp-server community acmread RO
no snmp-server community acmwrite RW
!
! ---- 4.3 VLAN 998 ----
vlan 998
 name NATIVE
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/3 - 9, GigabitEthernet1/0/11 - 12
 switchport nonegotiate
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
 spanning-tree bpduguard enable
! Gi1/0/10, WLC-01, on its own. If the pre-check found more than 3 addresses, leave out
! the five port-security lines here. 4.1 then stays Not met until an exception is approved.
interface GigabitEthernet1/0/10
 switchport nonegotiate
 spanning-tree bpduguard enable
 switchport port-security maximum 3
 switchport port-security violation restrict
 switchport port-security aging time 5
 switchport port-security aging type inactivity
 switchport port-security
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/13 - 14
 shutdown
 description UNUSED
 switchport access vlan 999
interface range GigabitEthernet1/0/15 - 16, TenGigabitEthernet1/1/5 - 8
 shutdown
 description UNUSED
 switchport mode access
 switchport access vlan 999
exit
!
! ---- 4.3 Trunks T1 to T5 ----
! T1 on Port-channel1 only. It passes the settings to both member links.
interface Port-channel1
 switchport trunk allowed vlan 20,30,40,50,70,99
 switchport trunk native vlan 998
 switchport nonegotiate
! T2 to ACC-02, T3 to ACC-03
interface TenGigabitEthernet1/1/3
 switchport trunk allowed vlan 20,40,60,70,99
 switchport trunk native vlan 998
 switchport nonegotiate
interface TenGigabitEthernet1/1/4
 switchport trunk allowed vlan 20,40,60,70,80,99
 switchport trunk native vlan 998
 switchport nonegotiate
! T4 and T5 to the hypervisors. ACM-JUMP-01 is tagged in VLAN 99, so this session stays up.
interface GigabitEthernet1/0/1
 switchport trunk allowed vlan 10,99
 switchport trunk native vlan 998
 switchport nonegotiate
interface GigabitEthernet1/0/2
 switchport trunk allowed vlan 10,99
 switchport trunk native vlan 998
 switchport nonegotiate
exit
!
! ---- 5.1 Radio gateway VLAN 50 ----
! Entry 10 is flow 50-1 in the network record, 20 is flow 50-2, and so on to 80.
! Both lists are complete before either goes on the interface. One-way flows 50-3 and
! 50-5 have no OUT entry.
ip access-list extended ACL-V50-IN
 10 permit tcp 10.20.50.0 0.0.0.255 eq 5060 10.20.30.0 0.0.0.255 established
 20 permit udp 10.20.50.0 0.0.0.255 range 10000 10999 10.20.30.0 0.0.0.255 range 10000 10999
 30 permit udp 10.20.50.0 0.0.0.255 host 10.20.10.18 range 9000 9099
 40 permit udp 10.20.50.0 0.0.0.255 host 10.20.99.30 eq 123
 41 permit udp 10.20.50.0 0.0.0.255 host 10.20.99.31 eq 123
 50 permit udp 10.20.50.0 0.0.0.255 host 10.20.99.21 eq 514
 60 permit udp 10.20.50.0 0.0.0.255 eq 161 host 10.20.99.20
 70 permit icmp 10.20.50.0 0.0.0.255 host 10.20.99.20 echo-reply
 80 permit tcp 10.20.50.0 0.0.0.255 eq 443 host 10.20.99.10 established
 990 deny ip any any log
exit
ip access-list extended ACL-V50-OUT
 10 permit tcp 10.20.30.0 0.0.0.255 10.20.50.0 0.0.0.255 eq 5060
 20 permit udp 10.20.30.0 0.0.0.255 range 10000 10999 10.20.50.0 0.0.0.255 range 10000 10999
 40 permit udp host 10.20.99.30 eq 123 10.20.50.0 0.0.0.255
 41 permit udp host 10.20.99.31 eq 123 10.20.50.0 0.0.0.255
 60 permit udp host 10.20.99.20 10.20.50.0 0.0.0.255 eq 161
 70 permit icmp host 10.20.99.20 10.20.50.0 0.0.0.255 echo
 80 permit tcp host 10.20.99.10 10.20.50.0 0.0.0.255 eq 443
 990 deny ip any any log
exit
interface Vlan50
 ip access-group ACL-V50-IN in
 ip access-group ACL-V50-OUT out
exit
!
! ---- 5.2 Camera and door VLAN 60 ----
! Entry 10 is flow 60-1, 20 is flow 60-2, and so on to 70.
ip access-list extended ACL-V60-IN
 10 permit tcp 10.20.60.0 0.0.0.255 eq 554 host 10.20.10.22 established
 20 permit tcp 10.20.60.0 0.0.0.255 eq 443 host 10.20.10.22 established
 30 permit tcp host 10.20.60.41 host 10.20.10.23 eq 4070
 31 permit tcp host 10.20.60.42 host 10.20.10.23 eq 4070
 32 permit tcp host 10.20.60.43 host 10.20.10.23 eq 4070
 40 permit udp 10.20.60.0 0.0.0.255 host 10.20.99.30 eq 123
 41 permit udp 10.20.60.0 0.0.0.255 host 10.20.99.31 eq 123
 50 permit udp 10.20.60.0 0.0.0.255 eq 161 host 10.20.99.20
 60 permit icmp 10.20.60.0 0.0.0.255 host 10.20.99.20 echo-reply
 70 permit tcp 10.20.60.0 0.0.0.255 eq 443 host 10.20.99.10 established
 990 deny ip any any log
exit
ip access-list extended ACL-V60-OUT
 10 permit tcp host 10.20.10.22 10.20.60.0 0.0.0.255 eq 554
 20 permit tcp host 10.20.10.22 10.20.60.0 0.0.0.255 eq 443
 30 permit tcp host 10.20.10.23 eq 4070 host 10.20.60.41 established
 31 permit tcp host 10.20.10.23 eq 4070 host 10.20.60.42 established
 32 permit tcp host 10.20.10.23 eq 4070 host 10.20.60.43 established
 40 permit udp host 10.20.99.30 eq 123 10.20.60.0 0.0.0.255
 41 permit udp host 10.20.99.31 eq 123 10.20.60.0 0.0.0.255
 50 permit udp host 10.20.99.20 10.20.60.0 0.0.0.255 eq 161
 60 permit icmp host 10.20.99.20 10.20.60.0 0.0.0.255 echo
 70 permit tcp host 10.20.99.10 10.20.60.0 0.0.0.255 eq 443
 990 deny ip any any log
exit
interface Vlan60
 ip access-group ACL-V60-IN in
 ip access-group ACL-V60-OUT out
exit
!
! ---- 2.2 SSH host key ----
! Last on purpose. Key generation can take up to a minute. The key must exist
! before it is assigned, or SSH shuts off.
crypto key generate rsa general-keys label SSH-3072 modulus 3072
ip ssh rsa keypair-name SSH-3072
!
end
!
! ==========================================================================
! PART 4  CHECKS AFTER THE CHANGE
! Paste, then compare. If a check fails and cannot be fixed, go to Part 5.
! ==========================================================================
show ip ssh
! 2.1 2.2 2.3  Expect version 2.0, timeout 60 secs, 3 retries, key SSH-3072, 3072 bits.
show running-config | section ^line
! 2.1 2.3 2.4  Expect exec-timeout 5 0 on con 0 and every VTY line. On VTY 0 4 and 5 15
! also expect access-class ACL-MGMT-VTY in and transport input ssh.
show ip access-lists ACL-MGMT-VTY
! 2.4  Expect 10.20.99.10, 10.20.99.20, 10.20.250.0/28, then deny any log. Nothing else.
show ip http server status | include server status
! 2.5  Expect HTTP and HTTPS both Disabled.
show running-config | include ^snmp-server
! 2.6  Expect the ACM-NMS group, the ACM-RO view and one host line, version 3 priv.
! No community line and no version 2c line.
show snmp user
! 2.6  Expect acm-nms, SHA, AES128, group ACM-NMS.
show ntp associations detail | include configured|authenticated
! 3.2  Expect 10.20.99.30 and 10.20.99.31 only, both authenticated.
show ntp status
! 3.2  Expect synchronized. Allow about 10 minutes after Part 3, then repeat.
show port-security
! 4.1  Expect Gi1/0/3-12, restrict, limit 3.
! Violation counts stay at 0.
show interfaces switchport | include ^Name|Administrative Mode|Negotiation
! 4.1 4.3  Expect Negotiation of Trunking: Off on every port in use and every trunk.
show interfaces status
! 4.2  Expect Gi1/0/13-22 and Te1/1/5-8
! disabled, VLAN 999, name UNUSED. Ports that were connected in Part 2 still connected.
show interfaces status err-disabled
! Expect no ports.
show etherchannel summary
! 4.3  Expect Po1(SU) with both members (P).
show interfaces trunk
! 4.3  Expect native 998 on all five trunks. Allowed VLANs:
!      Po1 20,30,40,50,70,99      Te1/1/3 20,40,60,70,99      Te1/1/4 20,40,60,70,80,99
!      Gi1/0/1 and Gi1/0/2 10,99
show spanning-tree inconsistentports
! 4.3  Expect none.
show ip interface Vlan50 | include access list
show ip interface Vlan60 | include access list
! 5.1 5.2  Expect the IN list inbound and the OUT list outbound on each.
show logging | include ACL-V50|ACL-V60
! 5.1 5.2  Expect no denied line for a flow in the network record. Other denied lines are
! the lists doing their job. Permit counters can read 0 on this platform: the hardware
! does the matching. Judge by the tests below.
!
! ---- BY HAND ----
! 1  Radio check with Dispatch on all six gateways, both directions. (flows 50-1, 50-2)
! 2  Phone test with Dispatch: one call in to a 614-555-01xx number, one local call out,
!    then dial 933 and hear the address read back. Do not dial 911.
! 3  The radio check is on RECORDER-01. (50-3)
! 4  NVR-01 shows live video from all five cameras. (60-1, 60-2)
! 5  The three door controllers are online on DOORSRV-01 and a badge opens a door. (60-3)
! 6  ACM-NMS-01 shows the gateways, cameras and door controllers up and polled.
!    (50-6, 50-7, 60-5, 60-6)
! 7  From ACM-JUMP-01, open https on one radio gateway and one camera. (50-8, 60-7)
! 8  ACM-LOG-01 is receiving syslog from a gateway. (50-5)
! 9  Wi-Fi: a client connects and reaches the network. show port-security interface
!    GigabitEthernet1/0/10 shows a violation count of 0.
! 10 Open a second SSH session from ACM-JUMP-01. The banner shows and the login works.
!
! ---- SAVE ----
! Only after every check above has passed, type these two lines yourself.
! They are comments so that a paste of Part 4 cannot save by accident.
!     write memory
!     delete /force flash:CHG-2026-0147_before.txt
! The second line removes the pre-change copy, which holds the old SNMP strings.
!
! ==========================================================================
! PART 5  BACKOUT
! Returns the device to its configuration before this change.
! Paste all of it for a full backout. To undo one control, type configure terminal,
! paste that one block, then type end.
! Tell Carl Warren first. Repeat the radio check and phone test afterwards.
! ==========================================================================
configure terminal
!
! ---- 5.1 Radio gateway VLAN 50. If only radio fails, this block is enough ----
interface Vlan50
 no ip access-group ACL-V50-IN in
 no ip access-group ACL-V50-OUT out
exit
no ip access-list extended ACL-V50-IN
no ip access-list extended ACL-V50-OUT
!
! ---- 5.2 Camera and door VLAN 60. If only cameras or doors fail, this block is enough ----
interface Vlan60
 no ip access-group ACL-V60-IN in
 no ip access-group ACL-V60-OUT out
exit
no ip access-list extended ACL-V60-IN
no ip access-list extended ACL-V60-OUT
!
! ---- 4.3 Trunks T1 to T5. T1 on Port-channel1 only ----
interface Port-channel1
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
interface TenGigabitEthernet1/1/3
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
interface TenGigabitEthernet1/1/4
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
interface GigabitEthernet1/0/1
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
interface GigabitEthernet1/0/2
 no switchport nonegotiate
 no switchport trunk native vlan
 no switchport trunk allowed vlan
exit
!
! ---- 4.2 Unused ports ----
interface range GigabitEthernet1/0/13 - 14
 switchport access vlan 10
 no shutdown
interface GigabitEthernet1/0/13
 description FAXSRV
interface GigabitEthernet1/0/14
 description LOG-OLD
interface range GigabitEthernet1/0/15 - 16, TenGigabitEthernet1/1/5 - 8
 no description
 no switchport access vlan
 no switchport mode
 no shutdown
exit
!
! ---- 4.1 Access ports in use ----
interface range GigabitEthernet1/0/3 - 12
 no switchport port-security
 no switchport port-security maximum
 no switchport port-security violation
 no switchport port-security aging time
 no switchport port-security aging type
 no spanning-tree bpduguard
 no switchport nonegotiate
exit
!
! ---- 4.3 VLAN 998 ----
no vlan 998
!
! ---- 2.2 SSH host key ----
! SSH goes back to the original 2048-bit key. The yes answers the zeroize question.
no ip ssh rsa keypair-name SSH-3072
crypto key zeroize rsa SSH-3072
yes
!
! ---- 2.6 SNMP ----
snmp-server community acmread RO
snmp-server community acmwrite RW
snmp-server host 10.20.99.20 version 2c acmread
no snmp-server host 10.20.99.20 version 3 priv acm-nms
no snmp-server user acm-nms ACM-NMS v3
no snmp-server group ACM-NMS v3 priv
no snmp-server view ACM-RO
no ip access-list standard ACL-MGMT-SNMP
!
! ---- 2.1, 2.3, 2.4 VTY lines and access list ----
line vty 5 15
 no access-class ACL-MGMT-VTY in
 exec-timeout 0 0
 transport input telnet ssh
exit
ip access-list standard ACL-MGMT-VTY
 15 permit 10.20.20.0 0.0.0.255
exit
!
! ---- 3.2 Time ----
no ntp authenticate
no ntp server 10.20.99.30
no ntp server 10.20.99.31
ntp server 10.20.99.30
ntp server 10.20.99.31
no ntp trusted-key 10
no ntp authentication-key 10
!
! ---- 2.5 Web server ----
ip http secure-server
!
end
show archive config differences flash:CHG-2026-0147_before.txt system:running-config
! Expect no configuration differences apart from the time-stamp lines.
! If Part 5 was run before the save step, startup still holds the old configuration
! and nothing needs saving. If it was run after the save step, type: write memory
! Then type: delete /force flash:CHG-2026-0147_before.txt
```

## CHG-2026-0147\_ACM-VGW-01.txt

[Open the file](output/CHG-2026-0147_ACM-VGW-01.txt) · text, 12 KB

```
! ==========================================================================
! PART 1  HEADER
! ==========================================================================
! Change           CHG-2026-0147
! Device           ACM-VGW-01, ISR4331, SIP voice gateway (CUBE), MDF
! Address          10.20.255.1 (Loopback0)
! Standard         NDS-03 revision 4
! Window           Saturday July 18, 2026, 10 p.m. to Sunday July 19, 2 a.m.
! Run order        5 of 5 (ACC-03, ACC-02, ACC-01, CORE-01, VGW-01)
! Run by           Hiroshi Myers, over SSH from ACM-JUMP-01 (10.20.99.10)
! Written from     Capture of July 8, 2026 and the ACM network record
! Closes           2.2 2.4 3.1 3.2 3.3 6.1 6.2 6.3 6.4
! Already met      2.1 2.3 2.5 2.6 2.7 2.8 2.9. Not touched.
!
! BEFORE THE WINDOW OPENS
! Work on a copy. Replace <<NTP_KEY_10>> from the vault, then search the copy for
! << and find none in Part 3. IOS accepts an unreplaced placeholder as if it were
! the key. Turn off terminal session logging and delete the copy after the window.
!
! HOW TO RUN IT
! Paste Part 2, then Part 3, then Part 4. Read every result against its note.
! Part 5 is only for backing out.
! Nothing is written to startup until the save step at the end of Part 4.
! Keep the SSH session open until a second SSH login has worked.
!
! WHAT TO EXPECT
! CALL CARL WARREN (DISPATCH) BEFORE PART 3. Radio check and phone test after it.
! Calls in progress stay up. After Part 3 this gateway can no longer ping the carrier:
! the replies are not on the permitted list. Use test calls, not ping, to test the trunk.
! The SSH host key changes. ACM-JUMP-01 and ACM-NMS-01 will warn at the next login.
! Accept the new key on both, or the nightly config backup may fail.
!
! ==========================================================================
! PART 2  PRE-CHECKS
! Read-only. Any result that differs from its note: stop before Part 3.
! ==========================================================================
terminal length 0
show clock
! Expect correct time, EDT.
show running-config | include Last configuration change
! Expect 14:24:07 EDT Tue Jun 23 2026 by hmyers.
! A later time means a change was made after the last one in the capture.
show running-config | redirect bootflash:CHG-2026-0147_before.txt
! Copy of the running config, used to compare after a backout. No output expected.
show crypto key mypubkey rsa | include Key name
! Expect no key named SSH-3072. If there is one, stop: Part 3 would ask to replace it.
show ip interface brief
! Expect Gi0/0/0, Gi0/0/1 and Loopback0 up/up.
show dial-peer voice summary
! Expect peers 100, 101, 110, 200, 201, 202, 210, 220, 911, 933 and 9911. 211 and 212
! must not exist. Peers 110, 200-202 and 210 show their keepalive active.
show running-config all | include silent-discard
! Expect silent-discard untrusted (the default). If it reads no silent-discard untrusted,
! note it: Part 3 turns it on and Part 5 has the line to turn it back off.
show call active voice brief | include Total
! Number of call legs up now. Better at 0, not required.
!
! ---- BY HAND ----
! 1  Dispatch has been called and Carl Warren has said to go ahead.
! 2  Call a cell phone from a desk phone. During the call: show voip rtp connections
!    Expect the carrier address between 203.0.113.64 and 203.0.113.95. If it is outside
!    that range, stop: 6.2 would block the audio.
!
! ==========================================================================
! PART 3  CHANGES
! Labeled with the NDS-03 control each block closes.
! ==========================================================================
configure terminal
!
! ---- 3.3 Configuration change log. First, so the key below is hidden in the log ----
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
 exit
exit
!
! ---- 3.1 Central logging. The level was warnings ----
logging trap informational
!
! ---- 3.2 Authenticated time ----
ntp authentication-key 10 hmac-sha2-256 <<NTP_KEY_10>>
ntp trusted-key 10
ntp server 10.20.99.30 key 10
ntp server 10.20.99.31 key 10
ntp authenticate
!
! ---- 2.4 Management source addresses. The list is already on the gateway ----
line vty 0 15
 access-class ACL-MGMT-VTY in
exit
!
! ---- 6.1 SIP trusted list. The four real peers go in before the open entry comes out ----
voice service voip
 ip address trusted list
  ipv4 203.0.113.10
  ipv4 203.0.113.11
  ipv4 10.20.10.15
  ipv4 10.20.10.16
  no ipv4 0.0.0.0 0.0.0.0
 exit
 sip
  silent-discard untrusted
 exit
exit
!
! ---- 6.4 Blocked destinations ----
! Peer 210 matched every area code from 200 to 999, 900 included. It is now split three
! ways so that only 900 has no match: 210 takes 200-899, 211 takes 910-999 and 212 takes
! 901-909. 211 and 212 go in first, so no call fails in between. Peers 911, 9911 and 933
! and the STRIP9 rules are not touched.
dial-peer voice 211 voip
 description Outbound long distance 910-999
 translation-profile outgoing STRIP9
 destination-pattern 919[1-9].[2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
exit
dial-peer voice 212 voip
 description Outbound long distance 901-909
 translation-profile outgoing STRIP9
 destination-pattern 9190[1-9][2-9]......
 session protocol sipv2
 session server-group 1
 voice-class codec 1
 voice-class sip bind control source-interface GigabitEthernet0/0/0
 voice-class sip bind media source-interface GigabitEthernet0/0/0
 voice-class sip options-keepalive profile 1
 dtmf-relay rtp-nte
 no vad
exit
dial-peer voice 210 voip
 destination-pattern 91[2-8]..[2-9]......
exit
! International
no dial-peer voice 220 voip
!
! ---- 6.2 Carrier-side filter. The list is complete before it goes on the interface ----
ip access-list extended ACL-CARRIER-IN
 10 permit udp host 203.0.113.10 eq 5060 host 198.51.100.34 eq 5060
 20 permit udp host 203.0.113.11 eq 5060 host 198.51.100.34 eq 5060
 30 permit udp 203.0.113.64 0.0.0.31 host 198.51.100.34 range 16384 32766
 40 permit icmp host 203.0.113.5 host 198.51.100.34 echo
 990 deny ip any any log
exit
interface GigabitEthernet0/0/0
 ip access-group ACL-CARRIER-IN in
exit
!
! ---- 6.3 Carrier-side interface ----
interface GigabitEthernet0/0/0
 no cdp enable
 no ip redirects
 no ip unreachables
 no ip proxy-arp
exit
!
! ---- 2.2 SSH host key ----
! Last on purpose. Key generation can take up to a minute. The key must exist
! before it is assigned, or SSH shuts off.
crypto key generate rsa general-keys label SSH-3072 modulus 3072
ip ssh rsa keypair-name SSH-3072
!
end
!
! ==========================================================================
! PART 4  CHECKS AFTER THE CHANGE
! Paste, then compare. If a check fails and cannot be fixed, go to Part 5.
! ==========================================================================
show ip ssh
! 2.1 2.2 2.3  Expect version 2.0, timeout 60 secs, 3 retries, key SSH-3072, 3072 bits.
show running-config | section ^line vty
! 2.4  Expect access-class ACL-MGMT-VTY in on VTY 0 4 and 5 15.
show logging | include Trap logging
! 3.1  Expect level informational.
show ntp associations detail | include configured|authenticated
! 3.2  Expect 10.20.99.30 and 10.20.99.31 only, both authenticated.
show ntp status
! 3.2  Expect synchronized. Allow about 10 minutes after Part 3, then repeat.
show running-config | section ^archive
! 3.3  Expect logging enable, logging size 500, notify syslog, hidekeys.
show ip address trusted list
! 6.1  Expect authentication UP and four configured addresses: 203.0.113.10, 203.0.113.11,
! 10.20.10.15, 10.20.10.16. No 0.0.0.0.
show running-config all | include silent-discard
! 6.1  Expect silent-discard untrusted.
show ip interface GigabitEthernet0/0/0 | include access list|redirects|unreachables|Proxy
! 6.2 6.3  Expect inbound list ACL-CARRIER-IN. Redirects, unreachables and proxy ARP never
! sent or disabled.
show cdp interface GigabitEthernet0/0/0
! 6.3  Expect no entry for the interface.
show ip access-lists ACL-CARRIER-IN
! 6.2  Expect hits on 10 or 20 (SIP) and on 40 (carrier ping, one a minute). 30 counts up
! during the test calls.
show logging | include ACL-CARRIER-IN
! 6.2  Expect no denied line from 203.0.113.10, .11, .5 or .64-.95.
show dial-peer voice summary
! 6.4  Expect 211 and 212 added, 220 gone, 911, 933 and 9911 as before. Keepalive active
! on 110, 200-202 and 210-212.
show dialplan number 9011442079460000
show dialplan number 919005550123
! 6.4  Expect no match for either. Both are blocked.
show dialplan number 918005550123
show dialplan number 912125550123
show dialplan number 919015550123
show dialplan number 919375550123
show dialplan number 96145550123
! 6.4  Expect peers 210, 210, 212, 211, 200 in that order.
show dialplan number 911
show dialplan number 9911
show dialplan number 933
! 6.4  Expect peers 911, 9911 and 933.
!
! ---- BY HAND ----
! 1  Phone test with Dispatch, from a console phone. Two-way audio on every call:
!    one call in from a cell phone, one local call out, one long distance call out, one
!    toll-free call out.
! 2  Dial 933 and hear the address read back. Do not dial 911.
! 3  Dial 9 011 44 20 7946 0000 and 9 1 900 555 0123. Both fail.
! 4  Radio check with Dispatch.
! 5  ACM-LOG-01 is receiving syslog from 10.20.255.1 and ACM-NMS-01 still polls it.
! 6  Open a second SSH session from ACM-JUMP-01. The banner shows and the login works.
!
! ---- SAVE ----
! Only after every check above has passed, type these two lines yourself.
! They are comments so that a paste of Part 4 cannot save by accident.
!     write memory
!     delete /force bootflash:CHG-2026-0147_before.txt
! The second line removes the pre-change copy, which holds the old SNMP strings.
!
! ==========================================================================
! PART 5  BACKOUT
! Returns the device to its configuration before this change.
! Paste all of it for a full backout. To undo one control, type configure terminal,
! paste that one block, then type end.
! Tell Carl Warren first. Repeat the radio check and phone test afterwards.
! ==========================================================================
configure terminal
!
! ---- 6.2 Carrier-side filter. If calls have no audio or fail, try this block first ----
interface GigabitEthernet0/0/0
 no ip access-group ACL-CARRIER-IN in
exit
no ip access-list extended ACL-CARRIER-IN
!
! ---- 6.1 SIP trusted list. The open entry goes back before the four come out ----
voice service voip
 ip address trusted list
  ipv4 0.0.0.0 0.0.0.0
  no ipv4 203.0.113.10
  no ipv4 203.0.113.11
  no ipv4 10.20.10.15
  no ipv4 10.20.10.16
 exit
exit
! Only if the pre-check read no silent-discard untrusted, also type by hand:
!     voice service voip, then sip, then no silent-discard untrusted
!
! ---- 6.4 Dial peers ----
dial-peer voice 210 voip
 destination-pattern 91[2-9]..[2-9]......
exit
no dial-peer voice 211 voip
no dial-peer voice 212 voip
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
exit
!
! ---- 6.3 Carrier-side interface. A message that CDP is not running is harmless ----
interface GigabitEthernet0/0/0
 cdp enable
 ip redirects
 ip unreachables
 ip proxy-arp
exit
!
! ---- 2.2 SSH host key ----
! SSH goes back to the original 2048-bit key. The yes answers the zeroize question.
no ip ssh rsa keypair-name SSH-3072
crypto key zeroize rsa SSH-3072
yes
!
! ---- 2.4 VTY access list ----
line vty 0 15
 no access-class ACL-MGMT-VTY in
exit
!
! ---- 3.2 Time ----
no ntp authenticate
no ntp server 10.20.99.30
no ntp server 10.20.99.31
ntp server 10.20.99.30
ntp server 10.20.99.31
no ntp trusted-key 10
no ntp authentication-key 10
!
! ---- 3.1 Logging ----
logging trap warnings
!
! ---- 3.3 Configuration change log ----
archive
 log config
  no hidekeys
  no notify syslog
  no logging size
  no logging enable
 exit
exit
!
end
show archive config differences bootflash:CHG-2026-0147_before.txt system:running-config
! Expect no configuration differences apart from the time-stamp lines.
! If Part 5 was run before the save step, startup still holds the old configuration
! and nothing needs saving. If it was run after the save step, type: write memory
! Then type: delete /force bootflash:CHG-2026-0147_before.txt
```

## NDS-03\_checklist\_CHG-2026-0147.xlsx

[Open the file](output/NDS-03_checklist_CHG-2026-0147.xlsx) · Excel workbook, 11 KB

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
| ACM-CORE-01 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet | Not met | SSH version 2 is on, but VTY 5-15 also accept Telnet. | VTY 5-15 | Met |   |
| ACM-CORE-01 | 2.2 | SSH host key. RSA host key, 3072 bits or longer | Not met | RSA key is 2048 bits and is the default host-name key. No SSH-3072 key pair. | Global setting | Met |   |
| ACM-CORE-01 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout | Not met | VTY 5-15 never time out. Console and VTY 0-4 are at 5 minutes. SSH timeout 60 seconds, 3 retries. | VTY 5-15 | Met |   |
| ACM-CORE-01 | 2.4 | Management source addresses. VTY lines limited to approved management sources | Not met | VTY 5-15 have no access list. ACL-MGMT-VTY, used on VTY 0-4, also permits the whole office VLAN 20. | VTY 5-15; ACL-MGMT-VTY line 15 (affects VTY 0-4) | Met |   |
| ACM-CORE-01 | 2.5 | Web server off. HTTP and HTTPS servers off | Not met | HTTP is off. HTTPS is on. | Global setting | Met |   |
| ACM-CORE-01 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities | Not met | No SNMPv3 group, view or user. Two v2c communities, one read-only and one read-write. Traps sent as v2c. | Global setting | Met |   |
| ACM-CORE-01 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds | Met | Blocks for 120 seconds after 5 failures in 60 seconds. ACL-MGMT-VTY sources exempt. Failures logged. | None | Met |   |
| ACM-CORE-01 | 2.8 | Login banner. Approved login banner, no other banner | Met | Login banner matches section 9 word for word. No other banner. | None | Met |   |
| ACM-CORE-01 | 2.9 | General services. Source routing off, password encryption and keepalives on | Met | Source routing off. Password encryption and inbound TCP keepalives on. | None | Met |   |
| ACM-CORE-01 | 3.1 | Central logging. Syslog to ACM-LOG-01 | Met | Syslog to ACM-LOG-01 at informational, sourced from VLAN 99. Buffer 64000 informational. Timestamps complete. | None | Met |   |
| ACM-CORE-01 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 | Not met | Both time servers are TIME-01 and TIME-02 and the source is the management interface, but there is no key and no authentication. | Global setting | Met |   |
| ACM-CORE-01 | 3.3 | Configuration change log. Configuration changes logged to syslog | Met | Commands logged per user, 500 entries, sent to syslog, keys hidden. | None | Met |   |
| ACM-CORE-01 | 4.1 | Access ports in use. In-use access ports hardened | Not met | All 10 access ports are static access in the right VLAN with PortFast. None has DTP negotiation off, BPDU guard or port security. | Gi1/0/3-12 | Met |   |
| ACM-CORE-01 | 4.2 | Unused ports. Unused ports shut and parked | Not met | 8 of the 14 unused ports are not shut down and not in VLAN 999. Gi1/0/17-22 are correct. | Gi1/0/13-16; Te1/1/5-8 | Met |   |
| ACM-CORE-01 | 4.3 | Trunks. Trunks limited, native VLAN 998 | Not met | All five trunks carry every VLAN, use native VLAN 1 and have DTP negotiation on. VLAN 998 does not exist. | Po1 (Te1/1/1-2); Te1/1/3; Te1/1/4; Gi1/0/1; Gi1/0/2 | Met |   |
| ACM-CORE-01 | 5.1 | Radio gateway VLAN 50. VLAN 50 limited to approved flows | Not met | No access lists on the VLAN interface. | Vlan50 | Met |   |
| ACM-CORE-01 | 5.2 | Camera and door VLAN 60. VLAN 60 limited to approved flows | Not met | No access lists on the VLAN interface. | Vlan60 | Met |   |
| ACM-ACC-01 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet | Met | SSH version 2. All VTY lines accept SSH only. | None | Met |   |
| ACM-ACC-01 | 2.2 | SSH host key. RSA host key, 3072 bits or longer | Met | 3072-bit RSA key pair SSH-3072, assigned to SSH. | None | Met |   |
| ACM-ACC-01 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout | Met | Console and all VTY lines at 5 minutes. SSH timeout 60 seconds, 3 retries. | None | Met |   |
| ACM-ACC-01 | 2.4 | Management source addresses. VTY lines limited to approved management sources | Met | ACL-MGMT-VTY has the three approved sources and is on VTY 0-15. | None | Met |   |
| ACM-ACC-01 | 2.5 | Web server off. HTTP and HTTPS servers off | Not met | HTTP and HTTPS are both on. | Global setting | Met |   |
| ACM-ACC-01 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities | Not met | SNMPv3 is set up correctly, but one read-only v2c community and one v2c trap host remain. | Global setting | Met |   |
| ACM-ACC-01 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds | Not met | No login block or quiet-mode list. Login failures not logged. | Global setting | Met |   |
| ACM-ACC-01 | 2.8 | Login banner. Approved login banner, no other banner | Met | Login banner matches section 9 word for word. No other banner. | None | Met |   |
| ACM-ACC-01 | 2.9 | General services. Source routing off, password encryption and keepalives on | Met | Source routing off. Password encryption and inbound TCP keepalives on. | None | Met |   |
| ACM-ACC-01 | 3.1 | Central logging. Syslog to ACM-LOG-01 | Met | Syslog to ACM-LOG-01 at informational, sourced from VLAN 99. Buffer 64000 informational. Timestamps complete. | None | Met |   |
| ACM-ACC-01 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 | Met | TIME-01 and TIME-02 with key 10, HMAC-SHA2-256, authentication on, sourced from VLAN 99. | None | Met |   |
| ACM-ACC-01 | 3.3 | Configuration change log. Configuration changes logged to syslog | Not met | Configuration commands are not logged. | Global setting | Met |   |
| ACM-ACC-01 | 4.1 | Access ports in use. In-use access ports hardened | Not met | 21 of 30 ports are correct. The six radio gateway and three training ports lack DTP off, BPDU guard and port security. | Gi1/0/15-20; Gi1/0/28-30 | Met |   |
| ACM-ACC-01 | 4.2 | Unused ports. Unused ports shut and parked | Not met | Gi1/0/31-36 are live in dispatch VLAN 30 with voice VLAN 40. Gi1/0/37-40 are shut but in VLAN 1. Te1/1/3-4 are not shut. Gi1/0/41-48 are correct. | Gi1/0/31-40; Te1/1/3-4 | Met |   |
| ACM-ACC-01 | 4.3 | Trunks. Trunks limited, native VLAN 998 | Not met | Uplink also carries VLANs 10, 60 and 80, uses native VLAN 1 and has DTP negotiation on. VLAN 998 does not exist. | Po1 (Te1/1/1-2) | Met |   |
| ACM-ACC-01 | 4.4 | DHCP snooping. DHCP snooping on DHCP VLANs | Not met | On for VLAN 30 only. VLANs 20, 40 and 70 are missing. No rate limit on 8 ports. Option 82 off and only the uplink trusted. | VLANs 20, 40, 70; Gi1/0/23-30 | Met |   |
| ACM-ACC-02 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet | Met | SSH version 2. All VTY lines accept SSH only. | None | Met |   |
| ACM-ACC-02 | 2.2 | SSH host key. RSA host key, 3072 bits or longer | Not met | RSA key is 2048 bits and is the default host-name key. No SSH-3072 key pair. | Global setting | Met |   |
| ACM-ACC-02 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout | Not met | Console never times out. SSH timeout is 120 seconds. All VTY lines are at 5 minutes. | Console; SSH timeout (global) | Met |   |
| ACM-ACC-02 | 2.4 | Management source addresses. VTY lines limited to approved management sources | Met | ACL-MGMT-VTY has the three approved sources and is on VTY 0-15. | None | Met |   |
| ACM-ACC-02 | 2.5 | Web server off. HTTP and HTTPS servers off | Met | HTTP and HTTPS are both off. | None | Met |   |
| ACM-ACC-02 | 2.6 | SNMPv3 only. SNMPv3 authPriv only, no communities | Not met | No SNMPv3 group, view or user. One read-only v2c community. Traps sent as v2c. | Global setting | Met |   |
| ACM-ACC-02 | 2.7 | Failed-login throttle. Login block after 5 failures in 60 seconds | Met | Blocks for 120 seconds after 5 failures in 60 seconds. ACL-MGMT-VTY sources exempt. Failures logged. | None | Met |   |
| ACM-ACC-02 | 2.8 | Login banner. Approved login banner, no other banner | Not met | No login banner. A message-of-the-day banner is set instead. | Global setting | Met |   |
| ACM-ACC-02 | 2.9 | General services. Source routing off, password encryption and keepalives on | Not met | IP source routing is on. Password encryption and inbound TCP keepalives are on. | Global setting | Met |   |
| ACM-ACC-02 | 3.1 | Central logging. Syslog to ACM-LOG-01 | Not met | Syslog goes to LOG-OLD, retired in March 2026, not to ACM-LOG-01. Level, source, buffer and timestamps are correct. | Global setting | Met |   |
| ACM-ACC-02 | 3.2 | Authenticated time. Authenticated NTP to TIME-01 and TIME-02 | Not met | Both time servers are TIME-01 and TIME-02 and the source is the management interface, but there is no key and no authentication. | Global setting | Met |   |
| ACM-ACC-02 | 3.3 | Configuration change log. Configuration changes logged to syslog | Met | Commands logged per user, 500 entries, sent to syslog, keys hidden. | None | Met |   |
| ACM-ACC-02 | 4.1 | Access ports in use. In-use access ports hardened | Not met | 26 of 40 ports are correct. 14 ports lack DTP off, PortFast, BPDU guard and port security. Gi1/0/36 has exception EX-2026-03, limit 10 addresses. | Gi1/0/25-36; Gi1/0/42-43 | Met with exception |   |
| ACM-ACC-02 | 4.2 | Unused ports. Unused ports shut and parked | Not met | Three vacant desk ports are live in VLAN 20 with voice VLAN 40. Five other ports are not shut down and not in VLAN 999. Gi1/0/46-48 are correct. | Gi1/0/9, 17, 22, 44, 45; Te1/1/2-4 | Met |   |
| ACM-ACC-02 | 4.3 | Trunks. Trunks limited, native VLAN 998 | Not met | Uplink carries every VLAN, uses native VLAN 1 and has DTP negotiation on. VLAN 998 does not exist. | Te1/1/1 | Met |   |
| ACM-ACC-02 | 4.4 | DHCP snooping. DHCP snooping on DHCP VLANs | Not met | VLANs 20 and 40 are listed, but snooping is not turned on. VLAN 70 is missing. Option 82 is on, the uplink is not trusted and no port has a rate limit. | VLANs 20, 40, 70; Te1/1/1; Gi1/0/1-8, 10-16, 18-21, 23-43 | Met |   |
| ACM-ACC-03 | 2.1 | SSH only. SSH version 2 on every VTY line, no Telnet | Not met | SSH version 1.99, so version 1 is accepted. All VTY lines also accept Telnet. | VTY 0-15 | Met |   |
| ACM-ACC-03 | 2.2 | SSH host key. RSA host key, 3072 bits or longer | Not met | RSA key is 2048 bits and is the default host-name key. No SSH-3072 key pair. | Global setting | Met |   |
| ACM-ACC-03 | 2.3 | Session timeouts. 5-minute idle timeout on console and VTY, 60-second SSH timeout | Not met | No idle timeout set, so the 10-minute default applies. SSH timeout is 120 seconds. | Console; VTY 0-15; SSH timeout (global) | Met |   |

… (29 more rows in the original file)
