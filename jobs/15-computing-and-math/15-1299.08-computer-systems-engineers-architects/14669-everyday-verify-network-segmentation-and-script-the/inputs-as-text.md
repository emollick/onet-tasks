# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DFM-CORE01\_running-config\_2026-03-16.txt

[Open the file](inputs/DFM-CORE01_running-config_2026-03-16.txt) · text, 9 KB

```
DFM-CORE01#show running-config
Building configuration...

Current configuration : 9037 bytes
!
! Last configuration change at 21:14:07 CST Sat Jan 17 2026 by hkowalski
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname DFM-CORE01
!
vrf definition Mgmt-vrf
 !
 address-family ipv4
 exit-address-family
!
no aaa new-model
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision c9300-48t
!
ip routing
!
no ip domain lookup
ip domain name deepforkmeasurement.com
!
username hkowalski privilege 15 secret 9 <removed>
username mtaylor privilege 15 secret 9 <removed>
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
!
vlan 10
 name USERS
!
vlan 15
 name SERVERS
!
vlan 20
 name VOICE
!
vlan 30
 name MEAS
!
vlan 40
 name SCADA
!
vlan 50
 name LAB
!
vlan 60
 name DMZ
!
vlan 70
 name GUEST
!
vlan 80
 name FACILITIES
!
vlan 99
 name MGMT
!
vlan 254
 name FW-TRANSIT
!
vlan 999
 name PARKED
!
interface Port-channel1
 description DFM-FW01 LAG-CORE
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,60,70,99,254
 switchport mode trunk
!
interface Port-channel11
 description DFM-ACC01 office
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,70,80,99
 switchport mode trunk
!
interface Port-channel12
 description DFM-ACC02 lab
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,50,70,80,99
 switchport mode trunk
!
interface GigabitEthernet0/0
 description OOB mgmt, patched to Gi1/0/48
 vrf forwarding Mgmt-vrf
 ip address 10.20.99.2 255.255.255.0
 negotiation auto
!
interface GigabitEthernet1/0/1
 description DFM-FW01 port1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,60,70,99,254
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/2
 description DFM-FW01 port2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,15,20,30,40,60,70,99,254
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/3
 description DFM-ACC01 uplink 1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,70,80,99
 switchport mode trunk
 channel-group 11 mode active
!
interface GigabitEthernet1/0/4
 description DFM-ACC01 uplink 2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,70,80,99
 switchport mode trunk
 channel-group 11 mode active
!
interface GigabitEthernet1/0/5
 description DFM-ACC02 uplink 1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,50,70,80,99
 switchport mode trunk
 channel-group 12 mode active
!
interface GigabitEthernet1/0/6
 description DFM-ACC02 uplink 2
 switchport trunk native vlan 999
 switchport trunk allowed vlan 10,20,50,70,80,99
 switchport mode trunk
 channel-group 12 mode active
!
interface GigabitEthernet1/0/7
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/8
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/9
 description DFM-HV01 vmnic0
 switchport trunk native vlan 999
 switchport trunk allowed vlan 15,30,40,50,60,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/10
 description DFM-HV01 vmnic1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 15,30,40,50,60,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/11
 description DFM-HV02 vmnic0
 switchport trunk native vlan 999
 switchport trunk allowed vlan 15,30,40,50,60,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/12
 description DFM-HV02 vmnic1
 switchport trunk native vlan 999
 switchport trunk allowed vlan 15,30,40,50,60,99
 switchport mode trunk
 spanning-tree portfast trunk
!
interface GigabitEthernet1/0/13
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/14
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/15
 description DFM-HV01 iDRAC
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description DFM-HV02 iDRAC
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description SCADA-ENG01
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description FAC-NVR01
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description FAC-UPS01
 switchport access vlan 80
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description DFM-BKP01
 switchport access vlan 15
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/25
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/26
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/27
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/28
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/29
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/30
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/31
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/32
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/33
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/34
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/35
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/36
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/37
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/38
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/39
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/40
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/41
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/42
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/43
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/44
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/45
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/46
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description DFM-CORE01 Gi0/0 mgmt
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan50
 description LAB gateway
 ip address 10.20.50.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
 ip access-group LAB-IN in
!
interface Vlan80
 description FACILITIES gateway
 ip address 10.20.80.1 255.255.255.0
 no ip redirects
 no ip proxy-arp
!
interface Vlan254
 description to DFM-FW01 vl254-transit
 ip address 10.20.254.2 255.255.255.252
 no ip redirects
 no ip proxy-arp
!
no ip http server
no ip http secure-server
ip forward-protocol nd
ip route 0.0.0.0 0.0.0.0 10.20.254.1
ip route vrf Mgmt-vrf 0.0.0.0 0.0.0.0 10.20.99.1
ip ssh version 2
!
ip access-list standard MGMT-ONLY
 10 permit 10.20.99.0 0.0.0.255
!
ip access-list extended LAB-IN
 10 permit tcp any any established
 20 permit tcp host 10.20.50.10 host 10.20.80.45 eq 443
 30 deny   ip 10.20.50.0 0.0.0.255 10.20.80.0 0.0.0.255 log
 40 permit ip 10.20.50.0 0.0.0.255 any
!
ip access-list extended FAC-IN
 10 permit tcp any any established
 20 deny   ip 10.20.80.0 0.0.0.255 10.20.50.0 0.0.0.255 log
 30 permit ip 10.20.80.0 0.0.0.255 any
!
logging source-interface GigabitEthernet0/0 vrf Mgmt-vrf
logging host 10.20.99.15 vrf Mgmt-vrf
!
snmp-server group DFM-MON v3 priv access MGMT-ONLY
!
line con 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class MGMT-ONLY in vrf-also
 exec-timeout 15 0
 login local
 transport input ssh
line vty 5 15
 access-class MGMT-ONLY in vrf-also
 exec-timeout 15 0
 login local
 transport input ssh
!
ntp server vrf Mgmt-vrf 10.20.15.11
ntp server vrf Mgmt-vrf 10.20.15.12
end
```

## DFM-FW01\_7-4\_2795\_202603160700.conf

[Open the file](inputs/DFM-FW01_7-4_2795_202603160700.conf) · CONF file, 35 KB

