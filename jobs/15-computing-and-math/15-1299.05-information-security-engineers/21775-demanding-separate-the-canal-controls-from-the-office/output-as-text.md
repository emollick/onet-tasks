# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_FGT-EDGE\_commands.txt

[Open the file](output/01_FGT-EDGE_commands.txt) · text, 22 KB

```
# ======================================================================
# FGT-EDGE  (FortiGate 60F, FortiOS 7.2.8)     Barber Bench Irrigation District
# Separation of the canal control network, Saturday, April 11, 2026
#
# WHO    Arjun Dixon, from PC-ADIXON (jack T-1)
# WHEN   Part A  Friday April 10, runbook step 8      no effect on traffic
#        Part B  Saturday April 11, runbook step 18
#        Part C  Saturday April 11, runbook step 19
#        Part D  Saturday April 11, runbook step 39
#        Part E  each time Owyhee Telemetry needs access
#        Part F  only if going back
#
# BLANKS Marked <<LIKE_THIS>>. Fill them in before pasting. Search for "<<".
#        Do not save the filled-in copy on a shared drive.
# LINES  that begin with # are notes. The firewall ignores them.
# STOP   if any line returns "Command fail" or "node_check_object fail".
#        Fix it before going on to the next line.
# ======================================================================


# ======================================================================
# PART A.  PREPARATION.  Creates names, people and tokens. Nothing uses them
#          until Part B.
#          First download a backup: admin name (top right) > Configuration >
#          Backup > Local PC. Name it FGT-EDGE_pre-cutover.conf
# ======================================================================

config firewall address
    edit "OFFICE_NET"
        set subnet 10.20.10.0 255.255.255.0
        set comment "Office network after April 11 2026"
    next
    edit "FGT_OFFICE_IP"
        set subnet 10.20.10.1 255.255.255.255
    next
    edit "ACCT01"
        set subnet 10.20.10.12 255.255.255.255
    next
    edit "GIS01"
        set subnet 10.20.10.13 255.255.255.255
    next
    edit "NAS01"
        set subnet 10.20.10.14 255.255.255.255
    next
    edit "MIRROR01"
        set subnet 10.20.10.17 255.255.255.255
        set comment "View-only canal screens for the office"
    next
    edit "HIST01"
        set subnet 192.168.10.21 255.255.255.255
    next
    edit "HMI-1"
        set subnet 192.168.10.22 255.255.255.255
    next
    edit "HMI-2"
        set subnet 192.168.10.23 255.255.255.255
    next
    edit "CANAL_CONTROLLERS"
        set type iprange
        set start-ip 192.168.10.201
        set end-ip 192.168.10.216
        set comment "16 controllers, RTU schedule rev 7"
    next
    edit "WAE_SFTP"
        set subnet 198.51.100.40 255.255.255.255
        set comment "Water Accounting Exchange"
    next
    edit "SSLVPN_CANAL"
        set type iprange
        set start-ip 10.212.135.1
        set end-ip 10.212.135.14
    next
    edit "SSLVPN_CONTRACTOR"
        set type iprange
        set start-ip 10.212.136.1
        set end-ip 10.212.136.2
    next
end

config firewall addrgrp
    edit "CANAL_DOMAIN_MEMBERS"
        set member "SCADA01" "HIST01" "HMI-1" "HMI-2" "ENG01"
        set comment "Canal computers joined to bbid.local"
    next
end

config firewall service custom
    edit "BB-DOMAIN"
        set tcp-portrange 53 88 135 389 445 464 636 3268 49152-65535
        set udp-portrange 53 88 123 389 464
        set comment "Windows sign-in, names, time, group policy"
    next
    edit "BB-CLOCK"
        set udp-portrange 123
    next
    edit "BB-CALLOUT"
        set udp-portrange 5060 10000-10200
        set comment "SIP and voice to PBX01"
    next
    edit "BB-MIRROR"
        set tcp-portrange 8090
    next
    edit "BB-SQL"
        set tcp-portrange 1433
    next
    edit "BB-SFTP"
        set tcp-portrange 22
    next
    edit "BB-FGT-ADMIN"
        set tcp-portrange 8443
    next
end

# The contractor schedule is created already expired. Part E opens it.
config firewall schedule onetime
    edit "OWYHEE-JOB"
        set start 00:00 2026/04/01
        set end 00:01 2026/04/01
    next
end

# One account per person. Each has a password and a FortiToken Mobile code.
# The names begin with "canal-" so they cannot be confused with the Windows
# accounts used by the office VPN.
config user local
    edit "canal-twillis"
        set type password
        set passwd <<PASSWORD_TWILLIS>>
        set two-factor fortitoken
        set fortitoken "FTKMOBE2ED829AF4"
        set email-to "<<EMAIL_TWILLIS>>"
        set username-sensitivity disable
    next
    edit "canal-bgreen"
        set type password
        set passwd <<PASSWORD_BGREEN>>
        set two-factor fortitoken
        set fortitoken "FTKMOB8D9D59CE6C"
        set email-to "bgreen@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-dgonzales"
        set type password
        set passwd <<PASSWORD_DGONZALES>>
        set two-factor fortitoken
        set fortitoken "FTKMOBA6B0B9658D"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-emp0417"
        set type password
        set passwd <<PASSWORD_EMP0417>>
        set two-factor fortitoken
        set fortitoken "FTKMOB7DBC036095"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-emp0388"
        set type password
        set passwd <<PASSWORD_EMP0388>>
        set two-factor fortitoken
        set fortitoken "FTKMOBE68DE96039"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-emp0452"
        set type password
        set passwd <<PASSWORD_EMP0452>>
        set two-factor fortitoken
        set fortitoken "FTKMOB211D9B963C"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-emp0460"
        set type password
        set passwd <<PASSWORD_EMP0460>>
        set two-factor fortitoken
        set fortitoken "FTKMOBC58EA44ECD"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "canal-emp0431"
        set type password
        set passwd <<PASSWORD_EMP0431>>
        set two-factor fortitoken
        set fortitoken "FTKMOB5B868EC5FF"
        set email-to "adixon@barberbenchirrigation.org"
        set username-sensitivity disable
    next
    edit "owyhee-support"
        set status disable
        set type password
        set passwd <<PASSWORD_OWYHEE_SUPPORT>>
        set two-factor fortitoken
        set fortitoken "FTKMOB527E03AF2A"
        set email-to "nsnyder@owyheetelemetryllc.com"
        set username-sensitivity disable
    next
end
# Token FTKMOB080AD8541C is left over as the spare.

config user group
    edit "VPN-Canal"
        set member "canal-twillis" "canal-bgreen" "canal-dgonzales" "canal-emp0417" "canal-emp0388" "canal-emp0452" "canal-emp0460" "canal-emp0431"
    next
    edit "VPN-Contractor"
        set member "owyhee-support"
    next
end

config vpn ssl web portal
    edit "canal-operate"
        set tunnel-mode enable
        set web-mode disable
        set ip-pools "SSLVPN_CANAL"
        set split-tunneling enable
        set split-tunneling-routing-address "SCADA01" "FGT_OFFICE_IP"
        set dns-server1 96.45.45.45
        set dns-server2 96.45.46.46
    next
    edit "contractor"
        set tunnel-mode enable
        set web-mode disable
        set ip-pools "SSLVPN_CONTRACTOR"
        set split-tunneling enable
        set split-tunneling-routing-address "SCADA01" "ENG01"
        set dns-server1 96.45.45.45
        set dns-server2 96.45.46.46
    next
    edit "no-access"
        set tunnel-mode disable
        set web-mode disable
    next
end

# Bryan Green can turn contractor access on and off without full rights.
config system accprofile
    edit "contractor-switch"
        set authgrp read-write
        set loggrp read
        set vpngrp read
        set fwgrp custom
        config fwgrp-permission
            set policy read
            set address read
            set service read
            set schedule read-write
        end
    next
end

# This model has no disk. Keep the firewall log in memory.
config log memory setting
    set status enable
end
config log memory filter
    set severity information
    set forward-traffic enable
end
config log setting
    set fwpolicy-implicit-log enable
end

# END OF PART A.
# Now send the token activation codes: User & Authentication > User
# Definition > open each user > Send Activation Code > Email.


# ======================================================================
# PART B.  CUTOVER, FIRST HALF.  Closes the old ways in and moves the office
#          side to 10.20.10.1.
#          Connect from PC-ADIXON (192.168.10.250 and 10.20.10.250) to
#          ssh adixon@192.168.10.1
#          THE SESSION WILL DROP AT THE LAST LINE. That is expected.
# ======================================================================

# B1. Close Remote Desktop from the internet to ENG01
config firewall policy
    delete 7
end
config firewall vip
    delete "VIP-ENG01-RDP"
end

# B2. Existing rules: name the networks instead of "all"
config firewall policy
    edit 1
        set srcaddr "OFFICE_NET"
    next
    edit 3
        set dstaddr "OFFICE_NET"
        set groups "VPN-Office"
        set comments "Office VPN reaches the office only"
    next
end

# B3. VPN: each group gets its own portal
config vpn ssl web portal
    edit "full-access"
        set split-tunneling-routing-address "OFFICE_NET"
    next
end
config vpn ssl settings
    set dns-server1 10.20.10.10
    set tunnel-ip-pools "SSLVPN_TUNNEL_ADDR1" "SSLVPN_CANAL" "SSLVPN_CONTRACTOR"
    set default-portal "no-access"
    config authentication-rule
        edit 1
            set groups "VPN-Office"
            set portal "full-access"
        next
        edit 2
            set groups "VPN-Canal"
            set portal "canal-operate"
        next
        edit 3
            set groups "VPN-Contractor"
            set portal "contractor"
        next
    end
end

# B4. Remove the shared logins
config user group
    delete "VPN-Riders"
    delete "VPN-Owyhee"
end
config user local
    delete "ditchrider"
    delete "owyhee"
end

# B5. Office devices at their new addresses
config firewall address
    edit "DC01"
        set subnet 10.20.10.10 255.255.255.255
    next
    edit "FS01"
        set subnet 10.20.10.11 255.255.255.255
    next
    edit "PBX01"
        set subnet 10.20.10.60 255.255.255.255
    next
    edit "PRN2-Boardroom"
        set subnet 10.20.10.51 255.255.255.255
    next
    delete "LAN_192.168.10.0"
end
config user ldap
    edit "BBID-AD"
        set server "10.20.10.10"
    next
end

# B6. Nobody in the office needs the radio units. SCADA01 and ENG01 have
#     their own route to them.
config router static
    delete 2
end
config firewall address
    delete "RadioMgmt"
end

# B7. Move the office side.  THE SESSION DROPS HERE.
config system interface
    edit "internal"
        set alias "OFFICE"
        set ip 10.20.10.1 255.255.255.0
    next
end


# ======================================================================
# PART C.  CUTOVER, SECOND HALF.  Reconnect to  ssh adixon@10.20.10.1
#          Builds the canal side on the "dmz" port and all of its rules.
#          Cable: firewall port marked DMZ to SW-CORE Gi1/0/31.
# ======================================================================

# C1. Canal interface. It takes over 192.168.10.1, so nothing on the canal
#     side needs a new address or gateway. No administration from this side.
config system interface
    edit "dmz"
        set alias "CANAL"
        set role lan
        set ip 192.168.10.1 255.255.255.0
        set allowaccess ping
        set device-identification disable
        set description "To SW-CORE Gi1/0/31, VLAN 30"
        set status up
    next
end

# C2. Addresses for the two canal devices that ask for one. No other device
#     is given an address on this side.
config system dhcp server
    edit 3
        set interface "dmz"
        set netmask 255.255.255.0
        set default-gateway 192.168.10.1
        set lease-time 691200
        set mac-acl-default-action block
        config ip-range
            edit 1
                set start-ip 192.168.10.52
                set end-ip 192.168.10.52
            next
            edit 2
                set start-ip 192.168.10.131
                set end-ip 192.168.10.131
            next
        end
        config reserved-address
            edit 1
                set ip 192.168.10.52
                set mac 30:05:5c:e1:5b:7d
                set description "PRN3 dispatch"
            next
            edit 2
                set ip 192.168.10.131
                set mac 00:05:e4:f0:8c:f7
                set description "OIT-PP2 operator panel"
            next
        end
    next
end

# C3. The controllers will go on asking 192.168.10.10 for the time. The
#     firewall answers at that address and passes the question to DC01.
config firewall vip
    edit "VIP-CANAL-CLOCK"
        set comment "Clock address fixed in the 16 controller programs"
        set extintf "dmz"
        set extip 192.168.10.10
        set mappedip "10.20.10.10"
        set portforward enable
        set protocol udp
        set extport 123
        set mappedport 123
    next
end

# C4. Rules. Each new rule is moved above the office rules, so the list reads
#     in the same order as the "Firewall rules" sheet of the workbook.
config firewall policy
    edit 101
        set name "Canal-VPN-to-SCADA01"
        set srcintf "ssl.root"
        set dstintf "dmz"
        set srcaddr "SSLVPN_CANAL"
        set dstaddr "SCADA01"
        set action accept
        set schedule "always"
        set service "HTTPS"
        set groups "VPN-Canal"
        set logtraffic all
        set comments "Res 2026-07 s3. Watermaster, technician, riders"
    next
    edit 102
        set name "Contractor-to-Canal"
        set srcintf "ssl.root"
        set dstintf "dmz"
        set srcaddr "SSLVPN_CONTRACTOR"
        set dstaddr "SCADA01" "ENG01"
        set action accept
        set schedule "OWYHEE-JOB"
        set schedule-timeout enable
        set service "RDP"
        set groups "VPN-Contractor"
        set logtraffic all
        set comments "Res 2026-07 s4. Passes only during the OWYHEE-JOB schedule"
    next
    edit 103
        set name "Deny-all-into-Canal"
        set srcintf "internal" "guest50" "wan1"
        set dstintf "dmz"
        set srcaddr "all"
        set dstaddr "all"
        set action deny
        set schedule "always"
        set service "ALL"
        set match-vip enable
        set logtraffic all
        set comments "Res 2026-07 s1. Keep above every other rule into CANAL"
    next
    edit 111
        set name "Canal-Sign-in-to-DC01"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "CANAL_DOMAIN_MEMBERS"
        set dstaddr "DC01"
        set action accept
        set schedule "always"
        set service "BB-DOMAIN"
        set logtraffic all
        set comments "Ends when the canal leaves bbid.local, Nov 2026"
    next
    edit 112
        set name "Controller-Clock"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "CANAL_CONTROLLERS"
        set dstaddr "VIP-CANAL-CLOCK"
        set action accept
        set schedule "always"
        set service "BB-CLOCK"
        set logtraffic all
        set comments "Without it timed rotation stops after 72 hours"
    next
    edit 113
        set name "Callout-to-PBX01"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "SCADA01"
        set dstaddr "PBX01"
        set action accept
        set schedule "always"
        set service "BB-CALLOUT"
        set logtraffic all
        set comments "High-water alarm calls. Extension 480"
    next
    edit 114
        set name "SCADA01-to-Mirror"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "SCADA01"
        set dstaddr "MIRROR01"
        set action accept
        set schedule "always"
        set service "BB-MIRROR"
        set logtraffic all
        set comments "View-only screens for office staff"
    next
    edit 115
        set name "HIST01-to-ACCT01"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "HIST01"
        set dstaddr "ACCT01"
        set action accept
        set schedule "always"
        set service "BB-SQL"
        set logtraffic all
        set comments "Delivery volumes, sent by HIST01"
    next
    edit 116
        set name "HIST01-to-GIS01"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "HIST01"
        set dstaddr "GIS01"
        set action accept
        set schedule "always"
        set service "SMB"
        set logtraffic all
        set comments "Three gauge readings for the public flow map"
    next
    edit 117
        set name "Canal-Backup-to-NAS01"
        set srcintf "dmz"
        set dstintf "internal"
        set srcaddr "SCADA01" "HIST01"
        set dstaddr "NAS01"
        set action accept
        set schedule "always"
        set service "SMB"
        set logtraffic all
        set comments "Monthly full backups, sent by the canal servers"
    next
    edit 118
        set name "HIST01-Daily-Report"
        set srcintf "dmz"
        set dstintf "wan1"
        set srcaddr "HIST01"
        set dstaddr "WAE_SFTP"
        set action accept
        set schedule "always"
        set service "BB-SFTP"
        set logtraffic all
        set nat enable
        set comments "Res 2026-07 s5. The only internet connection"
    next
    edit 119
        set name "Deny-all-from-Canal"
        set srcintf "dmz"
        set dstintf "internal" "guest50" "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action deny
        set schedule "always"
        set service "ALL"
        set match-vip enable
        set logtraffic all
        set comments "Res 2026-07 s2 and s5"
    next
    edit 120
        set name "BGreen-VPN-to-Firewall-page"
        set srcintf "ssl.root"
        set dstintf "internal"
        set srcaddr "SSLVPN_CANAL"
        set dstaddr "FGT_OFFICE_IP"
        set action accept
        set schedule "always"
        set service "BB-FGT-ADMIN"
        set users "canal-bgreen"
        set logtraffic all
        set comments "To turn contractor access on or off after hours"
    next
    move 101 before 1
    move 102 before 1
    move 103 before 1
    move 111 before 1
    move 112 before 1
    move 113 before 1
    move 114 before 1
    move 115 before 1
    move 116 before 1
    move 117 before 1
    move 118 before 1
    move 119 before 1
end

# C5. Look at the result.
#     Order must be 101 102 103 111 112 113 114 115 116 117 118 119 1 2 5 3 120
show firewall policy | grep edit
#     Two networks plus guest: 10.20.10.0 internal, 192.168.10.0 dmz,
#     192.168.50.0 guest50
get router info routing-table connected
execute ping 192.168.10.20
execute ping 192.168.10.254

# C6. Controller clocks. Run once DC01 has its new address. Each controller
#     asks once an hour. Leave it running and tick off .201 to .216.
#     A good exchange shows "dmz in" and "dmz out". Stop with Ctrl-C.
# diagnose sniffer packet any 'udp port 123 and net 192.168.10.192/27' 4 0 l

# C7. The two addresses handed out on the canal side
# execute dhcp lease-list dmz


# ======================================================================
# PART D.  LAST, WHEN EVERYTHING WORKS.  Limits who may sign in to the
#          firewall. After this it answers (and answers ping) only to
#          PC-ADIXON, the .250 set-up address, Bryan's office laptop and
#          Bryan's VPN.
# ======================================================================
config system admin
    edit "bgreen"
        set accprofile "contractor-switch"
        set vdom "root"
        set trusthost1 10.20.10.116 255.255.255.255
        set trusthost2 10.212.135.0 255.255.255.240
        set password <<PASSWORD_BGREEN_FIREWALL>>
    next
    edit "adixon"
        set trusthost1 10.20.10.114 255.255.255.255
        set trusthost2 10.20.10.250 255.255.255.255
    next
end
# Download a new backup now. Name it FGT-EDGE_after-cutover.conf


# ======================================================================
# PART E.  CONTRACTOR ACCESS.  For one job at a time. Bryan Green, or Arjun
#          Dixon if Bryan cannot be reached. The same two changes can be
#          made on the web page; see the last page of the runbook.
# ======================================================================

# E1. TURN ON.  Put in today's date, the start and the latest finish.
#     Take the # marks off first.
# config firewall schedule onetime
#     edit "OWYHEE-JOB"
#         set start <<HH:MM>> <<YYYY/MM/DD>>
#         set end <<HH:MM>> <<YYYY/MM/DD>>
#     next
# end
# config user local
#     edit "owyhee-support"
#         set passwd <<NEW_PASSWORD_FOR_THIS_JOB>>
#         set status enable
#     next
# end

# E2. TURN OFF.  As soon as the job is done.
# config user local
#     edit "owyhee-support"
#         set status disable
#     next
# end
# config firewall schedule onetime
#     edit "OWYHEE-JOB"
#         set start 00:00 2026/04/01
#         set end 00:01 2026/04/01
#     next
# end


# ======================================================================
# PART F.  GOING BACK.  Only on the decision in runbook step 34.
# ======================================================================
# F1. In the browser at https://10.20.10.1:8443: admin name > Configuration >
#     Restore > Local PC > FGT-EDGE_pre-cutover.conf. The firewall restarts
#     (about 4 minutes) and is again at 192.168.10.1.
# F2. The old file reopens Remote Desktop from the internet to ENG01, and the
#     shared Owyhee login. Close both again. Take the # marks off and enter:
# config firewall policy
#     edit 7
#         set status disable
#     next
# end
# config user local
#     edit "owyhee"
#         set status disable
#     next
# end
```

