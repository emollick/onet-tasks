# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW01\_7-4\_2795\_202602080610.conf

[Open the file](inputs/FW01_7-4_2795_202602080610.conf) · CONF file, 32 KB

```
#config-version=FGT60F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=asantiago
#conf_file_ver=182640117253018
#buildno=2795
#global_vdom=1
#password and key fields stripped before sharing - AS
config system global
    set admin-server-cert "self-sign"
    set admintimeout 30
    set alias "FW01"
    set hostname "FW01"
    set timezone "US/Eastern"
end
config system accprofile
    edit "prof_admin"
        set secfabgrp read-write
        set netgrp read-write
        set fwgrp read-write
        set vpngrp read-write
        set utmgrp read-write
    next
end
config system interface
    edit "wan1"
        set vdom "root"
        set ip 203.0.113.34 255.255.255.248
        set allowaccess ping https ssh
        set type physical
        set alias "Fiber"
        set role wan
        set snmp-index 1
    next
    edit "wan2"
        set vdom "root"
        set status down
        set type physical
        set role wan
        set snmp-index 2
    next
    edit "internal"
        set vdom "root"
        set type hard-switch
        set description "Trunk to SW01"
        set role lan
        set snmp-index 15
    next
    edit "OFFICE"
        set vdom "root"
        set dhcp-relay-service enable
        set ip 10.20.10.1 255.255.255.0
        set allowaccess ping https ssh http
        set dhcp-relay-ip "10.20.20.10"
        set role lan
        set snmp-index 20
        set interface "internal"
        set vlanid 10
    next
    edit "SERVERS"
        set vdom "root"
        set ip 10.20.20.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 21
        set interface "internal"
        set vlanid 20
    next
    edit "WAREHOUSE"
        set vdom "root"
        set dhcp-relay-service enable
        set ip 10.20.30.1 255.255.255.0
        set allowaccess ping
        set dhcp-relay-ip "10.20.20.10"
        set role lan
        set snmp-index 22
        set interface "internal"
        set vlanid 30
    next
    edit "VOICE"
        set vdom "root"
        set ip 10.20.40.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 23
        set interface "internal"
        set vlanid 40
    next
    edit "POS"
        set vdom "root"
        set ip 10.20.50.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 24
        set interface "internal"
        set vlanid 50
    next
    edit "REFRIG"
        set vdom "root"
        set ip 10.20.60.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 25
        set interface "internal"
        set vlanid 60
    next
    edit "CCTV"
        set vdom "root"
        set ip 10.20.70.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 26
        set interface "internal"
        set vlanid 70
    next
    edit "GUEST"
        set vdom "root"
        set ip 10.20.80.1 255.255.255.0
        set allowaccess ping
        set role lan
        set snmp-index 27
        set interface "internal"
        set vlanid 80
    next
    edit "MGMT"
        set vdom "root"
        set ip 10.20.99.1 255.255.255.0
        set allowaccess ping https ssh
        set role lan
        set snmp-index 28
        set interface "internal"
        set vlanid 99
    next
    edit "RA-VPN"
        set vdom "root"
        set type tunnel
        set snmp-index 31
        set interface "wan1"
    next
    edit "TOLEDO"
        set vdom "root"
        set type tunnel
        set snmp-index 32
        set interface "wan1"
    next
end
config system admin
    edit "admin"
        set accprofile "super_admin"
        set vdom "root"
        set password ENC <removed>
    next
    edit "asantiago"
        set trusthost1 10.20.99.0 255.255.255.0
        set accprofile "super_admin"
        set vdom "root"
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C36E84"
        set email-to "asantiago@fortgreenproduce.com"
        set password ENC <removed>
    next
    edit "netserv"
        set accprofile "super_admin"
        set vdom "root"
        set comments "Downriver Netserv"
        set password ENC <removed>
    next
end
config system dns
    set primary 9.9.9.9
    set secondary 149.112.112.112
end
config system ntp
    set ntpsync enable
    set server-mode disable
end
config system dhcp server
    edit 1
        set dns-server1 192.0.2.130
        set default-gateway 10.20.40.1
        set netmask 255.255.255.0
        set interface "VOICE"
        config ip-range
            edit 1
                set start-ip 10.20.40.20
                set end-ip 10.20.40.60
            next
        end
    next
    edit 2
        set dns-server1 9.9.9.9
        set default-gateway 10.20.80.1
        set netmask 255.255.255.0
        set interface "GUEST"
        config ip-range
            edit 1
                set start-ip 10.20.80.20
                set end-ip 10.20.80.200
            next
        end
    next
end
config firewall address
    edit "all"
        set uuid 283439cd-095e-14ed-ab97-24325a25aff0
    next
    edit "OFFICE-NET"
        set uuid 1d754968-f545-15c4-ba07-1664b13db81a
        set subnet 10.20.10.0 255.255.255.0
    next
    edit "SERVERS-NET"
        set uuid 257c53f5-0173-1171-b0e3-68af5a8f5b8a
        set subnet 10.20.20.0 255.255.255.0
    next
    edit "WAREHOUSE-NET"
        set uuid 9f7c0b78-191d-1567-b0f1-101286bbc3b2
        set subnet 10.20.30.0 255.255.255.0
    next
    edit "VOICE-NET"
        set uuid 3e97f109-1b27-13af-82b7-85c7d16eb91a
        set subnet 10.20.40.0 255.255.255.0
    next
    edit "POS-NET"
        set uuid a64a69bd-8fbf-1268-80b8-4c3d65598d0c
        set subnet 10.20.50.0 255.255.255.0
    next
    edit "REFRIG-NET"
        set uuid 94415b9e-6c9a-142b-83f1-d524c0aa6864
        set subnet 10.20.60.0 255.255.255.0
    next
    edit "CCTV-NET"
        set uuid 7eb41192-6267-11fc-a05e-a40898fe4299
        set subnet 10.20.70.0 255.255.255.0
    next
    edit "GUEST-NET"
        set uuid e186a6e0-c5d1-1a60-8857-3c586eb45281
        set subnet 10.20.80.0 255.255.255.0
    next
    edit "MGMT-NET"
        set uuid ebe239bb-92ae-12fd-8c1d-1ddda601c8f2
        set subnet 10.20.99.0 255.255.255.0
    next
    edit "DC01"
        set uuid 0b7b5da6-500e-11fd-8506-225119b97a41
        set subnet 10.20.20.10 255.255.255.255
    next
    edit "ERP-OLD"
        set uuid 77597910-7b0b-1d5a-a5ae-ae5844722109
        set subnet 10.20.20.12 255.255.255.255
        set comment "old ERP"
    next
    edit "FILE01"
        set uuid 2e9c1365-2fc8-1371-aea8-61a0975ac3c3
        set subnet 10.20.20.20 255.255.255.255
    next
    edit "FTP01"
        set uuid 33a6fdc8-85b0-1d84-a731-acf8df12bef4
        set subnet 10.20.20.22 255.255.255.255
        set comment "price list"
    next
    edit "EDI01"
        set uuid e8ea7f86-4e28-179b-90ae-f025a1e014ba
        set subnet 10.20.20.25 255.255.255.255
    next
    edit "TEMP01"
        set uuid f759c183-c8d5-14d0-98e6-ec8f33463a4b
        set subnet 10.20.20.35 255.255.255.255
    next
    edit "BKP01"
        set uuid 99174306-174c-1a77-a060-dd279532a76b
        set subnet 10.20.20.40 255.255.255.255
    next
    edit "NVR01"
        set uuid fcc29648-59c5-1cd8-8d75-750d85d549bd
        set subnet 10.20.70.10 255.255.255.255
    next
    edit "RACK-A"
        set uuid 9322bdf8-c8b8-104d-adfc-6e364a6fd87b
        set subnet 10.20.60.11 255.255.255.255
    next
    edit "RACK-B"
        set uuid be6cd931-e081-1d0f-bbe4-f35a65f3387b
        set subnet 10.20.60.12 255.255.255.255
    next
    edit "KHOLLIS-PC"
        set uuid 177fd423-4ca1-18d9-bdb6-1a841c47bc6d
        set subnet 10.20.10.31 255.255.255.255
    next
    edit "ADMIN-WS"
        set uuid cfe64550-d6d1-1f03-8ee0-34b1cb1098be
        set subnet 10.20.99.50 255.255.255.255
    next
    edit "ERP01"
        set uuid 70bc7ffc-4d2c-11c9-aaeb-426d0fe83627
        set subnet 10.20.20.15 255.255.255.255
    next
    edit "TOLEDO-LAN"
        set uuid 3ec8ada5-2de2-12f7-a5a9-6b2bb2480275
        set subnet 10.21.10.0 255.255.255.0
        set comment "Toledo cross-dock"
    next
    edit "EDI-TRADEBRIDGE"
        set uuid 1c3d7d72-ad00-123e-984f-532674fa4861
        set subnet 192.0.2.16 255.255.255.248
    next
    edit "EDI-LAKESHORE"
        set uuid 68ccc645-dd89-1b7f-8d62-0beaabcb3634
        set subnet 192.0.2.40 255.255.255.255
    next
    edit "EDI-MERIDIAN"
        set uuid b371262e-83f7-13e1-a211-04f43e79ee59
        set subnet 198.51.100.21 255.255.255.255
    next
    edit "GROWERS-COOP"
        set uuid e244431d-7d17-1aa1-8366-e752c4b94ebb
        set subnet 198.51.100.200 255.255.255.255
    next
    edit "VOICE-PROVIDER"
        set uuid 0256bcb8-63c1-13ae-b3d1-9138566f74e5
        set subnet 192.0.2.128 255.255.255.192
    next
    edit "CLOUD-BACKUP"
        set uuid cf78e03b-f477-12ab-b742-7eb610da88fe
        set subnet 192.0.2.64 255.255.255.224
    next
    edit "LABEL-PRINTERS"
        set uuid 88d57600-be12-13d9-872c-9b46723b7eee
        set type iprange
        set start-ip 10.20.30.21
        set end-ip 10.20.30.26
    next
    edit "RIPENING-CTRL"
        set uuid b223f6ab-fb74-1fab-83e4-43b2bf539773
        set type iprange
        set start-ip 10.20.60.21
        set end-ip 10.20.60.26
    next
    edit "RA-VPN-POOL"
        set uuid 0d567296-4654-1e24-ab13-44232e1e6942
        set type iprange
        set start-ip 10.20.200.10
        set end-ip 10.20.200.60
    next
end
config firewall addrgrp
    edit "EDI-PARTNERS"
        set uuid fbe103a8-9557-1319-9d1b-c68e7835fefa
        set member "EDI-TRADEBRIDGE" "EDI-LAKESHORE" "EDI-MERIDIAN"
    next
    edit "REFRIG-CONTROLLERS"
        set uuid 847c3703-f5e8-177e-bbd2-b7454610cfc5
        set member "RACK-A" "RACK-B" "RIPENING-CTRL"
    next
    edit "INTERNAL-NETS"
        set uuid 69519ec4-d45e-1774-b04c-3b87fd342a6d
        set member "OFFICE-NET" "SERVERS-NET" "WAREHOUSE-NET" "VOICE-NET" "POS-NET" "REFRIG-NET" "CCTV-NET" "MGMT-NET"
    next
    edit "RA-SPLIT"
        set uuid 077780cc-aeab-1dc1-ab40-7d06e682413e
        set member "OFFICE-NET" "SERVERS-NET" "REFRIG-NET"
    next
end
config firewall service custom
    edit "ALL"
        set category "General"
        set protocol IP
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "DNS"
        set tcp-portrange 53
        set udp-portrange 53
    next
    edit "NTP"
        set udp-portrange 123
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "FTP"
        set tcp-portrange 21
    next
    edit "TELNET"
        set tcp-portrange 23
    next
    edit "DHCP"
        set udp-portrange 67-68
    next
    edit "KERBEROS"
        set tcp-portrange 88 464
        set udp-portrange 88 464
    next
    edit "DCE-RPC"
        set tcp-portrange 135
    next
    edit "LDAP"
        set tcp-portrange 389
        set udp-portrange 389
    next
    edit "LDAPS"
        set tcp-portrange 636
    next
    edit "GC-3268"
        set tcp-portrange 3268-3269
    next
    edit "RPC-DYNAMIC"
        set tcp-portrange 49152-65535
    next
    edit "PRINT-9100"
        set tcp-portrange 9100
    next
    edit "MODBUS-TCP"
        set tcp-portrange 502
    next
    edit "ERP-8443"
        set tcp-portrange 8443
    next
    edit "AS2-4080"
        set tcp-portrange 4080
    next
    edit "NVR-8000"
        set tcp-portrange 8000
    next
    edit "SIP-TLS"
        set tcp-portrange 5061
    next
    edit "RTP-VOICE"
        set udp-portrange 16384-32767
    next
end
config firewall service group
    edit "AD-SERVICES"
        set member "DNS" "DHCP" "KERBEROS" "NTP" "DCE-RPC" "LDAP" "LDAPS" "SMB" "GC-3268" "RPC-DYNAMIC"
    next
end
config webfilter profile
    edit "default"
        set comment "Default web filtering."
    next
    edit "FGP-Web"
        set comment "Staff web"
    next
    edit "FGP-Guest"
        set comment "Guest Wi-Fi"
    next
end
config dnsfilter profile
    edit "default"
        set comment "Default dns filtering."
    next
end
config antivirus profile
    edit "default"
        set comment "Scan files and block viruses."
    next
end
config ips sensor
    edit "default"
        set comment "Prevent critical attacks."
    next
    edit "protect_http_server"
        set comment "Protect against HTTP server-side vulnerabilities."
    next
end
config firewall ssl-ssh-profile
    edit "certificate-inspection"
        set comment "Read-only SSL handshake inspection profile."
    next
end
config user fortitoken
    edit "FTKMOB5A11C2E071"
        set license "<removed>"
    next
    edit "FTKMOB5A11C2F4B8"
        set license "<removed>"
    next
    edit "FTKMOB5A11C30A6D"
        set license "<removed>"
    next
    edit "FTKMOB5A11C31E92"
        set license "<removed>"
    next
    edit "FTKMOB5A11C3273F"
        set license "<removed>"
    next
    edit "FTKMOB5A11C33B50"
        set license "<removed>"
    next
    edit "FTKMOB5A11C340C6"
        set license "<removed>"
    next
    edit "FTKMOB5A11C35D1B"
        set license "<removed>"
    next
    edit "FTKMOB5A11C36E84"
        set license "<removed>"
    next
end
config user local
    edit "asantiago"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C2E071"
        set email-to "asantiago@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "hking"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C2F4B8"
        set email-to "hking@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "khollis"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C30A6D"
        set email-to "khollis@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "mharvey"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C31E92"
        set email-to "mharvey@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "hreed"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C3273F"
        set email-to "hreed@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "glrc-tech1"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C33B50"
        set email-to "support@glreefercontrols.com"
        set passwd ENC <removed>
    next
    edit "orchardsoft-sup"
        set type password
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C340C6"
        set email-to "support@orchardsoft-erp.com"
        set passwd ENC <removed>
    next
    edit "jramos"
        set type password
        set email-to "jramos@fortgreenproduce.com"
        set passwd ENC <removed>
    next
    edit "camview-install"
        set type password
        set email-to "install@camview-detroit.com"
        set passwd ENC <removed>
    next
end
config user group
    edit "VPN-Staff"
        set member "hking" "khollis" "mharvey" "jramos" "hreed" "asantiago"
    next
    edit "VPN-Vendors"
        set member "glrc-tech1" "orchardsoft-sup" "camview-install"
    next
end
config vpn ipsec phase1-interface
    edit "RA-VPN"
        set type dynamic
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set mode-cfg enable
        set proposal aes256-sha256
        set dhgrp 20
        set eap enable
        set eap-identity send-request
        set comments "FortiClient. User group taken from the policies"
        set ipv4-start-ip 10.20.200.10
        set ipv4-end-ip 10.20.200.60
        set ipv4-netmask 255.255.255.0
        set dns-mode manual
        set ipv4-dns-server1 10.20.20.10
        set ipv4-split-include "RA-SPLIT"
        set psksecret ENC <removed>
    next
    edit "TOLEDO"
        set interface "wan1"
        set ike-version 2
        set peertype any
        set net-device disable
        set proposal aes256-sha256
        set dhgrp 14
        set remote-gw 203.0.113.178
        set psksecret ENC <removed>
    next
end
config vpn ipsec phase2-interface
    edit "RA-VPN"
        set phase1name "RA-VPN"
        set proposal aes256-sha256
        set dhgrp 20
    next
    edit "TOLEDO-p2"
        set phase1name "TOLEDO"
        set proposal aes256-sha256
        set dhgrp 14
        set src-subnet 10.20.0.0 255.255.0.0
        set dst-subnet 10.21.10.0 255.255.255.0
    next
end
config firewall vip
    edit "VIP-EDI01-AS2"
        set uuid 406b9003-d8af-1bf5-869b-13442e512fac
        set comment "AS2 from trading partners"
        set extip 203.0.113.35
        set mappedip "10.20.20.25"
        set extintf "wan1"
        set portforward enable
        set extport 4080
        set mappedport 4080
    next
    edit "VIP-ERP01-RDP"
        set uuid a73546d0-c076-17c3-9c12-c023b5353694
        set comment "OrchardSoft cutover support"
        set extip 203.0.113.35
        set mappedip "10.20.20.15"
        set extintf "wan1"
        set portforward enable
        set extport 3389
        set mappedport 3389
    next
    edit "VIP-NVR01"
        set uuid fb331f14-0da4-1ff7-8449-8ae9890bf30f
        set comment "Camera phone app"
        set extip 203.0.113.35
        set mappedip "10.20.70.10"
        set extintf "wan1"
        set portforward enable
        set extport 8000
        set mappedport 8000
    next
    edit "VIP-FTP01"
        set uuid 013e945c-888b-1573-a26f-b8aeca22583d
        set comment "Price list"
        set extip 203.0.113.35
        set mappedip "10.20.20.22"
        set extintf "wan1"
        set portforward enable
        set extport 21
        set mappedport 21
    next
    edit "VIP-RACK-A"
        set uuid c675a611-a1e9-19b2-8cc6-e6deee6fff3f
        set comment "GLRC rack controller"
        set extip 203.0.113.35
        set mappedip "10.20.60.11"
        set extintf "wan1"
        set portforward enable
        set extport 8081
        set mappedport 443
    next
end
config firewall policy
    edit 41
        set name "TEMP-ERP-CUTOVER"
        set uuid c5eb6799-f7dc-1863-8864-e14efbe91c55
        set srcintf "OFFICE" "WAREHOUSE" "SERVERS" "REFRIG" "CCTV" "MGMT"
        set dstintf "OFFICE" "WAREHOUSE" "SERVERS" "REFRIG" "CCTV" "MGMT"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "TEMP for ERP cutover 11/8. Take out after go-live. AS 10/27/25"
    next
    edit 1
        set name "OFFICE-to-Internet"
        set uuid 72c3097e-b373-1929-990f-d1ab6d47a30a
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
    next
    edit 2
        set name "WAREHOUSE-to-Internet"
        set uuid 1ccf5b1b-3ae1-1da7-88e7-4f3777aa9cc6
        set srcintf "WAREHOUSE"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
    next
    edit 3
        set name "SERVERS-to-Internet"
        set uuid 56b4cd02-9d51-1fb4-bc2c-4be95f774f91
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
    next
    edit 40
        set name "KH-Bank-Portal"
        set uuid b72e4421-2358-1de5-b902-f386d1a0d90d
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "KHOLLIS-PC"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
        set comments "Bank site trouble, no inspection. 7/2025"
    next
    edit 5
        set name "GUEST-to-Internet"
        set uuid 27c0dd00-9432-1954-89dc-8fd8af2fa05d
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "GUEST-NET"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic disable
        set nat enable
    next
    edit 44
        set name "GUEST-Block-Internal"
        set uuid f3578e23-5976-16ee-b370-d6fdfcf353c2
        set srcintf "GUEST"
        set dstintf "OFFICE" "SERVERS" "WAREHOUSE" "VOICE" "POS" "REFRIG" "CCTV" "MGMT"
        set srcaddr "GUEST-NET"
        set dstaddr "INTERNAL-NETS"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "S-20 guest stays outside"
    next
    edit 6
        set name "VOICE-to-Provider"
        set uuid a90eb811-58f8-166b-896b-962c0b11baeb
        set srcintf "VOICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "VOICE-NET"
        set dstaddr "VOICE-PROVIDER"
        set schedule "always"
        set service "SIP-TLS" "RTP-VOICE" "HTTPS" "DNS" "NTP"
        set logtraffic all
        set nat enable
        set comments "S-14"
    next
    edit 7
        set name "POS-to-Internet"
        set uuid 1f1761c8-b74a-1e56-bf7f-fd6de207d271
        set srcintf "POS"
        set dstintf "wan1"
        set action accept
        set srcaddr "POS-NET"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
        set comments "Card terminals"
    next
    edit 8
        set name "POS-to-DC01"
        set uuid 7af8c85f-dd0e-13ac-ab0d-79c4675eda09
        set srcintf "POS"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "POS-NET"
        set dstaddr "DC01"
        set schedule "always"
        set service "DNS" "NTP"
        set logtraffic all
        set comments "From old terminals"
    next
    edit 10
        set name "OFFICE-to-SERVERS"
        set uuid 74d02cd3-f839-1838-9b85-fc0b21bd4875
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "OFFICE-NET"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
    next
    edit 11
        set name "WAREHOUSE-to-ERP"
        set uuid 4ae574f8-5eeb-1ceb-b920-77fd09476719
        set srcintf "WAREHOUSE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "WAREHOUSE-NET"
        set dstaddr "ERP-OLD"
        set schedule "always"
        set service "TELNET"
        set logtraffic all
        set comments "Scanner terminal sessions"
    next
    edit 12
        set name "WAREHOUSE-to-DC01"
        set uuid 436a7501-409e-146b-894e-480a44fd4079
        set srcintf "WAREHOUSE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "WAREHOUSE-NET"
        set dstaddr "DC01"
        set schedule "always"
        set service "AD-SERVICES"
        set logtraffic all
        set comments "S-01"
    next
    edit 13
        set name "ERP-to-Label-Printers"
        set uuid 84040ca1-847e-1be9-aaf4-cb1f6cb53ce5
        set srcintf "SERVERS"
        set dstintf "WAREHOUSE"
        set action accept
        set srcaddr "ERP-OLD"
        set dstaddr "LABEL-PRINTERS"
        set schedule "always"
        set service "PRINT-9100"
        set logtraffic all
        set comments "S-05"
    next
    edit 14
        set name "TEMP01-to-REFRIG"
        set uuid d4e71f3f-63da-1772-b5f7-4dd25f91fa4d
        set srcintf "SERVERS"
        set dstintf "REFRIG"
        set action accept
        set srcaddr "TEMP01"
        set dstaddr "REFRIG-CONTROLLERS"
        set schedule "always"
        set service "MODBUS-TCP" "HTTPS"
        set logtraffic all
        set comments "S-10 cold chain record"
    next
    edit 15
        set name "OFFICE-to-NVR"
        set uuid 20c72d11-b215-1db5-845d-e561bd12350c
        set srcintf "OFFICE"
        set dstintf "CCTV"
        set action accept
        set srcaddr "OFFICE-NET"
        set dstaddr "NVR01"
        set schedule "always"
        set service "HTTPS" "NVR-8000"
        set logtraffic utm
        set comments "Camera viewing"
    next
    edit 16
        set name "OFFICE-to-MGMT"
        set uuid 414fdb22-1412-1a71-b384-4c39ec0f280a
        set srcintf "OFFICE"
        set dstintf "MGMT"
        set action accept
        set srcaddr "OFFICE-NET"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set comments "IT desk used to be on office VLAN"
    next
    edit 18
        set name "SERVERS-to-OFFICE"
        set uuid 4b0da803-c575-1a85-b1a4-8a08a92a42da
        set srcintf "SERVERS"
        set dstintf "OFFICE"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic disable
    next
    edit 42
        set name "ADMIN-WS-to-SERVERS"
        set uuid 6fda94e8-2173-1729-a155-7c9c0cd87d05
        set srcintf "MGMT"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "ADMIN-WS"
        set dstaddr "SERVERS-NET"
        set schedule "always"
        set service "RDP" "SSH" "HTTPS"
        set logtraffic all
        set comments "S-24"
    next
    edit 20
        set name "In-EDI-AS2"
        set uuid 5bc7346a-0647-1b82-a637-33eaea5b8845
        set srcintf "wan1"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-EDI01-AS2"
        set schedule "always"
        set service "AS2-4080"
        set logtraffic all
        set comments "S-07"
    next
    edit 21
        set name "In-ERP-RDP"
        set uuid 48fc6289-547e-18b5-bc9c-a490e151aaeb
        set srcintf "wan1"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-ERP01-RDP"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set comments "OrchardSoft cutover"
    next
    edit 22
        set name "In-NVR"
        set uuid a75a43b1-8730-1aea-aa7c-51032d824601
        set srcintf "wan1"
        set dstintf "CCTV"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-NVR01"
        set schedule "always"
        set service "NVR-8000"
        set logtraffic utm
        set comments "Phone app"
    next
    edit 23
        set status disable
        set name "In-FTP"
        set uuid 9ff9cc7f-27de-1abd-8179-814831f6d72c
        set srcintf "wan1"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-FTP01"
        set schedule "always"
        set service "FTP"
        set logtraffic utm
        set comments "off 6/13/25"
    next
    edit 24
        set name "In-RACK-A"
        set uuid d3d7fe4a-0397-18a6-9944-db142d78c691
        set srcintf "wan1"
        set dstintf "REFRIG"
        set action accept
        set srcaddr "all"
        set dstaddr "VIP-RACK-A"
        set schedule "always"
        set service "HTTPS"
        set logtraffic utm
        set comments "GLRC"
    next
    edit 26
        set name "VPN-Staff"
        set uuid 0c206fd8-4694-1de8-b014-3b507a7df4a3
        set srcintf "RA-VPN"
        set dstintf "SERVERS" "OFFICE"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set groups "VPN-Staff"
        set comments "Remote staff"
    next
    edit 27
        set name "VPN-Vendors"
        set uuid 5ae1dc74-3187-1ac0-bf37-e9a0526c6c11
        set srcintf "RA-VPN"
        set dstintf "SERVERS" "REFRIG" "CCTV"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set groups "VPN-Vendors"
        set comments "Remote vendors"
    next
    edit 30
        set name "to-Toledo"
        set uuid 00f47cc5-7094-1c0b-b18e-d9441402bbd3
        set srcintf "OFFICE" "SERVERS"
        set dstintf "TOLEDO"
        set action accept
        set srcaddr "all"
        set dstaddr "TOLEDO-LAN"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set comments "Toledo cross-dock"
    next
    edit 31
        set name "from-Toledo"
        set uuid 676e57ba-844e-1ba7-971b-d1261b3b5df7
        set srcintf "TOLEDO"
        set dstintf "OFFICE" "SERVERS"
        set action accept
        set srcaddr "TOLEDO-LAN"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set comments "Toledo cross-dock"
    next
    edit 33
        set name "EDI01-to-Partners"
        set uuid 7105587e-4eec-130f-909a-d72112c7af64
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "EDI01"
        set dstaddr "EDI-PARTNERS"
        set schedule "always"
        set service "HTTPS" "AS2-4080"
        set logtraffic all
        set nat enable
        set comments "S-08"
    next
    edit 34
        set name "EDI01-to-Growers-SFTP"
        set uuid 3a2661ec-557b-17be-9892-cf29befdaaad
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "EDI01"
        set dstaddr "GROWERS-COOP"
        set schedule "always"
        set service "SSH"
        set logtraffic all
        set nat enable
        set comments "S-09 season May-Oct"
    next
    edit 43
        set name "BKP01-to-Cloud-Backup"
        set uuid 51278aaf-159d-1f2c-a99b-9891ea93a5c3
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "BKP01"
        set dstaddr "CLOUD-BACKUP"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
        set comments "S-18"
    next
    edit 35
        set name "CCTV-to-Internet"
        set uuid 3eb225d7-d1db-16e0-981a-f13673979fa5
        set srcintf "CCTV"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic utm
        set nat enable
        set comments "CamView relay"
    next
    edit 36
        set name "REFRIG-to-Internet"
        set uuid 3a5c8104-78eb-128b-8081-b36c1a2381b9
        set srcintf "REFRIG"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
        set comments "Firmware? ask HR"
    next
    edit 37
        set name "MGMT-to-Internet"
        set uuid 5da58547-3e26-1178-86c3-b7db7aa72a9c
        set srcintf "MGMT"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic utm
        set nat enable
        set comments "APs"
    next
    edit 38
        set status disable
        set name "TEST-AS"
        set uuid 8ef077ec-46a9-19bc-a2d7-175ef21027e2
        set srcintf "any"
        set dstintf "any"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic disable
        set comments "test 3/2025"
    next
end
config router static
    edit 1
        set gateway 203.0.113.33
        set device "wan1"
    next
    edit 2
        set dst 10.21.10.0 255.255.255.0
        set device "TOLEDO"
    next
    edit 3
        set dst 10.21.10.0 255.255.255.0
        set distance 254
        set blackhole enable
    next
end
config log setting
    set fwpolicy-implicit-log disable
    set local-in-deny-unicast disable
end
config log fortiguard setting
    set status enable
    set upload-option realtime
end
```