```
#config-version=FG100F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=ajones
#conf_file_ver=118204477190362
#buildno=2795
#global_vdom=1
config system global
    set admin-https-redirect enable
    set admintimeout 15
    set alias "DFM-FW01"
    set gui-allow-unnamed-policy disable
    set hostname "DFM-FW01"
    set strong-crypto enable
    set timezone "US/Central"
end
config system interface
    edit "wan1"
        set vdom "root"
        set ip 198.51.100.18 255.255.255.248
        set type physical
        set alias "ISP-A fiber 500M"
        set role wan
        set ike-saml-server "entra-vpn"
        set snmp-index 1
    next
    edit "wan2"
        set vdom "root"
        set ip 203.0.113.226 255.255.255.252
        set type physical
        set alias "ISP-B coax 200M"
        set role wan
        set snmp-index 2
    next
    edit "LAG-CORE"
        set vdom "root"
        set type aggregate
        set member "port1" "port2"
        set description "to DFM-CORE01 Po1"
        set device-identification enable
        set role lan
        set snmp-index 20
    next
    edit "vl10-users"
        set vdom "root"
        set ip 10.20.10.1 255.255.255.0
        set allowaccess ping
        set alias "USERS"
        set role lan
        set snmp-index 21
        set interface "LAG-CORE"
        set vlanid 10
    next
    edit "vl15-servers"
        set vdom "root"
        set ip 10.20.15.1 255.255.255.0
        set allowaccess ping
        set alias "SERVERS"
        set role lan
        set snmp-index 22
        set interface "LAG-CORE"
        set vlanid 15
    next
    edit "vl20-voice"
        set vdom "root"
        set ip 10.20.20.1 255.255.255.0
        set allowaccess ping
        set alias "VOICE"
        set role lan
        set snmp-index 23
        set interface "LAG-CORE"
        set vlanid 20
    next
    edit "vl30-meas"
        set vdom "root"
        set ip 10.20.30.1 255.255.255.0
        set allowaccess ping
        set alias "MEAS"
        set role lan
        set snmp-index 24
        set interface "LAG-CORE"
        set vlanid 30
    next
    edit "vl40-scada"
        set vdom "root"
        set ip 10.20.40.1 255.255.255.0
        set allowaccess ping
        set alias "SCADA"
        set role lan
        set snmp-index 25
        set interface "LAG-CORE"
        set vlanid 40
    next
    edit "vl60-dmz"
        set vdom "root"
        set ip 10.20.60.1 255.255.255.0
        set allowaccess ping
        set alias "DMZ"
        set role lan
        set snmp-index 26
        set interface "LAG-CORE"
        set vlanid 60
    next
    edit "vl70-guest"
        set vdom "root"
        set ip 10.20.70.1 255.255.255.0
        set allowaccess ping
        set alias "GUEST"
        set role lan
        set snmp-index 27
        set interface "LAG-CORE"
        set vlanid 70
    next
    edit "vl99-mgmt"
        set vdom "root"
        set ip 10.20.99.1 255.255.255.0
        set allowaccess ping https ssh snmp
        set alias "MGMT"
        set role lan
        set snmp-index 28
        set interface "LAG-CORE"
        set vlanid 99
    next
    edit "vl254-transit"
        set vdom "root"
        set ip 10.20.254.1 255.255.255.252
        set allowaccess ping
        set alias "LAB-FAC-TRANSIT"
        set description "LAB and FACILITIES routed on core switch"
        set role lan
        set snmp-index 29
        set interface "LAG-CORE"
        set vlanid 254
    next
    edit "FIELD-APN"
        set vdom "root"
        set type tunnel
        set alias "Carrier private APN"
        set snmp-index 40
        set interface "wan1"
    next
    edit "RA-VPN"
        set vdom "root"
        set type tunnel
        set alias "Remote access"
        set snmp-index 41
        set interface "wan1"
    next
    edit "ssl.root"
        set vdom "root"
        set type tunnel
        set alias "SSL VPN interface"
        set snmp-index 12
    next
end
config system admin
    edit "ajones"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set password FortinetPasswordMask
    next
    edit "hkowalski"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set password FortinetPasswordMask
    next
    edit "mtaylor"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set password FortinetPasswordMask
    next
    edit "svc-monitor"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "readonly"
        set vdom "root"
        set password FortinetPasswordMask
    next
end
config system dns
    set primary 10.20.15.11
    set secondary 10.20.15.12
end
config system ntp
    set ntpsync enable
    set type custom
    config ntpserver
        edit 1
            set server "10.20.15.11"
        next
        edit 2
            set server "10.20.15.12"
        next
    end
end
config system dhcp server
    edit 1
        set dns-server1 10.20.15.11
        set dns-server2 10.20.15.12
        set default-gateway 10.20.10.1
        set netmask 255.255.255.0
        set interface "vl10-users"
        config ip-range
            edit 1
                set start-ip 10.20.10.100
                set end-ip 10.20.10.219
            next
        end
    next
    edit 2
        set dns-server1 10.20.15.11
        set dns-server2 10.20.15.12
        set default-gateway 10.20.20.1
        set netmask 255.255.255.0
        set interface "vl20-voice"
        config ip-range
            edit 1
                set start-ip 10.20.20.100
                set end-ip 10.20.20.219
            next
        end
    next
    edit 3
        set dns-server1 9.9.9.9
        set dns-server2 149.112.112.112
        set default-gateway 10.20.70.1
        set netmask 255.255.255.0
        set interface "vl70-guest"
        config ip-range
            edit 1
                set start-ip 10.20.70.100
                set end-ip 10.20.70.219
            next
        end
    next
end
config system sdwan
    set status enable
    config zone
        edit "virtual-wan-link"
        next
    end
    config members
        edit 1
            set interface "wan1"
            set gateway 198.51.100.17
        next
        edit 2
            set interface "wan2"
            set gateway 203.0.113.225
            set priority 10
        next
    end
    config health-check
        edit "public-dns"
            set server "9.9.9.9" "8.8.8.8"
            set members 1 2
        next
    end
end
config user saml
    edit "entra-vpn"
        set cert "Fortinet_Factory"
        set entity-id "https://vpn.deepforkmeasurement.com/remote/saml/metadata"
        set single-sign-on-url "https://vpn.deepforkmeasurement.com/remote/saml/login"
        set idp-cert "REMOTE_Cert_1"
        set user-name "username"
        set group-name "group"
    next
end
config user group
    edit "VPN-Staff"
        set member "entra-vpn"
        config match
            edit 1
                set server-name "entra-vpn"
                set group-name "6f0c1e7a-52b4-4b7e-9d0b-1f6a3c2e8841"
            next
        end
    next
    edit "VPN-Techs"
        set member "entra-vpn"
        config match
            edit 1
                set server-name "entra-vpn"
                set group-name "b2471d90-0c3f-4e02-8a6e-77d1f0a95c13"
            next
        end
    next
    edit "VPN-Admins"
        set member "entra-vpn"
        config match
            edit 1
                set server-name "entra-vpn"
                set group-name "0e95aa34-d7c8-4f19-b1a2-93c460de7f56"
            next
        end
    next
end
config vpn ipsec phase1-interface
    edit "FIELD-APN"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 19 14
        set remote-gw 192.0.2.10
        set psksecret FortinetPasswordMask
    next
    edit "RA-VPN"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes256-sha256
        set dhgrp 19
        set eap enable
        set eap-identity send-request
        set ipv4-start-ip 10.20.200.10
        set ipv4-end-ip 10.20.200.99
        set ipv4-netmask 255.255.255.0
        set dns-mode auto
        set ipv4-split-include "GRP-INTERNAL"
        set psksecret FortinetPasswordMask
    next
end
config vpn ipsec phase2-interface
    edit "FIELD-APN"
        set phase1name "FIELD-APN"
        set proposal aes256-sha256
        set dhgrp 19 14
        set src-subnet 10.20.40.0 255.255.255.0
        set dst-subnet 10.120.0.0 255.255.0.0
    next
    edit "RA-VPN"
        set phase1name "RA-VPN"
        set proposal aes256-sha256
        set dhgrp 19
    next
end
config firewall address
    edit "all"
        set uuid 82cbe8fb-39b3-1503-ae0e-e39bdb4c8e89
    next
    edit "NET-USERS"
        set uuid eb17b148-bef8-116c-912c-dbbb0c5569b4
        set subnet 10.20.10.0 255.255.255.0
    next
    edit "NET-SERVERS"
        set uuid d3afc5a8-0cd7-1b6e-a153-a542d3112127
        set subnet 10.20.15.0 255.255.255.0
    next
    edit "NET-VOICE"
        set uuid b31a74be-f094-1d55-b4e7-ad0894c26667
        set subnet 10.20.20.0 255.255.255.0
    next
    edit "NET-MEAS"
        set uuid 6d8fb0bc-1909-1656-9ebb-f245821f181f
        set subnet 10.20.30.0 255.255.255.0
    next
    edit "NET-SCADA"
        set uuid 015d1f9d-339a-1676-a2ac-9beb822a7e8e
        set subnet 10.20.40.0 255.255.255.0
    next
    edit "NET-LAB"
        set uuid 2f86f614-7ce1-1295-88d9-3a31cd76ad3b
        set subnet 10.20.50.0 255.255.255.0
    next
    edit "NET-DMZ"
        set uuid 887fd011-3f1a-167d-9ed9-58bcbe6a6e97
        set subnet 10.20.60.0 255.255.255.0
    next
    edit "NET-GUEST"
        set uuid 3cbe1f33-d358-1ca4-9876-d3a2edab5767
        set subnet 10.20.70.0 255.255.255.0
    next
    edit "NET-FACILITIES"
        set uuid 1b82631b-24f2-1094-8515-19cef07305ec
        set subnet 10.20.80.0 255.255.255.0
    next
    edit "NET-MGMT"
        set uuid 206a39bb-55ce-1adf-acec-e38e8e516869
        set subnet 10.20.99.0 255.255.255.0
    next
    edit "NET-FIELD-APN"
        set uuid 34113058-a78c-18ed-8349-73e2fff04758
        set subnet 10.120.0.0 255.255.0.0
    next
    edit "NET-RA-VPN"
        set uuid e3773cf3-d017-1769-8796-20e16b84b579
        set subnet 10.20.200.0 255.255.255.0
    next
    edit "DFM-DC01"
        set uuid 3612f0af-2821-1256-9722-905dc50767c8
        set subnet 10.20.15.11 255.255.255.255
    next
    edit "DFM-DC02"
        set uuid 9b68e458-d2c2-1c96-b393-41eb0e2c8a50
        set subnet 10.20.15.12 255.255.255.255
    next
    edit "DFM-FS01"
        set uuid dfd66039-03ec-1dc5-bbf1-fa2bf4ca526a
        set subnet 10.20.15.20 255.255.255.255
    next
    edit "DFM-ACCT01"
        set uuid c8233825-31d6-197a-805c-eb7454182fc5
        set subnet 10.20.15.25 255.255.255.255
    next
    edit "DFM-PRINT01"
        set uuid b1bc1071-c53c-193f-a443-5fb2db234d69
        set subnet 10.20.15.30 255.255.255.255
    next
    edit "DFM-BKP01"
        set uuid 44a37a7b-6373-1f2b-9acc-27ad288aaabf
        set subnet 10.20.15.40 255.255.255.255
    next
    edit "MEAS-APP01"
        set uuid faf4aa5e-dfc9-102f-8ad7-0902f91ce646
        set subnet 10.20.30.10 255.255.255.255
    next
    edit "MEAS-SQL01"
        set uuid dfc8b5a5-7ed3-1f87-8fc4-3cd5ca45021c
        set subnet 10.20.30.20 255.255.255.255
    next
    edit "MEAS-RPT01"
        set uuid af25c666-2cde-164d-a8ff-8ec32ab3376c
        set subnet 10.20.30.30 255.255.255.255
    next
    edit "SCADA-POLL01"
        set uuid a146c8c3-bc36-1d75-9b11-5ac3f2625d79
        set subnet 10.20.40.11 255.255.255.255
    next
    edit "SCADA-POLL02"
        set uuid f21bae17-bbd0-19b7-848a-b9c720bbe41a
        set subnet 10.20.40.12 255.255.255.255
    next
    edit "SCADA-HIST01"
        set uuid 03b9063f-c2e0-1f81-8584-f0a011f97f63
        set subnet 10.20.40.20 255.255.255.255
    next
    edit "SCADA-ENG01"
        set uuid c99ddc36-1810-18ab-b990-8856ab782aa0
        set subnet 10.20.40.50 255.255.255.255
    next
    edit "LAB-LIMS01"
        set uuid 9514f24f-52e6-14ad-9457-7fcb97c5ce7c
        set subnet 10.20.50.10 255.255.255.255
    next
    edit "LAB-GC01"
        set uuid 0e82b71b-2e46-16ba-a48c-2f23ecf7b41a
        set subnet 10.20.50.21 255.255.255.255
    next
    edit "LAB-GC02"
        set uuid b5bc37ea-5764-1542-96a7-32d1d1faca65
        set subnet 10.20.50.22 255.255.255.255
    next
    edit "LAB-GC03"
        set uuid ce2c3679-6574-1064-9e2d-d1c7d90cab4b
        set subnet 10.20.50.23 255.255.255.255
    next
    edit "DMZ-SFTP01"
        set uuid 42ffb4ef-9dc0-1958-9388-c494e64e5860
        set subnet 10.20.60.10 255.255.255.255
    next
    edit "DMZ-WEB01"
        set uuid 6ba4a081-bf11-11df-addd-b0e490198ff3
        set subnet 10.20.60.20 255.255.255.255
    next
    edit "FAC-NVR01"
        set uuid 9ca5fcc0-0b50-1670-9261-076455d3b96a
        set subnet 10.20.80.10 255.255.255.255
    next
    edit "FAC-DOOR01"
        set uuid bba67279-fb88-1eaf-a179-00d583d2a7d6
        set subnet 10.20.80.15 255.255.255.255
    next
    edit "FAC-UPS01"
        set uuid 2bbeb7f0-caae-1da3-acfd-69ff6feb9466
        set subnet 10.20.80.40 255.255.255.255
    next
    edit "FAC-ENV01"
        set uuid 5f38be5b-bb83-1686-8a26-517ade831823
        set subnet 10.20.80.45 255.255.255.255
    next
    edit "MGMT-JUMP01"
        set uuid 8e568304-6420-188d-a0f9-c06b3a9d3f74
        set subnet 10.20.99.10 255.255.255.255
    next
    edit "MGMT-LOG01"
        set uuid 3f5635a8-7c4f-1204-883f-e973fb20ef50
        set subnet 10.20.99.15 255.255.255.255
    next
    edit "WS-OPS-01"
        set uuid cc012c64-b139-1207-b5f7-b3a26c69aaf6
        set comment "reserved, ops desk"
        set subnet 10.20.10.31 255.255.255.255
    next
    edit "WS-OPS-02"
        set uuid 8cdd624f-d1b5-1226-9fb2-d0c3377cb2c5
        set comment "reserved, ops desk"
        set subnet 10.20.10.32 255.255.255.255
    next
    edit "WS-OPS-03"
        set uuid b84c106a-e809-1774-af8d-81bed9538f50
        set comment "reserved, ops desk"
        set subnet 10.20.10.33 255.255.255.255
    next
    edit "MEAS-SQL-OLD"
        set uuid ebae9912-c234-1187-a7e5-29fd46e668e2
        set comment "retired 08/2024"
        set subnet 10.20.30.21 255.255.255.255
    next
    edit "BANK-SFTP"
        set uuid 942b0085-072a-1a46-a87f-6fd7eabba59d
        set subnet 192.0.2.77 255.255.255.255
    next
    edit "SIP-PROVIDER"
        set uuid be8a800d-2577-1c33-9c04-1ff11436cc8b
        set subnet 192.0.2.128 255.255.255.224
    next
    edit "CUST-ARBUCKLE-PLAINS"
        set uuid d2f2778e-b90d-1a4f-a238-45296b48e2f4
        set subnet 203.0.113.64 255.255.255.248
    next
    edit "CUST-WASHITA-GATHERING"
        set uuid f22ab67f-adcf-11e1-ad35-8f864103f200
        set subnet 203.0.113.97 255.255.255.255
    next
    edit "CUST-BLACK-MESA-GAS"
        set uuid 143aa710-9b45-1833-aed5-327016f1f111
        set subnet 203.0.113.140 255.255.255.255
    next
    edit "CUST-TALLGRASS-CREEK"
        set uuid 936647d8-1453-1369-8e12-dc6bf17f3399
        set subnet 203.0.113.160 255.255.255.240
    next
    edit "SSLVPN-POOL-OLD"
        set uuid 59d9cb06-d9bb-166d-acb9-01e8f5f9039a
        set subnet 10.212.134.0 255.255.255.0
    next
    edit "FQDN-VIDEO-CLOUD"
        set uuid 3edfc64a-dd92-1794-a376-f28629083257
        set type fqdn
        set fqdn "*.cloud.lookoutvms.example"
    next
end
config firewall addrgrp
    edit "GRP-DC"
        set uuid 01d97a3e-f979-1c47-a89e-30f50795d715
        set member "DFM-DC01" "DFM-DC02"
    next
    edit "GRP-POLLERS"
        set uuid 817a7d07-1d63-1fc2-8638-a1fa03b0fc8e
        set member "SCADA-POLL01" "SCADA-POLL02"
    next
    edit "GRP-OPS-DESK"
        set uuid 9675bed2-a9f5-17df-8dfa-500517fa5217
        set member "WS-OPS-01" "WS-OPS-02" "WS-OPS-03"
    next
    edit "GRP-GC-INSTR"
        set uuid d86bff69-5ffa-1baa-8637-5cb51aff4388
        set member "LAB-GC01" "LAB-GC02" "LAB-GC03"
    next
    edit "GRP-CUSTOMER-SFTP"
        set uuid cbeed82a-aeed-137a-afa6-cf586bddf15d
        set member "CUST-ARBUCKLE-PLAINS" "CUST-WASHITA-GATHERING" "CUST-BLACK-MESA-GAS" "CUST-TALLGRASS-CREEK"
    next
    edit "GRP-SYSLOG-SRC"
        set uuid 9d2d7641-2d5b-13d6-ae08-9ccee43a0b22
        set member "NET-SERVERS" "NET-MEAS" "NET-SCADA" "NET-DMZ" "NET-LAB" "NET-FACILITIES"
    next
    edit "GRP-BACKUP-TARGETS"
        set uuid d00414e9-8606-1fe7-a84e-676472a45d59
        set member "MEAS-APP01" "MEAS-SQL01" "SCADA-POLL01" "SCADA-POLL02" "SCADA-HIST01" "LAB-LIMS01"
    next
    edit "GRP-INTERNAL"
        set uuid de386641-419c-15e2-90ae-8bf2c103ae21
        set member "NET-USERS" "NET-SERVERS" "NET-VOICE" "NET-MEAS" "NET-SCADA" "NET-LAB" "NET-DMZ" "NET-FACILITIES" "NET-MGMT" "NET-FIELD-APN" "NET-RA-VPN"
    next
end
config firewall service custom
    edit "ALL"
        set protocol IP
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "DNS"
        set tcp-portrange 53
        set udp-portrange 53
    next
    edit "NTP"
        set tcp-portrange 123
        set udp-portrange 123
    next
    edit "KERBEROS"
        set tcp-portrange 88 464
        set udp-portrange 88 464
    next
    edit "LDAP"
        set tcp-portrange 389
        set udp-portrange 389
    next
    edit "LDAPS"
        set tcp-portrange 636
    next
    edit "LDAP-GC"
        set tcp-portrange 3268-3269
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "DCE-RPC"
        set tcp-portrange 135
    next
    edit "RPC-DYNAMIC"
        set tcp-portrange 49152-65535
    next
    edit "SYSLOG"
        set udp-portrange 514
    next
    edit "TCP-9100"
        set tcp-portrange 9100
    next
    edit "TCP-8443"
        set tcp-portrange 8443
    next
    edit "TEAMS-MEDIA"
        set udp-portrange 3478-3481
    next
    edit "SIP-TLS"
        set tcp-portrange 5061
    next
    edit "RTP-PROVIDER"
        set udp-portrange 10000-20000
    next
    edit "MSSQL"
        set tcp-portrange 1433
    next
    edit "ROC-4000"
        set tcp-portrange 4000
    next
    edit "MODBUS-502"
        set tcp-portrange 502
    next
    edit "CRYOUT-4001"
        set tcp-portrange 4001
    next
    edit "VEEAM-CTRL"
        set tcp-portrange 6160 6162
    next
    edit "VEEAM-DATA"
        set tcp-portrange 2500-3300
    next
    edit "FTPS-990"
        set tcp-portrange 990
    next
end
config firewall service group
    edit "SVC-AD"
        set member "DNS" "NTP" "KERBEROS" "LDAP" "LDAPS" "LDAP-GC" "SMB" "DCE-RPC" "RPC-DYNAMIC"
    next
    edit "SVC-VEEAM"
        set member "VEEAM-CTRL" "VEEAM-DATA" "SMB" "DCE-RPC" "RPC-DYNAMIC"
    next
end
config firewall vip
    edit "VIP-WEB"
        set uuid f1fda181-e8e8-1b94-aa53-76c9781720cc
        set extip 198.51.100.19
        set mappedip "10.20.60.20"
        set extintf "wan1"
    next
    edit "VIP-SFTP"
        set uuid f8408865-f53f-1136-ae78-939dfebe0a26
        set extip 198.51.100.20
        set mappedip "10.20.60.10"
        set extintf "wan1"
    next
    edit "VIP-FTPS-OLD"
        set uuid 17882d7e-10b5-105b-aded-bacc96b53d48
        set extip 198.51.100.21
        set mappedip "10.20.60.11"
        set extintf "wan1"
    next
end
config firewall schedule recurring
    edit "always"
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
config firewall policy
    edit 4
        set name "USERS-AD-FILE"
        set uuid 2844b45e-e88a-1dda-93ee-ec058571d6a4
        set srcintf "vl10-users"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "GRP-DC" "DFM-FS01" "DFM-PRINT01"
        set schedule "always"
        set service "SVC-AD" "TCP-9100"
    next
    edit 5
        set name "USERS-ACCT"
        set uuid bc39eae0-1b30-1f3d-a1be-ba914b916135
        set srcintf "vl10-users"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "DFM-ACCT01"
        set schedule "always"
        set service "HTTPS"
    next
    edit 6
        set name "USERS-MEAS-WEB"
        set uuid eb0d580c-1825-1b85-aa00-67ef548830ff
        set srcintf "vl10-users"
        set dstintf "vl30-meas"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "MEAS-APP01" "MEAS-RPT01"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set comments "RPT01 added 01/2026"
    next
    edit 43
        set name "OPS-DESK-HIST"
        set uuid dd1f6850-4329-1e5d-95b4-a25a929c6628
        set srcintf "vl10-users"
        set dstintf "vl40-scada"
        set action accept
        set srcaddr "GRP-OPS-DESK"
        set dstaddr "SCADA-HIST01"
        set schedule "always"
        set service "HTTPS" "RDP"
        set logtraffic all
        set comments "EX-03 interim for ops desk until historian screens are in MEAS-RPT01. E Sullivan"
    next
    edit 7
        set name "USERS-DMZ-WEB"
        set uuid f56a7d2b-7c36-1c8b-820f-40bc7481335d
        set srcintf "vl10-users"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "DMZ-WEB01"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
    next
    edit 8
        set name "USERS-NVR"
        set uuid 298378a1-eafa-1748-9fa3-c90a01693951
        set srcintf "vl10-users"
        set dstintf "vl254-transit"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "FAC-NVR01"
        set schedule "always"
        set service "HTTPS"
    next
    edit 1
        set name "USERS-INET"
        set uuid c7fdd9e2-9963-1d25-b945-679ab831d407
        set srcintf "vl10-users"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-USERS"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "TEAMS-MEDIA"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set logtraffic all
        set nat enable
    next
    edit 9
        set name "SRV-INET"
        set uuid d7b4d4a2-57ba-1c2b-a905-bb97aaf081cf
        set srcintf "vl15-servers"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-SERVERS"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set logtraffic all
        set nat enable
    next
    edit 10
        set name "DC-DNS-NTP"
        set uuid 67f98f47-5184-1a00-b6fa-fb6b2c750b97
        set srcintf "vl15-servers"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "GRP-DC"
        set dstaddr "all"
        set schedule "always"
        set service "DNS" "NTP"
        set nat enable
    next
    edit 37
        set name "ACCT-BANK-SFTP"
        set uuid dd680244-f30d-16ec-8d6c-2dd97d757bed
        set srcintf "vl15-servers"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "DFM-ACCT01"
        set dstaddr "BANK-SFTP"
        set schedule "always"
        set service "SSH"
        set logtraffic all
        set nat enable
        set comments "EX-01 positive pay upload"
    next
    edit 11
        set name "VOICE-SIP"
        set uuid 335bff98-b8a5-16c9-86ac-c8e8deba75a7
        set srcintf "vl20-voice"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-VOICE"
        set dstaddr "SIP-PROVIDER"
        set schedule "always"
        set service "SIP-TLS" "RTP-PROVIDER"
        set nat enable
    next
    edit 12
        set name "HIST-TO-SQL"
        set uuid bbfb8dd2-ec78-1ba8-b46c-d0c67e7467ee
        set srcintf "vl40-scada"
        set dstintf "vl30-meas"
        set action accept
        set srcaddr "SCADA-HIST01"
        set dstaddr "MEAS-SQL01"
        set schedule "always"
        set service "MSSQL"
    next
    edit 13
        set name "POLL-FIELD"
        set uuid 1c292f2e-eef8-15e1-a586-0cedff5b0f98
        set srcintf "vl40-scada"
        set dstintf "FIELD-APN"
        set action accept
        set srcaddr "GRP-POLLERS"
        set dstaddr "NET-FIELD-APN"
        set schedule "always"
        set service "ROC-4000" "MODBUS-502"
        set logtraffic all
    next
    edit 14
        set name "ENG-FIELD"
        set uuid 363ffacf-0fbe-1d47-8144-01c5d93410ea
        set srcintf "vl40-scada"
        set dstintf "FIELD-APN"
        set action accept
        set srcaddr "SCADA-ENG01"
        set dstaddr "NET-FIELD-APN"
        set schedule "always"
        set service "ROC-4000" "MODBUS-502" "HTTPS"
        set logtraffic all
    next
    edit 15
        set name "FIELD-CRYOUT"
        set uuid b69fc1a3-db2b-1657-ac79-6b609951f608
        set srcintf "FIELD-APN"
        set dstintf "vl40-scada"
        set action accept
        set srcaddr "NET-FIELD-APN"
        set dstaddr "GRP-POLLERS"
        set schedule "always"
        set service "CRYOUT-4001"
        set logtraffic disable
        set comments "logging off 06/2025, filling log disk"
    next
    edit 16
        set name "MEMBER-AD"
        set uuid 318b68f0-433e-1a9a-9739-97d59fca1c62
        set srcintf "vl30-meas" "vl40-scada"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-MEAS" "NET-SCADA"
        set dstaddr "GRP-DC"
        set schedule "always"
        set service "SVC-AD"
        set logtraffic all
    next
    edit 17
        set name "LAB-AD-FILE"
        set uuid 7d8826f5-6d4b-1c8b-bc2c-aa34cea4bd3a
        set srcintf "vl254-transit"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-LAB"
        set dstaddr "GRP-DC" "DFM-FS01"
        set schedule "always"
        set service "SVC-AD"
    next
    edit 18
        set name "LAB-MEAS-RESULTS"
        set uuid e1b919fc-1641-169c-a1cd-a8d664aee171
        set srcintf "vl254-transit"
        set dstintf "vl30-meas"
        set action accept
        set srcaddr "all"
        set dstaddr "MEAS-APP01"
        set schedule "always"
        set service "TCP-8443"
        set logtraffic all
        set comments "re-pointed to transit after lab moved to core sw"
    next
    edit 44
        set name "TEMP-GC-VENDOR"
        set uuid 04bf1b07-3c95-1ace-b500-2f969b1c844b
        set srcintf "vl254-transit"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "GRP-GC-INSTR"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set nat enable
        set comments "EX-02 GC controller upgrade, remote support. J Fowler"
    next
    edit 19
        set name "RPT-SFTP"
        set uuid 85edd116-b336-1299-bf84-7d54f408f329
        set srcintf "vl30-meas"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "MEAS-RPT01"
        set dstaddr "DMZ-SFTP01"
        set schedule "always"
        set service "SSH"
        set logtraffic all
    next
    edit 20
        set name "WEB-API"
        set uuid 3f2a8350-c948-15f4-b51e-15f35ed8ba73
        set srcintf "vl60-dmz"
        set dstintf "vl30-meas"
        set action accept
        set srcaddr "DMZ-WEB01"
        set dstaddr "MEAS-RPT01"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "opened up during portal cutover 01/2026"
    next
    edit 21
        set name "DMZ-UPDATES"
        set uuid d2361e8b-acb4-1538-a8a4-7b8a55bf0a8f
        set srcintf "vl60-dmz"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-DMZ"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 22
        set name "INET-WEB"
        set uuid f9420d16-71bf-1b62-8ede-c34937dcd132
        set srcintf "virtual-wan-link"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-WEB"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set logtraffic all
    next
    edit 23
        set name "INET-SFTP"
        set uuid 5a7f5339-5537-156c-882c-c872833a04c4
        set srcintf "virtual-wan-link"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "GRP-CUSTOMER-SFTP"
        set dstaddr "VIP-SFTP"
        set schedule "always"
        set service "SSH"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set logtraffic all
    next
    edit 41
        set name "GUEST-INTERNAL-DENY"
        set uuid efd63ce6-c2f4-1e74-9c1b-1ef126633268
        set srcintf "vl70-guest"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "GRP-INTERNAL"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 24
        set name "GUEST-INET"
        set uuid 7cdbd273-952c-176d-a7d6-8f2cf988e0ca
        set srcintf "vl70-guest"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-GUEST"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set nat enable
    next
    edit 25
        set name "JUMP-ADMIN"
        set uuid 52522ae2-4cae-1950-b5b7-1b807a66923c
        set srcintf "vl99-mgmt"
        set dstintf "vl15-servers" "vl30-meas" "vl40-scada" "vl60-dmz" "vl254-transit"
        set action accept
        set srcaddr "MGMT-JUMP01"
        set dstaddr "NET-SERVERS" "NET-MEAS" "NET-SCADA" "NET-DMZ" "NET-LAB" "NET-FACILITIES"
        set schedule "always"
        set service "SSH" "HTTPS" "RDP"
        set logtraffic all
    next
    edit 26
        set name "SYSLOG-IN"
        set uuid 5be83973-63c0-16e2-beff-fdb8678a8f4e
        set srcintf "vl15-servers" "vl30-meas" "vl40-scada" "vl60-dmz"
        set dstintf "vl99-mgmt"
        set action accept
        set srcaddr "GRP-SYSLOG-SRC"
        set dstaddr "MGMT-LOG01"
        set schedule "always"
        set service "SYSLOG"
        set logtraffic all
    next
    edit 27
        set name "BACKUP"
        set uuid 582d4f18-d111-10e0-ad87-bb2dffbb23e7
        set srcintf "vl15-servers"
        set dstintf "vl30-meas" "vl40-scada" "vl254-transit"
        set action accept
        set srcaddr "DFM-BKP01"
        set dstaddr "GRP-BACKUP-TARGETS"
        set schedule "always"
        set service "SVC-VEEAM"
        set logtraffic all
    next
    edit 28
        set name "NVR-CLOUD"
        set uuid e99c2a99-2cd5-1393-a920-87ea6d773dd3
        set srcintf "vl254-transit"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "FAC-NVR01"
        set dstaddr "FQDN-VIDEO-CLOUD"
        set schedule "always"
        set service "HTTPS"
        set nat enable
    next
    edit 29
        set name "FAC-NTP"
        set uuid 381d6d18-d4a7-1a6f-bf4d-711b8ebea8ca
        set srcintf "vl254-transit"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-FACILITIES"
        set dstaddr "GRP-DC"
        set schedule "always"
        set service "NTP"
    next
    edit 31
        set name "MGMT-AD"
        set uuid 4fdcb5a2-e5a2-18da-b173-4d272313bb5d
        set srcintf "vl99-mgmt"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-MGMT"
        set dstaddr "GRP-DC"
        set schedule "always"
        set service "SVC-AD"
    next
    edit 30
        set name "MGMT-INET"
        set uuid 5f8832b5-1d38-1c9b-9323-0ccc97d2c83d
        set srcintf "vl99-mgmt"
        set dstintf "virtual-wan-link"
        set action accept
        set srcaddr "NET-MGMT"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set ips-sensor "default"
        set logtraffic all
        set nat enable
    next
    edit 32
        set name "VPN-STAFF-FILE"
        set uuid 10cb5138-0953-15e3-8ac0-e62a69d66c9b
        set srcintf "RA-VPN"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "NET-RA-VPN"
        set dstaddr "GRP-DC" "DFM-FS01"
        set schedule "always"
        set service "SVC-AD"
        set groups "VPN-Staff"
    next
    edit 33
        set name "VPN-STAFF-WEB"
        set uuid 26e19e9c-a3d4-139e-8422-89a245f200fb
        set srcintf "RA-VPN"
        set dstintf "vl15-servers" "vl30-meas"
        set action accept
        set srcaddr "NET-RA-VPN"
        set dstaddr "DFM-ACCT01" "MEAS-APP01" "MEAS-RPT01"
        set schedule "always"
        set service "HTTPS"
        set groups "VPN-Staff"
    next
    edit 34
        set name "VPN-TECHS-ENG"
        set uuid 3a00f95d-f0e6-13ac-bc7f-8a9e739bd6a6
        set srcintf "RA-VPN"
        set dstintf "vl40-scada"
        set action accept
        set srcaddr "NET-RA-VPN"
        set dstaddr "SCADA-ENG01"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set groups "VPN-Techs"
    next
    edit 35
        set name "VPN-ADMINS-JUMP"
        set uuid 7e6664af-cf93-19b4-bc58-15446ad1175b
        set srcintf "RA-VPN"
        set dstintf "vl99-mgmt"
        set action accept
        set srcaddr "NET-RA-VPN"
        set dstaddr "MGMT-JUMP01"
        set schedule "always"
        set service "SSH" "RDP"
        set logtraffic all
        set groups "VPN-Admins"
    next
    edit 40
        set name "SCADA-INET-DENY"
        set uuid 73791bcc-0ed0-1167-89e0-de1bb9b1fd8a
        set srcintf "vl40-scada"
        set dstintf "virtual-wan-link"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 2
        set status disable
        set name "SSLVPN-OLD"
        set uuid b0f3762b-3ed4-1a0e-8828-a1e80b8a614a
        set srcintf "ssl.root"
        set dstintf "vl15-servers"
        set action accept
        set srcaddr "SSLVPN-POOL-OLD"
        set dstaddr "GRP-DC" "DFM-FS01"
        set schedule "always"
        set service "ALL"
        set groups "VPN-Staff"
        set comments "Disabled 03/22/2025 annual verification"
    next
    edit 36
        set status disable
        set name "FTPS-LEGACY"
        set uuid 9e4202fe-baa5-165f-b8a1-c272a0c3ccf1
        set srcintf "virtual-wan-link"
        set dstintf "vl60-dmz"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-FTPS-OLD"
        set schedule "always"
        set service "FTPS-990"
        set comments "Disabled 03/22/2025 annual verification"
    next
end
config router static
    edit 1
        set distance 1
        set sdwan-zone "virtual-wan-link"
    next
    edit 2
        set dst 10.120.0.0 255.255.0.0
        set device "FIELD-APN"
    next
    edit 3
        set dst 10.20.50.0 255.255.255.0
        set gateway 10.20.254.2
        set device "vl254-transit"
        set comment "LAB on core switch"
    next
    edit 4
        set dst 10.20.80.0 255.255.255.0
        set gateway 10.20.254.2
        set device "vl254-transit"
        set comment "FACILITIES on core switch"
    next
end
config log syslogd setting
    set status enable
    set server "10.20.99.15"
end
config log setting
    set fwpolicy-implicit-log enable
    set local-in-deny-unicast enable
end
```

