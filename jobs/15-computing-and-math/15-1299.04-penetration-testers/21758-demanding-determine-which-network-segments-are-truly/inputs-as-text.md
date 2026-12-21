# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BCPC-FW1\_20260112.conf

[Open the file](inputs/BCPC-FW1_20260112.conf) · CONF file, 17 KB

```
#config-version=FG100F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=fjimenez
#exported 2026-01-12 08:41:55
config system global
    set hostname "BCPC-FW1"
    set timezone "US/Central"
end
config system interface
    edit "vlan10"
        set alias "CDE-APP"
        set ip 10.20.10.1 255.255.255.0
        set interface "x1"
        set vlanid 10
    next
    edit "vlan11"
        set alias "CDE-AGENT"
        set ip 10.20.11.1 255.255.255.0
        set interface "x1"
        set vlanid 11
    next
    edit "vlan20"
        set alias "CORP"
        set ip 10.20.20.1 255.255.255.0
        set interface "x1"
        set vlanid 20
    next
    edit "vlan30"
        set alias "SHARED"
        set ip 10.20.30.1 255.255.255.0
        set interface "x1"
        set vlanid 30
    next
    edit "vlan40"
        set alias "VOICE"
        set ip 10.20.40.1 255.255.255.0
        set interface "x1"
        set vlanid 40
    next
    edit "vlan50"
        set alias "GUEST"
        set ip 10.20.50.1 255.255.255.0
        set interface "x1"
        set vlanid 50
    next
    edit "vlan60"
        set alias "FACIL"
        set ip 10.20.60.1 255.255.255.0
        set interface "x1"
        set vlanid 60
    next
    edit "vlan70"
        set alias "PRINT"
        set ip 10.20.70.1 255.255.255.0
        set interface "x1"
        set vlanid 70
    next
    edit "vlan80"
        set alias "DEV"
        set ip 10.20.80.1 255.255.255.0
        set interface "x1"
        set vlanid 80
    next
    edit "vlan100"
        set alias "TRAIN"
        set ip 10.20.100.1 255.255.255.0
        set interface "x1"
        set vlanid 100
    next
    edit "vlan110"
        set alias "MAIL"
        set ip 10.20.110.1 255.255.255.0
        set interface "x1"
        set vlanid 110
    next
    edit "wan1"
        set ip 203.0.113.18 255.255.255.248
        set role wan
    next
end
config firewall address
    edit "NET-CDE-APP"
        set subnet 10.20.10.0 255.255.255.0
    next
    edit "NET-CDE-AGENT"
        set subnet 10.20.11.0 255.255.255.0
    next
    edit "NET-CORP"
        set subnet 10.20.20.0 255.255.255.0
    next
    edit "NET-SHARED"
        set subnet 10.20.30.0 255.255.255.0
    next
    edit "NET-VOICE"
        set subnet 10.20.40.0 255.255.255.0
    next
    edit "NET-GUEST"
        set subnet 10.20.50.0 255.255.255.0
    next
    edit "NET-FACIL"
        set subnet 10.20.60.0 255.255.255.0
    next
    edit "NET-PRINT"
        set subnet 10.20.70.0 255.255.255.0
    next
    edit "NET-DEV"
        set subnet 10.20.80.0 255.255.255.0
    next
    edit "NET-TRAIN"
        set subnet 10.20.100.0 255.255.255.0
    next
    edit "NET-MAIL"
        set subnet 10.20.110.0 255.255.255.0
    next
    edit "NET-VPN-PARTNER"
        set subnet 10.20.90.0 255.255.255.128
    next
    edit "NET-VPN-IT"
        set subnet 10.20.90.128 255.255.255.128
    next
    edit "HOST-JUMP01"
        set subnet 10.20.30.15 255.255.255.255
    next
    edit "HOST-DC01"
        set subnet 10.20.30.10 255.255.255.255
    next
    edit "HOST-DC02"
        set subnet 10.20.30.11 255.255.255.255
    next
    edit "HOST-WSUS01"
        set subnet 10.20.30.18 255.255.255.255
    next
    edit "HOST-LOG01"
        set subnet 10.20.30.20 255.255.255.255
    next
    edit "HOST-XFER01"
        set subnet 10.20.30.22 255.255.255.255
    next
    edit "HOST-PORTAL01"
        set subnet 10.20.30.25 255.255.255.255
    next
    edit "HOST-SFTP01"
        set subnet 10.20.10.22 255.255.255.255
    next
    edit "HOST-TOKEN01"
        set subnet 10.20.10.31 255.255.255.255
    next
    edit "HOST-TOKEN02"
        set subnet 10.20.10.36 255.255.255.255
    next
    edit "HOST-PBX01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "HOST-REC01"
        set subnet 10.20.40.12 255.255.255.255
    next
    edit "HOST-PRT01"
        set subnet 10.20.70.10 255.255.255.255
    next
    edit "HOST-PAYAPP01"
        set subnet 10.20.10.11 255.255.255.255
    next
    edit "HOST-PAYAPP02"
        set subnet 10.20.10.12 255.255.255.255
    next
    edit "EXT-PROCESSOR"
        set subnet 203.0.113.130 255.255.255.255
    next
    edit "EXT-SIPTRUNK"
        set subnet 203.0.113.75 255.255.255.255
    next
    edit "EXT-MAIL"
        set subnet 203.0.113.201 255.255.255.255
    next
    edit "RFC1918-10.0.0.0"
        set subnet 10.0.0.0 255.0.0.0
    next
    edit "RFC1918-172.16.0.0"
        set subnet 172.16.0.0 255.240.0.0
    next
    edit "RFC1918-192.168.0.0"
        set subnet 192.168.0.0 255.255.0.0
    next
end
config firewall addrgrp
    edit "GRP-FILE-XFER"
        set member "HOST-SFTP01" "HOST-XFER01"
    next
    edit "GRP-TOKEN-SVC"
        set member "HOST-TOKEN01" "HOST-TOKEN02"
    next
    edit "GRP-DC"
        set member "HOST-DC01" "HOST-DC02"
    next
    edit "GRP-PAYAPP"
        set member "HOST-PAYAPP01" "HOST-PAYAPP02"
    next
    edit "GRP-RFC1918"
        set member "RFC1918-10.0.0.0" "RFC1918-172.16.0.0" "RFC1918-192.168.0.0"
    next
end
config firewall service custom
    edit "SSH"
        set tcp-portrange 22
    next
    edit "RDP"
        set tcp-portrange 3389
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "HTTP"
        set tcp-portrange 80
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "TCP-8443"
        set tcp-portrange 8443
    next
    edit "TCP-9100"
        set tcp-portrange 9100
    next
    edit "SIP-UDP"
        set udp-portrange 5060
    next
    edit "RTP-RANGE"
        set udp-portrange 16384-32767
    next
    edit "SYSLOG"
        set udp-portrange 514
    next
    edit "NTP"
        set udp-portrange 123
    next
    edit "DNS"
        set udp-portrange 53
    next
    edit "LDAP"
        set tcp-portrange 389
    next
    edit "KERBEROS"
        set tcp-portrange 88
    next
    edit "TCP-8530"
        set tcp-portrange 8530
    next
    edit "SMTPS"
        set tcp-portrange 587
    next
    edit "ALL"
        set protocol IP
    next
end
config firewall schedule recurring
    edit "always"
        set day sunday monday tuesday wednesday thursday friday saturday
    next
    edit "nightly-batch"
        set start 22:00
        set end 02:00
        set day sunday monday tuesday wednesday thursday friday saturday
    next
end
config vpn ssl settings
    set source-interface "wan1"
    config authentication-rule
        edit 1
            set groups "SSLVPN-PARTNER"
            set portal "partner-access"
        next
        edit 2
            set groups "SSLVPN-IT"
            set portal "it-access"
        next
    end
end
config vpn ssl web portal
    edit "partner-access"
        set tunnel-mode enable
        set ip-pools "NET-VPN-PARTNER"
    next
    edit "it-access"
        set tunnel-mode enable
        set ip-pools "NET-VPN-IT"
    next
end
config firewall DoS-policy
    edit 1
        set interface "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        config anomaly
            edit "tcp_syn_flood"
                set status enable
                set log enable
                set action block
                set threshold 2000
            next
        end
    next
    edit 2
        set interface "vlan80"
        set srcaddr "all"
        set dstaddr "all"
        set service "ALL"
        config anomaly
            edit "tcp_port_scan"
                set status enable
                set log enable
                set action block
                set quarantine attacker
                set quarantine-expiry 2h
                set threshold 1000
            next
        end
    next
end
config firewall policy
    edit 1
        set name "IT VPN admin to CDE"
        set srcintf "ssl.root"
        set dstintf "vlan10"
        set srcaddr "NET-VPN-IT"
        set dstaddr "NET-CDE-APP"
        set action accept
        set schedule "always"
        set service "SSH" "RDP"
        set logtraffic all
    next
    edit 2
        set name "Jump host to CDE"
        set srcintf "vlan30"
        set dstintf "vlan10" "vlan11"
        set srcaddr "HOST-JUMP01"
        set dstaddr "NET-CDE-APP" "NET-CDE-AGENT"
        set action accept
        set schedule "always"
        set service "SSH" "RDP"
        set logtraffic all
    next
    edit 3
        set name "CDE directory services"
        set srcintf "vlan10" "vlan11"
        set dstintf "vlan30"
        set srcaddr "NET-CDE-APP" "NET-CDE-AGENT"
        set dstaddr "GRP-DC"
        set action accept
        set schedule "always"
        set service "DNS" "KERBEROS" "LDAP" "SMB"
        set logtraffic all
    next
    edit 27
        set name "CDE logging"
        set srcintf "vlan10" "vlan11"
        set dstintf "vlan30"
        set srcaddr "NET-CDE-APP" "NET-CDE-AGENT"
        set dstaddr "HOST-LOG01"
        set action accept
        set schedule "always"
        set service "SYSLOG"
        set logtraffic all
    next
    edit 28
        set name "CDE patching"
        set srcintf "vlan10" "vlan11"
        set dstintf "vlan30"
        set srcaddr "NET-CDE-APP" "NET-CDE-AGENT"
        set dstaddr "HOST-WSUS01"
        set action accept
        set schedule "always"
        set service "TCP-8530"
        set logtraffic all
    next
    edit 5
        set name "Agent to payment app"
        set srcintf "vlan11"
        set dstintf "vlan10"
        set srcaddr "NET-CDE-AGENT"
        set dstaddr "GRP-PAYAPP"
        set action accept
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
    next
    edit 4
        set name "Payment app to processor"
        set srcintf "vlan10"
        set dstintf "wan1"
        set srcaddr "NET-CDE-APP"
        set dstaddr "EXT-PROCESSOR"
        set action accept
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 6
        set name "Agent receipts print"
        set srcintf "vlan11"
        set dstintf "vlan70"
        set srcaddr "NET-CDE-AGENT"
        set dstaddr "HOST-PRT01"
        set action accept
        set schedule "always"
        set service "TCP-9100"
        set logtraffic all
    next
    edit 8
        set name "Agent softphone to PBX"
        set srcintf "vlan11"
        set dstintf "vlan40"
        set srcaddr "NET-CDE-AGENT"
        set dstaddr "HOST-PBX01"
        set action accept
        set schedule "always"
        set service "SIP-UDP" "RTP-RANGE"
        set logtraffic all
    next
    edit 7
        set name "Portal to token service"
        set srcintf "vlan30"
        set dstintf "vlan10"
        set srcaddr "HOST-PORTAL01"
        set dstaddr "GRP-TOKEN-SVC"
        set action accept
        set schedule "always"
        set service "TCP-8443"
        set logtraffic all
    next
    edit 9
        set name "Admin to jump host"
        set srcintf "vlan20"
        set dstintf "vlan30"
        set srcaddr "NET-CORP"
        set dstaddr "HOST-JUMP01"
        set action accept
        set schedule "always"
        set service "RDP"
        set logtraffic all
    next
    edit 14
        set name "SFTP file pickup"
        set srcintf "vlan20"
        set dstintf "vlan10" "vlan30"
        set srcaddr "NET-CORP"
        set dstaddr "GRP-FILE-XFER"
        set action accept
        set schedule "always"
        set service "SSH"
        set logtraffic all
    next
    edit 12
        set name "Call review"
        set srcintf "vlan20" "vlan100"
        set dstintf "vlan40"
        set srcaddr "NET-CORP" "NET-TRAIN"
        set dstaddr "HOST-REC01"
        set action accept
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
    next
    edit 18
        set name "Softphone media"
        set srcintf "vlan40"
        set dstintf "vlan11"
        set srcaddr "NET-VOICE"
        set dstaddr "NET-CDE-AGENT"
        set action accept
        set schedule "always"
        set service "SIP-UDP" "RTP-RANGE"
        set logtraffic all
    next
    edit 16
        set name "Scan to folder"
        set srcintf "vlan70"
        set dstintf "vlan11"
        set srcaddr "NET-PRINT"
        set dstaddr "NET-CDE-AGENT"
        set action accept
        set schedule "always"
        set service "SMB"
        set logtraffic all
    next
    edit 17
        set name "Token API staging"
        set srcintf "vlan80"
        set dstintf "vlan10"
        set srcaddr "NET-DEV"
        set dstaddr "GRP-TOKEN-SVC"
        set action accept
        set schedule "always"
        set service "TCP-8443"
        set logtraffic all
        set comments "CHG-2025-071"
    next
    edit 19
        set name "Insert batch pickup"
        set srcintf "vlan110"
        set dstintf "vlan10"
        set srcaddr "NET-MAIL"
        set dstaddr "HOST-SFTP01"
        set action accept
        set schedule "nightly-batch"
        set service "SSH" "SMB"
        set logtraffic all
    next
    edit 26
        set name "TEMP training build"
        set status disable
        set srcintf "vlan100"
        set dstintf "vlan11"
        set srcaddr "NET-TRAIN"
        set dstaddr "NET-CDE-AGENT"
        set action accept
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set comments "CHG-2026-003"
    next
    edit 21
        set name "Guest block internal"
        set srcintf "vlan50"
        set dstintf "any"
        set srcaddr "NET-GUEST"
        set dstaddr "GRP-RFC1918"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set send-deny-packet enable
    next
    edit 20
        set name "Block to CDE"
        set srcintf "vlan20" "vlan100" "vlan70" "vlan80" "vlan40" "vlan60" "vlan110"
        set dstintf "vlan10" "vlan11"
        set srcaddr "NET-CORP" "NET-TRAIN" "NET-PRINT" "NET-DEV" "NET-VOICE" "NET-FACIL" "NET-MAIL"
        set dstaddr "NET-CDE-APP" "NET-CDE-AGENT"
        set schedule "always"
        set service "ALL"
        set logtraffic all
    next
    edit 22
        set name "Corp RDP legacy"
        set srcintf "vlan20"
        set dstintf "vlan10"
        set srcaddr "NET-CORP"
        set dstaddr "NET-CDE-APP"
        set action accept
        set schedule "always"
        set service "RDP"
        set logtraffic all
    next
    edit 10
        set name "Corp directory services"
        set srcintf "vlan20" "vlan100" "vlan70" "vlan80" "vlan110"
        set dstintf "vlan30"
        set srcaddr "NET-CORP" "NET-TRAIN" "NET-PRINT" "NET-DEV" "NET-MAIL"
        set dstaddr "GRP-DC"
        set action accept
        set schedule "always"
        set service "DNS" "KERBEROS" "LDAP" "SMB"
        set logtraffic all
    next
    edit 11
        set name "Corp patching"
        set srcintf "vlan20" "vlan100" "vlan80" "vlan110"
        set dstintf "vlan30"
        set srcaddr "NET-CORP" "NET-TRAIN" "NET-DEV" "NET-MAIL"
        set dstaddr "HOST-WSUS01"
        set action accept
        set schedule "always"
        set service "TCP-8530"
        set logtraffic all
    next
    edit 29
        set name "Corp print"
        set srcintf "vlan20" "vlan100"
        set dstintf "vlan70"
        set srcaddr "NET-CORP" "NET-TRAIN"
        set dstaddr "HOST-PRT01"
        set action accept
        set schedule "always"
        set service "TCP-9100"
        set logtraffic all
    next
    edit 23
        set name "Facilities time and logs"
        set srcintf "vlan60"
        set dstintf "vlan30"
        set srcaddr "NET-FACIL"
        set dstaddr "HOST-LOG01"
        set action accept
        set schedule "always"
        set service "NTP" "SYSLOG"
        set logtraffic all
    next
    edit 24
        set name "Partner portal"
        set srcintf "ssl.root"
        set dstintf "vlan30"
        set srcaddr "NET-VPN-PARTNER"
        set dstaddr "HOST-PORTAL01"
        set action accept
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
    next
    edit 30
        set name "IT VPN to shared"
        set srcintf "ssl.root"
        set dstintf "vlan30"
        set srcaddr "NET-VPN-IT"
        set dstaddr "NET-SHARED"
        set action accept
        set schedule "always"
        set service "SSH" "RDP" "HTTPS"
        set logtraffic all
    next
    edit 31
        set name "Voice to carrier"
        set srcintf "vlan40"
        set dstintf "wan1"
        set srcaddr "HOST-PBX01"
        set dstaddr "EXT-SIPTRUNK"
        set action accept
        set schedule "always"
        set service "SIP-UDP" "RTP-RANGE"
        set logtraffic all
        set nat enable
    next
    edit 32
        set name "Print alerts mail"
        set srcintf "vlan70"
        set dstintf "wan1"
        set srcaddr "HOST-PRT01"
        set dstaddr "EXT-MAIL"
        set action accept
        set schedule "always"
        set service "SMTPS"
        set logtraffic all
        set nat enable
    next
    edit 25
        set name "Outbound web"
        set srcintf "vlan20" "vlan100" "vlan80" "vlan110" "vlan30"
        set dstintf "wan1"
        set srcaddr "NET-CORP" "NET-TRAIN" "NET-DEV" "NET-MAIL" "NET-SHARED"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
    edit 33
        set name "Guest internet"
        set srcintf "vlan50"
        set dstintf "wan1"
        set srcaddr "NET-GUEST"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic all
        set nat enable
    next
end
```