## 02\_SW-CORE\_commands.txt

[Open the file](output/02_SW-CORE_commands.txt) · text, 6 KB

```
! ======================================================================
! SW-CORE  (Cisco WS-C2960X-48FPS-L, IOS 15.2)   Barber Bench Irrigation District
! Separation of the canal control network, Saturday, April 11, 2026
!
! WHO    Arjun Dixon, from PC-ADIXON (192.168.10.250 and 10.20.10.250)
! WHEN   Part A  runbook step 12      save and look
!        Part B  runbook step 15     canal ports
!        Part C  runbook step 22     shop cable
!        Part D  runbook step 24     restart the office ports
!        Part E  runbook step 30     tidy up and new management address
!        Part F  only if going back
!
! VLAN 1   office (unchanged)     VLAN 30  canal control (new)
! VLAN 50  guest Wi-Fi (same)     VLAN 999 unused ports (new)
! A port that nobody has configured stays in the office, never in the canal.
! Lines that begin with ! are notes. No passwords are needed in this file.
! DO NOT type "write memory" before Part E. Until then, a power-off returns
! the switch to the old arrangement.
! ======================================================================


! ======================================================================
! PART A.  SAVE THE PRESENT SETTINGS
! ======================================================================
copy running-config flash:pre-cutover.cfg

! (press Enter at the file name question)
show flash: | include pre-cutover
show interfaces status | include connected


! ======================================================================
! PART B.  CANAL PORTS.  SCADA01 and the master radio move together, so
!          SCADA01 loses the sites for a few seconds only.
! ======================================================================
configure terminal
vlan 30
 name CANAL-CONTROL
exit
vlan 999
 name UNUSED
exit
interface range GigabitEthernet1/0/6 - 7
 switchport access vlan 30
exit
interface GigabitEthernet1/0/6
 description CANAL SCADA01
interface GigabitEthernet1/0/7
 description CANAL RADIO-M
interface GigabitEthernet1/0/31
 description CANAL FGT-EDGE port DMZ
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet1/0/32
 description CANAL VMHOST01 NIC2 (HIST01 only)
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet1/0/33
 description CANAL HMI-1 Dispatch D-2
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet1/0/34
 description CANAL PRN3 Dispatch D-3
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
end

! VLAN 30 must list Gi1/0/6, 7, 31, 32, 33 and 34 and no others
show vlan id 30
! 18 or more canal addresses must appear on Gi1/0/7
show mac address-table vlan 30


! ======================================================================
! PART C.  SHOP CABLE.  Enter when Bryan is ready to unplug the old desk
!          switch in the shop. The one cable now carries both networks, with
!          each marked. Nothing unmarked is accepted at either end.
! ======================================================================
configure terminal
interface GigabitEthernet1/0/22
 description TRUNK to SW-SHOP Gi0/9 (jack S-1)
 no spanning-tree portfast
 switchport trunk native vlan 999
 switchport trunk allowed vlan 1,30
 switchport mode trunk
 switchport nonegotiate
end

! After Bryan has connected SW-SHOP: trunking, native 999, allowed 1,30
show interfaces GigabitEthernet1/0/22 trunk
! HMI-2 and ENG01 now appear in VLAN 30 on Gi1/0/22
show mac address-table interface GigabitEthernet1/0/22


! ======================================================================
! PART D.  RESTART THE OFFICE PORTS so phones, PCs, printers and the time
!          clock ask for new addresses. Enter only after DC01 and PBX01 have
!          their new addresses. PC-ADIXON (Gi1/0/12) is left out on purpose.
! ======================================================================
configure terminal
interface range GigabitEthernet1/0/10 - 11 , GigabitEthernet1/0/13 - 14 , GigabitEthernet1/0/16 - 21 , GigabitEthernet1/0/24 - 30
 shutdown
end
! Wait 20 seconds
configure terminal
interface range GigabitEthernet1/0/10 - 11 , GigabitEthernet1/0/13 - 14 , GigabitEthernet1/0/16 - 21 , GigabitEthernet1/0/24 - 30
 no shutdown
end


! ======================================================================
! PART E.  TIDY UP AND NEW MANAGEMENT ADDRESS.
!          THE SESSION WILL DROP AT THE "ip address" LINE. Reconnect to
!          ssh adixon@10.20.10.2 and enter the last two lines.
! ======================================================================
configure terminal
! Recording is finished. Unplug the collector laptop from Gi1/0/47.
no monitor session 1
interface range GigabitEthernet1/0/3 , GigabitEthernet1/0/15 , GigabitEthernet1/0/23 , GigabitEthernet1/0/35 - 48
 switchport mode access
 switchport access vlan 999
 shutdown
exit
interface range GigabitEthernet1/0/49 - 52
 switchport mode access
 switchport access vlan 999
 shutdown
exit
interface GigabitEthernet1/0/47
 no description
exit
interface GigabitEthernet1/0/14
 description Dispatch D-1 (office: PC-TWILLIS, PHONE-405)
exit
! Only PC-ADIXON and the set-up address may sign in to the switch
no ip http secure-server
access-list 10 permit 10.20.10.114
access-list 10 permit 10.20.10.250
no ntp server 192.168.10.10
ntp server 10.20.10.10
ip default-gateway 10.20.10.1
interface Vlan1
 ip address 10.20.10.2 255.255.255.0
! ---- session drops here; reconnect to 10.20.10.2, then: ----
configure terminal
line vty 0 15
 access-class 10 in
end
write memory


! ======================================================================
! PART F.  GOING BACK.  Only on the decision in runbook step 34.
!          About 6 minutes. Answer "no" if asked to save.
!          Then move HMI-1, PRN3 and the shop cable back as in the runbook.
! ======================================================================
! copy flash:pre-cutover.cfg startup-config
! reload
```

## 03\_SW-SHOP\_commands.txt

[Open the file](output/03_SW-SHOP_commands.txt) · text, 5 KB