## FW01\_flows\_policies\_41\_1\_2\_3.csv

[Open the file](inputs/FW01_flows_policies_41_1_2_3.csv) · CSV table, 48 KB

| policyid | srcintf | srcip | srcname | dstintf | dstip | dstname | proto | dstport | sessions | sentbyte | rcvdbyte | last\_seen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 41 | CCTV | 10.20.70.10 | NVR01 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 13728 | 1076894 | 3895929 | 2026-02-08 04:08:00 |
| 41 | CCTV | 10.20.70.10 | NVR01 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 1769 | 20959 | 145081 | 2026-02-08 01:54:00 |
| 41 | CCTV | 10.20.70.10 | NVR01 | SERVERS | 10.20.20.20 | FILE01 | tcp | 445 | 10 | 5605531 | 54479438 | 2025-12-12 08:06:26 |
| 41 | MGMT | 10.20.99.2 | SW01 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 4488 | 393274 | 1170825 | 2026-02-08 02:13:00 |
| 41 | MGMT | 10.20.99.2 | SW01 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 1631 | 24993 | 182255 | 2026-02-08 01:52:00 |
| 41 | MGMT | 10.20.99.3 | SW02 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 4575 | 301106 | 1540192 | 2026-02-08 02:18:00 |
| 41 | MGMT | 10.20.99.3 | SW02 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 2219 | 64154 | 161653 | 2026-02-08 03:10:00 |
| 41 | MGMT | 10.20.99.11 | AP-01 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 3470 | 115126 | 957566 | 2026-02-08 00:09:00 |
| 41 | MGMT | 10.20.99.11 | AP-01 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 2130 | 53454 | 238595 | 2026-02-08 02:31:00 |
| 41 | MGMT | 10.20.99.12 | AP-02 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 3586 | 175386 | 1104746 | 2026-02-08 03:23:00 |
| 41 | MGMT | 10.20.99.12 | AP-02 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 1578 | 19566 | 126580 | 2026-02-08 03:41:00 |
| 41 | MGMT | 10.20.99.13 | AP-03 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 3567 | 218273 | 1062300 | 2026-02-08 02:12:00 |
| 41 | MGMT | 10.20.99.13 | AP-03 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 2560 | 59637 | 258988 | 2026-02-08 05:26:00 |
| 41 | MGMT | 10.20.99.14 | AP-04 | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 4055 | 302197 | 900012 | 2026-02-08 02:57:00 |
| 41 | MGMT | 10.20.99.14 | AP-04 | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 2379 | 44430 | 197807 | 2026-02-08 00:41:00 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | OFFICE | 10.20.10.32 | AP-PC | tcp | 3389 | 5 | 4428424 | 25527696 | 2026-01-29 10:54:16 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | OFFICE | 10.20.10.43 | SALES-PC2 | tcp | 3389 | 6 | 6655697 | 21509435 | 2026-01-22 11:47:27 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | OFFICE | 10.20.10.45 | SALES-PC4 | tcp | 3389 | 6 | 4528095 | 30771642 | 2026-01-17 07:38:34 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | OFFICE | 10.20.10.22 | TFERGUSON-PC | tcp | 3389 | 6 | 8163010 | 26972338 | 2026-01-12 15:14:46 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.40 | BKP01 | tcp | 443 | 114 | 3113248 | 8521926 | 2026-02-07 15:24:02 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.40 | BKP01 | tcp | 3389 | 36 | 75757617 | 333093097 | 2026-02-06 10:15:43 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 88 | 3179 | 1929118 | 8528690 | 2026-02-07 05:21:44 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 135 | 684 | 148114 | 601462 | 2026-02-06 06:51:38 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 389 | 1715 | 2128699 | 10222950 | 2026-02-07 12:28:57 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 445 | 1485 | 6921045 | 33288240 | 2026-02-06 15:46:36 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 3268 | 149 | 110156 | 655730 | 2026-02-06 09:12:13 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 3389 | 52 | 64613666 | 436344487 | 2026-02-07 05:25:42 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | tcp | 49667 | 482 | 648413 | 4758381 | 2026-02-06 09:42:41 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 45146 | 2734302 | 14453236 | 2026-02-06 14:34:05 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | udp | 67 | 76 | 14629 | 54030 | 2026-02-06 08:25:56 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 1598 | 27399 | 156401 | 2026-02-06 10:19:39 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.10 | DC01 | udp | 389 | 769 | 80908 | 249584 | 2026-02-06 06:37:20 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.25 | EDI01 | tcp | 3389 | 46 | 101786671 | 393142646 | 2026-02-07 06:26:04 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.15 | ERP01 | tcp | 3389 | 53 | 118877892 | 530466826 | 2026-02-06 11:47:11 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.20 | FILE01 | tcp | 3389 | 49 | 54029416 | 400004047 | 2026-02-06 14:54:31 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | SERVERS | 10.20.20.35 | TEMP01 | tcp | 3389 | 52 | 80379974 | 439748933 | 2026-02-07 05:29:25 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | WAREHOUSE | 10.20.30.11 | DOCK-PC1 | tcp | 3389 | 5 | 5752718 | 22538695 | 2026-01-15 11:58:39 |
| 41 | MGMT | 10.20.99.50 | ADMIN-WS | WAREHOUSE | 10.20.30.13 | DOCK-PC3 | tcp | 3389 | 5 | 6397687 | 25339148 | 2026-01-12 11:25:31 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | CCTV | 10.20.70.10 | NVR01 | tcp | 443 | 149 | 4787908 | 38496950 | 2026-02-07 06:51:14 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | CCTV | 10.20.70.10 | NVR01 | tcp | 8000 | 228 | 1978256473 | 10406533877 | 2026-02-07 15:04:16 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 88 | 2345 | 1885973 | 7043658 | 2026-02-07 13:57:59 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 135 | 756 | 117750 | 664202 | 2026-02-06 09:20:04 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 389 | 1623 | 1865844 | 9225488 | 2026-02-06 14:43:22 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 445 | 1840 | 4516515 | 29474919 | 2026-02-07 10:24:55 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 3268 | 178 | 143701 | 926338 | 2026-02-06 12:00:12 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 49667 | 673 | 1151490 | 5630880 | 2026-02-06 12:30:34 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 38053 | 3453018 | 8933211 | 2026-02-07 12:24:15 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | udp | 67 | 87 | 16103 | 67876 | 2026-02-06 13:54:54 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | udp | 123 | 1487 | 43813 | 119691 | 2026-02-07 13:41:19 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.10 | DC01 | udp | 389 | 610 | 58726 | 218508 | 2026-02-06 06:41:18 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.15 | ERP01 | tcp | 8443 | 5687 | 56090115 | 195212179 | 2026-02-06 09:26:26 |
| 41 | OFFICE | 10.20.10.21 | HKING-PC | SERVERS | 10.20.20.20 | FILE01 | tcp | 445 | 1753 | 84549843 | 311804389 | 2026-02-07 14:35:07 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 88 | 2777 | 2495823 | 6397403 | 2026-02-07 09:25:56 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 135 | 860 | 245817 | 752462 | 2026-02-06 06:46:27 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 389 | 1901 | 2073859 | 8960578 | 2026-02-06 06:45:23 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 445 | 1607 | 7943938 | 28111632 | 2026-02-06 09:50:06 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 3268 | 164 | 186238 | 755342 | 2026-02-06 15:01:30 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | tcp | 49667 | 715 | 1442565 | 5475302 | 2026-02-07 14:53:19 |
| 41 | OFFICE | 10.20.10.22 | TFERGUSON-PC | SERVERS | 10.20.20.10 | DC01 | udp | 53 | 43803 | 3699502 | 10954616 | 2026-02-07 08:13:37 |