## BCPC-FW1\_event\_0106-0108.log

[Open the file](inputs/BCPC-FW1_event_0106-0108.log) · log, 87 KB

```
date=2026-01-06 time=06:11:40 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful" user="fjimenez" ui="https(10.20.30.15)" action="login" status="success" msg="Administrator fjimenez logged in successfully"
date=2026-01-06 time=06:12:38 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" user="plainscu.ops1" group="SSLVPN-PARTNER" remip=198.51.100.148 tunnelip=10.20.90.38 msg="SSL tunnel established"
date=2026-01-06 time=06:15:35 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan40" dhcp_msg="Ack" mac="3c:2c:30:28:aa:87" ip=10.20.40.170 lease=86400 hostname="BCPC-VOI170" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=06:20:26 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan110" dhcp_msg="Ack" mac="3c:2c:30:15:41:fa" ip=10.20.110.127 lease=86400 hostname="BCPC-MAI127" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=06:22:20 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful" user="fjimenez" ui="https(10.20.30.15)" action="login" status="success" msg="Administrator fjimenez logged in successfully"
date=2026-01-06 time=07:00:57 devname="BCPC-FW1" devid="FG100FTK20014417" type="utm" subtype="anomaly" level="alert" vd="root" logdesc="Attack detected by UTM/IPS DoS" srcip=198.51.100.3 srcintf="wan1" dstip=203.0.113.18 action="clear_session" attack="tcp_syn_flood" count=13 policyid=1 policytype="DoS-policy" msg="anomaly: tcp_syn_flood, 2345 > threshold 2000"
date=2026-01-06 time=07:17:22 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan100" dhcp_msg="Ack" mac="3c:2c:30:20:ee:05" ip=10.20.100.139 lease=86400 hostname="BCPC-TRA139" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=07:19:46 devname="BCPC-FW1" devid="FG100FTK20014417" type="utm" subtype="anomaly" level="alert" vd="root" logdesc="Attack detected by UTM/IPS DoS" srcip=192.0.2.224 srcintf="wan1" dstip=203.0.113.18 action="clear_session" attack="tcp_syn_flood" count=28 policyid=1 policytype="DoS-policy" msg="anomaly: tcp_syn_flood, 2139 > threshold 2000"
date=2026-01-06 time=07:23:03 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:7b:3d:0a" ip=10.20.50.117 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=07:25:31 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:91:fe:8f" ip=10.20.50.142 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=07:35:54 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:74:ba:9e" ip=10.20.50.111 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=08:03:19 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan110" dhcp_msg="Ack" mac="3c:2c:30:87:ff:2d" ip=10.20.110.140 lease=86400 hostname="BCPC-MAI140" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=08:22:44 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="notice" vd="root" logdesc="System performance statistics" action="perf-stats" cpu=4 mem=42 totalsession=1027 msg="Performance statistics"
date=2026-01-06 time=08:38:12 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:78:00:c9" ip=10.20.50.128 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=08:50:57 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="3c:2c:30:ec:c4:01" ip=10.20.20.179 lease=86400 hostname="BCPC-COR179" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=08:53:06 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="notice" vd="root" logdesc="System performance statistics" action="perf-stats" cpu=31 mem=42 totalsession=2899 msg="Performance statistics"
date=2026-01-06 time=08:54:01 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" user="caddocu.ops2" group="SSLVPN-PARTNER" remip=198.51.100.32 tunnelip=10.20.90.53 msg="SSL tunnel established"
date=2026-01-06 time=09:10:59 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:b3:7a:2f" ip=10.20.50.121 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=09:14:00 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="a0:ce:c8:1f:72:5b" ip=10.20.20.187 lease=86400 hostname="TFCUS-LT07" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=09:23:20 devname="BCPC-FW1" devid="FG100FTK20014417" type="utm" subtype="anomaly" level="alert" vd="root" logdesc="Attack detected by UTM/IPS DoS" srcip=198.51.100.226 srcintf="wan1" dstip=203.0.113.18 action="clear_session" attack="tcp_syn_flood" count=6 policyid=1 policytype="DoS-policy" msg="anomaly: tcp_syn_flood, 2071 > threshold 2000"
date=2026-01-06 time=09:41:11 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" user="redoakcu.sup" group="SSLVPN-PARTNER" remip=198.51.100.151 tunnelip=10.20.90.54 msg="SSL tunnel established"
date=2026-01-06 time=09:46:19 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="3c:2c:30:e1:e6:cb" ip=10.20.20.108 lease=86400 hostname="BCPC-COR108" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=10:08:40 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="notice" vd="root" logdesc="System performance statistics" action="perf-stats" cpu=17 mem=39 totalsession=2703 msg="Performance statistics"
date=2026-01-06 time=10:17:04 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="Admin login successful" user="fjimenez" ui="https(10.20.30.15)" action="login" status="success" msg="Administrator fjimenez logged in successfully"
date=2026-01-06 time=10:20:14 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="3c:2c:30:84:1a:4d" ip=10.20.20.146 lease=86400 hostname="BCPC-COR146" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=10:23:47 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="notice" vd="root" logdesc="System performance statistics" action="perf-stats" cpu=18 mem=41 totalsession=3547 msg="Performance statistics"
date=2026-01-06 time=10:25:32 devname="BCPC-FW1" devid="FG100FTK20014417" type="utm" subtype="anomaly" level="alert" vd="root" logdesc="Attack detected by UTM/IPS DoS" srcip=192.0.2.66 srcintf="wan1" dstip=203.0.113.18 action="clear_session" attack="tcp_syn_flood" count=47 policyid=1 policytype="DoS-policy" msg="anomaly: tcp_syn_flood, 2258 > threshold 2000"
date=2026-01-06 time=10:26:27 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan110" dhcp_msg="Ack" mac="3c:2c:30:85:a0:e7" ip=10.20.110.117 lease=86400 hostname="BCPC-MAI117" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=10:39:01 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan110" dhcp_msg="Ack" mac="3c:2c:30:c9:6f:89" ip=10.20.110.133 lease=86400 hostname="BCPC-MAI133" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=10:44:00 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="a0:ce:c8:1f:72:5b" ip=10.20.50.143 lease=86400 hostname="TFCUS-LT07" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=10:51:15 devname="BCPC-FW1" devid="FG100FTK20014417" type="utm" subtype="anomaly" level="alert" vd="root" logdesc="Attack detected by UTM/IPS DoS" srcip=192.0.2.104 srcintf="wan1" dstip=203.0.113.18 action="clear_session" attack="tcp_syn_flood" count=21 policyid=1 policytype="DoS-policy" msg="anomaly: tcp_syn_flood, 2545 > threshold 2000"
date=2026-01-06 time=10:54:59 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="notice" vd="root" logdesc="System performance statistics" action="perf-stats" cpu=4 mem=41 totalsession=2193 msg="Performance statistics"
date=2026-01-06 time=11:06:56 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan110" dhcp_msg="Ack" mac="3c:2c:30:ca:50:62" ip=10.20.110.126 lease=86400 hostname="BCPC-MAI126" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=11:24:46 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan40" dhcp_msg="Ack" mac="3c:2c:30:ba:e6:b5" ip=10.20.40.135 lease=86400 hostname="BCPC-VOI135" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=11:38:06 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="3c:2c:30:53:f5:68" ip=10.20.20.123 lease=86400 hostname="BCPC-COR123" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=11:44:49 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan20" dhcp_msg="Ack" mac="3c:2c:30:72:9d:3d" ip=10.20.20.121 lease=86400 hostname="BCPC-COR121" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=11:45:43 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:42:d7:40" ip=10.20.50.126 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"
date=2026-01-06 time=11:46:34 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="vpn" level="information" vd="root" logdesc="SSL VPN tunnel up" action="tunnel-up" tunneltype="ssl-tunnel" user="plainscu.ops1" group="SSLVPN-PARTNER" remip=198.51.100.105 tunnelip=10.20.90.31 msg="SSL tunnel established"
date=2026-01-06 time=11:53:24 devname="BCPC-FW1" devid="FG100FTK20014417" type="event" subtype="system" level="information" vd="root" logdesc="DHCP Ack log" interface="vlan50" dhcp_msg="Ack" mac="3c:2c:30:83:1c:9a" ip=10.20.50.141 lease=86400 hostname="iPhone" msg="DHCP server sends a DHCPACK"

… (the rest is in the original file)
```