```
! ======================================================================
! SW-SHOP  (Cisco WS-C2960CX-8TC-L, IOS 15.2, new in box)
! Barber Bench Irrigation District
! Separation of the canal control network, Saturday, April 11, 2026
!
! WHO    Arjun Dixon
! WHEN   Part A  Thursday April 9, evening, on the bench (runbook step 4).
!                The switch is not connected to anything.
!        Part B  Saturday April 11, after Bryan installs it (step 22)
! HOW    Console port of the switch to a laptop, 9600 baud. Answer "no" to
!        the initial configuration dialog, then type "enable".
! BLANKS Marked <<LIKE_THIS>>. Fill them in before pasting.
!
! PORTS  Gi0/1  HMI-2        canal      Gi0/5  PRN4                office
!        Gi0/2  ENG01 dock   canal      Gi0/6  PHONE-410           office
!        Gi0/3  PC-SHOP1     office     Gi0/7  SPARE-LT1 (B.Green) office
!        Gi0/4  PC-SHOP2     office     Gi0/8  unused, off
!        Gi0/9  jack S-1, to SW-CORE Gi1/0/22
! This switch does not supply power to phones. PHONE-410 uses its adapter.
! ======================================================================


! ======================================================================
! PART A.  ALL SETTINGS
! ======================================================================
enable
configure terminal
hostname SW-SHOP
no ip domain-lookup
ip domain-name bbid.local
service timestamps log datetime msec localtime
service password-encryption
clock timezone MST -7 0
clock summer-time MDT recurring
enable secret <<SWITCH_ENABLE_SECRET>>
username adixon privilege 15 secret <<SWITCH_PASSWORD_ADIXON>>
crypto key generate rsa general-keys modulus 2048
ip ssh version 2
no ip http server
no ip http secure-server
vtp mode transparent
spanning-tree mode rapid-pvst
spanning-tree extend system-id
! SW-CORE stays in charge of the spanning tree
spanning-tree vlan 1,30 priority 61440
vlan 30
 name CANAL-CONTROL
exit
vlan 999
 name UNUSED
exit
interface GigabitEthernet0/1
 description CANAL HMI-2
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/2
 description CANAL ENG01 dock
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/3
 description OFFICE PC-SHOP1
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/4
 description OFFICE PC-SHOP2
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/5
 description OFFICE PRN4
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/6
 description OFFICE PHONE-410
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/7
 description OFFICE SPARE-LT1 (B. Green)
 switchport mode access
 switchport access vlan 1
 spanning-tree portfast edge
 no shutdown
interface GigabitEthernet0/8
 description UNUSED
 switchport mode access
 switchport access vlan 999
 shutdown
interface GigabitEthernet0/9
 description TRUNK to SW-CORE Gi1/0/22 (jack S-1)
 switchport trunk native vlan 999
 switchport trunk allowed vlan 1,30
 switchport mode trunk
 switchport nonegotiate
 no shutdown
interface range GigabitEthernet0/10 - 12
 description UNUSED
 switchport mode access
 switchport access vlan 999
 shutdown
exit
! Management from the office side only
interface Vlan1
 ip address 10.20.10.3 255.255.255.0
 no shutdown
exit
ip default-gateway 10.20.10.1
ntp server 10.20.10.10
access-list 10 permit 10.20.10.114
access-list 10 permit 10.20.10.250
line con 0
 logging synchronous
line vty 0 15
 login local
 transport input ssh
 access-class 10 in
end
write memory

! Look: Gi0/1 and Gi0/2 in VLAN 30; Gi0/3 to Gi0/7 in VLAN 1
show vlan brief
show running-config | include secret


! ======================================================================
! PART B.  CHECK AFTER INSTALLATION  (ssh adixon@10.20.10.3)
! ======================================================================
! Gi0/9 trunking, native 999, VLANs 1,30
show interfaces GigabitEthernet0/9 trunk
show interfaces status
show mac address-table dynamic


! ======================================================================
! GOING BACK.  Unplug S-1 from this switch and put the old desk switch back
! as it was. Nothing to enter here.
! ======================================================================
```

## 04\_Windows\_server\_commands.txt

[Open the file](output/04_Windows_server_commands.txt) · text, 15 KB

```
# ======================================================================
# WINDOWS SERVERS AND PCs                      Barber Bench Irrigation District
# Separation of the canal control network, Saturday, April 11, 2026
#
# Extra to the firewall and switch files. The runbook calls for these parts
# by number (W1 to W12).
# HOW    Windows PowerShell, "Run as administrator", on the machine named.
#        Servers on VMHOST01: use the Hyper-V window, not Remote Desktop,
#        because the address of the machine changes while you are working.
# BLANKS Marked <<LIKE_THIS>>.
# ======================================================================


# ======================================================================
# W1.  ON VMHOST01, Thursday evening (step 3).  New machine for the
#      view-only screens: 4 processors, 8 GB.
# ======================================================================
$office = (Get-VMNetworkAdapter -VMName DC01).SwitchName
New-VM -Name MIRROR01 -Generation 2 -MemoryStartupBytes 8GB -NewVHDPath "<<VM_FOLDER>>\MIRROR01.vhdx" -NewVHDSizeBytes 120GB -SwitchName $office
Set-VM -Name MIRROR01 -ProcessorCount 4 -StaticMemory -AutomaticStartAction Start
Add-VMDvdDrive -VMName MIRROR01 -Path "<<WINDOWS_SERVER_2022_ISO>>"
Set-VMFirmware -VMName MIRROR01 -FirstBootDevice (Get-VMDvdDrive -VMName MIRROR01)
Start-VM MIRROR01
# Install Windows Server 2022 Standard/Datacenter (Desktop Experience).
# Until Saturday give it 192.168.10.17, mask 255.255.255.0,
# gateway 192.168.10.1, DNS 192.168.10.10. Name it MIRROR01. Join bbid.local.
# Then, on MIRROR01, allow the feed from SCADA01 and the office browsers:
New-NetFirewallRule -DisplayName "Mirror feed from SCADA01" -Direction Inbound -Protocol TCP -LocalPort 8090 -RemoteAddress 192.168.10.20 -Action Allow
New-NetFirewallRule -DisplayName "Mirror screens" -Direction Inbound -Protocol TCP -LocalPort 443 -Action Allow


# ======================================================================
# W2.  ON DC01, Friday after 16:45 (step 8).  New office address scope.
#      It stays switched off until Saturday.
# ======================================================================
Add-DhcpServerv4Scope -Name "BBID OFFICE" -StartRange 10.20.10.50 -EndRange 10.20.10.199 -SubnetMask 255.255.255.0 -LeaseDuration 8.00:00:00 -State InActive
Add-DhcpServerv4ExclusionRange -ScopeId 10.20.10.0 -StartRange 10.20.10.56 -EndRange 10.20.10.60
Set-DhcpServerv4OptionValue -ScopeId 10.20.10.0 -OptionId 3 -Value 10.20.10.1
Set-DhcpServerv4OptionValue -ScopeId 10.20.10.0 -OptionId 6 -Value 10.20.10.10 -Force
Set-DhcpServerv4OptionValue -ScopeId 10.20.10.0 -OptionId 15 -Value "bbid.local"
Set-DhcpServerv4OptionValue -ScopeId 10.20.10.0 -OptionId 66 -Value "http://10.20.10.60:8089/zccgi"
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.50 -ClientId "30-05-5c-38-99-2e" -Name PRN1
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.51 -ClientId "3c-52-82-9d-1f-9a" -Name PRN2
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.53 -ClientId "30-05-5c-e9-30-38" -Name PRN4
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.55 -ClientId "00-40-8c-9a-d1-7c" -Name TCLK1
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.114 -ClientId "b8-cb-29-ad-72-46" -Name PC-ADIXON
Add-DhcpServerv4Reservation -ScopeId 10.20.10.0 -IPAddress 10.20.10.116 -ClientId "<<MAC_OF_SPARE-LT1>>" -Name SPARE-LT1
# PRN3 and OIT-PP2 are NOT here. The firewall gives them their addresses.
Get-DhcpServerv4Reservation -ScopeId 10.20.10.0


# ======================================================================
# W3.  ON VMHOST01, at its own keyboard (step 17).  HIST01 goes to the
#      canal network through the second network port. Its address, gateway
#      and settings inside Windows stay as they are.
# ======================================================================
# The second port shows "Up" once the cable to SW-CORE Gi1/0/32 is in
Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, Status, MacAddress
New-VMSwitch -Name "CANAL" -NetAdapterName "<<NAME_OF_SECOND_PORT>>" -AllowManagementOS $false
Connect-VMNetworkAdapter -VMName HIST01 -SwitchName "CANAL"
Get-VMNetworkAdapter -VMName * | Format-Table VMName, SwitchName
# Only HIST01 may show CANAL.
#
# IF THERE IS NO WORKING SECOND PORT: leave HIST01 on its present virtual
# switch and mark its traffic instead. On VMHOST01:
#     Set-VMNetworkAdapterVlan -VMName HIST01 -Access -VlanId 30
# and on SW-CORE:
#     configure terminal
#     interface GigabitEthernet1/0/2
#      switchport trunk allowed vlan 1,30
#      switchport mode trunk
#      spanning-tree portfast edge trunk
#     end


# ======================================================================
# W4.  ON DC01, Hyper-V window (step 20).  New address, names, DHCP.
# ======================================================================
function Move-Address([string]$Old, [string]$New, [string]$Gateway, [string[]]$Dns) {
  $i = (Get-NetIPAddress -IPAddress $Old -ErrorAction Stop).InterfaceIndex
  Remove-NetRoute -InterfaceIndex $i -DestinationPrefix "0.0.0.0/0" -Confirm:$false -ErrorAction SilentlyContinue
  Remove-NetIPAddress -IPAddress $Old -Confirm:$false
  New-NetIPAddress -InterfaceIndex $i -IPAddress $New -PrefixLength 24 -DefaultGateway $Gateway
  Set-DnsClientServerAddress -InterfaceIndex $i -ServerAddresses $Dns
  ipconfig /flushdns
  ipconfig /registerdns
}
Move-Address "192.168.10.10" "10.20.10.10" "10.20.10.1" @("10.20.10.10","127.0.0.1")
# DNS: answer on the new address, and add the reverse zone
dnscmd /ResetListenAddresses
Add-DnsServerPrimaryZone -NetworkId "10.20.10.0/24" -ReplicationScope "Domain"
Restart-Service DNS
Restart-Service Netlogon
nltest /dsregdns
# Remove the old office names. The five canal computers keep theirs.
$keep = "192.168.10.20","192.168.10.21","192.168.10.22","192.168.10.23","192.168.10.24"
foreach ($zone in "bbid.local","_msdcs.bbid.local") {
  Get-DnsServerResourceRecord -ZoneName $zone -RRType A -ErrorAction SilentlyContinue |
    Where-Object { $a = $_.RecordData.IPv4Address.IPAddressToString; $a -like "192.168.10.*" -and $a -notin $keep } |
    Remove-DnsServerResourceRecord -ZoneName $zone -Force
}
# DHCP: the domain records the server by address, so it must be approved again
Add-DhcpServerInDC -DnsName "DC01.bbid.local" -IPAddress 10.20.10.10
Remove-DhcpServerInDC -DnsName "DC01.bbid.local" -IPAddress 192.168.10.10
Set-DhcpServerv4Binding -InterfaceAlias (Get-NetIPAddress -IPAddress 10.20.10.10).InterfaceAlias -BindingState $true
Set-DhcpServerv4Scope -ScopeId 192.168.10.0 -State InActive
Set-DhcpServerv4Scope -ScopeId 10.20.10.0 -State Active
Restart-Service DHCPServer
# Look: every line "passed"; DC01 resolves to 10.20.10.10; new scope Active
dcdiag /test:dns /dnsbasic
nslookup dc01.bbid.local 10.20.10.10
Get-DhcpServerInDC
Get-DhcpServerv4Scope
w32tm /query /status


# ======================================================================
# W5.  OTHER OFFICE SERVERS (step 23).  On each one, paste the
#      Move-Address function from W4, then its own line below.
# ======================================================================
# FS01:
Move-Address "192.168.10.11" "10.20.10.11" "10.20.10.1" @("10.20.10.10")
# ACCT01:
Move-Address "192.168.10.12" "10.20.10.12" "10.20.10.1" @("10.20.10.10")
# GIS01:
Move-Address "192.168.10.13" "10.20.10.13" "10.20.10.1" @("10.20.10.10")
# MIRROR01:
Move-Address "192.168.10.17" "10.20.10.17" "10.20.10.1" @("10.20.10.10")
# VMHOST01 (at its own keyboard, last):
Move-Address "192.168.10.15" "10.20.10.15" "10.20.10.1" @("10.20.10.10")
# On each one afterward. Both must say success / DomainAuthenticated:
nltest /sc_verify:bbid.local
Get-NetConnectionProfile | Format-Table InterfaceAlias, NetworkCategory


# ======================================================================
# W6.  CANAL COMPUTERS (step 26).  On SCADA01, HIST01, HMI-1, HMI-2 and
#      ENG01 (docked). Their own addresses do NOT change. Do not restart
#      SCADA01.
# ======================================================================
$ip = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object IPAddress -like "192.168.10.*" | Select-Object -First 1)
$i  = $ip.InterfaceIndex
"This computer is $($ip.IPAddress)"
Set-DnsClientServerAddress -InterfaceIndex $i -ServerAddresses 10.20.10.10
# HMI-1 and HMI-2 may never have been given a gateway. Add it only if missing.
if (-not (Get-NetRoute -InterfaceIndex $i -DestinationPrefix "0.0.0.0/0" -ErrorAction SilentlyContinue)) {
  New-NetRoute -InterfaceIndex $i -DestinationPrefix "0.0.0.0/0" -NextHop 192.168.10.1
}
ipconfig /flushdns
klist -li 0x3e7 purge
Restart-Service Netlogon
Start-Sleep 10
nltest /sc_verify:bbid.local
w32tm /resync
Get-NetConnectionProfile | Format-Table InterfaceAlias, NetworkCategory
# NetworkCategory must be DomainAuthenticated. If it says Public or Private,
# Windows may block the operator screens and the historian. Enter:
#     Restart-Service NlaSvc -Force
# wait one minute and look again.


# ======================================================================
# W7.  ON SCADA01, at its own keyboard (step 27).  Stop the standing remote
#      support program. It holds a connection to 192.0.2.143 port 5938.
# ======================================================================
Get-NetTCPConnection -RemotePort 5938 -ErrorAction SilentlyContinue | ForEach-Object { Get-Process -Id $_.OwningProcess }
# The service is expected to be TeamViewer. If another name is shown, use it.
Get-Service *TeamViewer*
Stop-Service -Name "TeamViewer" -Force
Set-Service -Name "TeamViewer" -StartupType Disabled
Get-NetTCPConnection -RemotePort 5938 -ErrorAction SilentlyContinue
# The last line must show nothing.


# ======================================================================
# W8.  ON ACCT01, SQL Server Management Studio, Friday (step 10).
#      A place for HIST01 to put delivery volumes. This part is SQL.
# ======================================================================
# CREATE DATABASE CanalData;
# GO
# IF SUSER_ID('BBID\svc_hist') IS NULL CREATE LOGIN [BBID\svc_hist] FROM WINDOWS;
# GO
# USE CanalData;
# CREATE USER [BBID\svc_hist] FOR LOGIN [BBID\svc_hist];
# ALTER ROLE db_datareader ADD MEMBER [BBID\svc_hist];
# ALTER ROLE db_datawriter ADD MEMBER [BBID\svc_hist];
# -- Readers: Victoria Gray, and the account that runs the 01:30 job
# CREATE USER [BBID\<<VICTORIA_LOGIN>>] FOR LOGIN [BBID\<<VICTORIA_LOGIN>>];
# ALTER ROLE db_datareader ADD MEMBER [BBID\<<VICTORIA_LOGIN>>];
# GO
# -- Create the table with the columns named on the Export page of HIST01.
#
# On GIS01, PowerShell. HIST01 writes three gauge readings to this file share:
# New-Item -ItemType Directory C:\CanalExport
# New-SmbShare -Name CanalExport -Path C:\CanalExport -ChangeAccess "BBID\svc_hist"
# icacls C:\CanalExport /grant "BBID\svc_hist:(OI)(CI)M"


# ======================================================================
# W9.  ON EACH OFFICE PC (step 35).  The PCs print straight to the printers
#      by number. This points them to the new numbers.
# ======================================================================
ipconfig /renew
foreach ($n in 50,51,53) {
  $old = "192.168.10.$n"; $new = "10.20.10.$n"
  $ports = (Get-PrinterPort | Where-Object PrinterHostAddress -eq $old).Name
  if ($ports) {
    if (-not (Get-PrinterPort -Name $new -ErrorAction SilentlyContinue)) { Add-PrinterPort -Name $new -PrinterHostAddress $new }
    Get-Printer | Where-Object PortName -in $ports | Set-Printer -PortName $new
  }
}
Get-Printer | Format-Table Name, PortName
# If the printers are queues shared from FS01, change the ports on FS01 only.


# ======================================================================
# W10. SEPARATION TEST, from an office PC (step 32).
#      ONLY on Saturday, canal dry, gates on manual. NEVER once water is in:
#      on March 19 unexpected connections stopped three controllers. The test
#      tries the servers first and stops if anything answers.
# ======================================================================
function Test-Port([string]$Address, [int]$Port) {
  $c = New-Object System.Net.Sockets.TcpClient
  try { $r = $c.ConnectAsync($Address, $Port).Wait(1000) -and $c.Connected } catch { $r = $false }
  $c.Close(); return $r
}
"Control test, must be True: " + (Test-Port "10.20.10.10" 53)
$open = 0
foreach ($h in 20,21,22,23,24) { foreach ($p in 135,443,445,1433,3389,8300) {
  if (Test-Port "192.168.10.$h" $p) { $open++; "OPEN  192.168.10.$h port $p" } } }
if ($open -eq 0) {
  foreach ($h in (201..216) + 131 + 254 + 52) { $p = @{52=9100; 254=443; 131=443}[$h]; if (-not $p) { $p = 502 }
    if (Test-Port "192.168.10.$h" $p) { $open++; "OPEN  192.168.10.$h port $p"; break } }
}
"Connections that got through: $open   (must be 0)"


# ======================================================================
# W11. ON SCADA01 AND HIST01, by April 30 (step 52).  Monthly full
#      backups, now sent to NAS01 by the canal servers. First make the share
#      \\NAS01\canal-backup and an account "canal-backup" on NAS01 that can
#      use nothing else.
# ======================================================================
Install-WindowsFeature Windows-Server-Backup
# SCADA01 at 02:00, HIST01 at 03:30, first Sunday of the month:
$cmd = 'wbadmin start backup -backupTarget:\\NAS01\canal-backup\%COMPUTERNAME% -allCritical -include:<<DRIVES, e.g. C:,D:>> -user:canal-backup -password:<<NAS_PASSWORD>> -quiet'
New-Item -ItemType Directory C:\CanalBackup -Force
Set-Content C:\CanalBackup\backup.cmd $cmd
icacls C:\CanalBackup /inheritance:r /grant "SYSTEM:(OI)(CI)F" "Administrators:(OI)(CI)F"
schtasks /create /tn "Canal monthly backup" /sc MONTHLY /mo FIRST /d SUN /st <<02:00 or 03:30>> /ru SYSTEM /tr C:\CanalBackup\backup.cmd


# ======================================================================
# W12. GOING BACK (runbook, "Going back").  Paste Move-Address from W4 first.
# ======================================================================
# VMHOST01: HIST01 to the office virtual switch
# Connect-VMNetworkAdapter -VMName HIST01 -SwitchName (Get-VMNetworkAdapter -VMName DC01).SwitchName
# DC01:
# Move-Address "10.20.10.10" "192.168.10.10" "192.168.10.1" @("192.168.10.10","127.0.0.1")
# Restart-Service DNS ; Restart-Service Netlogon ; nltest /dsregdns
# Add-DhcpServerInDC -DnsName "DC01.bbid.local" -IPAddress 192.168.10.10
# Remove-DhcpServerInDC -DnsName "DC01.bbid.local" -IPAddress 10.20.10.10
# Set-DhcpServerv4Scope -ScopeId 10.20.10.0 -State InActive
# Set-DhcpServerv4Scope -ScopeId 192.168.10.0 -State Active
# Restart-Service DHCPServer
# FS01, ACCT01, GIS01, MIRROR01, VMHOST01: same as W5 with the addresses
# exchanged, gateway 192.168.10.1 and DNS 192.168.10.10. For example:
# Move-Address "10.20.10.11" "192.168.10.11" "192.168.10.1" @("192.168.10.10")
# SCADA01, HIST01, HMI-1, HMI-2, ENG01: W6 with -ServerAddresses 192.168.10.10
# Office PCs: W9 with "192.168.10." and "10.20.10." exchanged
```