… (398 more rows in the original file)

## FW01\_policy\_hits\_2026-02-08.csv

[Open the file](inputs/FW01_policy_hits_2026-02-08.csv) · CSV table, 3 KB

| Seq | ID | Name | From | To | Action | Status | Hit Count | Bytes | First Used | Last Used |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 41 | TEMP-ERP-CUTOVER | OFFICE WAREHOUSE SERVERS REFRIG CCTV MGMT | OFFICE WAREHOUSE SERVERS REFRIG CCTV MGMT | ACCEPT | enabled | 1701660 | 52619714293 | 2025-11-10 05:21:50 | 2026-02-08 05:54:00 |
| 2 | 1 | OFFICE-to-Internet | OFFICE | wan1 | ACCEPT | enabled | 1036028 | 122118530318 | 2025-11-10 05:58:40 | 2026-02-07 14:59:34 |
| 3 | 2 | WAREHOUSE-to-Internet | WAREHOUSE | wan1 | ACCEPT | enabled | 96509 | 5576809900 | 2025-11-10 05:36:53 | 2026-02-07 12:48:54 |
| 4 | 3 | SERVERS-to-Internet | SERVERS | wan1 | ACCEPT | enabled | 469247 | 958990914478 | 2025-11-10 05:15:34 | 2026-02-08 05:55:00 |
| 5 | 40 | KH-Bank-Portal | OFFICE | wan1 | ACCEPT | enabled | 0 | 0 |   |   |
| 6 | 5 | GUEST-to-Internet | GUEST | wan1 | ACCEPT | enabled | 418822 | 207021462700 | 2025-11-10 05:38:28 | 2026-02-07 14:52:10 |
| 7 | 44 | GUEST-Block-Internal | GUEST | OFFICE SERVERS WAREHOUSE VOICE POS REFRIG CCTV MGMT | DENY | enabled | 1163 | 0 | 2025-11-10 05:39:23 | 2026-02-07 11:20:41 |
| 8 | 6 | VOICE-to-Provider | VOICE | wan1 | ACCEPT | enabled | 96411 | 72749493678 | 2025-11-10 05:56:54 | 2026-02-08 05:58:02 |
| 9 | 7 | POS-to-Internet | POS | wan1 | ACCEPT | enabled | 24870 | 315857689 | 2025-11-10 05:17:57 | 2026-02-07 11:47:33 |
| 10 | 8 | POS-to-DC01 | POS | SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 11 | 10 | OFFICE-to-SERVERS | OFFICE | SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 12 | 11 | WAREHOUSE-to-ERP | WAREHOUSE | SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 13 | 12 | WAREHOUSE-to-DC01 | WAREHOUSE | SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 14 | 13 | ERP-to-Label-Printers | SERVERS | WAREHOUSE | ACCEPT | enabled | 0 | 0 |   |   |
| 15 | 14 | TEMP01-to-REFRIG | SERVERS | REFRIG | ACCEPT | enabled | 0 | 0 |   |   |
| 16 | 15 | OFFICE-to-NVR | OFFICE | CCTV | ACCEPT | enabled | 0 | 0 |   |   |
| 17 | 16 | OFFICE-to-MGMT | OFFICE | MGMT | ACCEPT | enabled | 0 | 0 |   |   |
| 18 | 18 | SERVERS-to-OFFICE | SERVERS | OFFICE | ACCEPT | enabled | 0 | 0 |   |   |
| 19 | 42 | ADMIN-WS-to-SERVERS | MGMT | SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 20 | 20 | In-EDI-AS2 | wan1 | SERVERS | ACCEPT | enabled | 13944 | 418212880 | 2025-11-10 05:23:46 | 2026-02-08 05:41:19 |
| 21 | 21 | In-ERP-RDP | wan1 | SERVERS | ACCEPT | enabled | 88216 | 380776230 | 2025-11-10 05:43:19 | 2026-02-08 06:02:57 |
| 22 | 22 | In-NVR | wan1 | CCTV | ACCEPT | enabled | 15307 | 42741441 | 2025-11-10 05:57:25 | 2026-02-08 05:57:40 |
| 23 | 23 | In-FTP | wan1 | SERVERS | ACCEPT | disabled | 0 | 0 |   |   |
| 24 | 24 | In-RACK-A | wan1 | REFRIG | ACCEPT | enabled | 9128 | 61676678 | 2025-11-10 05:15:38 | 2026-02-08 04:36:08 |
| 25 | 26 | VPN-Staff | RA-VPN | SERVERS OFFICE | ACCEPT | enabled | 2216 | 37035760973 | 2025-11-10 05:34:13 | 2026-02-07 21:15:22 |
| 26 | 27 | VPN-Vendors | RA-VPN | SERVERS REFRIG CCTV | ACCEPT | enabled | 64 | 1376343278 | 2025-11-13 13:40:27 | 2026-01-29 10:08:49 |
| 27 | 30 | to-Toledo | OFFICE SERVERS | TOLEDO | ACCEPT | enabled | 0 | 0 |   |   |
| 28 | 31 | from-Toledo | TOLEDO | OFFICE SERVERS | ACCEPT | enabled | 0 | 0 |   |   |
| 29 | 33 | EDI01-to-Partners | SERVERS | wan1 | ACCEPT | enabled | 0 | 0 |   |   |
| 30 | 34 | EDI01-to-Growers-SFTP | SERVERS | wan1 | ACCEPT | enabled | 0 | 0 |   |   |
| 31 | 43 | BKP01-to-Cloud-Backup | SERVERS | wan1 | ACCEPT | enabled | 0 | 0 |   |   |
| 32 | 35 | CCTV-to-Internet | CCTV | wan1 | ACCEPT | enabled | 26518 | 188085003362 | 2025-11-10 05:44:32 | 2026-02-08 06:07:11 |
| 33 | 36 | REFRIG-to-Internet | REFRIG | wan1 | ACCEPT | enabled | 4 | 21598 | 2025-11-19 09:29:02 | 2025-11-19 09:31:26 |
| 34 | 37 | MGMT-to-Internet | MGMT | wan1 | ACCEPT | enabled | 151230 | 9099644627 | 2025-11-10 05:47:55 | 2026-02-08 06:08:55 |
| 35 | 38 | TEST-AS | any | any | ACCEPT | disabled | 0 | 0 |   |   |