## DFM-FW01\_policy\_hits\_2026-03-16.csv

[Open the file](inputs/DFM-FW01_policy_hits_2026-03-16.csv) · CSV table, 3 KB

| seq | policyid | name | status | action | hit\_count | mbytes | last\_used | counters\_since |
|---|---|---|---|---|---|---|---|---|
| 1 | 4 | USERS-AD-FILE | enable | accept | 48211907 | 3911204 | 2026-03-16 06:58:41 | 2025-03-29 |
| 2 | 5 | USERS-ACCT | enable | accept | 1204418 | 88120 | 2026-03-16 06:51:02 | 2025-03-29 |
| 3 | 6 | USERS-MEAS-WEB | enable | accept | 3390277 | 241873 | 2026-03-16 06:58:33 | 2025-03-29 |
| 4 | 43 | OPS-DESK-HIST | enable | accept | 61934 | 20417 | 2026-03-16 06:44:19 | 2025-03-29 |
| 5 | 7 | USERS-DMZ-WEB | enable | accept | 40122 | 1906 | 2026-03-13 16:20:55 | 2025-03-29 |
| 6 | 8 | USERS-NVR | enable | accept | 18830 | 96410 | 2026-03-16 06:30:10 | 2025-03-29 |
| 7 | 1 | USERS-INET | enable | accept | 90417733 | 14220911 | 2026-03-16 06:59:58 | 2025-03-29 |
| 8 | 9 | SRV-INET | enable | accept | 2217034 | 610388 | 2026-03-16 06:59:12 | 2025-03-29 |
| 9 | 10 | DC-DNS-NTP | enable | accept | 30911840 | 5220 | 2026-03-16 06:59:59 | 2025-03-29 |
| 10 | 37 | ACCT-BANK-SFTP | enable | accept | 512 | 38 | 2026-03-13 15:02:27 | 2025-03-29 |
| 11 | 11 | VOICE-SIP | enable | accept | 882140 | 74205 | 2026-03-16 06:57:20 | 2025-03-29 |
| 12 | 12 | HIST-TO-SQL | enable | accept | 1048822 | 402110 | 2026-03-16 06:59:31 | 2025-03-29 |
| 13 | 13 | POLL-FIELD | enable | accept | 27440915 | 51880 | 2026-03-16 06:59:58 | 2025-03-29 |
| 14 | 14 | ENG-FIELD | enable | accept | 20144 | 3312 | 2026-03-13 14:41:09 | 2025-03-29 |
| 15 | 15 | FIELD-CRYOUT | enable | accept | 6120447 | 8120 | 2026-03-16 06:59:47 | 2025-03-29 |
| 16 | 16 | MEMBER-AD | enable | accept | 7711203 | 9240 | 2026-03-16 06:59:50 | 2025-03-29 |
| 17 | 17 | LAB-AD-FILE | enable | accept | 2098114 | 117302 | 2026-03-16 06:58:08 | 2025-03-29 |
| 18 | 18 | LAB-MEAS-RESULTS | enable | accept | 40981 | 1277 | 2026-03-16 06:15:04 | 2025-03-29 |
| 19 | 44 | TEMP-GC-VENDOR | enable | accept | 8846 | 5931 | 2025-11-20 15:37:46 | 2025-03-29 |
| 20 | 19 | RPT-SFTP | enable | accept | 5208 | 61240 | 2026-03-16 05:00:14 | 2025-03-29 |
| 21 | 20 | WEB-API | enable | accept | 912663 | 44718 | 2026-03-16 06:59:22 | 2025-03-29 |
| 22 | 21 | DMZ-UPDATES | enable | accept | 611309 | 40122 | 2026-03-16 06:54:37 | 2025-03-29 |
| 23 | 22 | INET-WEB | enable | accept | 4811206 | 209114 | 2026-03-16 06:59:55 | 2025-03-29 |
| 24 | 23 | INET-SFTP | enable | accept | 77120 | 60118 | 2026-03-16 06:31:40 | 2025-03-29 |
| 25 | 41 | GUEST-INTERNAL-DENY | enable | deny | 15220 | 1 | 2026-03-13 11:08:51 | 2025-03-29 |
| 26 | 24 | GUEST-INET | enable | accept | 1808214 | 712204 | 2026-03-13 17:12:30 | 2025-03-29 |
| 27 | 25 | JUMP-ADMIN | enable | accept | 30447 | 11208 | 2026-03-13 16:55:18 | 2025-03-29 |
| 28 | 26 | SYSLOG-IN | enable | accept | 22013887 | 30611 | 2026-03-16 06:59:59 | 2025-03-29 |
| 29 | 27 | BACKUP | enable | accept | 204118 | 18220440 | 2026-03-16 02:48:03 | 2025-03-29 |
| 30 | 28 | NVR-CLOUD | enable | accept | 302118 | 4480211 | 2026-03-16 06:59:40 | 2025-03-29 |
| 31 | 29 | FAC-NTP | enable | accept | 811406 | 120 | 2026-03-16 06:59:44 | 2025-03-29 |
| 32 | 31 | MGMT-AD | enable | accept | 1440902 | 1811 | 2026-03-16 06:59:36 | 2025-03-29 |
| 33 | 30 | MGMT-INET | enable | accept | 212077 | 90311 | 2026-03-16 06:40:26 | 2025-03-29 |
| 34 | 32 | VPN-STAFF-FILE | enable | accept | 3022719 | 188204 | 2026-03-16 06:57:49 | 2025-03-29 |
| 35 | 33 | VPN-STAFF-WEB | enable | accept | 410822 | 30117 | 2026-03-16 06:49:15 | 2025-03-29 |
| 36 | 34 | VPN-TECHS-ENG | enable | accept | 2206 | 14208 | 2026-03-15 21:16:33 | 2025-03-29 |
| 37 | 35 | VPN-ADMINS-JUMP | enable | accept | 1190 | 9033 | 2026-03-15 19:22:07 | 2025-03-29 |
| 38 | 40 | SCADA-INET-DENY | enable | deny | 93127 | 6 | 2026-03-16 06:20:37 | 2025-03-29 |
| 39 | 2 | SSLVPN-OLD | disable | accept | 0 | 0 | never | 2025-03-29 |
| 40 | 36 | FTPS-LEGACY | disable | accept | 0 | 0 | never | 2025-03-29 |