## BBID\_Cutover\_Runbook.docx

[Open the file](output/BBID_Cutover_Runbook.docx) · Word document, 54 KB

**BARBER BENCH IRRIGATION DISTRICT**

#### Memorandum

**To:** Emily Daniels, General Manager

**From:** Information Security Engineer

**Date:** April 9, 2026

**Subject:** Separating the canal controls from the office network, Resolution 2026-07

The separation can be done on **Saturday, April 11**, four days before water is turned in, with equipment the District already owns. Nothing needs to be bought. No controller is reprogrammed, so the Owyhee warranty stands. Arjun and Bryan will work from 07:00 to 18:00. Telephones, internet and shared drives will be off for most of the morning. Two points will remain open after April 15; they are reported below.

##### What I ask you to decide, by noon on Friday

1.  **Approve the work on Saturday.** Arjun and Bryan will telephone you at 14:30 with the result. They may put everything back as it was if the checks fail.

2.  **Ask Arjun to be reachable by telephone on Monday, April 13, from 06:00 to 10:00.** It is his day off and the first day staff use the new arrangement.

3.  **Name Bryan, and Arjun as second, to turn contractor access on and off at any hour.** Owyhee asked to keep its standing access. Section 4 does not allow it. Owyhee’s two-hour response will start once one of them has let it in.

4.  **Agree to book Owyhee for November** to finish the two open points, and to decline its \$11,800 offer to renumber the canal. That work could not begin until April 27.

##### What changes for staff

- **Leticia, the front counter, Delia and you** see the live canal screens at a new address. They refresh within 30 seconds and cannot give commands.

- **Tuan** sets gates from HMI-1, which moves to his desk, and no longer from his office PC.

- **Riders** each get their own login and a six-digit code on the tablet. They connect over cellular, not office Wi-Fi.

- **Victoria’s** delivery workbook will read the same figures from the accounting server, ready before May 1.

- **Bryan** uses a second laptop for e-mail and documents. The dispatch printer prints only the shift log.

##### Report under section 6: what will not be met in full by April 15

| **What remains**                                                                                                                                                                                                                                                     | **Why**                                                                                                                                                                          | **Closed by**     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|
| **The canal computers still use the office sign-in server, and the controllers take their clock from it.** The canal side opens these connections, so section 1 is met. Section 2 is not met in full. Anyone who took over that server could use the canal accounts. | A new installation takes two days without screens, with Owyhee on site. The clock setting is inside the controllers, and a site changed by anyone but Owyhee loses its warranty. | November 30, 2026 |
| **The canal historian runs on the same machine as the office servers.** The networks are apart, but whoever controls that machine controls the historian.                                                                                                            | There is no spare server. The cost is not known; above \$5,000 it returns to the Board.                                                                                          | November 30, 2026 |

If Saturday’s checks pass, every other requirement is met that day. Arjun and Bryan will confirm this to you in writing by 13:00 on Tuesday, April 14, or say what did not pass.

#### Cutover runbook

For Arjun Dixon and Bryan Green. Work through the steps in number order and tick each one. Do not go past a step whose result is not what the page says. The addresses, rules and cables are listed in full in the workbook; everything to be typed is in the four command files.

|                 | **Office**                                                   | **Canal control**                                                            |
|-----------------|--------------------------------------------------------------|------------------------------------------------------------------------------|
| Network         | 10.20.10.x. The office moves. The last number stays the same | 192.168.10.x. Nothing is renumbered                                          |
| On the switches | VLAN 1                                                       | VLAN 30                                                                      |
| At the firewall | Port internal, 10.20.10.1                                    | Port DMZ, 192.168.10.1                                                       |
| Devices         | Office servers, PCs, phones, printers, staff Wi-Fi           | SCADA01, HIST01, HMI-1, HMI-2, ENG01, RADIO-M, PRN3, OIT-PP2, 16 controllers |

##### Dates

| **When**                         | **What**                                                                                            | **Who**            |
|----------------------------------|-----------------------------------------------------------------------------------------------------|--------------------|
| Thu April 9, 17:15 to 20:00      | Read, check parts, build MIRROR01, set up the shop switch                                           | Arjun, Bryan       |
| Fri April 10, 08:00 to 19:00     | Mirror software. After 16:45, firewall names and logins; after 17:15, feeds from SCADA01 and HIST01 | Arjun, Bryan, Tuan |
| **Sat April 11, 07:00 to 18:00** | **Cutover. Decision at 14:30**                                                                      | Arjun, Bryan       |
| Sun April 12, 08:00 to 12:00     | Panel at Pump Plant 2. Time in reserve                                                              | Bryan, Arjun       |
| Mon April 13, 07:00              | Tablets to the riders. Arjun is away                                                                | Bryan              |
| Tue April 14, 08:15 to 13:00     | Clock check, callout on, written confirmation                                                       | Arjun, Bryan       |
| Wed April 15, 06:00              | Water in                                                                                            |                    |

##### Four rules

- Never download a program to a controller. It stops the site and ends the warranty.

- Never join the two networks with a cable, a desk switch or a laptop on both. From 06:00 on April 15 the resolution forbids it.

- Do not run the separation test (W10) once water is in. Unexpected connections stopped three controllers on March 19.

- If SCADA01 loses all sites and it is not back in five minutes, stop and look at cables and Gi1/0/6 and Gi1/0/7 before going on.

##### Thursday, April 9, evening

Payroll finishes at 17:00. Nothing in this part touches a working system.

[TABLE]

##### Friday, April 10

The gate stroke test needs the control screens from 07:00 to 17:00. The payroll bank file goes out by 14:00. Until 16:45, work only on MIRROR01.

[TABLE]

##### Saturday, April 11: cutover

Office closed, canal dry, gates on manual, control screens not needed. Both on from 07:00 to 18:00. Telephones, internet and shared drives will be off from about 07:55 to 11:15.

[TABLE]

###### Table 1. Clock check, all 16 controllers (step 31)

| **Controller** | **Seen** | **Controller** | **Seen** | **Controller** | **Seen** | **Controller** | **Seen** |
|----------------|----------|----------------|----------|----------------|----------|----------------|----------|
| .201 HG-01     | ☐        | .205 CK-05     | ☐        | .209 CK-09     | ☐        | .213 MS-13     | ☐        |
| .202 CK-02     | ☐        | .206 CK-06     | ☐        | .210 LH-10     | ☐        | .214 PP-14     | ☐        |
| .203 CK-03     | ☐        | .207 CK-07     | ☐        | .211 LH-11     | ☐        | .215 PP-15     | ☐        |
| .204 CK-04     | ☐        | .208 CK-08     | ☐        | .212 LH-12     | ☐        | .216 PP-16     | ☐        |

###### Table 2. Decision at 14:30 (step 34)

|     | **Must be true**                                                          | **If this fails and cannot be mended by 15:30**                                                              | **Met** |
|-----|---------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|---------|
| 1   | All 16 sites answer on HMI-1 and HMI-2                                    | **Go back**                                                                                                  | ☐       |
| 2   | An operator can sign in and give a command on HMI-1 (canal dry, one gate) | **Go back**                                                                                                  | ☐       |
| 3   | An outside telephone call works in and out                                | **Go back**                                                                                                  | ☐       |
| 4   | ACCT01 opens from an office PC and the test punch is in it                | **Go back**                                                                                                  | ☐       |
| 5   | The separation test shows 0 from the office and guest Wi-Fi               | Do not go back. Unplug the firewall’s DMZ cable, correct the rules against the workbook, plug in, test again | ☐       |
| 6   | HIST01 is recording                                                       | Mend by Monday 08:00; the pump test needs trends                                                             | ☐       |
| 7   | All 16 controllers have had an answer from the clock                      | Mend by Tuesday 07:30, when the 72 hours run out                                                             | ☐       |
| 8   | The callout test reached Bryan’s mobile                                   | Mend by Tuesday 12:00. If still not working, ask Tuan for a person in dispatch each night                    | ☐       |
| 9   | Live values at https://MIRROR01                                           | Mend by Monday 07:30. Until then Leticia works at HMI-1 with her own view-only account                       | ☐       |
| 10  | HIST01 reaches 198.51.100.40                                              | Mend by Thursday 06:15. If not, send the report by hand                                                      | ☐       |

###### Table 3. Office PCs (step 35)

| **PC**      | **Done** | **PC**       | **Done** | **PC**     | **Done** | **PC**    | **Done** |
|-------------|----------|--------------|----------|------------|----------|-----------|----------|
| PC-EDANIELS | ☐        | PC-KJOHNSTON | ☐        | PC-SHOP2   | ☐        | PC-BOARD  | ☐        |
| PC-VGRAY    | ☐        | PC-DGONZALES | ☐        | PC-ASSESS1 | ☐        | PC-FIELD1 | ☐        |
| PC-ADIXON   | ☐        | PC-FRONT1    | ☐        | PC-ASSESS2 | ☐        |           |          |
| PC-LSTEWART | ☐        | PC-FRONT2    | ☐        | PC-ENGR1   | ☐        |           |          |
| PC-TWILLIS  | ☐        | PC-SHOP1     | ☐        | PC-ENGR2   | ☐        |           |          |