## NS-04\_Firewall\_Standard.docx

[Open the file](inputs/NS-04_Firewall_Standard.docx) · Word document, 38 KB

#### NS-04 Firewall Standard

Revision 3, August 18, 2025. Approved by Helen King, General Manager. Applies to FW01. Used for our card payment self-assessment and the cyber insurance renewal.

##### 1. Firewall policies

**1.1** What is not allowed is denied. Each accept policy matches an Active or Seasonal line in the Network Services Register, and goes no wider than that line: named sources, named destinations, listed ports. "all" is used as an address only for the Internet, and for VPN users who are identified by account or group. Service ALL is not used in an accept policy.

**1.2** From the Internet, only services published in the register are allowed. Where the other party has fixed addresses, the source is limited to them. Remote desktop, SSH, camera, controller and management pages are never published.

**1.3** The POS VLAN talks to the card processor and to nothing else. No other VLAN reaches POS.

**1.4** REFRIG and CCTV have no Internet access except as the register lists.

**1.5** GUEST reaches the Internet only.

**1.6** Web traffic to the Internet at large carries antivirus "default", IPS "default", SSL "certificate-inspection" and web filter "FGP-Web" ("FGP-Guest" for guests). DNS to the Internet carries DNS filter "default". Published services carry IPS "protect_http_server". Policies to a single named outside party do not need profiles.