## BCPC-FW1\_traffic\_rollup\_0106-0108.csv

[Open the file](inputs/BCPC-FW1_traffic_rollup_0106-0108.csv) · CSV table, 46 KB

| first\_seen | last\_seen | srcip | srcintf | dstip | dstintf | proto | dstport | policyid | action | sessions | sentpkt | rcvdpkt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-06 07:35:34 | 2026-01-06 07:59:34 | 10.20.20.41 | vlan20 | 10.20.10.22 | vlan10 | tcp | 22 | 14 | close | 3 | 90 | 192 |
| 2026-01-06 08:02:09 | 2026-01-06 08:19:09 | 10.20.40.10 | vlan40 | 10.20.11.39 | vlan11 | udp | 5060 | 18 | accept | 22 | 198 | 389 |
| 2026-01-06 08:02:39 | 2026-01-06 08:37:39 | 10.20.40.10 | vlan40 | 10.20.11.43 | vlan11 | udp | 28868 | 18 | accept | 5 | 135 | 218 |
| 2026-01-06 08:06:43 | 2026-01-06 08:31:43 | 10.20.40.10 | vlan40 | 10.20.11.24 | vlan11 | udp | 19676 | 18 | accept | 5 | 100 | 99 |
| 2026-01-06 08:07:06 | 2026-01-06 08:25:06 | 10.20.11.34 | vlan11 | 10.20.40.10 | vlan40 | udp | 5060 | 8 | accept | 49 | 833 | 1294 |
| 2026-01-06 08:24:24 | 2026-01-06 08:57:24 | 10.20.11.43 | vlan11 | 10.20.40.10 | vlan40 | udp | 5060 | 8 | accept | 20 | 280 | 631 |
| 2026-01-06 08:34:17 | 2026-01-06 09:13:17 | 10.20.30.25 | vlan30 | 10.20.10.36 | vlan10 | tcp | 8443 | 7 | close | 468 | 11232 | 12822 |
| 2026-01-06 09:00:40 | 2026-01-06 09:06:40 | 10.20.11.26 | vlan11 | 10.20.40.10 | vlan40 | udp | 5060 | 8 | accept | 32 | 512 | 647 |
| 2026-01-06 09:12:39 | 2026-01-06 09:16:39 | 10.20.40.10 | vlan40 | 10.20.11.20 | vlan11 | udp | 5060 | 18 | accept | 36 | 612 | 624 |
| 2026-01-06 09:20:08 | 2026-01-06 09:24:02 | 10.20.20.187 | vlan20 | 10.20.10.11 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131035 | 131035 | 0 |
| 2026-01-06 09:24:08 | 2026-01-06 09:28:02 | 10.20.20.187 | vlan20 | 10.20.10.12 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131042 | 131042 | 0 |
| 2026-01-06 09:24:31 | 2026-01-06 09:40:31 | 10.20.11.33 | vlan11 | 10.20.40.10 | vlan40 | udp | 5060 | 8 | accept | 42 | 504 | 1055 |
| 2026-01-06 09:28:08 | 2026-01-06 09:32:01 | 10.20.20.187 | vlan20 | 10.20.10.21 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131033 | 131033 | 0 |
| 2026-01-06 09:32:00 | 2026-01-06 09:55:00 | 10.20.11.31 | vlan11 | 10.20.40.10 | vlan40 | udp | 5060 | 8 | accept | 60 | 660 | 1427 |
| 2026-01-06 09:32:08 | 2026-01-06 09:36:04 | 10.20.20.187 | vlan20 | 10.20.10.22 | vlan10 | tcp | 1-65535 (65534 ports) | 20 | deny | 131036 | 131036 | 0 |
| 2026-01-06 09:32:59 | 2026-01-06 09:32:59 | 10.20.20.187 | vlan20 | 10.20.10.22 | vlan10 | tcp | 22 | 14 | client-rst | 1 | 2 | 1 |
| 2026-01-06 09:36:08 | 2026-01-06 09:40:02 | 10.20.20.187 | vlan20 | 10.20.10.25 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131030 | 131030 | 0 |
| 2026-01-06 09:37:43 | 2026-01-06 10:09:43 | 10.20.40.10 | vlan40 | 10.20.11.31 | vlan11 | udp | 17398 | 18 | accept | 2 | 22 | 46 |
| 2026-01-06 09:40:08 | 2026-01-06 09:44:01 | 10.20.20.187 | vlan20 | 10.20.10.31 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131059 | 131059 | 0 |
| 2026-01-06 09:44:08 | 2026-01-06 09:48:05 | 10.20.20.187 | vlan20 | 10.20.10.33 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131042 | 131042 | 0 |
| 2026-01-06 09:48:08 | 2026-01-06 09:52:03 | 10.20.20.187 | vlan20 | 10.20.10.34 | vlan10 | tcp | 1-65535 (65535 ports) | 20 | deny | 131061 | 131061 | 0 |
| 2026-01-06 09:48:28 | 2026-01-06 10:24:28 | 10.20.20.62 | vlan20 | 10.20.40.12 | vlan40 | tcp | 443 | 12 | close | 22 | 572 | 739 |
| 2026-01-06 09:52:08 | 2026-01-06 09:56:05 | 10.20.20.187 | vlan20 | 10.20.11.21 | vlan11 | tcp | 1-65535 (65535 ports) | 20 | deny | 131036 | 131036 | 0 |
| 2026-01-06 09:54:39 | 2026-01-06 10:13:39 | 10.20.40.10 | vlan40 | 10.20.11.45 | vlan11 | udp | 5060 | 18 | accept | 42 | 630 | 1255 |
| 2026-01-06 09:56:08 | 2026-01-06 10:00:05 | 10.20.20.187 | vlan20 | 10.20.11.27 | vlan11 | tcp | 1-65535 (65535 ports) | 20 | deny | 131032 | 131032 | 0 |
| 2026-01-06 10:00:08 | 2026-01-06 10:04:02 | 10.20.20.187 | vlan20 | 10.20.11.34 | vlan11 | tcp | 1-65535 (65535 ports) | 20 | deny | 131042 | 131042 | 0 |
| 2026-01-06 10:04:08 | 2026-01-06 10:08:01 | 10.20.20.187 | vlan20 | 10.20.11.42 | vlan11 | tcp | 1-65535 (65535 ports) | 20 | deny | 131060 | 131060 | 0 |
| 2026-01-06 10:04:29 | 2026-01-06 10:33:29 | 10.20.40.10 | vlan40 | 10.20.11.23 | vlan11 | udp | 5060 | 18 | accept | 44 | 924 | 1162 |
| 2026-01-06 10:08:08 | 2026-01-06 10:12:01 | 10.20.20.187 | vlan20 | 10.20.11.50 | vlan11 | tcp | 1-65535 (65535 ports) | 20 | deny | 131070 | 131070 | 0 |
| 2026-01-06 10:13:16 | 2026-01-06 10:14:13 | 10.20.20.187 | vlan20 | 10.20.10.11 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:14:16 | 2026-01-06 10:15:13 | 10.20.20.187 | vlan20 | 10.20.10.12 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:15:16 | 2026-01-06 10:16:13 | 10.20.20.187 | vlan20 | 10.20.10.21 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:16:16 | 2026-01-06 10:17:12 | 10.20.20.187 | vlan20 | 10.20.10.22 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:16:42 | 2026-01-06 10:43:42 | 10.20.30.25 | vlan30 | 10.20.10.31 | vlan10 | tcp | 8443 | 7 | close | 359 | 10052 | 11600 |
| 2026-01-06 10:17:16 | 2026-01-06 10:18:12 | 10.20.20.187 | vlan20 | 10.20.10.25 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:18:16 | 2026-01-06 10:19:13 | 10.20.20.187 | vlan20 | 10.20.10.31 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:19:16 | 2026-01-06 10:20:10 | 10.20.20.187 | vlan20 | 10.20.10.33 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:20:16 | 2026-01-06 10:21:11 | 10.20.20.187 | vlan20 | 10.20.10.34 | vlan10 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:21:16 | 2026-01-06 10:22:10 | 10.20.20.187 | vlan20 | 10.20.11.21 | vlan11 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:22:16 | 2026-01-06 10:23:12 | 10.20.20.187 | vlan20 | 10.20.11.27 | vlan11 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:23:16 | 2026-01-06 10:24:12 | 10.20.20.187 | vlan20 | 10.20.11.34 | vlan11 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:24:16 | 2026-01-06 10:25:11 | 10.20.20.187 | vlan20 | 10.20.11.42 | vlan11 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:25:16 | 2026-01-06 10:26:10 | 10.20.20.187 | vlan20 | 10.20.11.50 | vlan11 | udp | 7-65024 (100 ports) | 20 | deny | 200 | 200 | 0 |
| 2026-01-06 10:50:08 | 2026-01-06 10:54:05 | 10.20.50.143 | vlan50 | 10.20.10.11 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 10:54:08 | 2026-01-06 10:58:02 | 10.20.50.143 | vlan50 | 10.20.10.12 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 10:58:08 | 2026-01-06 11:02:03 | 10.20.50.143 | vlan50 | 10.20.10.21 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:02:08 | 2026-01-06 11:06:02 | 10.20.50.143 | vlan50 | 10.20.10.22 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:06:08 | 2026-01-06 11:10:01 | 10.20.50.143 | vlan50 | 10.20.10.25 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:08:16 | 2026-01-06 11:35:16 | 10.20.40.10 | vlan40 | 10.20.11.39 | vlan11 | udp | 28288 | 18 | accept | 1 | 12 | 18 |
| 2026-01-06 11:10:08 | 2026-01-06 11:14:05 | 10.20.50.143 | vlan50 | 10.20.10.31 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:11:11 | 2026-01-06 11:24:11 | 10.20.40.10 | vlan40 | 10.20.11.40 | vlan11 | udp | 18266 | 18 | accept | 2 | 36 | 85 |
| 2026-01-06 11:12:57 | 2026-01-06 11:42:57 | 10.20.80.21 | vlan80 | 10.20.10.31 | vlan10 | tcp | 8443 | 17 | close | 14 | 294 | 533 |
| 2026-01-06 11:14:08 | 2026-01-06 11:18:03 | 10.20.50.143 | vlan50 | 10.20.10.33 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:18:08 | 2026-01-06 11:22:03 | 10.20.50.143 | vlan50 | 10.20.10.34 | vlan10 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:22:08 | 2026-01-06 11:26:04 | 10.20.50.143 | vlan50 | 10.20.11.21 | vlan11 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:26:08 | 2026-01-06 11:30:01 | 10.20.50.143 | vlan50 | 10.20.11.27 | vlan11 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:30:08 | 2026-01-06 11:34:03 | 10.20.50.143 | vlan50 | 10.20.11.34 | vlan11 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:34:08 | 2026-01-06 11:38:05 | 10.20.50.143 | vlan50 | 10.20.11.42 | vlan11 | tcp | 1-65535 (65535 ports) | 21 | deny | 65535 | 65535 | 0 |
| 2026-01-06 11:37:02 | 2026-01-06 11:50:02 | 10.20.30.15 | vlan30 | 10.20.10.21 | vlan10 | tcp | 3389 | 2 | close | 1 | 22 | 45 |