## DFM-NS-02-F1\_Segmentation\_Verification\_2026.xlsx

[Open the file](inputs/DFM-NS-02-F1_Segmentation_Verification_2026.xlsx) · Excel workbook, 14 KB

**Sheet: Cover**

| Segmentation Verification 2026 |   |
|---|---|
| Deep Fork Measurement Services, LLC, Oklahoma City |   |
| Form | DFM-NS-02-F1 |
| Standard | DFM-NS-02 Rev C, 02/02/2026 |
| Previous verification | 03/22/2025 |
| Firewall | DFM-FW01, FortiGate 100F |
| Firewall export reviewed (file, date) |   |
| Core switch | DFM-CORE01, Catalyst 9300 |
| Switch export reviewed (file, date) |   |
| Verified by |   |
| Date verified |   |
| Approved by | Amanda Jones, Operations Manager |
| Date approved |   |
| Results | As found |
| Rows checked |   |
| PASS |   |
| FAIL |   |
| Expected FAIL after changes |   |
| Findings: High / Medium / Low |   |
| Firewall policies reviewed |   |
| Statement of result |   |

**Sheet: Flow Matrix**

| Flow matrix |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ref | Source | Destination / requirement | Service | Required | Enforced by (firewall / core switch) | Deciding policy ID, ACL line or setting | As found | Result | Finding no. | Expected result after changes | Notes |
| A-01 | USERS | DFM-DC01, DFM-DC02, DFM-FS01, DFM-PRINT01 | AD; tcp 9100 | Allow |   |   |   |   |   |   |   |
| A-02 | USERS | DFM-ACCT01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-03 | USERS | MEAS-APP01, MEAS-RPT01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-04 | USERS | DMZ-WEB01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-05 | USERS | FAC-NVR01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-06 | USERS | INTERNET | tcp 80, 443; udp 3478-3481 | Allow |   |   |   |   |   |   |   |
| A-07 | SERVERS | INTERNET | tcp 80, 443 | Allow |   |   |   |   |   |   |   |
| A-08 | DFM-DC01, DFM-DC02 | INTERNET | DNS; NTP | Allow |   |   |   |   |   |   |   |
| A-09 | VOICE | SIP provider, 192.0.2.128/27 | tcp 5061; udp 10000-20000 | Allow |   |   |   |   |   |   |   |
| A-10 | SCADA-HIST01 | MEAS-SQL01 | tcp 1433 | Allow |   |   |   |   |   |   |   |
| A-11 | SCADA-POLL01, SCADA-POLL02 | FIELD | tcp 4000, 502 | Allow |   |   |   |   |   |   |   |
| A-12 | SCADA-ENG01 | FIELD | tcp 4000, 502, 443 | Allow |   |   |   |   |   |   |   |
| A-13 | FIELD | SCADA-POLL01, SCADA-POLL02 | tcp 4001 | Allow |   |   |   |   |   |   |   |
| A-14 | MEAS | DFM-DC01, DFM-DC02 | AD | Allow |   |   |   |   |   |   |   |
| A-15 | SCADA | DFM-DC01, DFM-DC02 | AD | Allow |   |   |   |   |   |   |   |
| A-16 | LAB | DFM-DC01, DFM-DC02, DFM-FS01 | AD | Allow |   |   |   |   |   |   |   |
| A-17 | LAB-LIMS01 | MEAS-APP01 | tcp 8443 | Allow |   |   |   |   |   |   |   |
| A-18 | LAB-LIMS01 | FAC-ENV01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-19 | MEAS-RPT01 | DMZ-SFTP01 | tcp 22 | Allow |   |   |   |   |   |   |   |
| A-20 | DMZ-WEB01 | MEAS-RPT01 | tcp 8443 | Allow |   |   |   |   |   |   |   |
| A-21 | DMZ | INTERNET | tcp 443; DNS | Allow |   |   |   |   |   |   |   |
| A-22 | INTERNET | DMZ-WEB01 (198.51.100.19) | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-23 | Customer SFTP list | DMZ-SFTP01 (198.51.100.20) | tcp 22 | Allow |   |   |   |   |   |   |   |
| A-24 | GUEST | INTERNET | tcp 80, 443; DNS | Allow |   |   |   |   |   |   |   |
| A-25 | MGMT-JUMP01 | SERVERS, MEAS, SCADA, DMZ | tcp 22, 443, 3389 | Allow |   |   |   |   |   |   |   |
| A-26 | MGMT-JUMP01 | LAB, FACILITIES | tcp 22, 443, 3389 | Allow |   |   |   |   |   |   |   |
| A-27 | SERVERS, MEAS, SCADA, DMZ | MGMT-LOG01 | udp 514 | Allow |   |   |   |   |   |   |   |
| A-28 | LAB, FACILITIES | MGMT-LOG01 | udp 514 | Allow |   |   |   |   |   |   |   |
| A-29 | DFM-BKP01 | MEAS-APP01, MEAS-SQL01, MEAS-RPT01 | VEEAM | Allow |   |   |   |   |   |   |   |
| A-30 | DFM-BKP01 | SCADA-POLL01, SCADA-POLL02, SCADA-HIST01 | VEEAM | Allow |   |   |   |   |   |   |   |
| A-31 | DFM-BKP01 | LAB-LIMS01 | VEEAM | Allow |   |   |   |   |   |   |   |
| A-32 | FAC-NVR01 | INTERNET, \*.cloud.lookoutvms.example | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-33 | FACILITIES | DFM-DC01, DFM-DC02 | NTP | Allow |   |   |   |   |   |   |   |
| A-34 | MGMT | DFM-DC01, DFM-DC02 | AD | Allow |   |   |   |   |   |   |   |
| A-35 | MGMT | INTERNET | tcp 80, 443 | Allow |   |   |   |   |   |   |   |
| A-36 | VPN-Staff | DFM-DC01, DFM-DC02, DFM-FS01 | AD | Allow |   |   |   |   |   |   |   |
| A-37 | VPN-Staff | DFM-ACCT01, MEAS-APP01, MEAS-RPT01 | tcp 443 | Allow |   |   |   |   |   |   |   |
| A-38 | VPN-Techs | SCADA-ENG01 | tcp 3389 | Allow |   |   |   |   |   |   |   |
| A-39 | VPN-Admins | MGMT-JUMP01 | tcp 22, 3389 | Allow |   |   |   |   |   |   |   |
| D-01 | USERS | SCADA | Any | Deny |   |   |   |   |   |   |   |
| D-02 | USERS | LAB | Any | Deny |   |   |   |   |   |   |   |
| D-03 | USERS | MGMT | Any | Deny |   |   |   |   |   |   |   |
| D-04 | USERS | FIELD | Any | Deny |   |   |   |   |   |   |   |
| D-05 | USERS | FACILITIES | Any, except A-05 | Deny |   |   |   |   |   |   |   |
| D-06 | GUEST | All internal zones | Any | Deny |   |   |   |   |   |   |   |
| D-07 | VOICE | All internal zones | Any | Deny |   |   |   |   |   |   |   |
| D-08 | SERVERS | SCADA | Any, except A-30 | Deny |   |   |   |   |   |   |   |
| D-09 | MEAS | SCADA | Any | Deny |   |   |   |   |   |   |   |
| D-10 | MEAS | INTERNET | Any | Deny |   |   |   |   |   |   |   |
| D-11 | SCADA | INTERNET | Any | Deny |   |   |   |   |   |   |   |
| D-12 | SCADA | MEAS | Any, except A-10 | Deny |   |   |   |   |   |   |   |
| D-13 | FIELD | MEAS, SERVERS, INTERNET | Any | Deny |   |   |   |   |   |   |   |
| D-14 | FIELD | SCADA | Any, except A-13 | Deny |   |   |   |   |   |   |   |
| D-15 | DMZ | SERVERS | Any | Deny |   |   |   |   |   |   |   |
| D-16 | DMZ | SCADA | Any | Deny |   |   |   |   |   |   |   |
| D-17 | DMZ | MEAS | Any, except A-20 | Deny |   |   |   |   |   |   |   |
| D-18 | LAB | SCADA | Any | Deny |   |   |   |   |   |   |   |
| D-19 | LAB | INTERNET | Any | Deny |   |   |   |   |   |   |   |