**1.7** Every policy logs all sessions. Denied traffic is logged.

**1.8** Temporary policies come out when the work they were for is done. Disabled policies are deleted at the next review. A policy that nothing needs comes out, with any forward, tunnel, route or address object that only it used.

##### 2. Administration and remote access

**2.1** FW01 is managed from the MGMT VLAN only. Other interfaces, WAN included, answer ping and nothing more.

**2.2** Every administrator account has trusted hosts set to 10.20.99.0/24. Accounts of people or firms no longer working for us are deleted.

**2.3** Staff and vendors connect from outside by VPN, with their own account and a FortiToken. Each vendor reaches only the hosts and ports on its register line.

##### 3. Review

**3.1** All policies are reviewed every February and August.

**3.2** The review record shows, for each policy on the firewall: ID, name, decision (keep, change or remove), the reason, and the register line it serves. Administrator accounts, interface access and VPN accounts are reviewed in the same record.

**3.3** A kept or changed policy keeps its ID. New policies are numbered from 101. A policy whose comment is the only thing edited counts as kept.

**3.4** Policy names say source, destination and purpose, 35 characters at most. The comment gives the register line, the owner and the review month, for example "S-05 J Ramos 2026-02".

## Network\_Services\_Register.xlsx

[Open the file](inputs/Network_Services_Register.xlsx) · Excel workbook, 15 KB