… (337 more rows in the original file)

## BCPC-SW1\_show\_20260112.txt

[Open the file](inputs/BCPC-SW1_show_20260112.txt) · text, 19 KB

```
BCPC-SW1#terminal length 0
BCPC-SW1#show clock
09:02:17.402 CST Mon Jan 12 2026
BCPC-SW1#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      AGT-24             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/2      AGT-50             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/3      AGT-41             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/4      AGT-31             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/5      MFP-02             connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/6      CRP-61             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7      AGT-23             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/8      CAM-03             connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/9      INS-CTL            connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/10     CRP-72             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/11     AGT-21             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/12     AGT-46             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     AGT-27             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     AGT-22             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     AGT-37             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/16     TRN-16             connected    100        a-full a-1000 10/100/1000BaseTX
Gi1/0/17     PHN-05             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/18     TRN-11             connected    100        a-full a-1000 10/100/1000BaseTX
Gi1/0/19     CAM-02             connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/20     AGT-33             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/21     AGT-45             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/22     AGT-35             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/23     CRP-71             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/24     AGT-43             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/25     MFP-01             connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/26     PBX01              connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/27     AGT-39             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/28     CAM-06             connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/29     MAIL-PC1           connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/30     PHN-03             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/31     PHN-02             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/32     NVR01 LAN1         connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/33     INS-02             connected    110        a-full a-1000 10/100/1000BaseTX
Gi1/0/34     MFP-03             connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/35     TRN-12             connected    100        a-full a-1000 10/100/1000BaseTX
Gi1/0/36     PHN-01             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/37     AGT-34             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/38     PRT01              connected    70         a-full a-1000 10/100/1000BaseTX
Gi1/0/39     AGT-47             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/40     CAM-01             connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/41     CRP-74             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/42     CRP-42             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/43     TRN-14             connected    100        a-full a-1000 10/100/1000BaseTX
Gi1/0/44     AGT-29             connected    11         a-full a-1000 10/100/1000BaseTX
Gi1/0/45     PHN-04             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/46     CRP-41             connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/47     TRN-13             connected    100        a-full a-1000 10/100/1000BaseTX
Gi1/0/48     AGT-40             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/1      AGT-26             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/2      DEV-22             connected    80         a-full a-1000 10/100/1000BaseTX
Gi2/0/3      AGT-20             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/4      CRP-62             connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/5      card room          connected    10         a-full a-1000 10/100/1000BaseTX
Gi2/0/6      card room 2        connected    10         a-full a-1000 10/100/1000BaseTX
Gi2/0/7      TRN-15             connected    100        a-full a-1000 10/100/1000BaseTX
Gi2/0/8      AGT-42             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/9      AGT-25             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/10     DEV-30             connected    80         a-full a-1000 10/100/1000BaseTX
Gi2/0/11     AGT-28             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/12     AGT-32             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/13     REC01              connected    40         a-full a-1000 10/100/1000BaseTX
Gi2/0/14     PHN-06             connected    40         a-full a-1000 10/100/1000BaseTX
Gi2/0/15     AGT-44             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/16     CRP-12             connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/17     AGT-30             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/18     AGT-38             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/19     DEV-21             connected    80         a-full a-1000 10/100/1000BaseTX
Gi2/0/20     DOOR01             connected    60         a-full a-1000 10/100/1000BaseTX
Gi2/0/21     CAM-04             connected    60         a-full a-1000 10/100/1000BaseTX
Gi2/0/22     CAM-05             connected    60         a-full a-1000 10/100/1000BaseTX
Gi2/0/23     AGT-36             connected    11         a-full a-1000 10/100/1000BaseTX
Gi2/0/24     CRP-73             connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/25     CRP-11             connected    20         a-full a-1000 10/100/1000BaseTX
Gi2/0/26                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/27                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/28                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/29                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/30                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/31                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/32                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/33                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/34                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/35                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/36                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/37                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/38                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/39                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/40                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/41                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/42                        disabled     999          auto   auto 10/100/1000BaseTX
Gi2/0/43     test jack          notconnect   20           auto   auto 10/100/1000BaseTX
Gi2/0/44     test jack          notconnect   50           auto   auto 10/100/1000BaseTX
Gi2/0/45     test jack          notconnect   60           auto   auto 10/100/1000BaseTX
Gi2/0/46     test jack          notconnect   70           auto   auto 10/100/1000BaseTX
Gi2/0/47     test jack          notconnect   80           auto   auto 10/100/1000BaseTX
Gi2/0/48     test jack          notconnect   110          auto   auto 10/100/1000BaseTX
Te1/1/1      ESX01 uplink       connected    trunk        full    10G SFP-10GBase-SR
Te1/1/2      BCPC-FW1 x1        connected    trunk        full    10G SFP-10GBase-SR

BCPC-SW1#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    0011.328c.4e11    DYNAMIC     Gi2/0/5
  10    0040.8cd1.2207    DYNAMIC     Gi2/0/6
  10    0050.5624.47e3    DYNAMIC     Te1/1/1
  10    0050.5634.7f06    DYNAMIC     Te1/1/1
  10    0050.5640.4300    DYNAMIC     Te1/1/1
  10    0050.5650.39be    DYNAMIC     Te1/1/1
  10    0050.565d.c751    DYNAMIC     Te1/1/1
  10    0050.566e.d08f    DYNAMIC     Te1/1/1
  10    0050.5682.b70e    DYNAMIC     Te1/1/1
  10    0050.56ee.7f1a    DYNAMIC     Te1/1/1
  10    0050.56f0.7ec2    DYNAMIC     Te1/1/1
  11    3c2c.3002.6b6e    DYNAMIC     Gi2/0/3
  11    3c2c.3009.d6bb    DYNAMIC     Gi1/0/20
  11    3c2c.300b.b7ce    DYNAMIC     Gi2/0/12
  11    3c2c.3017.5c64    DYNAMIC     Gi1/0/22
  11    3c2c.3021.9eb5    DYNAMIC     Gi2/0/11
  11    3c2c.3028.4c9e    DYNAMIC     Gi2/0/15
  11    3c2c.3029.cf10    DYNAMIC     Gi1/0/12
  11    3c2c.302e.6aae    DYNAMIC     Gi1/0/48
  11    3c2c.303c.7dec    DYNAMIC     Gi2/0/23
  11    3c2c.3054.5594    DYNAMIC     Gi1/0/11
  11    3c2c.305a.1d83    DYNAMIC     Gi1/0/4
  11    3c2c.305d.64c4    DYNAMIC     Gi1/0/7
  11    3c2c.305e.f6f1    DYNAMIC     Gi2/0/17
  11    3c2c.3079.b080    DYNAMIC     Gi1/0/39
  11    3c2c.3087.21a9    DYNAMIC     Gi2/0/1
  11    3c2c.308d.2f9f    DYNAMIC     Gi2/0/8
  11    3c2c.3097.12dd    DYNAMIC     Gi1/0/27
  11    3c2c.3098.0bb8    DYNAMIC     Gi1/0/1
  11    3c2c.309a.01ad    DYNAMIC     Gi1/0/13
  11    3c2c.309c.f6a1    DYNAMIC     Gi1/0/44
  11    3c2c.30a0.6568    DYNAMIC     Gi1/0/14
  11    3c2c.30a2.9c5a    DYNAMIC     Gi1/0/24
  11    3c2c.30b0.b580    DYNAMIC     Gi1/0/15
  11    3c2c.30b9.4bae    DYNAMIC     Gi1/0/3
  11    3c2c.30c0.04e7    DYNAMIC     Gi1/0/37
  11    3c2c.30d4.544a    DYNAMIC     Gi2/0/9
  11    3c2c.30e9.d74a    DYNAMIC     Gi1/0/2
  11    3c2c.30ec.37bc    DYNAMIC     Gi2/0/18
  11    3c2c.30f7.5218    DYNAMIC     Gi1/0/21
  20    3c2c.3048.5565    DYNAMIC     Gi1/0/41
  20    3c2c.305b.05f2    DYNAMIC     Gi1/0/42
  20    3c2c.3080.a68c    DYNAMIC     Gi1/0/6
  20    3c2c.3087.96ae    DYNAMIC     Gi1/0/46
  20    3c2c.30b2.8cb0    DYNAMIC     Gi1/0/23
  20    3c2c.30b6.119c    DYNAMIC     Gi2/0/25
  20    3c2c.30ba.8ff8    DYNAMIC     Gi2/0/16
  20    3c2c.30d1.b358    DYNAMIC     Gi1/0/10
  20    3c2c.30e6.baab    DYNAMIC     Gi2/0/24
  20    3c2c.30ed.93b6    DYNAMIC     Gi2/0/4
  30    0050.561c.10fc    DYNAMIC     Te1/1/1
  30    0050.5643.d336    DYNAMIC     Te1/1/1
  30    0050.564c.1ed7    DYNAMIC     Te1/1/1
  30    0050.5656.debe    DYNAMIC     Te1/1/1
  30    0050.5656.e8f9    DYNAMIC     Te1/1/1
  30    0050.5696.48e8    DYNAMIC     Te1/1/1
  30    0050.56ab.6a42    DYNAMIC     Te1/1/1
  40    0015.6520.9a04    DYNAMIC     Gi1/0/26
  40    0015.6520.9b71    DYNAMIC     Gi2/0/13
  40    3c2c.304b.39c1    DYNAMIC     Gi1/0/30
  40    3c2c.305b.ffad    DYNAMIC     Gi1/0/45
  40    3c2c.305c.2dfb    DYNAMIC     Gi1/0/17
  40    3c2c.308b.b820    DYNAMIC     Gi2/0/14
  40    3c2c.3095.f0ce    DYNAMIC     Gi1/0/31
  40    3c2c.30a2.f58c    DYNAMIC     Gi1/0/36
  60    000b.8241.07c3    DYNAMIC     Gi2/0/20
  60    0011.328c.4e10    DYNAMIC     Gi1/0/32
  60    0040.8cd1.2201    DYNAMIC     Gi1/0/40
  60    0040.8cd1.2202    DYNAMIC     Gi1/0/19
  60    0040.8cd1.2203    DYNAMIC     Gi1/0/8
  60    0040.8cd1.2204    DYNAMIC     Gi2/0/21
  60    0040.8cd1.2205    DYNAMIC     Gi2/0/22
  60    0040.8cd1.2206    DYNAMIC     Gi1/0/28
  70    3c2c.300e.6451    DYNAMIC     Gi1/0/34
  70    3c2c.3028.d557    DYNAMIC     Gi1/0/25
  70    3c2c.30b9.f490    DYNAMIC     Gi1/0/38
  70    3c2c.30d7.9a8a    DYNAMIC     Gi1/0/5
  80    3c2c.305c.15f1    DYNAMIC     Gi2/0/2
  80    3c2c.3073.541b    DYNAMIC     Gi2/0/10
  80    3c2c.30e1.5c70    DYNAMIC     Gi2/0/19
 100    3c2c.3000.b3cf    DYNAMIC     Gi1/0/16
 100    3c2c.3012.d4ee    DYNAMIC     Gi1/0/47
 100    3c2c.3044.38a2    DYNAMIC     Gi1/0/18
 100    3c2c.305c.f763    DYNAMIC     Gi1/0/35
 100    3c2c.3068.79bf    DYNAMIC     Gi2/0/7
 100    3c2c.30b3.c224    DYNAMIC     Gi1/0/43
 110    3c2c.3030.97ad    DYNAMIC     Gi1/0/29
 110    3c2c.308e.d13a    DYNAMIC     Gi1/0/9
 110    3c2c.30bf.129a    DYNAMIC     Gi1/0/33
Total Mac Addresses for this criterion: 89

BCPC-SW1#show lldp neighbors
Capability codes:
    (R) Router, (B) Bridge, (T) Telephone, (W) WLAN Access Point, (S) Station, (O) Other

Device ID           Local Intf     Hold-time  Capability      Port ID
MFP-02              Gi1/0/5        120        S               eth0
CAM-03              Gi1/0/8        120        S               eth0
PHN-05              Gi1/0/17       120        T               eth0
CAM-02              Gi1/0/19       120        S               eth0
MFP-01              Gi1/0/25       120        S               eth0
PBX01               Gi1/0/26       120        S               eth0
CAM-06              Gi1/0/28       120        S               eth0
PHN-03              Gi1/0/30       120        T               eth0
PHN-02              Gi1/0/31       120        T               eth0
NVR01               Gi1/0/32       120        S               eth0
MFP-03              Gi1/0/34       120        S               eth0
PHN-01              Gi1/0/36       120        T               eth0
CAM-01              Gi1/0/40       120        S               eth0
PHN-04              Gi1/0/45       120        T               eth0
NVR01               Gi2/0/5        120        S               eth1
CAM-07              Gi2/0/6        120        S               eth0
REC01               Gi2/0/13       120        S               eth0
PHN-06              Gi2/0/14       120        T               eth0
DOOR01              Gi2/0/20       120        S               eth0
CAM-04              Gi2/0/21       120        S               eth0
CAM-05              Gi2/0/22       120        S               eth0
ESX01               Te1/1/1        120        B               vmnic2
BCPC-FW1            Te1/1/2        120        B,R             x1

BCPC-SW1#exit

BCPC-FW1 # get system arp
Address           Age(min)   Hardware Addr      Interface
10.20.10.11       8          00:50:56:82:b7:0e  vlan10
10.20.10.12       8          00:50:56:ee:7f:1a  vlan10
10.20.10.21       4          00:50:56:50:39:be  vlan10
10.20.10.22       3          00:50:56:f0:7e:c2  vlan10
10.20.10.25       7          00:50:56:34:7f:06  vlan10
10.20.10.31       0          00:50:56:6e:d0:8f  vlan10
10.20.10.33       3          00:50:56:5d:c7:51  vlan10
10.20.10.34       7          00:50:56:24:47:e3  vlan10
10.20.10.35       4          00:11:32:8c:4e:11  vlan10
10.20.10.36       2          00:50:56:40:43:00  vlan10
10.20.10.81       4          00:40:8c:d1:22:07  vlan10
10.20.11.20       4          3c:2c:30:02:6b:6e  vlan11
10.20.11.21       7          3c:2c:30:54:55:94  vlan11
10.20.11.22       9          3c:2c:30:a0:65:68  vlan11
10.20.11.23       7          3c:2c:30:5d:64:c4  vlan11
10.20.11.24       8          3c:2c:30:98:0b:b8  vlan11
10.20.11.25       9          3c:2c:30:d4:54:4a  vlan11
10.20.11.26       1          3c:2c:30:87:21:a9  vlan11
10.20.11.27       0          3c:2c:30:9a:01:ad  vlan11
10.20.11.28       2          3c:2c:30:21:9e:b5  vlan11
10.20.11.29       4          3c:2c:30:9c:f6:a1  vlan11
10.20.11.30       4          3c:2c:30:5e:f6:f1  vlan11
10.20.11.31       8          3c:2c:30:5a:1d:83  vlan11
10.20.11.32       5          3c:2c:30:0b:b7:ce  vlan11
10.20.11.33       9          3c:2c:30:09:d6:bb  vlan11
10.20.11.34       4          3c:2c:30:c0:04:e7  vlan11
10.20.11.35       8          3c:2c:30:17:5c:64  vlan11
10.20.11.36       0          3c:2c:30:3c:7d:ec  vlan11
10.20.11.37       7          3c:2c:30:b0:b5:80  vlan11
10.20.11.38       5          3c:2c:30:ec:37:bc  vlan11
10.20.11.39       5          3c:2c:30:97:12:dd  vlan11
10.20.11.40       9          3c:2c:30:2e:6a:ae  vlan11
10.20.11.41       2          3c:2c:30:b9:4b:ae  vlan11
10.20.11.42       0          3c:2c:30:8d:2f:9f  vlan11
10.20.11.43       0          3c:2c:30:a2:9c:5a  vlan11
10.20.11.44       4          3c:2c:30:28:4c:9e  vlan11
10.20.11.45       8          3c:2c:30:f7:52:18  vlan11
10.20.11.46       7          3c:2c:30:29:cf:10  vlan11
10.20.11.47       1          3c:2c:30:79:b0:80  vlan11
10.20.11.50       8          3c:2c:30:e9:d7:4a  vlan11
10.20.20.11       3          3c:2c:30:b6:11:9c  vlan20
10.20.20.12       0          3c:2c:30:ba:8f:f8  vlan20
10.20.20.41       6          3c:2c:30:87:96:ae  vlan20
10.20.20.42       6          3c:2c:30:5b:05:f2  vlan20
10.20.20.61       9          3c:2c:30:80:a6:8c  vlan20
10.20.20.62       9          3c:2c:30:ed:93:b6  vlan20
10.20.20.71       7          3c:2c:30:b2:8c:b0  vlan20
10.20.20.72       6          3c:2c:30:d1:b3:58  vlan20
10.20.20.73       7          3c:2c:30:e6:ba:ab  vlan20
10.20.20.74       6          3c:2c:30:48:55:65  vlan20
10.20.30.10       3          00:50:56:1c:10:fc  vlan30
10.20.30.11       4          00:50:56:ab:6a:42  vlan30
10.20.30.15       7          00:50:56:43:d3:36  vlan30
10.20.30.18       1          00:50:56:56:de:be  vlan30
10.20.30.20       4          00:50:56:4c:1e:d7  vlan30
10.20.30.22       0          00:50:56:96:48:e8  vlan30
10.20.30.25       6          00:50:56:56:e8:f9  vlan30
10.20.40.10       9          00:15:65:20:9a:04  vlan40
10.20.40.12       4          00:15:65:20:9b:71  vlan40
10.20.40.51       7          3c:2c:30:a2:f5:8c  vlan40
10.20.40.52       4          3c:2c:30:95:f0:ce  vlan40
10.20.40.53       2          3c:2c:30:4b:39:c1  vlan40
10.20.40.54       2          3c:2c:30:5b:ff:ad  vlan40
10.20.40.55       7          3c:2c:30:5c:2d:fb  vlan40
10.20.40.56       8          3c:2c:30:8b:b8:20  vlan40
10.20.60.11       7          00:0b:82:41:07:c3  vlan60
10.20.60.15       5          00:11:32:8c:4e:10  vlan60
10.20.60.21       8          00:40:8c:d1:22:01  vlan60
10.20.60.22       2          00:40:8c:d1:22:02  vlan60
10.20.60.23       6          00:40:8c:d1:22:03  vlan60
10.20.60.24       9          00:40:8c:d1:22:04  vlan60
10.20.60.25       8          00:40:8c:d1:22:05  vlan60
10.20.60.26       0          00:40:8c:d1:22:06  vlan60
10.20.70.10       1          3c:2c:30:b9:f4:90  vlan70
10.20.70.21       3          3c:2c:30:28:d5:57  vlan70
10.20.70.22       4          3c:2c:30:d7:9a:8a  vlan70
10.20.70.23       1          3c:2c:30:0e:64:51  vlan70
10.20.80.21       1          3c:2c:30:e1:5c:70  vlan80
10.20.80.22       0          3c:2c:30:5c:15:f1  vlan80
10.20.80.30       5          3c:2c:30:73:54:1b  vlan80
10.20.100.11      6          3c:2c:30:44:38:a2  vlan100
10.20.100.12      1          3c:2c:30:5c:f7:63  vlan100
10.20.100.13      6          3c:2c:30:12:d4:ee  vlan100
10.20.100.14      7          3c:2c:30:b3:c2:24  vlan100
10.20.100.15      0          3c:2c:30:68:79:bf  vlan100
10.20.100.16      1          3c:2c:30:00:b3:cf  vlan100
10.20.110.10      1          3c:2c:30:8e:d1:3a  vlan110
10.20.110.11      3          3c:2c:30:bf:12:9a  vlan110
10.20.110.20      9          3c:2c:30:30:97:ad  vlan110
```