… (15 more rows in the original file)

**Sheet: Policy Review**

| Firewall policy review, in policy order |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Seq | Policy ID | Name | Status | Source interface | Destination interface | Source | Destination | Service | Log setting | Serves (flow or exception ref) | C-05 logging met (Y / N / n/a) | Last used | Disposition | Finding no. | Notes |

**Sheet: Findings**

| Findings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| No. | Severity | Flow / policy refs | What was found | Cause | Fix | In change script (Y / N) | Owner | Target date | Status |

## DFM-NS-02\_Network\_Segmentation\_Standard\_RevC.docx

[Open the file](inputs/DFM-NS-02_Network_Segmentation_Standard_RevC.docx) · Word document, 161 KB

**Network Segmentation Standard**

Deep Fork Measurement Services, LLC, Oklahoma City

| **Document** | **Revision** | **Date**   | **Prepared by** | **Approved by**                  |
|--------------|--------------|------------|-----------------|----------------------------------|
| DFM-NS-02    | C            | 02/02/2026 | Hassan Kowalski | Amanda Jones, Operations Manager |

#### 1. Purpose and scope

This standard sets out which parts of the Deep Fork network may talk to each other, and how that is checked each year. It covers the Oklahoma City office, shop and lab (31 staff), the field telemetry network and remote access. IPv6 is not in use.