**Sheet: Services**

| Fort &amp; Green Produce Co. - Network services register, confirmed with owners January 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Line | Service | From | To | Ports | Owner | Status | Confirmed / closed | Notes |
| S-01 | Domain services | OFFICE, WAREHOUSE, MGMT (whole VLANs) | DC01 | DNS 53, DHCP udp 67-68, Kerberos 88/464, NTP udp 123, RPC tcp 135 + 49152-65535, LDAP 389, LDAPS 636, SMB tcp 445, GC tcp 3268-3269 | Abebe Santiago | Active | 01/22/2026 | Same list as AD-SERVICES on the firewall. Scanners, printers and switches use the DNS/DHCP/time part. |
| S-02 | ERP client | OFFICE, WAREHOUSE (whole VLANs) | ERP01 | tcp 8443 | Monique Harvey | Active | 01/22/2026 | Desktop client and scanner app both. Telnet went away with ERP-OLD. |
| S-03 | File shares | OFFICE; DOCK-PC1 to DOCK-PC3 | FILE01 | SMB tcp 445 | Tiffany Ferguson | Active | 01/20/2026 | Dock PCs save signed BOL scans. |
| S-04 | Finance reports (Excel to SQL) | KHOLLIS-PC, AP-PC | ERP01 | tcp 1433 | Kelly Hollis | Active | 01/20/2026 | Read-only login. Nobody else. |
| S-05 | Label and pick ticket printing | ERP01 | LBL-PRT-01 to LBL-PRT-06 | tcp 9100 | Jose Ramos | Active | 01/21/2026 | Was ERP-OLD until cutover. |
| S-06 | Reefer and ripening controller web pages | HREED-PC to all controllers; RIPEN-PC to RIPEN-1 to RIPEN-6 | REFRIG controllers | tcp 443 | Hector Reed | Active | 01/21/2026 |   |
| S-07 | EDI inbound (AS2) | The three EDI parties on the Outside parties tab | EDI01, public 203.0.113.35 | tcp 4080 | Monique Harvey | Active | 01/22/2026 | All three send from fixed addresses. |
| S-08 | EDI outbound (AS2) | EDI01 | The three EDI parties | tcp 443, tcp 4080 | Monique Harvey | Active | 01/22/2026 |   |
| S-09 | Grower settlement files | EDI01 | West Michigan Growers Co-op | SFTP tcp 22 | Monique Harvey | Seasonal | 01/22/2026 | Asparagus through apples, May 1 to Oct 31. Idle in winter. |
| S-10 | Temperature logging | TEMP01 | REFRIG controllers (all 8) | Modbus tcp 502, tcp 443 | Julia Cunningham | Active | 01/21/2026 | FSMA temperature record. Controllers set their clocks from DC01 (NTP udp 123). |
| S-11 | Alert and invoice mail | TEMP01, ERP01 | smtp.office365.com | tcp 587 | Julia Cunningham | Active | 01/21/2026 | ERP01 added at cutover for invoices. |
| S-12 | Reefer vendor remote support | Great Lakes Reefer Controls, VPN account glrc-tech1 | RACK-A, RACK-B | tcp 443 | Hector Reed | Active | 01/21/2026 | On the VPN since 09/15/2025. No longer uses the 8081 forward. |
| S-13 | Card payments | CARD-TERM-1 to CARD-TERM-3 | Card processor | tcp 443 | Kelly Hollis | Active | 01/20/2026 | Terminals call the processor by address. They need nothing else. |
| S-14 | Phones | VOICE | Hosted voice provider | SIP-TLS tcp 5061, RTP udp 16384-32767, tcp 443, DNS 53, NTP udp 123 | Tiffany Ferguson | Active | 01/20/2026 |   |
| S-15 | Office web and meetings | OFFICE, ADMIN-WS | Internet | tcp 80, tcp 443, Teams media udp 3478-3481 | Tiffany Ferguson | Active | 01/20/2026 |   |
| S-16 | Dock web | DOCK-PC1 to DOCK-PC3, RIPEN-PC | Internet | tcp 80, tcp 443 | Jose Ramos | Active | 01/21/2026 | Carrier portals, market news. Scanners stay off the Internet; updates go on by cradle. |
| S-17 | Time clock | TIMECLOCK | Payroll service | tcp 443 | Kelly Hollis | Active | 01/20/2026 |   |
| S-18 | Cloud backup | BKP01 | Cloud backup provider | tcp 443 | Abebe Santiago | Active | 01/22/2026 | Nightly, 22:30. |
| S-19 | Server updates, DNS and time | SERVERS web to Internet; DC01 DNS to public resolvers; DC01 NTP to Internet | Internet | tcp 80, tcp 443; DNS 53; NTP udp 123 | Abebe Santiago | Active | 01/22/2026 | DNS and NTP from DC01 only. Everything inside asks DC01. |
| S-20 | Guest Wi-Fi | GUEST | Internet | tcp 80, tcp 443; DNS 53 to public resolvers | Tiffany Ferguson | Active | 01/20/2026 | Drivers and visitors. |
| S-21 | Staff remote access | VPN group VPN-Staff | ERP01, FILE01, DC01, office PCs | ERP01 tcp 8443; FILE01 SMB tcp 445; DC01 DNS 53; OFFICE RDP tcp 3389 | Abebe Santiago | Active | 01/22/2026 |   |
| S-22 | Camera viewing in the office | HKING-PC, JRAMOS-PC, HREED-PC | NVR01 | tcp 443, tcp 8000 | Hector Reed | Active | 01/21/2026 |   |
| S-23 | Camera viewing off site | NVR01 | CamView relay service | tcp 443 | Hector Reed | Active | 01/21/2026 | Phone app goes through the relay. NVR01 uses DC01 for DNS and time. |
| S-24 | IT administration | ADMIN-WS | SERVERS; OFFICE and WAREHOUSE PCs | SERVERS RDP tcp 3389, SSH tcp 22, tcp 443; PCs RDP tcp 3389 only | Abebe Santiago | Active | 01/22/2026 | Switches, APs and FW01 are on the same VLAN as ADMIN-WS. |
| S-25 | Access point management | AP-01 to AP-04 | AP cloud controller | tcp 443 | Abebe Santiago | Active | 01/22/2026 |   |
| S-26 | ERP vendor support | OrchardSoft, VPN account orchardsoft-sup | ERP01 | RDP tcp 3389, tcp 8443 | Monique Harvey | Active | 01/22/2026 | Replaces S-28. |
| S-27 | Toledo cross-dock tunnel | Toledo 10.21.10.0/24 | OFFICE, SERVERS | all | Jose Ramos | Closed | 11/03/2025 | Site closed 10/31/2025, lease given up. |
| S-28 | ERP cutover, RDP from outside | OrchardSoft | ERP01, public 203.0.113.35 | tcp 3389 | Monique Harvey | Closed | 12/05/2025 | Cutover support ended 12/05/2025. |
| S-29 | Camera viewing by port forward | Anywhere | NVR01, public 203.0.113.35 | tcp 8000 | Hector Reed | Closed | 09/30/2025 | Replaced by S-23. |
| S-30 | Price list FTP | Customers | FTP01, public 203.0.113.35 | tcp 21 | Monique Harvey | Closed | 06/13/2025 | Price list goes by e-mail now. |
| S-31 | Downriver Netserv remote management | Downriver Netserv | FW01 | tcp 443, tcp 22 | Kelly Hollis | Closed | 06/30/2025 | Contract ended 06/30/2025. Login was netserv. |