##### Sunday, April 12 to Saturday, April 18

No changes to the firewall or switches after 17:00 on Tuesday unless something is broken.

[TABLE]

##### Later

[TABLE]

#### Going back

Only on Saturday, on the decision in step 34, or at once if the canal side cannot be made to work. Allow two hours. Begin by 15:30. After Saturday, mend what is wrong; do not go back.

| **Step** | **After** | **Who** | **Do this**                                                                                                                                                              | **You should see**                       | **Done** |
|----------|-----------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|----------|
| **G1**   | 0:00      | Arjun   | Set PC-ADIXON to both addresses again (step 13).                                                                                                                         | It reaches 10.20.10.1.                   | ☐        |
| **G2**   | 0:05      | Bryan   | Dispatch: HMI-1 and PRN3 back on the desk switch at D-1. Shop: old desk switch back on S-1 with all six devices. Unplug SW-SHOP.                                         | As in the photographs.                   | ☐        |
| **G3**   | 0:10      | Arjun   | SW-CORE: 02_SW-CORE part F. Answer “no” to saving. Wait for the restart.                                                                                                 | Gi1/0/6 and Gi1/0/7 are in VLAN 1.       | ☐        |
| **G4**   | 0:20      | Arjun   | VMHOST01: HIST01 to the office virtual switch (W12).                                                                                                                     | HIST01 and DC01 show the same switch.    | ☐        |
| **G5**   | 0:25      | Arjun   | Firewall: 01_FGT-EDGE part F. Restore the saved file, then close rule 7 and the old owyhee login.                                                                        | Firewall at 192.168.10.1. Rule 7 is off. | ☐        |
| **G6**   | 0:35      | Arjun   | DC01: W12. Old address, old DHCP scope on, new scope off.                                                                                                                | dcdiag passes.                           | ☐        |
| **G7**   | 0:50      | Arjun   | PBX01, NAS01, FS01, ACCT01, GIS01, MIRROR01, VMHOST01, AP1 and AP2: old addresses, gateway 192.168.10.1, DNS 192.168.10.10. PBX01: old local network and set-up address. | Each server signs in to the domain.      | ☐        |
| **G8**   | 1:10      | Bryan   | SCADA01, HIST01, HMI-1, HMI-2, ENG01: DNS back to 192.168.10.10. SCADA01 Callout page: 192.168.10.60. Leave the remote program stopped.                                  | 16 sites on HMI-1.                       | ☐        |
| **G9**   | 1:20      | Arjun   | Restart the office ports (02_SW-CORE part D). TCLK1 server 192.168.10.12. PRN1 and PRN2 scan folder \\192.168.10.11\scans. ACCT01’s job and the gauge script as before.  | Phones, a PC, a scan and a punch work.   | ☐        |
| **G10**  | 1:50      | Both    | Compare the 16 sites with the picture from step 11. Telephone Ms. Daniels.                                                                                               | No differences.                          | ☐        |

If the cause is known and can be put right, try again on Sunday between 07:00 and 12:00. If not, Ms. Daniels must be told at once that the resolution will not be met by April 15.

#### If something fails later

| **What you see**                         | **What it means**                                                                                                               | **What to do**                                                                                                                                |
|------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| All sites lost on HMI-1                  | Each controller goes on holding its own level. The firewall is not in this path                                                 | Bryan: SCADA01 and RADIO-M powered, lights on Gi1/0/6 and Gi1/0/7. Then telephone Arjun                                                       |
| The firewall is dead                     | HMI-1 and HMI-2 still work; sign in with an account used there before. **Callout, riders, mirror and office internet are down** | Put a person in dispatch day and night until it is back. Clocks hold for 72 hours. Arjun: restart, then reload FGT-EDGE_after-cutover.conf    |
| DC01 is down                             | As above for sign-in and clocks. Office names and addresses fail                                                                | Arjun: start DC01 on VMHOST01                                                                                                                 |
| CLOCK FAULT at a site                    | It has had no clock for 72 hours and holds its last gate position                                                               | Arjun: rule 112 and the time service on DC01. Bryan: clear the fault at the panel once the clock is back. Set the laterals by hand until then |
| The mirror stops                         | Only the office view is affected                                                                                                | Restart MIRROR01, then the publishing service on SCADA01. Leticia works at HMI-1 meanwhile                                                    |
| A rider cannot connect                   | Usually staff Wi-Fi, or the wrong code                                                                                          | Wi-Fi off, try again. Then use the relief tablet with its own rider, or ask HMI-1 to set the gate                                             |
| A PC or phone does not work              | It still has its old address                                                                                                    | Turn it off and on. Then part W9 for printing                                                                                                 |
| Something new is stopped by the firewall | A use nobody listed                                                                                                             | Read the log for rule 103 or 119. Do not open anything into the canal side. From the canal side out, ask Ms. Daniels first                    |

#### Contractor access

For Bryan, or Arjun if Bryan cannot be reached. One job at a time. The contractor must not set gates or pumps; section 3 leaves that to the watermaster, the technician and the riders. Stay on the telephone during the work.

Open the firewall page at https://10.20.10.1:8443 from SPARE-LT1. Away from the office, connect FortiClient first with canal-bgreen and a code.

|     | **Turn on**                                                                                                | **Turn off, as soon as the job is done**                     |
|-----|------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| 1   | User & Authentication \> User Definition \> owyhee-support. Set a new password. Set the account to Enabled | User Definition \> owyhee-support. Set to Disabled           |
| 2   | Policy & Objects \> Schedules \> OWYHEE-JOB. Start now; end no more than four hours from now               | Schedules \> OWYHEE-JOB. Set the end to a past date          |
| 3   | Give Owyhee the password by telephone. They add their own code                                             | Write the date, times, person and reason in the controls log |

If you forget, the schedule cuts the session off at the time you set. Owyhee then uses Remote Desktop to SCADA01 (192.168.10.20) or ENG01 (192.168.10.24) and can reach nothing else.

##### Notice to Owyhee Telemetry (step 6, from Bryan)

Nathan,

The Board’s resolution does not allow standing outside access, so the support program on SCADA01, the owyhee VPN login and Remote Desktop to ENG01 end on Saturday, April 11 at 07:00.

When we need you, we will telephone, turn on a new login for the job and give you the password. You will also need a six-digit code. An e-mail this evening will set it up on your telephone; please activate it within three days. Please count the two hours from the time the login is on.

We are not changing any controller address or program. SCADA01 and HIST01 stay in the office domain for now. Please send dates in November for moving them out, and the cost of anything the service agreement does not cover.

Bryan Green

##### Notice to staff (step 7)

Please save your work and shut down your PC when you leave on Friday, April 10. Telephones, internet and shared drives will be off at times on Saturday.

On Monday, if a PC or telephone does not work, turn it off and on once. If that does not help, call Arjun.

To see the canal screens, open **https://MIRROR01**. They are for viewing only. Gates are set by Tuan, Bryan and the riders.

#### Record of completion

To Emily Daniels, General Manager, by 13:00 on Tuesday, April 14, 2026. Resolution 2026-07.

| **Section** | **Requirement**                                                                                          | **How it was checked**                                                                           | **Met? Date and initials**  |
|-------------|----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|-----------------------------|
| 1           | No office or guest device can open a connection to the canal side                                        | Separation test, step 32: 0 connections got through. Dialing 480 does not reach SCADA01, step 28 |                             |
| 2           | Information goes out from the canal side only, to the machines that need it                              | Rules 111 to 119 match the workbook, step 19                                                     | In part. See the memorandum |
| 3           | Gates away from the operator stations: own login and second proof for watermaster, technician and riders | Eight logins tried with a code, steps 9, 37 and 44. Shared login gone                            |                             |
| 4           | Contractor access only when turned on for a job                                                          | Tried on and off, step 38. Standing program stopped, step 27                                     |                             |
| 5           | No other internet connection but the daily report                                                        | Steps 32 and 33                                                                                  |                             |
| 6           | Report of what remains                                                                                   | The memorandum at the front, and anything below                                                  |                             |
| 7           | Spending                                                                                                 | No purchase made                                                                                 |                             |

**Ready for water**

| **Check**                                                         | **Result** | **Date and initials** |
|-------------------------------------------------------------------|------------|-----------------------|
| No CLOCK FAULT at any of 16 sites (step 45)                       |            |                       |
| Callout on, test call received (step 46)                          |            |                       |
| Panel at Pump Plant 2 has its address from the firewall (step 41) |            |                       |
| Settings of the firewall and both switches saved (step 39)        |            |                       |

Anything that did not pass, why, and the date it will be closed:

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Arjun Dixon \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

Bryan Green \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date \_\_\_\_\_\_\_\_\_\_\_\_

## BBID\_Separation\_Workbook.xlsx

[Open the file](output/BBID_Separation_Workbook.xlsx) · Excel workbook, 36 KB

**Sheet: Summary**

| Separation of the canal control network |   |   |
|---|---|---|
| Barber Bench Irrigation District. Resolution 2026-07. Cutover Saturday, April 11, 2026, 07:00 to 18:00 |   |   |
|   | Office | Canal control |
| Network | 10.20.10.0/24 (new) | 192.168.10.0/24 (as today) |
| VLAN | 1 | 30 |
| Firewall port and address | internal, 10.20.10.1 | DMZ, 192.168.10.1 |
| Gives out addresses | DC01 | Firewall, to PRN3 and OIT-PP2 only |
| Devices | 48 | 24 |
| May open a connection to the other side? | No. Rule 103 stops it. | Yes, to six named office servers: DC01, PBX01, MIRROR01, ACCT01, GIS01, NAS01 |
| Internet | As today | Daily report to 198.51.100.40 only |
| Sheets |   |   |
| Devices | Network and address of every device after the change |   |
| Firewall rules | In order, each with its reason; what is removed; VPN people and tokens |   |
| Connections | What becomes of each connection between the two sides |   |
| Switch ports | SW-CORE, SW-SHOP and the firewall, before and after |   |
| Cabling | Cables to move |   |
| Device settings | Every setting to change, with the old and new value |   |
| Open items | Section 6 items, choices and assumptions |   |

**Sheet: Devices**