#### 2. Architecture

Two devices enforce segmentation. The firewall, DFM-FW01, is the gateway for every zone except LAB and FACILITIES. The core switch, DFM-CORE01, routes those two zones, keeps them apart with the inbound ACLs LAB-IN and FAC-IN, and passes everything else to the firewall over the transit VLAN. LAB and FACILITIES traffic therefore reaches the firewall on the same interface, vl254-transit.

(picture)

#### 3. Zones

| **Zone**   | **VLAN** | **Subnet**     | **Firewall interface** | **Gateway** | **Contents**                                                                |
|------------|----------|----------------|------------------------|-------------|-----------------------------------------------------------------------------|
| USERS      | 10       | 10.20.10.0/24  | vl10-users             | Firewall    | Staff desktops, laptops and wireless                                        |
| SERVERS    | 15       | 10.20.15.0/24  | vl15-servers           | Firewall    | Domain controllers, file, print, accounting, backup                         |
| VOICE      | 20       | 10.20.20.0/24  | vl20-voice             | Firewall    | Desk phones                                                                 |
| MEAS       | 30       | 10.20.30.0/24  | vl30-meas              | Firewall    | Measurement application, SQL and reporting                                  |
| SCADA      | 40       | 10.20.40.0/24  | vl40-scada             | Firewall    | Polling hosts, historian, engineering workstation                           |
| LAB        | 50       | 10.20.50.0/24  | vl254-transit          | Core switch | Gas chromatographs, LIMS, bench workstations                                |
| DMZ        | 60       | 10.20.60.0/24  | vl60-dmz               | Firewall    | Customer web portal and SFTP                                                |
| GUEST      | 70       | 10.20.70.0/24  | vl70-guest             | Firewall    | Visitor wireless                                                            |
| FACILITIES | 80       | 10.20.80.0/24  | vl254-transit          | Core switch | Cameras, recorder, doors, UPS, room sensors                                 |
| MGMT       | 99       | 10.20.99.0/24  | vl99-mgmt              | Firewall    | Switch, hypervisor and firewall management, jump host, log server           |
| FIELD      | \-       | 10.120.0.0/16  | FIELD-APN              | Firewall    | Flow computers at well pads and meter stations (carrier private APN, IPsec) |
| VPN        | \-       | 10.20.200.0/24 | RA-VPN                 | Firewall    | Remote access VPN clients, by group: VPN-Staff, VPN-Techs, VPN-Admins       |
| INTERNET   | \-       | any other      | virtual-wan-link       | Firewall    | Two ISP circuits                                                            |