**Sheet: Hosts**

| Hosts (fixed addresses and DHCP reservations) |   |   |   |   |   |
|---|---|---|---|---|---|
| Host | Address | VLAN | What it is | Owner | Status |
| DC01 | 10.20.20.10 | SERVERS | Windows Server 2022 - AD, DNS, DHCP, time | Abebe Santiago | In service |
| ERP-OLD | 10.20.20.12 | SERVERS | Old ERP host (terminal sessions, telnet) | Abebe Santiago | Retired 11/28/2025, VM deleted |
| ERP01 | 10.20.20.15 | SERVERS | OrchardSoft ERP, app + SQL | Monique Harvey | In service 11/08/2025 |
| FILE01 | 10.20.20.20 | SERVERS | File shares | Tiffany Ferguson | In service |
| FTP01 | 10.20.20.22 | SERVERS | Price list FTP | Monique Harvey | Retired 06/13/2025 |
| EDI01 | 10.20.20.25 | SERVERS | EDI gateway (AS2, SFTP) | Monique Harvey | In service |
| TEMP01 | 10.20.20.35 | SERVERS | Cold chain temperature logging | Julia Cunningham | In service |
| BKP01 | 10.20.20.40 | SERVERS | Backup server | Abebe Santiago | In service |
| HKING-PC | 10.20.10.21 | OFFICE | Desktop | Helen King | In service |
| TFERGUSON-PC | 10.20.10.22 | OFFICE | Desktop | Tiffany Ferguson | In service |
| FRONTDESK-PC | 10.20.10.23 | OFFICE | Desktop, front desk | Tiffany Ferguson | In service |
| JCUNNINGHAM-PC | 10.20.10.24 | OFFICE | Desktop, food safety | Julia Cunningham | In service |
| KHOLLIS-PC | 10.20.10.31 | OFFICE | Desktop | Kelly Hollis | In service |
| AP-PC | 10.20.10.32 | OFFICE | Desktop, payables/receivables | Kelly Hollis | In service |
| JRAMOS-PC | 10.20.10.35 | OFFICE | Desktop | Jose Ramos | In service |
| HREED-PC | 10.20.10.36 | OFFICE | Laptop dock, maintenance | Hector Reed | In service |
| MHARVEY-PC | 10.20.10.41 | OFFICE | Desktop | Monique Harvey | In service |
| SALES-PC1 | 10.20.10.42 | OFFICE | Desktop, sales desk | Monique Harvey | In service |
| SALES-PC2 | 10.20.10.43 | OFFICE | Desktop, sales desk | Monique Harvey | In service |
| SALES-PC3 | 10.20.10.44 | OFFICE | Desktop, sales desk | Monique Harvey | In service |
| SALES-PC4 | 10.20.10.45 | OFFICE | Desktop, sales desk | Monique Harvey | In service |
| SALES-PC5 | 10.20.10.46 | OFFICE | Desktop, sales desk | Monique Harvey | In service |
| DOCK-PC1 | 10.20.30.11 | WAREHOUSE | Dock office PC | Jose Ramos | In service |
| DOCK-PC2 | 10.20.30.12 | WAREHOUSE | Dock office PC | Jose Ramos | In service |
| DOCK-PC3 | 10.20.30.13 | WAREHOUSE | Dock office PC | Jose Ramos | In service |
| RIPEN-PC | 10.20.30.14 | WAREHOUSE | Ripening room PC | Jose Ramos | In service |
| TIMECLOCK | 10.20.30.15 | WAREHOUSE | Badge time clock | Kelly Hollis | In service |
| LBL-PRT-01 | 10.20.30.21 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| LBL-PRT-02 | 10.20.30.22 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| LBL-PRT-03 | 10.20.30.23 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| LBL-PRT-04 | 10.20.30.24 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| LBL-PRT-05 | 10.20.30.25 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| LBL-PRT-06 | 10.20.30.26 | WAREHOUSE | Label / pick ticket printer | Jose Ramos | In service |
| SCAN-01 | 10.20.30.50 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-02 | 10.20.30.51 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-03 | 10.20.30.52 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-04 | 10.20.30.53 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-05 | 10.20.30.54 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-06 | 10.20.30.55 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-07 | 10.20.30.56 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-08 | 10.20.30.57 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-09 | 10.20.30.58 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-10 | 10.20.30.59 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-11 | 10.20.30.60 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-12 | 10.20.30.61 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-13 | 10.20.30.62 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-14 | 10.20.30.63 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-15 | 10.20.30.64 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| SCAN-16 | 10.20.30.65 | WAREHOUSE | Handheld scanner | Jose Ramos | In service |
| CARD-TERM-1 | 10.20.50.11 | POS | Will-call counter card terminal | Kelly Hollis | In service |
| CARD-TERM-2 | 10.20.50.12 | POS | Will-call counter card terminal | Kelly Hollis | In service |
| CARD-TERM-3 | 10.20.50.13 | POS | Will-call counter card terminal | Kelly Hollis | In service |
| RACK-A | 10.20.60.11 | REFRIG | Compressor rack A controller | Hector Reed | In service |
| RACK-B | 10.20.60.12 | REFRIG | Compressor rack B controller | Hector Reed | In service |
| RIPEN-1 | 10.20.60.21 | REFRIG | Ripening room 1 controller | Jose Ramos | In service |
| RIPEN-2 | 10.20.60.22 | REFRIG | Ripening room 2 controller | Jose Ramos | In service |
| RIPEN-3 | 10.20.60.23 | REFRIG | Ripening room 3 controller | Jose Ramos | In service |
| RIPEN-4 | 10.20.60.24 | REFRIG | Ripening room 4 controller | Jose Ramos | In service |