| Every device after the change |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Green = canal control (192.168.10.0/24, VLAN 30, addresses unchanged). Blue = office (10.20.10.0/24, VLAN 1; the last number of every fixed address stays the same). Yellow = serves both. |   |   |   |   |   |   |   |   |   |
| Device | Type | Location | Network after | VLAN | Address now | Address after | Address set by | Connected to (after) | Change to be made |
| FGT-EDGE | Firewall | Server closet | Both, and guest | 1, 30, 50 | 192.168.10.1 | Office 10.20.10.1<br>Canal 192.168.10.1<br>Guest 192.168.50.1 | Typed in | internal1 to SW-CORE Gi1/0/1<br>DMZ to SW-CORE Gi1/0/31 | Canal side on the DMZ port. New rules, VPN groups and tokens |
| SW-CORE | Switch | Server closet | Office | 1 | 192.168.10.2 | 10.20.10.2 | Typed in | — | New management address. Canal ports in VLAN 30 |
| DC01 | Server (VM) | VMHOST01 | Office | 1 | 192.168.10.10 | 10.20.10.10 | Typed in | VMHOST01, SW-CORE Gi1/0/2 | New address. Names and DHCP renewed (W4) |
| FS01 | Server (VM) | VMHOST01 | Office | 1 | 192.168.10.11 | 10.20.10.11 | Typed in | VMHOST01, SW-CORE Gi1/0/2 | New address (W5) |
| ACCT01 | Server (VM) | VMHOST01 | Office | 1 | 192.168.10.12 | 10.20.10.12 | Typed in | VMHOST01, SW-CORE Gi1/0/2 | New address. 01:30 job reads its own CanalData database |
| GIS01 | Server (VM) | VMHOST01 | Office | 1 | 192.168.10.13 | 10.20.10.13 | Typed in | VMHOST01, SW-CORE Gi1/0/2 | New address. Gauge script reads a file from HIST01, not the controllers |
| WSUS01 | Server (VM) | — | Retired October 2024 | — | 192.168.10.16 | None | — | — | None. Address left unused |
| NAS01 | Storage | Server closet | Office | 1 | 192.168.10.14 | 10.20.10.14 | Typed in | SW-CORE Gi1/0/4 | New address. Stops collecting from SCADA01 and HIST01 |
| VMHOST01 | Server | Server closet | Office | 1 | 192.168.10.15 | 10.20.10.15 | Typed in | SW-CORE Gi1/0/2 | New address. Second network port in use for HIST01 only |
| SCADA01 | Server | Server closet | Canal control | 30 | 192.168.10.20 | 192.168.10.20 | Typed in | SW-CORE Gi1/0/6 | DNS 10.20.10.10. Phone system address. Mirror feed. Standing remote program stopped |
| HIST01 | Server (VM) | VMHOST01 | Canal control | 30 | 192.168.10.21 | 192.168.10.21 | Typed in | VMHOST01 second port, SW-CORE Gi1/0/32 | DNS 10.20.10.10. Exports turned on. Moves to second port of VMHOST01 |
| HMI-1 | Workstation | Dispatch | Canal control | 30 | 192.168.10.22 | 192.168.10.22 | Typed in | SW-CORE Gi1/0/33 (jack D-2) | DNS, and gateway if missing. Own jack. Screen goes to Tuan’s desk |
| HMI-2 | Workstation | Shop | Canal control | 30 | 192.168.10.23 | 192.168.10.23 | Typed in | SW-SHOP Gi0/1 | DNS, and gateway if missing |
| ENG01 | Laptop | Shop (dock) | Canal control | 30 | 192.168.10.24 and 192.168.10.118 on Wi-Fi | 192.168.10.24 | Typed in | SW-SHOP Gi0/2 (dock) | DNS. Wi-Fi off. No e-mail or web |
| PRN1 | Printer | Front office | Office | 1 | 192.168.10.50 | 10.20.10.50 | DC01 DHCP, reserved | SW-CORE Gi1/0/17 (jack F-5) | Scan folder to \\\\10.20.10.11\\scans |
| PRN2 | Printer | Boardroom | Office | 1 | 192.168.10.51 | 10.20.10.51 | DC01 DHCP, reserved | SW-CORE Gi1/0/19 (jack B-2) | Scan folder to \\\\10.20.10.11\\scans |
| PRN3 | Printer | Dispatch | Canal control | 30 | 192.168.10.52 | 192.168.10.52 | Firewall DHCP, reserved | SW-CORE Gi1/0/34 (jack D-3) | Moves to its own jack. No setting changes |
| PRN4 | Printer | Shop | Office | 1 | 192.168.10.53 | 10.20.10.53 | DC01 DHCP, reserved | SW-SHOP Gi0/5 | Restart only |
| TCLK1 | Time clock | Back hall | Office | 1 | 192.168.10.55 | 10.20.10.55 | DC01 DHCP, reserved | SW-CORE Gi1/0/24 (jack H-1) | Server to 10.20.10.12 on front panel |
| AP1 | Wi-Fi | Front office ceiling | Office | 1 (and 50) | 192.168.10.56 | 10.20.10.56 | Typed in | SW-CORE Gi1/0/8 (jack C-1) | New address, in UniFi console |
| AP2 | Wi-Fi | Back hall ceiling | Office | 1 (and 50) | 192.168.10.57 | 10.20.10.57 | Typed in | SW-CORE Gi1/0/9 (jack C-2) | New address, in UniFi console |
| PBX01 | Phone system | Server closet | Office | 1 | 192.168.10.60 | 10.20.10.60 | Typed in | SW-CORE Gi1/0/5 | New address. Local network and phone set-up address. Extension 480 cannot be rung |
| RADIO-M | Radio | Server closet / roof mast | Canal control | 30 | 192.168.10.254 | 192.168.10.254 | Typed in | SW-CORE Gi1/0/7 | None |
| OIT-PP2 | Operator panel | Pump Plant 2 | Canal control | 30 | 192.168.10.131 | 192.168.10.131 | Firewall DHCP, reserved | Pump Plant 2 site switch, by radio | None. Turn off and on once, Sunday April 12 |
| PC-EDANIELS | PC | GM office | Office | 1 | 192.168.10.117 | 10.20.10.117 or next free | DC01 DHCP | SW-CORE Gi1/0/10 (jack G-1) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-VGRAY | PC | Finance | Office | 1 | 192.168.10.127 | 10.20.10.127 or next free | DC01 DHCP | SW-CORE Gi1/0/11 (jack F-7) | Printer ports (W9). Delivery workbook reads ACCT01 |
| PC-ADIXON | PC | IT room | Office | 1 | 192.168.10.114 | 10.20.10.114 | DC01 DHCP, reserved | SW-CORE Gi1/0/12 (jack T-1) | Printer ports (W9) |
| PC-LSTEWART | PC | Front office | Office | 1 | 192.168.10.122 | 10.20.10.122 or next free | DC01 DHCP | SW-CORE Gi1/0/13 (jack F-1) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-TWILLIS | PC | Dispatch | Office | 1 | 192.168.10.101 | 10.20.10.101 or next free | DC01 DHCP | SW-CORE Gi1/0/14 (jack D-1) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-KJOHNSTON | PC | Front office | Office | 1 | 192.168.10.106 | 10.20.10.106 or next free | DC01 DHCP | SW-CORE Gi1/0/16 (jack F-3) | Printer ports (W9) |
| PC-DGONZALES | PC | Riders room | Office | 1 | 192.168.10.109 | 10.20.10.109 or next free | DC01 DHCP | SW-CORE Gi1/0/18 (jack R-1) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-FRONT1 | PC | Front counter | Office | 1 | 192.168.10.123 | 10.20.10.123 or next free | DC01 DHCP | SW-CORE Gi1/0/20 (jack F-9) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-FRONT2 | PC | Front counter | Office | 1 | 192.168.10.120 | 10.20.10.120 or next free | DC01 DHCP | SW-CORE Gi1/0/21 (jack F-10) | Printer ports (W9). Canal screens at https://MIRROR01 |
| PC-SHOP1 | PC | Shop | Office | 1 | 192.168.10.130 | 10.20.10.130 or next free | DC01 DHCP | SW-SHOP Gi0/3 | Printer ports (W9) |
| PC-SHOP2 | PC | Shop | Office | 1 | 192.168.10.126 | 10.20.10.126 or next free | DC01 DHCP | SW-SHOP Gi0/4 | Printer ports (W9) |
| PC-ASSESS1 | PC | Records | Office | 1 | 192.168.10.102 | 10.20.10.102 or next free | DC01 DHCP | SW-CORE Gi1/0/25 (jack F-11) | Printer ports (W9) |
| PC-ASSESS2 | PC | Records | Office | 1 | 192.168.10.113 | 10.20.10.113 or next free | DC01 DHCP | SW-CORE Gi1/0/26 (jack F-12) | Printer ports (W9) |
| PC-ENGR1 | PC | Engineering | Office | 1 | 192.168.10.125 | 10.20.10.125 or next free | DC01 DHCP | SW-CORE Gi1/0/27 (jack E-1) | Printer ports (W9) |
| PC-ENGR2 | PC | Engineering | Office | 1 | 192.168.10.115 | 10.20.10.115 or next free | DC01 DHCP | SW-CORE Gi1/0/28 (jack E-2) | Printer ports (W9) |
| PC-BOARD | PC | Boardroom | Office | 1 | 192.168.10.105 | 10.20.10.105 or next free | DC01 DHCP | SW-CORE Gi1/0/29 (jack B-1) | Printer ports (W9) |
| PC-FIELD1 | PC | Riders room | Office | 1 | 192.168.10.111 | 10.20.10.111 or next free | DC01 DHCP | SW-CORE Gi1/0/30 (jack R-2) | Printer ports (W9) |
| PHONE-401 | Phone | GM office | Office | 1 | 192.168.10.140 | 10.20.10.140 or next free | DC01 DHCP | SW-CORE Gi1/0/10 (jack G-1) | Restart only |
| PHONE-402 | Phone | Finance | Office | 1 | 192.168.10.141 | 10.20.10.141 or next free | DC01 DHCP | SW-CORE Gi1/0/11 (jack F-7) | Restart only |
| PHONE-403 | Phone | IT room | Office | 1 | 192.168.10.142 | 10.20.10.142 or next free | DC01 DHCP | SW-CORE Gi1/0/12 (jack T-1) | Restart only |
| PHONE-404 | Phone | Front office | Office | 1 | 192.168.10.143 | 10.20.10.143 or next free | DC01 DHCP | SW-CORE Gi1/0/13 (jack F-1) | Restart only |
| PHONE-405 | Phone | Dispatch | Office | 1 | 192.168.10.144 | 10.20.10.144 or next free | DC01 DHCP | SW-CORE Gi1/0/14 (jack D-1) | Restart only |
| PHONE-406 | Phone | Front office | Office | 1 | 192.168.10.145 | 10.20.10.145 or next free | DC01 DHCP | SW-CORE Gi1/0/16 (jack F-3) | Restart only |
| PHONE-407 | Phone | Riders room | Office | 1 | 192.168.10.146 | 10.20.10.146 or next free | DC01 DHCP | SW-CORE Gi1/0/18 (jack R-1) | Restart only |
| PHONE-408 | Phone | Front counter | Office | 1 | 192.168.10.147 | 10.20.10.147 or next free | DC01 DHCP | SW-CORE Gi1/0/20 (jack F-9) | Restart only |
| PHONE-409 | Phone | Front counter | Office | 1 | 192.168.10.148 | 10.20.10.148 or next free | DC01 DHCP | SW-CORE Gi1/0/21 (jack F-10) | Restart only |
| PHONE-410 | Phone | Shop | Office | 1 | 192.168.10.149 | 10.20.10.149 or next free | DC01 DHCP | SW-SHOP Gi0/6 | Restart only |
| PHONE-411 | Phone | Records | Office | 1 | 192.168.10.150 | 10.20.10.150 or next free | DC01 DHCP | SW-CORE Gi1/0/25 (jack F-11) | Restart only |
| PHONE-412 | Phone | Records | Office | 1 | 192.168.10.151 | 10.20.10.151 or next free | DC01 DHCP | SW-CORE Gi1/0/26 (jack F-12) | Restart only |
| PHONE-413 | Phone | Engineering | Office | 1 | 192.168.10.152 | 10.20.10.152 or next free | DC01 DHCP | SW-CORE Gi1/0/27 (jack E-1) | Restart only |
| PHONE-414 | Phone | Engineering | Office | 1 | 192.168.10.153 | 10.20.10.153 or next free | DC01 DHCP | SW-CORE Gi1/0/28 (jack E-2) | Restart only |
| PHONE-415 | Phone | Riders room | Office | 1 | 192.168.10.154 | 10.20.10.154 or next free | DC01 DHCP | SW-CORE Gi1/0/30 (jack R-2) | Restart only |
| RIDER-TAB-1 | Tablet | Riders room | Outside (cellular) | — | 192.168.10.170 on staff Wi-Fi | 10.212.135.1 to .14 while on the VPN | Firewall VPN | Cellular | Staff Wi-Fi forgotten. Login canal-dgonzales and code |

… (28 more rows in the original file)

**Sheet: Firewall rules**