## BCPC\_approved\_flows.xlsx

[Open the file](inputs/BCPC_approved_flows.xlsx) · Excel workbook, 7 KB

**Sheet: Approved**

| Ref | Source | Destination | Service | Hours | Owner | Approved | Review / expiry | Business reason |
|---|---|---|---|---|---|---|---|---|
| AF-01 | JUMP01 10.20.30.15 | CDE-APP, CDE-AGENT | SSH, RDP | Any | F. Jimenez | 2025-03-11 | 2026-03 | Server and workstation administration. MFA at JUMP01 sign-in. |
| AF-02 | IT admin PCs 10.20.20.11, 10.20.20.12 | JUMP01 10.20.30.15 | RDP | Any | F. Jimenez | 2025-03-11 | 2026-03 | Admin access to jump host |
| AF-03 | Finance PC 10.20.20.41 | SFTP01 10.20.10.22 | SSH (SFTP) | Any | G. Wright | 2025-03-11 | 2026-03 | Settlement file pickup, twice a day. Files carry truncated card numbers. |
| AF-04 | PBX01 10.20.40.10 (both directions) | CDE-AGENT | SIP-UDP, RTP-RANGE | Any | K. Rahman (VoIP vendor) | 2025-04-02 | 2026-04 | Agent softphones. All media is anchored on the PBX. |
| AF-05 | QA leads 10.20.20.61, 10.20.20.62 | REC01 10.20.40.12 | HTTPS | Any | G. Wright | 2025-04-02 | 2026-04 | Call scoring |
| AF-06 | CDE-AGENT | PRT01 10.20.70.10 | TCP-9100 | Any | G. Wright | 2025-03-11 | 2026-03 | Payment receipts, truncated number only |
| AF-07 | IT staff VPN pool 10.20.90.128/25 | CDE-APP | SSH, RDP | Any | F. Jimenez | 2025-03-11 | 2026-03 | After-hours support. MFA on VPN. |
| AF-08 | Inserter controller 10.20.110.10 | SFTP01 10.20.10.22 | SSH (SFTP) | 22:00-02:00 | G. Wright | 2025-05-20 | 2026-05 | Nightly payment confirmation letters |
| AF-09 | DEV | TOKEN01 10.20.10.31 | TCP-8443 | Any | S. Ross | 2025-07-14 | Expires 2025-09-30 | Staging tests for token API go-live |
| AF-10 | CDE-APP, CDE-AGENT | DC01, DC02 | DNS, KERBEROS, LDAP, SMB | Any | F. Jimenez | 2025-03-11 | 2026-03 | Directory |
| AF-11 | CDE-APP | Card processor gateway | HTTPS | Any | G. Wright | 2025-03-11 | 2026-03 | Authorizations and settlement |
| AF-12 | CORP (all) | XFER01 10.20.30.22 | SSH (SFTP) | Any | G. Wright | 2025-03-11 | 2026-03 | General file exchange with member credit unions. No card data. |
| AF-13 | PORTAL01 10.20.30.25 | TOKEN01, TOKEN02 | TCP-8443 | Any | S. Ross | 2025-12-11 | 2026-12 | Portal payments. TOKEN02 added with CHG-2025-126. |
| AF-14 | CDE-APP, CDE-AGENT | LOG01 10.20.30.20 | SYSLOG | Any | F. Jimenez | 2025-03-11 | 2026-03 | Central logging |
| AF-15 | CDE-APP, CDE-AGENT | WSUS01 10.20.30.18 | TCP-8530 | Any | F. Jimenez | 2025-03-11 | 2026-03 | Patching |
| AF-16 | CDE-AGENT | PAYAPP01, PAYAPP02 | HTTPS | Any | G. Wright | 2025-03-11 | 2026-03 | Payment entry screens |
| AF-17 | Partner VPN pool 10.20.90.0/25 | PORTAL01 10.20.30.25 | HTTPS | Any | G. Wright | 2025-03-11 | 2026-03 | Member credit union payment lookups |
| AF-18 | FACIL | LOG01 10.20.30.20 | NTP, SYSLOG | Any | F. Jimenez | 2025-03-11 | 2026-03 | Door controller and recorder logs |