… (13 more rows in the original file)

**Sheet: Outside parties**

| Outside parties and their published addresses |   |   |   |
|---|---|---|---|
| Firewall name | Party | Address | Register line |
| EDI-TRADEBRIDGE | TradeBridge VAN | 192.0.2.16/29 | S-07, S-08 |
| EDI-LAKESHORE | Lakeshore Markets (direct AS2) | 192.0.2.40/32 | S-07, S-08 |
| EDI-MERIDIAN | Meridian Grocers (direct AS2) | 198.51.100.21/32 | S-07, S-08 |
| GROWERS-COOP | West Michigan Growers Co-op SFTP | 198.51.100.200/32 | S-09 |
| CARD-PROCESSOR | Straits Merchant Services (card processor) | 198.51.100.64/28 | S-13 |
| VOICE-PROVIDER | Wolverine Hosted Voice | 192.0.2.128/26 | S-14 |
| CLOUD-BACKUP | Keweenaw Vault (cloud backup) | 192.0.2.64/27 | S-18 |
| PAYROLL-CLOUD | Woodward Payroll (time clock) | 198.51.100.96/28 | S-17 |
| CAMERA-CLOUD | CamView relay service | 198.51.100.144/28 | S-23 |
| WIFI-CLOUD | Access point cloud controller | 198.51.100.224/28 | S-25 |
| DNS-QUAD9 | Public DNS resolvers | 9.9.9.9 and 149.112.112.112 | S-19, S-20 |

**Sheet: VPN accounts**

| VPN accounts |   |   |   |   |
|---|---|---|---|---|
| Account | Person / company | Group | Status | Notes |
| hking | Helen King | VPN-Staff | Active |   |
| khollis | Kelly Hollis | VPN-Staff | Active |   |
| mharvey | Monique Harvey | VPN-Staff | Active |   |
| jramos | Jose Ramos | VPN-Staff | Active | Set up 12/18/2025. Token still to be assigned, one spare on FW01. |
| hreed | Hector Reed | VPN-Staff | Active |   |
| asantiago | Abebe Santiago | VPN-Staff | Active |   |
| glrc-tech1 | Great Lakes Reefer Controls | VPN-Vendors | Active | S-12 |
| orchardsoft-sup | OrchardSoft | VPN-Vendors | Active | S-26 |
| camview-install | Camera installer | VPN-Vendors | Closed 10/10/2025 | Install finished |

## external\_scan\_2026-02-03.txt

[Open the file](inputs/external_scan_2026-02-03.txt) · text, 1 KB

```
# Nmap 7.95 scan initiated Tue Feb  3 21:04:12 2026 as: nmap -Pn -sS -sV -p- -T3 -oN external_scan_2026-02-03.txt 203.0.113.34-38
Nmap scan report for 203.0.113.34
Host is up (0.019s latency).
Not shown: 65533 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
22/tcp   open  ssh           FortiSSH (protocol 2.0)
443/tcp  open  ssl/http      Fortinet FortiGate web admin
| ssl-cert: Subject: commonName=FW01/organizationName=Fortinet Ltd.
|_http-title: FW01

Nmap scan report for 203.0.113.35
Host is up (0.020s latency).
Not shown: 65531 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
3389/tcp open  ms-wbt-server Microsoft Terminal Services
| rdp-ntlm-info:
|   NetBIOS_Computer_Name: ERP01
|_  DNS_Domain_Name: fgp.local
4080/tcp open  http          AS2 listener
8000/tcp open  http-alt?     network video recorder
8081/tcp open  ssl/http      rack controller login page
|_http-title: RACK-A - Sign in

Nmap scan report for 203.0.113.36
All 65535 scanned ports on 203.0.113.36 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 203.0.113.37
All 65535 scanned ports on 203.0.113.37 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 203.0.113.38
All 65535 scanned ports on 203.0.113.38 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Service detection performed.
# Nmap done at Tue Feb  3 23:31:50 2026 -- 5 IP addresses (5 hosts up) scanned in 8858.31 seconds
```