| Firewall rules on FGT-EDGE, in order |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The firewall reads from the top and stops at the first match. Replies to an allowed connection return on their own. “Resolution” is the section of Resolution 2026-07 served. Yellow = new, red = stops traffic, white = kept. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Order | Rule ID | Name | From | To | Source | Destination | Service | Action | Address hidden (NAT) | Schedule | Status | Reason | Resolution |
| 1 | 101 | Canal-VPN-to-SCADA01 | VPN | CANAL | SSLVPN\_CANAL: 10.212.135.1–.14<br>Group VPN-Canal | SCADA01: 192.168.10.20 | TCP 443 | ALLOW | No | always | New | Riders, the watermaster and the technician set gates from away. Each has an own login and a six-digit code. They reach the SCADA01 screens and nothing else. | 3 |
| 2 | 102 | Contractor-to-Canal | VPN | CANAL | SSLVPN\_CONTRACTOR: 10.212.136.1–.2<br>Group VPN-Contractor | SCADA01: 192.168.10.20<br>ENG01: 192.168.10.24 | TCP 3389 | ALLOW | No | OWYHEE-JOB | New | Owyhee Telemetry, for one job. Passes only between the start and end times that a District employee enters, and only while the login is switched on. | 4 |
| 3 | 103 | Deny-all-into-Canal | OFFICE, GUEST, INTERNET | CANAL | Any | Any | All | DENY | No | always | New | Stops every office computer, telephone, printer, guest device and the internet from opening anything on the canal side. It stands above all other rules so that a later rule cannot undo it. VPN users outside rules 101 and 102 are stopped by the last line. | 1 |
| 4 | 111 | Canal-Sign-in-to-DC01 | CANAL | OFFICE | CANAL\_DOMAIN\_MEMBERS: SCADA01, HIST01, HMI-1, HMI-2, ENG01 (192.168.10.20–.24) | DC01: 10.20.10.10 | TCP 53, 88, 135, 389, 445, 464, 636, 3268, 49152–65535; UDP 53, 88, 123, 389, 464 | ALLOW | No | always | New | Windows sign-in on the five canal computers still depends on DC01. The canal side opens it. Closes in November. See “Open items”. | 2, 6 |
| 5 | 112 | Controller-Clock | CANAL | OFFICE | CANAL\_CONTROLLERS: 192.168.10.201–.216 | VIP-CANAL-CLOCK: 192.168.10.10, passed on to DC01 10.20.10.10 | UDP 123 | ALLOW | No | always | New | The clock address is fixed in the controller programs at 192.168.10.10. The firewall answers there. Works for the seven controllers with no gateway too. Without a clock for 72 hours, CK-03, CK-05, CK-08 and LH-12 leave timed rotation. | 2, 6 |
| 6 | 113 | Callout-to-PBX01 | CANAL | OFFICE | SCADA01: 192.168.10.20 | PBX01: 10.20.10.60 | UDP 5060, 10000–10200 | ALLOW | No | always | New | High-water and pump alarms by telephone. The only alarm path after hours. Off for the winter, so it does not show in the recorded traffic. | 2 |
| 7 | 114 | SCADA01-to-Mirror | CANAL | OFFICE | SCADA01: 192.168.10.20 | MIRROR01: 10.20.10.17 | TCP 8090 | ALLOW | No | always | New | Sends current values to the view-only screens every 30 seconds, for Leticia, Emily, Delia, Tuan and the front counter. | 2 |
| 8 | 115 | HIST01-to-ACCT01 | CANAL | OFFICE | HIST01: 192.168.10.21 | ACCT01: 10.20.10.12 | TCP 1433 | ALLOW | No | always | New | HIST01 sends delivery volumes. Replaces the 01:30 collection by ACCT01 and Victoria’s direct reading. | 2 |
| 9 | 116 | HIST01-to-GIS01 | CANAL | OFFICE | HIST01: 192.168.10.21 | GIS01: 10.20.10.13 | TCP 445 | ALLOW | No | always | New | HIST01 writes three gauges to a file. Replaces the script that read the controllers directly every 15 minutes. | 2 |
| 10 | 117 | Canal-Backup-to-NAS01 | CANAL | OFFICE | SCADA01: 192.168.10.20<br>HIST01: 192.168.10.21 | NAS01: 10.20.10.14 | TCP 445 | ALLOW | No | always | New | SCADA01 and HIST01 send their own monthly backup. Replaces the collection by NAS01. | 2 |
| 11 | 118 | HIST01-Daily-Report | CANAL | INTERNET | HIST01: 192.168.10.21 | WAE\_SFTP: 198.51.100.40 | TCP 22 | ALLOW | Yes | always | New | Daily report at 06:15, April 15 to October 15. The only internet connection of the canal side. | 5 |
| 12 | 119 | Deny-all-from-Canal | CANAL | OFFICE, GUEST, INTERNET | Any | Any | All | DENY | No | always | New | Stops everything else leaving the canal side: web, e-mail, the standing remote support program, software updates. | 2, 5 |
| 13 | 1 | LAN-to-WAN | OFFICE | INTERNET | OFFICE\_NET: 10.20.10.0/24 | Any | All | ALLOW | Yes | always | Kept; source narrowed | Office internet, as today. Web and virus filters unchanged. | — |
| 14 | 2 | Guest-to-WAN | GUEST | INTERNET | Guest\_WiFi: 192.168.50.0/24 | Any | All | ALLOW | Yes | always | Kept | Guest internet, as today. | — |
| 15 | 5 | Guest-to-Boardroom-Print | GUEST | OFFICE | Guest\_WiFi: 192.168.50.0/24 | PRN2-Boardroom: 10.20.10.51 | TCP 9100 | ALLOW | No | always | Kept; new address | Visitors print in the boardroom. Office printer only. | — |
| 16 | 3 | SSLVPN-to-LAN | VPN | OFFICE | SSLVPN\_TUNNEL\_ADDR1: 10.212.134.200–.210<br>Group VPN-Office | OFFICE\_NET: 10.20.10.0/24 | All | ALLOW | No | always | Kept; riders and Owyhee taken out | Office staff from home. Reaches the office only. Canal screens through MIRROR01. | 1 |
| 17 | 120 | BGreen-VPN-to-Firewall-page | VPN | OFFICE | SSLVPN\_CANAL: 10.212.135.1–.14<br>User canal-bgreen | FGT\_OFFICE\_IP: 10.20.10.1 | TCP 8443 | ALLOW | No | always | New | Lets Bryan turn contractor access on or off when he is away. No other canal VPN user. | 4 |
| 18 | — | Implicit deny | Any | Any | Any | Any | All | DENY | No | always | Built in; now logged | Anything not listed above. | 1, 2, 5 |
| Rule and settings removed |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Removed | 7 | Ext-RDP-ENG01 | INTERNET | OFFICE | Any | ENG01 (port 33890) | TCP 3389 | — | — | — | Removed | Remote Desktop open to the whole internet, left from the August 2025 panel job. Used three times in March from 198.51.100.77. | 1, 4, 5 |
| Removed | — | VIP-ENG01-RDP | INTERNET | OFFICE | 203.0.113.18 port 33890 | 192.168.10.24 port 3389 | TCP 3389 | — | — | — | Removed | The address mapping used by rule 7. | 1, 4, 5 |
| Removed | — | Logins ditchrider, owyhee | VPN | — | — | — | — | — | — | — | Removed | Shared logins with a password only. Replaced by nine separate logins with codes. | 3, 4 |
| Removed | — | Route 192.168.20.0/24 | OFFICE | CANAL | — | — | — | — | — | — | Removed | Office path to the radio units. SCADA01 and ENG01 have their own. | 1 |
| VPN people and tokens |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. |   | Login | Group |   | Person | Token | Where the code appears |   |   |   |   |   |   |
| 1 |   | canal-twillis | VPN-Canal |   | Tuan Willis | FTKMOBE2ED829AF4 | His phone |   |   |   |   |   |   |
| 2 |   | canal-bgreen | VPN-Canal |   | Bryan Green | FTKMOB8D9D59CE6C | His phone |   |   |   |   |   |   |
| 3 |   | canal-dgonzales | VPN-Canal |   | Delia Gonzales, ride 1 | FTKMOBA6B0B9658D | RIDER-TAB-1 |   |   |   |   |   |   |
| 4 |   | canal-emp0417 | VPN-Canal |   | Employee 0417, ride 2 | FTKMOB7DBC036095 | RIDER-TAB-2 |   |   |   |   |   |   |
| 5 |   | canal-emp0388 | VPN-Canal |   | Employee 0388, ride 3 | FTKMOBE68DE96039 | RIDER-TAB-3 |   |   |   |   |   |   |
| 6 |   | canal-emp0452 | VPN-Canal |   | Employee 0452, ride 4 | FTKMOB211D9B963C | RIDER-TAB-4 |   |   |   |   |   |   |
| 7 |   | canal-emp0460 | VPN-Canal |   | Employee 0460, ride 5 | FTKMOBC58EA44ECD | RIDER-TAB-5 |   |   |   |   |   |   |
| 8 |   | canal-emp0431 | VPN-Canal |   | Employee 0431, relief | FTKMOB5B868EC5FF | RIDER-TAB-6 |   |   |   |   |   |   |
| 9 |   | owyhee-support | VPN-Contractor |   | Owyhee Telemetry (N. Snyder) | FTKMOB527E03AF2A | His phone. Login off except during a job |   |   |   |   |   |   |
| 10 |   | Spare |   |   | Not assigned | FTKMOB080AD8541C |   |   |   |   |   |   |   |

**Sheet: Connections**

| What becomes of each connection |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Evidence is from the recorded traffic, March 9 to April 5, 2026 (28 days). Yellow lines were out of season or idle in those weeks and are taken from the papers. |   |   |   |   |   |   |   |
| Group | No. | What it is for | Today | Outcome | After the change | Rule ID | Runbook |
| Crossing today | 1 | Live canal screens for Leticia, Emily, Delia and the front counter | Office PCs to SCADA01, TCP 443. 630 connections on 19 of 28 days | REPLACED | Office browsers open https://MIRROR01. SCADA01 sends it current values every 30 seconds. No commands can be given from it. | 114 | Step 5, Step 10, Step 29 |
| Crossing today | 2 | Tuan sets gates from his desk PC | PC-TWILLIS to SCADA01, TCP 443. 260 connections on 20 of 28 days | REPLACED | HMI-1’s screen and keyboard move to his desk and he operates from there. The canal map stays on his PC. His PC can view through MIRROR01. | none | Step 16 |
| Crossing today | 3 | Delivery volumes to Assessments, nightly | ACCT01 to HIST01, TCP 1433 at 01:30. 28 connections on 28 of 28 days | TURNED AROUND | HIST01 sends daily totals to database CanalData on ACCT01 at 00:30. The 01:30 job reads them there. | 115 | Step 10, Step 29 |
| Crossing today | 4 | Victoria’s monthly delivery workbook | PC-VGRAY to HIST01, TCP 1433. 7 connections on 2 of 28 days | REPLACED | The workbook reads CanalData on ACCT01. Needed by May 1. | 115 | Step 53 |
| Crossing today | 5 | Gauges for the public flow map | GIS01 to HG-01, CK-09 and MS-13, TCP 502. 8,064 connections on 28 of 28 days | TURNED AROUND | HIST01 writes the three gauges to a file on GIS01 every 15 minutes. GIS01 no longer touches a controller. The upload to the website is unchanged. | 116 | Step 10, Step 29 |
| Crossing today | 6 | Full backups of SCADA01 and HIST01 | NAS01 to both, TCP 445, first Sunday of the month. 7 connections on 1 of 28 days | TURNED AROUND | Each server sends its own backup to NAS01. Next due May 3. | 117 | Step 52 |
| Crossing today | 7 | Arjun looks after SCADA01 and HIST01 | PC-ADIXON to both, TCP 3389. 9 connections on 7 of 28 days | ENDED | He uses the SCADA01 keyboard, the Hyper-V window for HIST01, or ENG01 in the shop. | none | Step 32 |
| Crossing today | 8 | Windows sign-in, names, group policy | SCADA01, HIST01, HMI-1, HMI-2, ENG01 to DC01. 61,944 connections on 28 of 28 days | KEPT, NARROWED | Opened from the canal side, to DC01 only. Open item for section 6. | 111 | Step 26 |
| Crossing today | 9 | Clock for 16 controllers | Controllers to 192.168.10.10, UDP 123, hourly. 10,752 connections on 28 of 28 days | KEPT, REDIRECTED | They go on asking the same number. The firewall answers there and asks DC01. No controller is touched. Open item for section 6. | 112 | Step 31, Step 45 |
| Crossing today | 10 | Address for the panel at Pump Plant 2 | OIT-PP2 to DC01, UDP 67, every four days. 7 connections on 7 of 28 days | REPLACED | The firewall gives it the same address, 192.168.10.131. If missed, the panel would drop out on April 18 at 03:12. | none | Step 19, Step 41 |
| Crossing today | 11 | Shift log printed at 06:00, 14:00, 22:00 | HMI-1 to PRN3, TCP 9100. 84 connections on 28 of 28 days | MOVED INSIDE | PRN3 joins the canal network at its present address. No office PC printed to it in the four weeks. | none | Step 26 |
| Crossing today | 12 | Bryan’s e-mail, web and documents on ENG01 | ENG01 by cable and Wi-Fi at once, to the internet and FS01. FS01: 61 connections on 20 of 28 days | ENDED ON ENG01 | SPARE-LT1 does this work. ENG01 stays on the canal side with Wi-Fi off. | none | Step 36 |
| Crossing today | 13 | Owyhee on SCADA01 at any hour | SCADA01 to 192.0.2.143, TCP 5938, always connected. 55 connections on 28 of 28 days | ENDED | Program stopped and path closed. See contractor access, line 17. | 119 | Step 27 |
| Crossing today | 14 | Owyhee on ENG01 by Remote Desktop | 198.51.100.77 through public port 33890. 3 connections on 3 of 28 days | ENDED | Rule and mapping removed. See line 17. | none | Step 18 |
| Crossing today | 15 | Wednesday 03:00 downloads by SCADA01 | SCADA01 to 192.0.2.23, TCP 443. 33 connections on 4 of 28 days | ENDED | Taken to be software updates. Updates are to be brought in by hand after the season starts. | 119 | After May 1 |
| Not in the recording | 16 | Riders set gates from tablets | One shared VPN login to the whole network. Not recorded (out of season) | KEPT, NARROWED | Own login and code, SCADA01 screens only. Over cellular, not office Wi-Fi. | 101 | Step 37, Step 44 |
| Not in the recording | 17 | Owyhee VPN | Login owyhee to the whole network. Not used in the four weeks | REPLACED | Login owyhee-support, off until Bryan or Arjun turns it on for a job. Remote Desktop to SCADA01 and ENG01. | 102 | Step 38 |
| Not in the recording | 18 | Alarm callout | SCADA01, extension 480, to PBX01, UDP 5060 and 10000–10200. Off for the winter | KEPT | Opened from the canal side. New telephone system address on the Callout page. | 113 | Step 28, Step 46 |
| Not in the recording | 19 | Daily report to the Water Accounting Exchange | HIST01 to 198.51.100.40, TCP 22, at 06:15. Last run October 15, 2025 | KEPT | Same public address as before, so the Exchange sees no change. First report April 16. | 118 | Step 33, Step 49 |
| Not in the recording | 20 | Emily and others from home | Office VPN reaches the whole network, SCADA01 included. Not used in the four weeks | REPLACED | Office VPN reaches MIRROR01. It no longer reaches the canal side. | 3 | Step 37 |
| Should not happen | 21 | Printer set-up program, March 19 | PC-FRONT2 to all 16 controllers, SCADA01 and HMI-1, 10:12 to 10:27 | STOPPED | Every attempt ends at the firewall and is logged. | 103 | Step 32 |
| Inside the canal side | 22 | SCADA01 to the controllers | TCP 502. 1,101 connections on 28 of 28 days | NO CHANGE | Same addresses, same network. | none | Step 15 |
| Inside the canal side | 23 | Controllers reading a neighbor’s level | By radio every 10 seconds. Does not pass the office switch | NO CHANGE | Same addresses, same network. | none | Step 15 |
| Inside the canal side | 24 | Operator screens: HMI-1, HMI-2, OIT-PP2 | To SCADA01, TCP 8300. 139 connections on 28 of 28 days | NO CHANGE | Same addresses. HMI-2 is carried through SW-SHOP. | none | Step 16, Step 22 |
| Inside the canal side | 25 | SCADA01 and HIST01 | Windows COM, TCP 135 and changing high ports, both ways | NO CHANGE | Both on the canal side, so no firewall stands between them. | none | Step 17 |
| Inside the canal side | 26 | ENG01 to controllers and radios | TCP 502, and 443 to 192.168.20.17 | NO CHANGE | From the dock in the shop or at a site. | none | Step 36 |

**Sheet: Switch ports**