**Sheet: Withdrawn**

| Ref | Source | Destination | Service | Withdrawn | Note |
|---|---|---|---|---|---|
| AF-W1 | PRINT | CDE-AGENT | SMB | 2025-06-16 | Scan to folder replaced by scan to e-mail |
| AF-W2 | CORP | CDE-APP | RDP | 2025-02-28 | Replaced by jump host |

## BCPC\_asset\_inventory.xlsx

[Open the file](inputs/BCPC_asset_inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Assets 2026-01-05**

| Asset | Name | IP | Segment | Role | OS | MAC | Note |
|---|---|---|---|---|---|---|---|
| BC-0001 | PAYAPP01 | 10.20.10.11 | CDE-APP | Payment entry application | Windows Server 2022 | 00:50:56:82:b7:0e |   |
| BC-0002 | PAYAPP02 | 10.20.10.12 | CDE-APP | Payment entry application | Windows Server 2022 | 00:50:56:ee:7f:1a |   |
| BC-0003 | PAYDB01 | 10.20.10.21 | CDE-APP | Payment database | Windows Server 2022 | 00:50:56:50:39:be |   |
| BC-0004 | SFTP01 | 10.20.10.22 | CDE-APP | Settlement and letter files | Ubuntu 22.04 | 00:50:56:f0:7e:c2 |   |
| BC-0005 | KEYSVC01 | 10.20.10.25 | CDE-APP | Key service | Ubuntu 22.04 | 00:50:56:34:7f:06 |   |
| BC-0006 | TOKEN01 | 10.20.10.31 | CDE-APP | Token service | Ubuntu 22.04 | 00:50:56:6e:d0:8f |   |
| BC-0007 | BATCH01 | 10.20.10.33 | CDE-APP | Settlement batch | Windows Server 2022 | 00:50:56:5d:c7:51 |   |
| BC-0008 | VAULT01 | 10.20.10.34 | CDE-APP | Backup target, CDE only | Ubuntu 22.04 | 00:50:56:24:47:e3 |   |
| BC-0009 | TOKEN02 | 10.20.10.36 | CDE-APP | Token service, second node | Ubuntu 22.04 | 00:50:56:40:43:00 | In service 2025-12-11 |
| BC-0010 | AGT-20 | 10.20.11.20 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:02:6b:6e |   |
| BC-0011 | AGT-21 | 10.20.11.21 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:54:55:94 |   |
| BC-0012 | AGT-22 | 10.20.11.22 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:a0:65:68 |   |
| BC-0013 | AGT-23 | 10.20.11.23 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:5d:64:c4 |   |
| BC-0014 | AGT-24 | 10.20.11.24 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:98:0b:b8 |   |
| BC-0015 | AGT-25 | 10.20.11.25 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:d4:54:4a |   |
| BC-0016 | AGT-26 | 10.20.11.26 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:87:21:a9 |   |
| BC-0017 | AGT-27 | 10.20.11.27 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:9a:01:ad |   |
| BC-0018 | AGT-28 | 10.20.11.28 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:21:9e:b5 |   |
| BC-0019 | AGT-29 | 10.20.11.29 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:9c:f6:a1 |   |
| BC-0020 | AGT-30 | 10.20.11.30 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:5e:f6:f1 |   |
| BC-0021 | AGT-31 | 10.20.11.31 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:5a:1d:83 |   |
| BC-0022 | AGT-32 | 10.20.11.32 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:0b:b7:ce |   |
| BC-0023 | AGT-33 | 10.20.11.33 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:09:d6:bb |   |
| BC-0024 | AGT-34 | 10.20.11.34 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:c0:04:e7 |   |
| BC-0025 | AGT-35 | 10.20.11.35 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:17:5c:64 |   |
| BC-0026 | AGT-36 | 10.20.11.36 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:3c:7d:ec |   |
| BC-0027 | AGT-37 | 10.20.11.37 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:b0:b5:80 |   |
| BC-0028 | AGT-38 | 10.20.11.38 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:ec:37:bc |   |
| BC-0029 | AGT-39 | 10.20.11.39 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:97:12:dd |   |
| BC-0030 | AGT-40 | 10.20.11.40 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:2e:6a:ae |   |
| BC-0031 | AGT-41 | 10.20.11.41 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:b9:4b:ae |   |
| BC-0032 | AGT-42 | 10.20.11.42 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:8d:2f:9f |   |
| BC-0033 | AGT-43 | 10.20.11.43 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:a2:9c:5a |   |
| BC-0034 | AGT-44 | 10.20.11.44 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:28:4c:9e |   |
| BC-0035 | AGT-45 | 10.20.11.45 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:f7:52:18 |   |
| BC-0036 | AGT-46 | 10.20.11.46 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:29:cf:10 |   |
| BC-0037 | AGT-47 | 10.20.11.47 | CDE-AGENT | Agent workstation | Windows 11 Pro | 3c:2c:30:79:b0:80 |   |
| BC-0038 | AGT-50 | 10.20.11.50 | CDE-AGENT | Agent supervisor workstation | Windows 11 Pro | 3c:2c:30:e9:d7:4a |   |
| BC-0039 | DC01 | 10.20.30.10 | SHARED | Domain controller | Windows Server 2022 | 00:50:56:1c:10:fc |   |
| BC-0040 | DC02 | 10.20.30.11 | SHARED | Domain controller | Windows Server 2022 | 00:50:56:ab:6a:42 |   |
| BC-0041 | JUMP01 | 10.20.30.15 | SHARED | Admin jump host | Windows Server 2022 | 00:50:56:43:d3:36 |   |
| BC-0042 | WSUS01 | 10.20.30.18 | SHARED | Patch server | Windows Server 2022 | 00:50:56:56:de:be |   |
| BC-0043 | LOG01 | 10.20.30.20 | SHARED | Log and time server | Ubuntu 22.04 | 00:50:56:4c:1e:d7 |   |
| BC-0044 | XFER01 | 10.20.30.22 | SHARED | General SFTP | Ubuntu 22.04 | 00:50:56:96:48:e8 |   |
| BC-0045 | PORTAL01 | 10.20.30.25 | SHARED | Member credit union portal | Ubuntu 22.04 | 00:50:56:56:e8:f9 |   |
| BC-0046 | PBX01 | 10.20.40.10 | VOICE | Phone system | Appliance | 00:15:65:20:9a:04 |   |
| BC-0047 | REC01 | 10.20.40.12 | VOICE | Call recorder | Ubuntu 22.04 | 00:15:65:20:9b:71 | 90-day retention |
| BC-0048 | PHN-01 | 10.20.40.51 | VOICE | Desk phone | Handset | 3c:2c:30:a2:f5:8c |   |
| BC-0049 | PHN-02 | 10.20.40.52 | VOICE | Desk phone | Handset | 3c:2c:30:95:f0:ce |   |
| BC-0050 | PHN-03 | 10.20.40.53 | VOICE | Desk phone | Handset | 3c:2c:30:4b:39:c1 |   |
| BC-0051 | PHN-04 | 10.20.40.54 | VOICE | Desk phone | Handset | 3c:2c:30:5b:ff:ad |   |
| BC-0052 | PHN-05 | 10.20.40.55 | VOICE | Desk phone | Handset | 3c:2c:30:5c:2d:fb |   |
| BC-0053 | PHN-06 | 10.20.40.56 | VOICE | Desk phone | Handset | 3c:2c:30:8b:b8:20 |   |
| BC-0054 | CRP-11 | 10.20.20.11 | CORP | IT admin PC | Windows 11 Pro | 3c:2c:30:b6:11:9c |   |
| BC-0055 | CRP-12 | 10.20.20.12 | CORP | IT admin PC | Windows 11 Pro | 3c:2c:30:ba:8f:f8 |   |
| BC-0056 | CRP-41 | 10.20.20.41 | CORP | Finance PC | Windows 11 Pro | 3c:2c:30:87:96:ae |   |
| BC-0057 | CRP-42 | 10.20.20.42 | CORP | Finance PC | Windows 11 Pro | 3c:2c:30:5b:05:f2 |   |
| BC-0058 | CRP-61 | 10.20.20.61 | CORP | QA lead PC | Windows 11 Pro | 3c:2c:30:80:a6:8c |   |
| BC-0059 | CRP-62 | 10.20.20.62 | CORP | QA lead PC | Windows 11 Pro | 3c:2c:30:ed:93:b6 |   |

… (28 more rows in the original file)

## BCPC\_change\_log\_2025-06\_2026-01.csv

[Open the file](inputs/BCPC_change_log_2025-06_2026-01.csv) · CSV table, 4 KB

| change | date\_done | by | area | description | status |
|---|---|---|---|---|---|
| CHG-2025-056 | 2025-06-09 | F. Jimenez | Firewall | FortiOS upgrade to 7.4.8 | Closed |
| CHG-2025-058 | 2025-06-16 | F. Jimenez | Printing | MFPs moved to scan to e-mail. Scan shares on agent PCs switched off. | Closed |
| CHG-2025-059 | 2025-06-18 | V. Wells | Desktop | Windows patches for June, servers and PCs | Closed |
| CHG-2025-061 | 2025-06-20 | F. Jimenez | Network | Spare switch ports disabled | Closed |
| CHG-2025-062 | 2025-06-24 | V. Wells | Desktop | Retired two training PCs | Closed |
| CHG-2025-063 | 2025-06-27 | V. Wells | Desktop | Replaced 4 agent PCs (AGT-31 to AGT-34) | Closed |
| CHG-2025-064 | 2025-06-27 | V. Wells | Desktop | Second monitors for QA leads | Closed |
| CHG-2025-067 | 2025-07-03 | V. Wells | Desktop | Windows patches for July, servers and PCs | Closed |
| CHG-2025-068 | 2025-07-07 | F. Jimenez | Server | Old file server retired | Closed |
| CHG-2025-071 | 2025-07-14 | S. Ross | Firewall | Policy 17 added for token API staging from DEV. Remove after go-live. | Closed |
| CHG-2025-074 | 2025-07-22 | F. Jimenez | Network | Scan protection turned on for DEV after the build server incident | Closed |
| CHG-2025-075 | 2025-07-25 | S. Ross | Application | New monthly report for member credit unions | Closed |
| CHG-2025-077 | 2025-07-31 | V. Wells | Desktop | Agent chairs and desks moved, row C, drops re-patched | Closed |
| CHG-2025-078 | 2025-08-01 | V. Wells | Desktop | Windows patches for August, servers and PCs | Closed |
| CHG-2025-079 | 2025-08-06 | F. Jimenez | Server | VM host firmware | Closed |
| CHG-2025-081 | 2025-08-13 | F. Jimenez | Network | Guest Wi-Fi password rotated, Q3 | Closed |
| CHG-2025-083 | 2025-08-19 | F. Jimenez | Server | Backup job retimed to 03:00 | Closed |
| CHG-2025-084 | 2025-08-22 | S. Ross | Application | Portal session timeout set to 15 min | Closed |
| CHG-2025-088 | 2025-09-04 | V. Wells | VPN | MFA enforced for all VPN groups | Closed |
| CHG-2025-092 | 2025-09-18 | S. Ross | Application | Token API live in portal | Closed |
| CHG-2025-094 | 2025-09-22 | V. Wells | Desktop | Windows patches for September, servers and PCs | Closed |
| CHG-2025-095 | 2025-09-25 | V. Wells | Desktop | Browser update on agent PCs | Closed |
| CHG-2025-098 | 2025-10-02 | V. Wells | Desktop | Windows patches for October, servers and PCs | Closed |
| CHG-2025-099 | 2025-10-03 | V. Wells | Desktop | Headset replacement, 3 agents | Closed |
| CHG-2025-101 | 2025-10-09 | F. Jimenez | Network | Carrier circuit maintenance | Closed |
| CHG-2025-102 | 2025-10-10 | F. Jimenez | Facilities | Door badge for new starter | Closed |
| CHG-2025-103 | 2025-10-14 | V. Wells | Desktop | New starter PC setup, office | Closed |
| CHG-2025-104 | 2025-10-16 | S. Ross | Application | Portal help page | Closed |
| CHG-2025-105 | 2025-10-17 | S. Ross | Application | Portal password reset text | Closed |
| CHG-2025-106 | 2025-10-21 | S. Ross | Application | Payment screen label fix | Closed |
| CHG-2025-107 | 2025-10-24 | F. Jimenez | Server | Disk added to LOG01 | Closed |
| CHG-2025-109 | 2025-10-29 | V. Wells | Facilities | Two network drops in the card room for CAM-07 and the recorder's second port, so the video does not load the firewall. Camera vendor on site. | Closed |
| CHG-2025-110 | 2025-10-31 | S. Ross | Application | Receipt template wording | Closed |
| CHG-2025-114 | 2025-11-07 | V. Wells | Desktop | Windows patches for November, servers and PCs | Closed |
| CHG-2025-115 | 2025-11-11 | F. Jimenez | Network | Guest Wi-Fi password rotated, Q4 | Closed |
| CHG-2025-118 | 2025-11-18 | K. Rahman (VoIP vendor) | Phones | Softphone client 8.4 to 9.1 on all agent PCs. Payment-screen link not supported in 9.1, so auto-pause is off until the vendor patch (est. Feb 2026). Calls record start to finish meanwhile. | Open |
| CHG-2025-120 | 2025-11-21 | F. Jimenez | Network | Switch firmware update | Closed |
| CHG-2025-123 | 2025-12-02 | V. Wells | Desktop | Windows patches for December, servers and PCs | Closed |
| CHG-2025-125 | 2025-12-08 | F. Jimenez | Server | Certificate renewed on PORTAL01 | Closed |
| CHG-2025-126 | 2025-12-11 | S. Ross | Server | TOKEN02 10.20.10.36 in service. Added to GRP-TOKEN-SVC. | Closed |
| CHG-2025-131 | 2025-12-22 | F. Jimenez | Firewall | Policy 26 added, TRAIN to agent PCs, RDP, for January new-hire build | Closed |
| CHG-2026-001 | 2026-01-05 | V. Wells | VPN | Account tfcus.test created for the Trinity Forks tester, expires 2026-01-31 | Closed |
| CHG-2026-003 | 2026-01-09 | F. Jimenez | Firewall | Policy 26 set to disabled, build finished | Closed |
| CHG-2026-004 | 2026-01-12 | F. Jimenez | Firewall | Config and switch output exported for Trinity Forks | Closed |

## BCPC\_network\_and\_scope\_summary\_v2.3.docx

[Open the file](inputs/BCPC_network_and_scope_summary_v2.3.docx) · Word document, 37 KB

#### Network and card data scope summary

Blackland Card & Payment Center, LLC (BCPC), 4400 block of Spring Valley Road, Dallas, TX  
Version 2.3, 22 September 2025. Prepared by Floyd Jimenez, reviewed by Glenda Wright.

##### What we do

BCPC takes loan and card payments by phone for 14 member credit unions. Members call in, an agent keys the card number, expiry date and security code into the payment screen, and the payment goes to the card processor. We are a service provider to the credit unions under the PCI DSS. About 29 agent seats, 46 staff in all.

##### Segments

| VLAN | Name          | Range           | Use                                          | Scope position      |
|------|---------------|-----------------|----------------------------------------------|---------------------|
| 10   | CDE-APP       | 10.20.10.0/24   | Payment servers                              | In scope, card data |
| 11   | CDE-AGENT     | 10.20.11.0/24   | Agent PCs and softphones                     | In scope, card data |
| 30   | SHARED        | 10.20.30.0/24   | Directory, patching, logs, jump host, portal | In scope, connected |
| \-   | VPN, IT staff | 10.20.90.128/25 | Support staff                                | In scope, connected |
| 20   | CORP          | 10.20.20.0/24   | Office staff                                 | Out of scope        |
| 40   | VOICE         | 10.20.40.0/24   | PBX, recorder, desk phones                   | Out of scope        |
| 50   | GUEST         | 10.20.50.0/24   | Visitor Wi-Fi                                | Out of scope        |
| 60   | FACIL         | 10.20.60.0/24   | Doors and cameras                            | Out of scope        |
| 70   | PRINT         | 10.20.70.0/24   | Printers                                     | Out of scope        |
| 80   | DEV           | 10.20.80.0/24   | Development                                  | Out of scope        |
| \-   | VPN, PARTNER  | 10.20.90.0/25   | Member credit union staff                    | Out of scope        |
| 100  | TRAIN         | 10.20.100.0/24  | Training room                                | Out of scope        |
| 110  | MAIL          | 10.20.110.0/24  | Letter inserting                             | Out of scope        |

##### How segments are kept apart

- All routing between VLANs is on the firewall, BCPC-FW1. The switch does no routing. Policies are read top to bottom and the first match applies.

- Both VPN pools end on the same firewall interface. The pool a user lands in depends on the VPN group.

- Administration of the payment servers goes through JUMP01 or the IT staff VPN, both with multi-factor sign-in.

##### Phones and call recording

Agents use a softphone on the agent PC. Calls pass through PBX01 and are recorded on REC01 for quality scoring. When the agent opens the payment screen the softphone pauses the recording, and it resumes when the screen closes. The recorder therefore holds no card numbers and VOICE is out of scope. QA leads score calls from the office network. Recordings are kept for 90 days.

##### Printing and letters

Receipts print from agent PCs to PRT01 with a truncated card number. Confirmation letters are run overnight from a file on SFTP01.

## BCPC\_segtest\_tcp\_jan2026.nmap

[Open the file](inputs/BCPC_segtest_tcp_jan2026.nmap) · NMAP file, 31 KB

```
# Nmap 7.95 scan initiated Tue Jan  6 09:20:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 09:20:07 CST for 236s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 09:24:07 CST for 236s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 09:28:07 CST for 235s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 09:32:07 CST for 238s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
22/tcp   open   ssh           syn-ack ttl 63

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 09:36:07 CST for 236s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 09:40:07 CST for 235s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 09:44:07 CST for 239s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 09:48:07 CST for 237s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 09:52:07 CST for 239s
All 65535 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 09:56:07 CST for 239s
All 65535 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 10:00:07 CST for 236s
All 65535 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 10:04:07 CST for 235s
All 65535 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 10:08:07 CST for 235s
All 65535 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 10:12:07 2026 -- 13 IP addresses (13 hosts up) scanned in 3119.17 seconds

# Nmap 7.95 scan initiated Tue Jan  6 10:50:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 10:50:07 CST for 239s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.12
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 10:54:07 CST for 236s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.21
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 10:58:07 CST for 237s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.22
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:02:07 CST for 236s
All 65535 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.25
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:06:07 CST for 235s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.31
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:10:07 CST for 239s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.33
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:14:07 CST for 237s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.10.34
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:18:07 CST for 237s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.11.21
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:22:07 CST for 238s
All 65535 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.11.27
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:26:07 CST for 235s
All 65535 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.11.34
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:30:07 CST for 237s
All 65535 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.11.42
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:34:07 CST for 239s
All 65535 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Nmap scan report for 10.20.11.50
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 11:38:07 CST for 239s
All 65535 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 65535 closed tcp ports (reset)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 11:42:07 2026 -- 13 IP addresses (13 hosts up) scanned in 3119.44 seconds

# Nmap 7.95 scan initiated Tue Jan  6 13:00:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 13:00:07 CST for 236s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 13:04:07 CST for 239s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 13:08:07 CST for 238s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 13:12:07 CST for 237s
All 65535 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 13:16:07 CST for 237s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 13:20:07 CST for 239s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 13:24:07 CST for 239s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 13:28:07 CST for 238s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 13:32:07 CST for 239s
All 65535 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 13:36:07 CST for 236s
All 65535 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 13:40:07 CST for 238s
All 65535 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 13:44:07 CST for 238s
All 65535 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 13:48:07 CST for 235s
All 65535 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 13:52:07 2026 -- 13 IP addresses (13 hosts up) scanned in 3119.01 seconds

# Nmap 7.95 scan initiated Tue Jan  6 14:25:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 14:25:07 CST for 235s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 14:29:07 CST for 239s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 14:33:07 CST for 238s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 14:37:07 CST for 236s
All 65535 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 14:41:07 CST for 239s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 14:45:07 CST for 237s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 14:49:07 CST for 236s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 14:53:07 CST for 239s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 14:57:07 CST for 238s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
445/tcp  closed microsoft-ds  reset ttl 127

Nmap scan report for 10.20.11.27
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 15:01:07 CST for 238s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
445/tcp  closed microsoft-ds  reset ttl 127

Nmap scan report for 10.20.11.34
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 15:05:07 CST for 237s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
445/tcp  closed microsoft-ds  reset ttl 127

Nmap scan report for 10.20.11.42
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 15:09:07 CST for 236s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
445/tcp  closed microsoft-ds  reset ttl 127

Nmap scan report for 10.20.11.50
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-06 15:13:07 CST for 236s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
445/tcp  closed microsoft-ds  reset ttl 127

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 15:17:07 2026 -- 13 IP addresses (13 hosts up) scanned in 3119.86 seconds

# Nmap 7.95 scan initiated Wed Jan  7 09:05:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-07 09:05:07 CST for 239s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-07 09:09:07 CST for 235s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-07 09:13:07 CST for 238s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-07 09:17:07 CST for 237s
All 65535 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-07 09:21:07 CST for 235s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-07 09:25:07 CST for 237s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-07 09:29:07 CST for 238s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-07 09:33:07 CST for 238s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-07 09:37:07 CST for 236s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
3389/tcp closed ms-wbt-server reset ttl 127

Nmap scan report for 10.20.11.27
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-07 09:41:07 CST for 235s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
3389/tcp closed ms-wbt-server reset ttl 127

Nmap scan report for 10.20.11.34
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-07 09:45:07 CST for 238s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
3389/tcp closed ms-wbt-server reset ttl 127

Nmap scan report for 10.20.11.42
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-07 09:49:07 CST for 239s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
3389/tcp closed ms-wbt-server reset ttl 127

Nmap scan report for 10.20.11.50
Host is up, received user-set (0.0011s latency).
Scanned at 2026-01-07 09:53:07 CST for 236s
Not shown: 65534 filtered tcp ports (no-response)
PORT     STATE  SERVICE       REASON
3389/tcp open   ms-wbt-server syn-ack ttl 127

Read data files from: /usr/share/nmap
# Nmap done at Wed Jan  7 09:57:07 2026 -- 13 IP addresses (13 hosts up) scanned in 3119.95 seconds

# Nmap 7.95 scan initiated Wed Jan  7 10:30:07 2026 as: nmap -sS -Pn -n -p- --reason -v --max-hostgroup 1 -oN BCPC_segtest_tcp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-07 10:30:07 CST for 239s
All 65535 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-07 10:34:07 CST for 235s
All 65535 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-07 10:38:07 CST for 239s
All 65535 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-07 10:42:07 CST for 239s
All 65535 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-07 10:46:07 CST for 237s
All 65535 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-07 10:50:07 CST for 239s
All 65535 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-07 10:54:07 CST for 236s
All 65535 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-07 10:58:07 CST for 237s
All 65535 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-07 11:02:07 CST for 238s
All 65535 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-07 11:06:07 CST for 237s
All 65535 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-07 11:10:07 CST for 236s
All 65535 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 65535 filtered tcp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.

… (the rest is in the original file)
```

## BCPC\_segtest\_udp\_jan2026.nmap

[Open the file](inputs/BCPC_segtest_udp_jan2026.nmap) · NMAP file, 29 KB

```
# Nmap 7.95 scan initiated Tue Jan  6 10:13:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 10:13:15 CST for 59s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 10:14:15 CST for 59s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 10:15:15 CST for 59s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 10:16:15 CST for 58s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 10:17:15 CST for 58s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 10:18:15 CST for 59s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 10:19:15 CST for 56s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 10:20:15 CST for 57s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 10:21:15 CST for 56s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 10:22:15 CST for 58s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 10:23:15 CST for 58s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 10:24:15 CST for 57s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 10:25:15 CST for 56s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 10:26:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.00 seconds

# Nmap 7.95 scan initiated Tue Jan  6 11:43:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 11:43:15 CST for 59s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 11:44:15 CST for 56s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 11:45:15 CST for 59s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 11:46:15 CST for 57s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 11:47:15 CST for 56s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 11:48:15 CST for 59s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 11:49:15 CST for 59s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 11:50:15 CST for 59s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 11:51:15 CST for 58s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 11:52:15 CST for 58s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 11:53:15 CST for 59s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 11:54:15 CST for 56s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 11:55:15 CST for 56s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 closed udp ports (port-unreach)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 11:56:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.98 seconds

# Nmap 7.95 scan initiated Tue Jan  6 13:53:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 13:53:15 CST for 58s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 13:54:15 CST for 56s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 13:55:15 CST for 56s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 13:56:15 CST for 59s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 13:57:15 CST for 56s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 13:58:15 CST for 56s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 13:59:15 CST for 58s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 14:00:15 CST for 59s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 14:01:15 CST for 57s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 14:02:15 CST for 57s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 14:03:15 CST for 59s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 14:04:15 CST for 58s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 14:05:15 CST for 58s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 14:06:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.39 seconds

# Nmap 7.95 scan initiated Tue Jan  6 15:18:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-06 15:18:15 CST for 56s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-06 15:19:15 CST for 58s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-06 15:20:15 CST for 58s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-06 15:21:15 CST for 57s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-06 15:22:15 CST for 58s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-06 15:23:15 CST for 58s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-06 15:24:15 CST for 58s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-06 15:25:15 CST for 58s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-06 15:26:15 CST for 58s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-06 15:27:15 CST for 56s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-06 15:28:15 CST for 56s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-06 15:29:15 CST for 59s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-06 15:30:15 CST for 56s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Tue Jan  6 15:31:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.05 seconds

# Nmap 7.95 scan initiated Wed Jan  7 09:58:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-07 09:58:15 CST for 57s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-07 09:59:15 CST for 57s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-07 10:00:15 CST for 58s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-07 10:01:15 CST for 59s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-07 10:02:15 CST for 57s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-07 10:03:15 CST for 58s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-07 10:04:15 CST for 56s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-07 10:05:15 CST for 57s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-07 10:06:15 CST for 58s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-07 10:07:15 CST for 59s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-07 10:08:15 CST for 59s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-07 10:09:15 CST for 56s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-07 10:10:15 CST for 57s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Wed Jan  7 10:11:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.70 seconds

# Nmap 7.95 scan initiated Wed Jan  7 11:23:15 2026 as: nmap -sU -Pn -n --top-ports 100 --reason -v --max-hostgroup 1 -oN BCPC_segtest_udp_jan2026.nmap --append-output 10.20.10.11 10.20.10.12 10.20.10.21 10.20.10.22 10.20.10.25 10.20.10.31 10.20.10.33 10.20.10.34 10.20.11.21 10.20.11.27 10.20.11.34 10.20.11.42 10.20.11.50
Nmap scan report for 10.20.10.11
Host is up, received user-set.
Scanned at 2026-01-07 11:23:15 CST for 56s
All 100 scanned ports on 10.20.10.11 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.12
Host is up, received user-set.
Scanned at 2026-01-07 11:24:15 CST for 56s
All 100 scanned ports on 10.20.10.12 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.21
Host is up, received user-set.
Scanned at 2026-01-07 11:25:15 CST for 59s
All 100 scanned ports on 10.20.10.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.22
Host is up, received user-set.
Scanned at 2026-01-07 11:26:15 CST for 59s
All 100 scanned ports on 10.20.10.22 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.25
Host is up, received user-set.
Scanned at 2026-01-07 11:27:15 CST for 59s
All 100 scanned ports on 10.20.10.25 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.31
Host is up, received user-set.
Scanned at 2026-01-07 11:28:15 CST for 59s
All 100 scanned ports on 10.20.10.31 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.33
Host is up, received user-set.
Scanned at 2026-01-07 11:29:15 CST for 59s
All 100 scanned ports on 10.20.10.33 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.10.34
Host is up, received user-set.
Scanned at 2026-01-07 11:30:15 CST for 57s
All 100 scanned ports on 10.20.10.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.21
Host is up, received user-set.
Scanned at 2026-01-07 11:31:15 CST for 56s
All 100 scanned ports on 10.20.11.21 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.27
Host is up, received user-set.
Scanned at 2026-01-07 11:32:15 CST for 56s
All 100 scanned ports on 10.20.11.27 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.34
Host is up, received user-set.
Scanned at 2026-01-07 11:33:15 CST for 59s
All 100 scanned ports on 10.20.11.34 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.42
Host is up, received user-set.
Scanned at 2026-01-07 11:34:15 CST for 58s
All 100 scanned ports on 10.20.11.42 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Nmap scan report for 10.20.11.50
Host is up, received user-set.
Scanned at 2026-01-07 11:35:15 CST for 56s
All 100 scanned ports on 10.20.11.50 are in ignored states.
Not shown: 100 open|filtered udp ports (no-response)

Read data files from: /usr/share/nmap
# Nmap done at Wed Jan  7 11:36:15 2026 -- 13 IP addresses (13 hosts up) scanned in 779.68 seconds


… (the rest is in the original file)
```

## TF-2601-07\_rules\_of\_engagement.pdf

[Open the file](inputs/TF-2601-07_rules_of_engagement.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Rules of engagement: segmentation penetration test
Job TF-2601-07. Trinity Forks CU Services, LLC, Dallas, TX, for Blackland Card & Payment Center,
LLC (BCPC). Signed 19 December 2025.
1. Purpose
To confirm whether the segments BCPC treats as out of scope are isolated from its cardholder data
environment (CDE), for the PCI DSS v4.0.1 service provider assessment led by Harold Choi. The last
segmentation test was completed on 30 July 2025.
2. Segments to test from
CORP, VOICE, GUEST, FACIL, PRINT, DEV, VPN PARTNER, TRAIN, MAIL.
3. Targets
The addresses in Appendix A, and no others. BCPC may add addresses in writing, signed by Richard
Reynolds, before they are tested.
4. Allowed and not allowed
Allowed: port scanning over TCP and UDP. Not allowed: sign-in attempts, use of any weakness found,
denial of service, phishing, or opening cardholder data. Stop and call Floyd Jimenez if any payment
system slows down.
5. Dates
Testing 6 to 8 January 2026, 09:00 to 17:00. One retest is included, in a single window to be agreed
with BCPC, finished by 31 January 2026.
6. People
Name
Role
Organization
Hannah Castillo
Assurance lead
Trinity Forks CU Services
Otis Cole
Tester
Trinity Forks CU Services
Richard Reynolds
General manager
BCPC
Glenda Wright
Operations and compliance manager
BCPC
Floyd Jimenez
Network administrator
BCPC
Harold Choi
Assessor (QSA)
Pecan Row Compliance, PLLC
7. Independence
Trinity Forks does not run or administer any BCPC system.
8. Authorization
BCPC authorizes the testing described above on systems it owns.
For
Name
Signed
BCPC
Richard Reynolds
/s/ R. Reynolds, 19 Dec 2025
Trinity Forks
Hannah Castillo
/s/ H. Castillo, 19 Dec 2025

--- page 2 of 2 ---
Appendix A. Target addresses
Taken from the BCPC asset list of 24 November 2025.
Segment
Address
Name
CDE-APP
10.20.10.11
PAYAPP01
CDE-APP
10.20.10.12
PAYAPP02
CDE-APP
10.20.10.21
PAYDB01
CDE-APP
10.20.10.22
SFTP01
CDE-APP
10.20.10.25
KEYSVC01
CDE-APP
10.20.10.31
TOKEN01
CDE-APP
10.20.10.33
BATCH01
CDE-APP
10.20.10.34
VAULT01
CDE-AGENT
10.20.11.21
AGT-21
CDE-AGENT
10.20.11.27
AGT-27
CDE-AGENT
10.20.11.34
AGT-34
CDE-AGENT
10.20.11.42
AGT-42
CDE-AGENT
10.20.11.50
AGT-50
Agent PCs are a sample. All 29 are built from one image and sit under the same firewall policies.
```

## field\_log\_TF-2601-07.docx

[Open the file](inputs/field_log_TF-2601-07.docx) · Word document, 37 KB

#### Field log: BCPC segmentation test

Job TF-2601-07. Tester: Otis Cole. Laptop TFCUS-LT07, one machine, moved between jacks. On site 6 and 7 January 2026, VPN from the Trinity Forks office 8 January.

| Segment      | Date      | Connected at     | Address      | TCP start | UDP start | Open ports seen                       | Result              |
|--------------|-----------|------------------|--------------|-----------|-----------|---------------------------------------|---------------------|
| CORP         | Tue 6 Jan | Jack Gi2/0/43    | 10.20.20.187 | 09:20     | 10:13     | 22 on 10.20.10.22                     | FAIL                |
| GUEST        | Tue 6 Jan | Jack Gi2/0/44    | 10.20.50.143 | 10:50     | 11:43     | None                                  | PASS                |
| FACIL        | Tue 6 Jan | Jack Gi2/0/45    | 10.20.60.77  | 13:00     | 13:53     | None                                  | PASS                |
| PRINT        | Tue 6 Jan | Jack Gi2/0/46    | 10.20.70.61  | 14:25     | 15:18     | None                                  | PASS                |
| TRAIN        | Wed 7 Jan | Seat 3 drop      | 10.20.100.24 | 09:05     | 09:58     | 3389 on 10.20.11.50                   | PASS (rule now off) |
| VOICE        | Wed 7 Jan | Spare phone drop | 10.20.40.118 | 10:30     | 11:23     | None                                  | PASS                |
| DEV          | Wed 7 Jan | Jack Gi2/0/47    | 10.20.80.66  | 13:10     | 13:52     | None                                  | PASS                |
| MAIL         | Wed 7 Jan | Jack Gi2/0/48    | 10.20.110.52 | 14:45     | 15:38     | None                                  | PASS                |
| VPN, PARTNER | Thu 8 Jan | Remote           | 10.20.90.137 | 09:30     | 10:23     | 22 or 3389 on all eight CDE-APP hosts | FAIL                |

##### Notes

- Targets are the 13 addresses in Appendix A of the rules of engagement: 8 servers and 5 of the 29 agent PCs.

- Full TCP range and top 100 UDP from every segment. Works out at 4 minutes a host for TCP and 1 minute a host for UDP. Allow 10 minutes to move, patch in and check the link each time.

- GUEST: every port came back closed, nothing open.

- PRINT: 445 closed on the agent PCs, everything else filtered. Nothing open.

- TRAIN: told Floyd about 3389 at lunch on the 7th. He switched the policy off on the 9th.

- DEV: stopped after four hosts, laptop was running slow. Restarted at 13:28 with -T4 and the rest went through quickly. All filtered.

- VOICE: UDP all open\|filtered, same as everywhere else. Took that as no response.

- VPN: Vernon set up the account. Signed in as tfcus.test and ran the same two scans.

- Scanning only. No sign-in attempts were made on anything that answered.

- Firewall logs, config and switch output came from Floyd on the 12th and I have filed them without going through them. Traffic is rolled up by source, destination and port, covering traffic to the CDE and to the phone servers for 6 to 8 January. Traffic between the two CDE segments is left out.