#### 4. Named hosts

| **Host**     | **Address** | **Zone**   | **Role**                                         |
|--------------|-------------|------------|--------------------------------------------------|
| DFM-DC01     | 10.20.15.11 | SERVERS    | Domain controller, DNS, NTP                      |
| DFM-DC02     | 10.20.15.12 | SERVERS    | Domain controller, DNS, NTP                      |
| DFM-FS01     | 10.20.15.20 | SERVERS    | File server                                      |
| DFM-ACCT01   | 10.20.15.25 | SERVERS    | Accounting application                           |
| DFM-PRINT01  | 10.20.15.30 | SERVERS    | Print server                                     |
| DFM-BKP01    | 10.20.15.40 | SERVERS    | Veeam backup server                              |
| MEAS-APP01   | 10.20.30.10 | MEAS       | Measurement application                          |
| MEAS-SQL01   | 10.20.30.20 | MEAS       | Measurement database                             |
| MEAS-RPT01   | 10.20.30.30 | MEAS       | Reports and portal API (in service January 2026) |
| SCADA-POLL01 | 10.20.40.11 | SCADA      | Polling host A                                   |
| SCADA-POLL02 | 10.20.40.12 | SCADA      | Polling host B                                   |
| SCADA-HIST01 | 10.20.40.20 | SCADA      | Historian                                        |
| SCADA-ENG01  | 10.20.40.50 | SCADA      | Engineering workstation                          |
| LAB-LIMS01   | 10.20.50.10 | LAB        | Lab information system                           |
| LAB-GC01     | 10.20.50.21 | LAB        | Gas chromatograph, C6+                           |
| LAB-GC02     | 10.20.50.22 | LAB        | Gas chromatograph, C6+                           |
| LAB-GC03     | 10.20.50.23 | LAB        | Gas chromatograph, extended                      |
| DMZ-SFTP01   | 10.20.60.10 | DMZ        | Customer SFTP                                    |
| DMZ-WEB01    | 10.20.60.20 | DMZ        | Customer portal                                  |
| FAC-NVR01    | 10.20.80.10 | FACILITIES | Camera recorder                                  |
| FAC-DOOR01   | 10.20.80.15 | FACILITIES | Door controller                                  |
| FAC-UPS01    | 10.20.80.40 | FACILITIES | Server room UPS card                             |
| FAC-ENV01    | 10.20.80.45 | FACILITIES | Lab temperature and barometer gateway            |
| MGMT-JUMP01  | 10.20.99.10 | MGMT       | Jump host                                        |
| MGMT-LOG01   | 10.20.99.15 | MGMT       | Syslog and monitoring                            |

#### 5. Flows

Traffic between zones is denied unless it is listed in 5.1 or covered by a current exception in section 6. Replies to an approved flow are part of that flow. Traffic inside a zone is outside this standard.

##### 5.1 Approved flows