| Switch and firewall ports |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| VLAN 1 = office, 30 = canal control, 50 = guest, 999 = unused. A port nobody has set up stays in the office, never in the canal. |   |   |   |   |   |   |   |   |
| Equipment | Port | Jack | Today | VLAN today | Type after | VLAN after | Connected to (after) | Change |
| SW-CORE | Gi1/0/1 |   | FGT-EDGE internal1 | 1, 50 | trunk | 1, 50 | FGT-EDGE internal1. Office and guest | No change |
| SW-CORE | Gi1/0/2 |   | VMHOST01 NIC1 | 1 | access | 1 | VMHOST01 first port: office servers | No change |
| SW-CORE | Gi1/0/3 |   | VMHOST01 iDRAC (not cabled) | 1 | off | 999 | Unused; spare for VMHOST01 iDRAC | Turned off |
| SW-CORE | Gi1/0/4 |   | NAS01 | 1 | access | 1 | NAS01 | No change |
| SW-CORE | Gi1/0/5 |   | PBX01 | 1 | access | 1 | PBX01 | No change |
| SW-CORE | Gi1/0/6 |   | SCADA01 | 1 | access | 30 | SCADA01 | VLAN 1 to 30 |
| SW-CORE | Gi1/0/7 |   | RADIO-M | 1 | access | 30 | RADIO-M | VLAN 1 to 30 |
| SW-CORE | Gi1/0/8 | C-1 | AP1 | 1, 50 | trunk | 1, 50 | AP1 | No change |
| SW-CORE | Gi1/0/9 | C-2 | AP2 | 1, 50 | trunk | 1, 50 | AP2 | No change |
| SW-CORE | Gi1/0/10 | G-1 | G-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/11 | F-7 | F-7 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/12 | T-1 | T-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/13 | F-1 | F-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/14 | D-1 | Dispatch D-1 | 1 | access | 1 | Dispatch D-1: PC-TWILLIS, PHONE-405 | HMI-1 and PRN3 taken off |
| SW-CORE | Gi1/0/15 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/16 | F-3 | F-3 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/17 | F-5 | F-5 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/18 | R-1 | R-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/19 | B-2 | B-2 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/20 | F-9 | F-9 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/21 | F-10 | F-10 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/22 | S-1 | Shop S-1 | 1 | trunk | 1, 30 (unmarked 999) | SW-SHOP Gi0/9 (jack S-1) | Was an ordinary port |
| SW-CORE | Gi1/0/23 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/24 | H-1 | TCLK1 H-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/25 | F-11 | F-11 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/26 | F-12 | F-12 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/27 | E-1 | E-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/28 | E-2 | E-2 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/29 | B-1 | B-1 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/30 | R-2 | R-2 | 1 | access | 1 | Office, as today | No change |
| SW-CORE | Gi1/0/31 |   | unused | 1 | access | 30 | FGT-EDGE port DMZ | New cable |
| SW-CORE | Gi1/0/32 |   | unused | 1 | access | 30 | VMHOST01 second port: HIST01 only | New cable |
| SW-CORE | Gi1/0/33 |   | unused | 1 | access | 30 | HMI-1 (jack D-2, PP-18) | New patch |
| SW-CORE | Gi1/0/34 |   | unused | 1 | access | 30 | PRN3 (jack D-3, PP-19) | New patch |
| SW-CORE | Gi1/0/35 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/36 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/37 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/38 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/39 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/40 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/41 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/42 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/43 |   | unused | 1 | off | 999 | Unused | Already off |
| SW-CORE | Gi1/0/44 |   | unused | 1 | off | 999 | Unused | Already off |
| SW-CORE | Gi1/0/45 |   | unused | 1 | off | 999 | Unused | Already off |
| SW-CORE | Gi1/0/46 |   | unused | 1 | off | 999 | Unused | Already off |
| SW-CORE | Gi1/0/47 |   | SPAN to collector laptop | 1 | off | 999 | Unused; collector laptop removed | Turned off |
| SW-CORE | Gi1/0/48 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/49 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/50 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/51 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-CORE | Gi1/0/52 |   | unused | 1 | off | 999 | Unused | Turned off |
| SW-SHOP | Gi0/1 |   | new switch | — | access | 30 | HMI-2 | New |
| SW-SHOP | Gi0/2 |   | new switch | — | access | 30 | ENG01 dock | New |
| SW-SHOP | Gi0/3 |   | new switch | — | access | 1 | PC-SHOP1 | New |
| SW-SHOP | Gi0/4 |   | new switch | — | access | 1 | PC-SHOP2 | New |
| SW-SHOP | Gi0/5 |   | new switch | — | access | 1 | PRN4 | New |

… (12 more rows in the original file)

**Sheet: Cabling**

| Cables to move |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Seven patch cords are needed; fourteen are in the closet. Never join a canal jack (D-2, D-3) to a desk switch. |   |   |   |   |   |   |
| No. | Place | From | To | Cable | Who | Runbook step |
| 1 | Server closet | FGT-EDGE port DMZ | SW-CORE Gi1/0/31 | Blue patch cord | Bryan | 16 |
| 2 | Server closet | VMHOST01 second network port | SW-CORE Gi1/0/32 | Blue patch cord | Bryan | 16 |
| 3 | Server closet | Patch panel PP-18 (jack D-2) | SW-CORE Gi1/0/33 | Blue patch cord | Bryan | 16 |
| 4 | Server closet | Patch panel PP-19 (jack D-3) | SW-CORE Gi1/0/34 | Blue patch cord | Bryan | 16 |
| 5 | Dispatch | HMI-1: from the desk switch | Jack D-2 | Blue patch cord, 15 ft | Bryan | 16 |
| 6 | Dispatch | PRN3: from the desk switch | Jack D-3 | Blue patch cord, 15 ft | Bryan | 16 |
| 7 | Dispatch | HMI-1 screen, keyboard, mouse | Tuan’s desk | — | Bryan | 16 |
| 8 | Shop | Jack S-1: from the desk switch | SW-SHOP Gi0/9 | Present cord | Bryan | 22 |
| 9 | Shop | HMI-2, ENG01 dock, PC-SHOP1, PC-SHOP2, PRN4, PHONE-410 | SW-SHOP Gi0/1 to Gi0/6, in that order | Present cords | Bryan | 22 |
| 10 | Shop | SPARE-LT1 | SW-SHOP Gi0/7 | Blue patch cord | Bryan | 22 |
| 11 | Shop | Old desk switch | Take away | — | Bryan | 22 |
| 12 | Server closet | Collector laptop | Unplug from Gi1/0/47 | — | Arjun | 30 |

**Sheet: Device settings**

| Settings to change on each device |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Firewall and switch settings are in the command files. |   |   |   |   |   |   |
| Device | Setting | Today | After | Where | Who | Runbook step |
| SCADA01 | DNS server | 192.168.10.10 | 10.20.10.10 | Windows network settings (W6) | Bryan | 26 |
| SCADA01 | Telephone system address | 192.168.10.60 | 10.20.10.60 | Callout page | Arjun and Bryan | 28 |
| SCADA01 | View mirror | Not in use | On, to MIRROR01 port 8090 | Publishing settings; restart publishing service | Arjun and Bryan | 10 |
| SCADA01 | Standing remote program (port 5938) | Always on | Stopped and disabled | Windows services (W7) | Bryan | 27 |
| SCADA01, HIST01 | Address and gateway | 192.168.10.20, .21; 192.168.10.1 | NO CHANGE | — | — | — |
| HIST01 | DNS server | 192.168.10.10 | 10.20.10.10 | Windows network settings (W6) | Bryan | 26 |
| HIST01 | Export 1 | Not in use | Daily totals to ACCT01, database CanalData, 00:30 | Export page | Arjun and Bryan | 10 |
| HIST01 | Export 2 | Not in use | HG-01, CK-09, MS-13 to \\\\GIS01\\CanalExport\\gauges.csv every 15 min | Export page | Arjun and Bryan | 10 |
| HIST01 | Virtual switch | Office | CANAL (second port of VMHOST01) | Hyper-V (W3) | Arjun | 17 |
| HMI-1, HMI-2 | DNS server; gateway | 192.168.10.10; not on register | 10.20.10.10; 192.168.10.1 | Windows network settings (W6) | Bryan | 26 |
| ENG01 | DNS server on the dock | 192.168.10.10 | 10.20.10.10 | Windows network settings (W6) | Bryan | 26 |
| ENG01 | Wi-Fi | On, 192.168.10.118 | Adapter off; staff Wi-Fi forgotten | Device Manager | Bryan | 36 |
| 16 controllers | Address, gateway, clock, peers | As RTU schedule rev 7 | NO CHANGE. Do not download to any controller | — | — | — |
| RADIO-M and site radios | All | — | NO CHANGE | — | — | — |
| OIT-PP2 | Address | DHCP from DC01 | DHCP from firewall, same number | Turn off and on | Bryan | 41 |
| DC01 | Address, gateway | 192.168.10.10; .1 | 10.20.10.10; 10.20.10.1 | W4 | Arjun | 20 |
| DC01 | DHCP scope | 192.168.10.50–.199 | 10.20.10.50–.199, options 3, 6, 15, 66, six reservations | W2, W4 | Arjun | 8 |
| FS01, ACCT01, GIS01 | Address, gateway, DNS | 192.168.10.11, .12, .13 | 10.20.10.11, .12, .13; 10.20.10.1; 10.20.10.10 | W5 | Arjun | 23 |
| VMHOST01 | Address, gateway, DNS | 192.168.10.15 | 10.20.10.15; 10.20.10.1; 10.20.10.10 | W5, at its keyboard | Arjun | 23 |
| NAS01 | Address, gateway, DNS; job targets | 192.168.10.14 | 10.20.10.14; 10.20.10.1; 10.20.10.10 | NAS web page | Arjun | 23 |
| ACCT01 | Source of the 01:30 job | HIST01 | CanalData on ACCT01 | Job settings | Arjun | 29 |
| GIS01 | Gauge script source | Controllers, TCP 502 | C:\\CanalExport\\gauges.csv | Script | Arjun | 29 |
| PBX01 | Address, gateway, DNS | 192.168.10.60 | 10.20.10.60; 10.20.10.1; 10.20.10.10 | PBX web page | Arjun | 21 |
| PBX01 | Local network; phone set-up server | 192.168.10.0/24; 192.168.10.60 | 10.20.10.0/24; 10.20.10.60 | SIP NAT settings; Zero Config | Arjun | 21 |
| PBX01 | Extension 480 | Can be rung | Do Not Disturb on | Extension features | Arjun | 21 |
| AP1, AP2 | Address, gateway, DNS | 192.168.10.56, .57 | 10.20.10.56, .57; 10.20.10.1; 10.20.10.10 | UniFi console | Arjun | 14 |
| TCLK1 | Server | 192.168.10.12 | 10.20.10.12 | Front panel | Arjun | 25 |
| PRN1, PRN2 | Scan folder | \\\\192.168.10.11\\scans | \\\\10.20.10.11\\scans | Printer panel or web page | Arjun | 25 |
| 17 office PCs | Printer ports | 192.168.10.50, .51, .53 | 10.20.10.50, .51, .53 | W9 | Arjun and Bryan | 35 |
| 6 office PCs | Canal screens bookmark | SCADA01 | https://MIRROR01 | Browser | Arjun and Bryan | 35 |
| PC-VGRAY | Delivery workbook connection | HIST01 | ACCT01, database CanalData | Excel data connection | Arjun | 53 |
| 6 tablets | VPN login; Wi-Fi | ditchrider; staff Wi-Fi | Own canal- login with code; Wi-Fi forgotten | FortiClient, FortiToken Mobile | Arjun | 37 |
| SPARE-LT1 | Use | Not assigned | Bryan’s office work; address 10.20.10.116 | Shop | Bryan | 36 |
| SW-CORE | Management address; who may sign in | 192.168.10.2; anyone with password | 10.20.10.2; 10.20.10.114 and .250 only | 02\_SW-CORE part E | Arjun | 30 |
| FGT-EDGE | Who may sign in | Any office address | PC-ADIXON, .250, SPARE-LT1, Bryan’s VPN | 01\_FGT-EDGE part D | Arjun | 39 |

**Sheet: Open items**

| Open items, choices and assumptions |   |   |   |
|---|---|---|---|
| The first two are the report required by section 6 of the resolution. Correct an assumption before Saturday if it is wrong. |   |   |   |
| Kind | Point | Why | Date or runbook step |
| Open item (section 6) | Canal computers sign in through DC01, and controllers take their clock from it. The canal side opens both, so section 1 is met. DC01 does not need canal information, so section 2 is not met in full, and whoever controls DC01 controls the canal accounts. | Reinstalling SCADA01 and HIST01 takes two days without screens and Owyhee on site. The clock address is inside the controller programs. | November 30, 2026 |
| Open item (section 6) | HIST01 runs on VMHOST01 with the office servers. The networks are apart, but whoever controls VMHOST01 controls HIST01. | The District has no spare server. | November 30, 2026. If the machine takes the work above \$5,000 it goes to the Board |
| Design choice | The office moves to new addresses and the canal side keeps the old ones. | Owyhee’s plan (move the canal) needs 16 site visits, costs \$11,800, starts April 27 and stops each controller. Moving the office needs no program change, so the warranty to October 31, 2026 is untouched. |   |
| Not tested | The command files were written from the supplied settings. They have not been run on the District’s equipment. | Saturday leaves time to correct an error; the order of the steps allows a return at any point to 15:30. |   |
| Assumption | SCADA01 and HIST01 use 192.168.10.1 as gateway. HMI-1 and HMI-2 may have none. | Register lists a gateway for the servers only. Part W6 adds one if missing. | Step 26 |
| Assumption | VMHOST01 has a second network port. | Register says one cable is in use and the switch calls it NIC1. If not, part W3 gives another method. | Step 2 |
| Assumption | There is a small desk switch at D-1 and at S-1. | SW-CORE shows four devices on Gi1/0/14 and six on Gi1/0/22. | Step 2 |
| Assumption | The program on port 5938 is TeamViewer and is Owyhee’s standing access. | It is the usual port of that program, and Owyhee’s letter says its desk reaches SCADA01 at any hour. | Step 27 |
| Assumption | SCADA01’s Wednesday 03:00 connection to 192.0.2.23 is software updates. | Office PCs use the same address. Stopping it does no harm in the first weeks. |   |
| Assumption | HIST01 can run two exports at once, and takes names as destinations. | The manual does not say. Step 10 gives the method if it takes only one. | Step 10 |
| Assumption | Rider codes appear on the District tablets. | Riders’ own phones are not in the papers. The code can be moved to a phone later. Tablet and app each need a PIN. | Step 37 |
| Assumption | The tablets’ cellular plan is active on April 11. | The plan runs April to October. | Step 37 |
| Assumption | Riders open SCADA01 at https://192.168.10.20. | By number, so tablets do not need DC01. | Step 37 |
| Assumption | Extension 480 can be barred from being rung. | Uses Do Not Disturb on PBX01. The test call shows whether it works. | Step 28 |
| Assumption | Gauge script and 01:30 job can be edited by Arjun. | If the script is not ready, stop it. The public map stands still; the canal is not affected. | Step 29 |
| Assumption | Owyhee’s November work is covered by the service agreement. | Stated in its letter of March 30. A date is still to be agreed. | November |
| Left for later | Names on the internet can still be looked up from the canal side through DC01. | No data path is open, but the lookup could be barred on DC01 after the first weeks of water. | By May 31 |
| Left for later | Firewall software is not upgraded in this change. Office VPN logins still use a password only. | One change at a time before water. Both are worth doing once the season has settled. | By May 31 |