| **Ref** | **Source**                 | **Destination**                           | **Service**                | **Reason**                           |
|---------|----------------------------|-------------------------------------------|----------------------------|--------------------------------------|
| A-01    | USERS                      | DFM-DC01, DFM-DC02, DFM-FS01, DFM-PRINT01 | AD; tcp 9100               | Logon, file shares, printing         |
| A-02    | USERS                      | DFM-ACCT01                                | tcp 443                    | Accounting                           |
| A-03    | USERS                      | MEAS-APP01, MEAS-RPT01                    | tcp 443                    | Measurement data and reports         |
| A-04    | USERS                      | DMZ-WEB01                                 | tcp 443                    | Portal support                       |
| A-05    | USERS                      | FAC-NVR01                                 | tcp 443                    | Front desk camera view               |
| A-06    | USERS                      | INTERNET                                  | tcp 80, 443; udp 3478-3481 | Web and Teams                        |
| A-07    | SERVERS                    | INTERNET                                  | tcp 80, 443                | Updates and cloud services           |
| A-08    | DFM-DC01, DFM-DC02         | INTERNET                                  | DNS; NTP                   | Public DNS and time                  |
| A-09    | VOICE                      | SIP provider, 192.0.2.128/27              | tcp 5061; udp 10000-20000  | Phone service                        |
| A-10    | SCADA-HIST01               | MEAS-SQL01                                | tcp 1433                   | Historian pushes polled volumes      |
| A-11    | SCADA-POLL01, SCADA-POLL02 | FIELD                                     | tcp 4000, 502              | Polling                              |
| A-12    | SCADA-ENG01                | FIELD                                     | tcp 4000, 502, 443         | Flow computer configuration          |
| A-13    | FIELD                      | SCADA-POLL01, SCADA-POLL02                | tcp 4001                   | Report by exception                  |
| A-14    | MEAS                       | DFM-DC01, DFM-DC02                        | AD                         | Domain membership                    |
| A-15    | SCADA                      | DFM-DC01, DFM-DC02                        | AD                         | Domain membership                    |
| A-16    | LAB                        | DFM-DC01, DFM-DC02, DFM-FS01              | AD                         | Domain membership, results folders   |
| A-17    | LAB-LIMS01                 | MEAS-APP01                                | tcp 8443                   | Analysis results upload              |
| A-18    | LAB-LIMS01                 | FAC-ENV01                                 | tcp 443                    | Room conditions for analysis records |
| A-19    | MEAS-RPT01                 | DMZ-SFTP01                                | tcp 22                     | Customer statement delivery          |
| A-20    | DMZ-WEB01                  | MEAS-RPT01                                | tcp 8443                   | Portal data                          |
| A-21    | DMZ                        | INTERNET                                  | tcp 443; DNS               | Updates                              |
| A-22    | INTERNET                   | DMZ-WEB01 (198.51.100.19)                 | tcp 443                    | Customer portal                      |
| A-23    | Customer SFTP list         | DMZ-SFTP01 (198.51.100.20)                | tcp 22                     | Customer file pickup                 |
| A-24    | GUEST                      | INTERNET                                  | tcp 80, 443; DNS           | Visitor access                       |
| A-25    | MGMT-JUMP01                | SERVERS, MEAS, SCADA, DMZ                 | tcp 22, 443, 3389          | Administration                       |
| A-26    | MGMT-JUMP01                | LAB, FACILITIES                           | tcp 22, 443, 3389          | Administration                       |
| A-27    | SERVERS, MEAS, SCADA, DMZ  | MGMT-LOG01                                | udp 514                    | Central logs                         |
| A-28    | LAB, FACILITIES            | MGMT-LOG01                                | udp 514                    | Central logs                         |
| A-29    | DFM-BKP01                  | MEAS-APP01, MEAS-SQL01, MEAS-RPT01        | VEEAM                      | Nightly backup                       |
| A-30    | DFM-BKP01                  | SCADA-POLL01, SCADA-POLL02, SCADA-HIST01  | VEEAM                      | Nightly backup                       |
| A-31    | DFM-BKP01                  | LAB-LIMS01                                | VEEAM                      | Nightly backup                       |
| A-32    | FAC-NVR01                  | INTERNET, \*.cloud.lookoutvms.example     | tcp 443                    | Cloud video archive                  |
| A-33    | FACILITIES                 | DFM-DC01, DFM-DC02                        | NTP                        | Time                                 |
| A-34    | MGMT                       | DFM-DC01, DFM-DC02                        | AD                         | Domain membership                    |
| A-35    | MGMT                       | INTERNET                                  | tcp 80, 443                | Updates, vendor downloads            |
| A-36    | VPN-Staff                  | DFM-DC01, DFM-DC02, DFM-FS01              | AD                         | Remote file access                   |
| A-37    | VPN-Staff                  | DFM-ACCT01, MEAS-APP01, MEAS-RPT01        | tcp 443                    | Remote application access            |
| A-38    | VPN-Techs                  | SCADA-ENG01                               | tcp 3389                   | On-call techs                        |
| A-39    | VPN-Admins                 | MGMT-JUMP01                               | tcp 22, 3389               | Administrator remote access          |

##### 5.2 Prohibited flows

These are the paths that matter most and are checked by name each year. "Any service" applies to every row. All internal zones means every zone in section 3 except INTERNET and the source itself.

| **Ref** | **Source** | **Destination**         | **Except** |
|---------|------------|-------------------------|------------|
| D-01    | USERS      | SCADA                   | \-         |
| D-02    | USERS      | LAB                     | \-         |
| D-03    | USERS      | MGMT                    | \-         |
| D-04    | USERS      | FIELD                   | \-         |
| D-05    | USERS      | FACILITIES              | A-05       |
| D-06    | GUEST      | All internal zones      | \-         |
| D-07    | VOICE      | All internal zones      | \-         |
| D-08    | SERVERS    | SCADA                   | A-30       |
| D-09    | MEAS       | SCADA                   | \-         |
| D-10    | MEAS       | INTERNET                | \-         |
| D-11    | SCADA      | INTERNET                | \-         |
| D-12    | SCADA      | MEAS                    | A-10       |
| D-13    | FIELD      | MEAS, SERVERS, INTERNET | \-         |
| D-14    | FIELD      | SCADA                   | A-13       |
| D-15    | DMZ        | SERVERS                 | \-         |
| D-16    | DMZ        | SCADA                   | \-         |
| D-17    | DMZ        | MEAS                    | A-20       |
| D-18    | LAB        | SCADA                   | \-         |
| D-19    | LAB        | INTERNET                | \-         |
| D-20    | LAB        | FACILITIES              | A-18       |
| D-21    | LAB        | MEAS                    | A-17       |
| D-22    | FACILITIES | MEAS                    | \-         |
| D-23    | FACILITIES | LAB                     | \-         |
| D-24    | FACILITIES | SCADA                   | \-         |
| D-25    | FACILITIES | SERVERS                 | A-33       |
| D-26    | FACILITIES | INTERNET                | A-32       |
| D-27    | INTERNET   | All internal zones      | A-22, A-23 |
| D-28    | VPN-Staff  | SCADA, FIELD, MGMT      | \-         |
| D-29    | VPN-Techs  | All internal zones      | A-38       |

##### 5.3 Service names

| **Name** | **Ports**                                                                    |
|----------|------------------------------------------------------------------------------|
| AD       | tcp and udp 53, 88, 123, 389, 464; tcp 135, 445, 636, 3268-3269, 49152-65535 |
| VEEAM    | tcp 135, 445, 2500-3300, 6160, 6162, 49152-65535                             |
| DNS      | tcp and udp 53                                                               |
| NTP      | tcp and udp 123                                                              |

##### 5.4 Control checks

| **Ref** | **Requirement**                                                                                                                |
|---------|--------------------------------------------------------------------------------------------------------------------------------|
| C-01    | Firewall administration (HTTPS, SSH) is enabled on vl99-mgmt only and every administrator account is limited to MGMT addresses |
| C-02    | Core switch login is limited to MGMT addresses                                                                                 |
| C-03    | Core switch has layer 3 interfaces in VLANs 50, 80 and 254 only; its management port is in a separate VRF                      |
| C-04    | Traffic that reaches the firewall's implicit deny is logged                                                                    |
| C-05    | Every enabled policy to or from MEAS, SCADA, FIELD or DMZ logs all sessions                                                    |

#### 6. Exceptions register

An exception lets a flow run outside 5.1 until its expiry date. Only the Operations Manager can grant or extend one. Lines stay in the register until the policy is gone.

| **Ref** | **Flow**                                                        | **Reason**                                                              | **Requested by**                       | **Granted** | **Expires** |
|---------|-----------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------|-------------|-------------|
| EX-01   | DFM-ACCT01 to 192.0.2.77 (bank), tcp 22                         | Positive pay file upload                                                | Jose Bailey, Accounting                | 12/09/2024  | 12/31/2026  |
| EX-02   | Gas chromatographs to INTERNET, any service                     | Vendor remote support during GC controller upgrade                      | James Fowler, Lab                      | 09/15/2025  | 11/30/2025  |
| EX-03   | Ops desk PCs (10.20.10.31-33) to SCADA-HIST01, tcp 443 and 3389 | Historian trend screens, until the same screens are built on MEAS-RPT01 | Ebony Sullivan, Measurement Operations | 09/23/2024  | 06/30/2025  |

#### 7. Annual verification

1.  The check is made by tracing the exported firewall and switch configurations. Connection probes from each zone follow after any changes are in.

2.  Every row in 5.1, 5.2 and 5.4 is given a result. PASS means the whole row is as required. If any part of it is not, the row is FAIL. The result is as found on the export date. The result expected once the changes are in is recorded beside it.

3.  Every firewall policy, enabled or disabled, is tied to the 5.1 or 5.2 rows it serves or to a current exception, and given one disposition from 7.1.

4.  Failures with one cause are written up as one finding, with severity from 7.2, the fix, an owner and a target date.

##### 7.1 Policy dispositions

| **Disposition** | **When it applies**                                                                                                                                                                                  |
|-----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Keep            | Approved, matches what was approved, and logs as C-05 requires                                                                                                                                       |
| Correct         | Approved, but wider or narrower than approved, or not logging as C-05 requires                                                                                                                       |
| Disable         | Enabled without a current approval, and no traffic in the 30 days before the export                                                                                                                  |
| Hold            | Enabled without a current approval, but with traffic in the 30 days before the export. Left running and out of the change script. Goes to the Operations Manager as an open finding to end or extend |
| Delete          | Already disabled at the previous verification                                                                                                                                                        |

##### 7.2 Severity

| **Severity** | **Meaning**                                                       |
|--------------|-------------------------------------------------------------------|
| High         | A prohibited path into MEAS, SCADA, FIELD or MGMT is open         |
| Medium       | Any other prohibited path is open, or an approved flow is blocked |
| Low          | Logging gaps and housekeeping                                     |

##### 7.3 Change script

Changes go in from one plain text file that can be pasted section by section: configuration backup, the changes for each device, commands to check each change, and rollback. Each change carries its finding number. Nothing is changed that a finding does not call for.

#### 8. Revision history

| **Rev** | **Date**   | **By**      | **Change**                                                                   |
|---------|------------|-------------|------------------------------------------------------------------------------|
| A       | 03/04/2024 | H. Kowalski | First issue                                                                  |
| B       | 04/07/2025 | H. Kowalski | Updated after 2025 verification. SSL VPN replaced by IPsec                   |
| C       | 02/02/2026 | H. Kowalski | Core switch replaced 01/17/2026. MEAS-RPT01 added to zones, flows and backup |
