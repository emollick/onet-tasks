# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-19\_QSA\_comments\_SEC-TP-07.eml

[Open the file](inputs/2026-03-19_QSA_comments_SEC-TP-07.eml) · email, 2 KB

```
From: John Morris <jmorris@tasmanridgeassurance.com>
To: Anita Welch <awelch@almadencardlock.com>
Cc: Svetlana Lopez <slopez@almadencardlock.com>
Date: Thu, 19 Mar 2026 14:22:07 -0700
Subject: Almaden Cardlock: comments on H1 segmentation test and SEC-TP-07

Anita,

I have been through the February segmentation test file and procedure SEC-TP-07 v1.2. I accepted the H1 result because of the extra firewall log review your team did afterwards. The procedure itself needs to be replaced before the H2 test. If H2 is run the same way I will not be able to mark 11.4.6 as in place.

My comments:

1. All HQ testing started from CORP-USERS. Requirement 11.4.5 covers all segmentation controls in use, so I need to see every out-of-scope network tested. The connected-to networks should be there too.

2. Live hosts were found with a ping sweep, and subnets with no replies were recorded as "not reachable". ICMP is blocked at the firewall, so that shows nothing about TCP or UDP.

3. Nmap defaults were used. That is 1,000 TCP ports and no UDP.

4. Nothing in the file shows that the scan traffic left the laptop, reached the firewall, or would have been seen in the CDE if the firewall had let it through. I need evidence from both ends.

5. Five sites were visited, but the file does not say why those five.

6. Results were not compared with the approved flows. Two ports open from CARD-SUPPORT were written up as "expected" with no flow reference.

7. Nothing was tested from the CDE outward.

8. Please state who tests, their qualification, and that they are independent of the team running the firewalls.

Please send me the new procedure and the list of tests once they are approved, ahead of fieldwork. I will use both as the test plan when I sample the H2 evidence.

Regards,

John Morris, QSA
Tasman Ridge Assurance
San Jose, CA
```

## HQ-FW01\_export\_2026-08-03.conf

[Open the file](inputs/HQ-FW01_export_2026-08-03.conf) · CONF file, 30 KB

```
#config-version=FG200F-7.4.8-FW-build2795-250523:opmode=0:vdom=0:user=ealvarado_ro
#hostname=HQ-FW01  ha-mode=a-p  export=2026-08-03 09:12 PDT
#partial export: system interface, firewall address, addrgrp, service, policy, DoS-policy

config system settings
    set gui-ipv6 disable
end
config system interface
    edit "wan1"
        set ip 192.0.2.18 255.255.255.248
        set role wan
    next
    edit "vlan10"
        set ip 10.20.10.1 255.255.254.0
        set allowaccess ping
        set alias "CORP-USERS"
        set interface "core-lag"
        set vlanid 10
    next
    edit "vlan12"
        set ip 10.20.14.1 255.255.255.0
        set allowaccess ping
        set alias "CORP-VOICE"
        set interface "core-lag"
        set vlanid 12
    next
    edit "vlan14"
        set ip 10.20.16.1 255.255.254.0
        set allowaccess ping
        set alias "CORP-WIFI"
        set interface "core-lag"
        set vlanid 14
    next
    edit "vlan16"
        set ip 172.20.0.1 255.255.252.0
        unset allowaccess
        set alias "GUEST-WIFI"
        set interface "core-lag"
        set vlanid 16
    next
    edit "vlan18"
        set ip 10.20.18.1 255.255.255.0
        set allowaccess ping
        set alias "PRINT"
        set interface "core-lag"
        set vlanid 18
    next
    edit "vlan20"
        set ip 10.20.20.1 255.255.255.0
        set allowaccess ping
        set alias "CORP-SERVERS"
        set interface "core-lag"
        set vlanid 20
    next
    edit "vlan22"
        set ip 10.20.22.1 255.255.255.0
        set allowaccess ping
        set alias "DEV-TEST"
        set interface "core-lag"
        set vlanid 22
    next
    edit "vlan24"
        set ip 10.20.24.1 255.255.255.0
        set allowaccess ping
        set alias "BLDG-CCTV"
        set interface "core-lag"
        set vlanid 24
    next
    edit "vlan26"
        set ip 10.20.26.1 255.255.255.192
        set allowaccess ping
        set alias "FUEL-TELEM"
        set interface "core-lag"
        set vlanid 26
    next
    edit "vlan28"
        set ip 10.20.28.1 255.255.255.192
        set allowaccess ping
        set alias "EV-CHARGE"
        set interface "core-lag"
        set vlanid 28
    next
    edit "vlan30"
        set ip 10.20.30.1 255.255.255.224
        unset allowaccess
        set alias "DMZ-WEB"
        set interface "core-lag"
        set vlanid 30
    next
    edit "vlan40"
        set ip 10.20.40.1 255.255.255.192
        set allowaccess ping https ssh
        set alias "SEC-MGMT"
        set interface "core-lag"
        set vlanid 40
    next
    edit "vlan42"
        set ip 10.20.42.1 255.255.255.224
        set allowaccess ping
        set alias "SHARED-SVC"
        set interface "core-lag"
        set vlanid 42
    next
    edit "vlan44"
        set ip 10.20.44.1 255.255.255.192
        set allowaccess ping
        set alias "CARD-SUPPORT"
        set interface "core-lag"
        set vlanid 44
    next
    edit "vlan60"
        set ip 10.20.60.1 255.255.255.192
        unset allowaccess
        set alias "CDE-AUTH"
        set interface "core-lag"
        set vlanid 60
    next
    edit "vlan61"
        set ip 10.20.61.1 255.255.255.224
        unset allowaccess
        set alias "CDE-DB"
        set interface "core-lag"
        set vlanid 61
    next
    edit "vlan62"
        set ip 10.20.62.1 255.255.255.240
        unset allowaccess
        set alias "CDE-SETTLE"
        set interface "core-lag"
        set vlanid 62
    next
    edit "vlan64"
        set ip 10.20.64.1 255.255.255.240
        unset allowaccess
        set alias "CDE-EDGE"
        set interface "core-lag"
        set vlanid 64
    next
    edit "vpn-sites"
        set type tunnel
        set alias "Cardlock site hub (ADVPN off)"
        set interface "wan1"
    next
end

config firewall address
    edit "net-corp-users"
        set subnet 10.20.10.0 255.255.254.0
    next
    edit "net-corp-voice"
        set subnet 10.20.14.0 255.255.255.0
    next
    edit "net-corp-wifi"
        set subnet 10.20.16.0 255.255.254.0
    next
    edit "net-guest-wifi"
        set subnet 172.20.0.0 255.255.252.0
    next
    edit "net-print"
        set subnet 10.20.18.0 255.255.255.0
    next
    edit "net-corp-servers"
        set subnet 10.20.20.0 255.255.255.0
    next
    edit "net-dev-test"
        set subnet 10.20.22.0 255.255.255.0
    next
    edit "net-bldg-cctv"
        set subnet 10.20.24.0 255.255.255.0
    next
    edit "net-fuel-telem"
        set subnet 10.20.26.0 255.255.255.192
    next
    edit "net-ev-charge"
        set subnet 10.20.28.0 255.255.255.192
    next
    edit "net-dmz-web"
        set subnet 10.20.30.0 255.255.255.224
    next
    edit "net-sec-mgmt"
        set subnet 10.20.40.0 255.255.255.192
    next
    edit "net-shared-svc"
        set subnet 10.20.42.0 255.255.255.224
    next
    edit "net-card-support"
        set subnet 10.20.44.0 255.255.255.192
    next
    edit "net-cde-auth"
        set subnet 10.20.60.0 255.255.255.192
    next
    edit "net-cde-db"
        set subnet 10.20.61.0 255.255.255.224
    next
    edit "net-cde-settle"
        set subnet 10.20.62.0 255.255.255.240
    next
    edit "net-cde-edge"
        set subnet 10.20.64.0 255.255.255.240
    next
    edit "h-cdeauth01"
        set subnet 10.20.60.10 255.255.255.255
    next
    edit "h-cdeauth02"
        set subnet 10.20.60.11 255.255.255.255
    next
    edit "h-cdeauth-vip"
        set subnet 10.20.60.12 255.255.255.255
    next
    edit "h-hsm01"
        set subnet 10.20.60.20 255.255.255.255
    next
    edit "h-hsm02"
        set subnet 10.20.60.21 255.255.255.255
    next
    edit "h-keymgt01"
        set subnet 10.20.60.30 255.255.255.255
    next
    edit "h-cdedb01"
        set subnet 10.20.61.10 255.255.255.255
    next
    edit "h-cdedb02"
        set subnet 10.20.61.11 255.255.255.255
    next
    edit "h-cdedb-vip"
        set subnet 10.20.61.12 255.255.255.255
    next
    edit "h-cdebkp01"
        set subnet 10.20.61.15 255.255.255.255
    next
    edit "h-settle01"
        set subnet 10.20.62.5 255.255.255.255
    next
    edit "h-sftpgw01"
        set subnet 10.20.62.6 255.255.255.255
    next
    edit "h-recon01"
        set subnet 10.20.62.7 255.255.255.255
    next
    edit "h-siteconc01"
        set subnet 10.20.64.4 255.255.255.255
    next
    edit "h-siteconc02"
        set subnet 10.20.64.5 255.255.255.255
    next
    edit "h-cdeproxy01"
        set subnet 10.20.64.6 255.255.255.255
    next
    edit "h-jump01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "h-siem01"
        set subnet 10.20.40.15 255.255.255.255
    next
    edit "h-patch01"
        set subnet 10.20.40.16 255.255.255.255
    next
    edit "h-vulnscan01"
        set subnet 10.20.40.17 255.255.255.255
    next
    edit "h-cdedc01"
        set subnet 10.20.40.20 255.255.255.255
    next
    edit "h-dns01"
        set subnet 10.20.42.5 255.255.255.255
    next
    edit "h-dns02"
        set subnet 10.20.42.6 255.255.255.255
    next
    edit "h-erpint01"
        set subnet 10.20.20.35 255.255.255.255
    next
    edit "h-nvr01"
        set subnet 10.20.24.10 255.255.255.255
    next
    edit "h-atgpoll01"
        set subnet 10.20.26.10 255.255.255.255
    next
    edit "h-devmig01"
        set subnet 10.20.22.40 255.255.255.255
    next
    edit "h-portal01"
        set subnet 10.20.30.5 255.255.255.255
    next
    edit "x-proc-sftp"
        set subnet 203.0.113.40 255.255.255.255
    next
    edit "x-proc-auth-a"
        set subnet 198.51.100.20 255.255.255.255
    next
    edit "x-proc-auth-b"
        set subnet 198.51.100.21 255.255.255.255
    next
    edit "x-sip-carrier"
        set subnet 198.51.100.128 255.255.255.224
    next
    edit "s01-pay"
        set subnet 10.101.10.0 255.255.255.240
    next
    edit "s01-sc"
        set subnet 10.101.10.2 255.255.255.255
    next
    edit "s01-tank"
        set subnet 10.101.30.0 255.255.255.240
    next
    edit "s01-cctv"
        set subnet 10.101.40.0 255.255.255.224
    next
    edit "s02-pay"
        set subnet 10.102.10.0 255.255.255.240
    next
    edit "s02-sc"
        set subnet 10.102.10.2 255.255.255.255
    next
    edit "s02-tank"
        set subnet 10.102.30.0 255.255.255.240
    next
    edit "s02-cctv"
        set subnet 10.102.40.0 255.255.255.224
    next
    edit "s03-pay"
        set subnet 10.103.10.0 255.255.255.240
    next
    edit "s03-sc"
        set subnet 10.103.10.2 255.255.255.255
    next
    edit "s03-tank"
        set subnet 10.103.30.0 255.255.255.240
    next
    edit "s03-cctv"
        set subnet 10.103.40.0 255.255.255.224
    next
    edit "s04-pay"
        set subnet 10.104.10.0 255.255.255.240
    next
    edit "s04-sc"
        set subnet 10.104.10.2 255.255.255.255
    next
    edit "s04-tank"
        set subnet 10.104.30.0 255.255.255.240
    next
    edit "s04-cctv"
        set subnet 10.104.40.0 255.255.255.224
    next
    edit "s05-pay"
        set subnet 10.105.10.0 255.255.255.240
    next
    edit "s05-sc"
        set subnet 10.105.10.2 255.255.255.255
    next
    edit "s05-tank"
        set subnet 10.105.30.0 255.255.255.240
    next
    edit "s05-cctv"
        set subnet 10.105.40.0 255.255.255.224
    next
    edit "s06-pay"
        set subnet 10.106.10.0 255.255.255.240
    next
    edit "s06-sc"
        set subnet 10.106.10.2 255.255.255.255
    next
    edit "s06-tank"
        set subnet 10.106.30.0 255.255.255.240
    next
    edit "s06-cctv"
        set subnet 10.106.40.0 255.255.255.224
    next
    edit "s06-office"
        set subnet 10.106.50.0 255.255.255.224
    next
    edit "s07-pay"
        set subnet 10.107.10.0 255.255.255.240
    next
    edit "s07-sc"
        set subnet 10.107.10.2 255.255.255.255
    next
    edit "s07-tank"
        set subnet 10.107.30.0 255.255.255.240
    next
    edit "s07-cctv"
        set subnet 10.107.40.0 255.255.255.224
    next
    edit "s07-office"
        set subnet 10.107.50.0 255.255.255.224
    next
    edit "s08-pay"
        set subnet 10.108.10.0 255.255.255.240
    next
    edit "s08-sc"
        set subnet 10.108.10.2 255.255.255.255
    next
    edit "s08-tank"
        set subnet 10.108.30.0 255.255.255.240
    next
    edit "s08-cctv"
        set subnet 10.108.40.0 255.255.255.224
    next
    edit "s09-pay"
        set subnet 10.109.10.0 255.255.255.240
    next
    edit "s09-sc"
        set subnet 10.109.10.2 255.255.255.255
    next
    edit "s09-tank"
        set subnet 10.109.30.0 255.255.255.240
    next
    edit "s09-cctv"
        set subnet 10.109.40.0 255.255.255.224
    next
    edit "s09-office"
        set subnet 10.109.50.0 255.255.255.224
    next
    edit "s10-pay"
        set subnet 10.110.10.0 255.255.255.240
    next
    edit "s10-sc"
        set subnet 10.110.10.2 255.255.255.255
    next
    edit "s10-tank"
        set subnet 10.110.30.0 255.255.255.240
    next
    edit "s10-cctv"
        set subnet 10.110.40.0 255.255.255.224
    next
    edit "s11-pay"
        set subnet 10.111.10.0 255.255.255.240
    next
    edit "s11-sc"
        set subnet 10.111.10.2 255.255.255.255
    next
    edit "s11-tank"
        set subnet 10.111.30.0 255.255.255.240
    next
    edit "s11-cctv"
        set subnet 10.111.40.0 255.255.255.224
    next
    edit "s12-pay"
        set subnet 10.112.10.0 255.255.255.240
    next
    edit "s12-sc"
        set subnet 10.112.10.2 255.255.255.255
    next
    edit "s12-tank"
        set subnet 10.112.30.0 255.255.255.240
    next
    edit "s12-cctv"
        set subnet 10.112.40.0 255.255.255.224
    next
    edit "s12-office"
        set subnet 10.112.50.0 255.255.255.224
    next
    edit "s13-pay"
        set subnet 10.113.10.0 255.255.255.240
    next
    edit "s13-sc"
        set subnet 10.113.10.2 255.255.255.255
    next
    edit "s13-tank"
        set subnet 10.113.30.0 255.255.255.240
    next
    edit "s13-cctv"
        set subnet 10.113.40.0 255.255.255.224
    next
    edit "s13-office"
        set subnet 10.113.50.0 255.255.255.224
    next
    edit "s14-pay"
        set subnet 10.114.10.0 255.255.255.240
    next
    edit "s14-sc"
        set subnet 10.114.10.2 255.255.255.255
    next
    edit "s14-tank"
        set subnet 10.114.30.0 255.255.255.240
    next
    edit "s14-cctv"
        set subnet 10.114.40.0 255.255.255.224
    next
    edit "s15-pay"
        set subnet 10.115.10.0 255.255.255.240
    next
    edit "s15-sc"
        set subnet 10.115.10.2 255.255.255.255
    next
    edit "s15-tank"
        set subnet 10.115.30.0 255.255.255.240
    next
    edit "s15-cctv"
        set subnet 10.115.40.0 255.255.255.224
    next
    edit "s16-pay"
        set subnet 10.116.10.0 255.255.255.240
    next
    edit "s16-sc"
        set subnet 10.116.10.2 255.255.255.255
    next
    edit "s16-tank"
        set subnet 10.116.30.0 255.255.255.240
    next
    edit "s16-cctv"
        set subnet 10.116.40.0 255.255.255.224
    next
end
config firewall addrgrp
    edit "grp-cde-hq"
        set member "net-cde-auth" "net-cde-db" "net-cde-settle" "net-cde-edge"
    next
    edit "grp-site-pay"
        set member "s01-pay" "s02-pay" "s03-pay" "s04-pay" "s05-pay" "s06-pay" "s07-pay" "s08-pay" "s09-pay" "s10-pay" "s11-pay" "s12-pay" "s13-pay" "s14-pay" "s15-pay" "s16-pay"
    next
    edit "grp-site-sc"
        set member "s01-sc" "s02-sc" "s03-sc" "s04-sc" "s05-sc" "s06-sc" "s07-sc" "s08-sc" "s09-sc" "s10-sc" "s11-sc" "s12-sc" "s13-sc" "s14-sc" "s15-sc" "s16-sc"
    next
    edit "grp-site-tank"
        set member "s01-tank" "s02-tank" "s03-tank" "s04-tank" "s05-tank" "s06-tank" "s07-tank" "s08-tank" "s09-tank" "s10-tank" "s11-tank" "s12-tank" "s13-tank" "s14-tank" "s15-tank" "s16-tank"
    next
    edit "grp-site-cctv"
        set member "s01-cctv" "s02-cctv" "s03-cctv" "s04-cctv" "s05-cctv" "s06-cctv" "s07-cctv" "s08-cctv" "s09-cctv" "s10-cctv" "s11-cctv" "s12-cctv" "s13-cctv" "s14-cctv" "s15-cctv" "s16-cctv"
    next
    edit "grp-site-office"
        set member "s06-office" "s07-office" "s09-office" "s12-office" "s13-office"
    next
    edit "grp-dns"
        set member "h-dns01" "h-dns02"
    next
    edit "grp-siteconc"
        set member "h-siteconc01" "h-siteconc02"
    next
    edit "grp-cdeauth-nodes"
        set member "h-cdeauth01" "h-cdeauth02"
    next
    edit "grp-settle-db-clients"
        set member "h-settle01" "h-recon01"
    next
    edit "grp-proc-auth"
        set member "x-proc-auth-a" "x-proc-auth-b"
    next
end

config firewall service custom
    edit "ALL"
        set category "General"
        set protocol IP
    next
    edit "HTTPS"
        set tcp-portrange 443
    next
    edit "HTTP"
        set tcp-portrange 80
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
        set udp-portrange 123
    next
    edit "KERBEROS-TCP"
        set tcp-portrange 88
    next
    edit "LDAPS"
        set tcp-portrange 636
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "MS-SQL"
        set tcp-portrange 1433
    next
    edit "RTSP"
        set tcp-portrange 554
    next
    edit "SIP"
        set udp-portrange 5060-5061
    next
    edit "TFTP"
        set udp-portrange 69
    next
    edit "svc-tls-syslog"
        set tcp-portrange 6514
    next
    edit "svc-patch-8531"
        set tcp-portrange 8531
    next
    edit "svc-cardadmin-8443"
        set tcp-portrange 8443
    next
    edit "svc-auth-7010"
        set tcp-portrange 7010
    next
    edit "svc-pgsql-5432"
        set tcp-portrange 5432
    next
    edit "svc-siteconc-9443"
        set tcp-portrange 9443
    next
    edit "svc-atg-10001"
        set tcp-portrange 10001
    next
    edit "svc-portalapi-8444"
        set tcp-portrange 8444
    next
    edit "svc-print"
        set tcp-portrange 9100 515 631
    next
    edit "svc-erp"
        set tcp-portrange 443 8000
    next
end

config firewall policy
    edit 1
        set name "users-web"
        set srcintf "vlan10"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-corp-users"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set logtraffic utm
        set nat enable
    next
    edit 2
        set name "staffwifi-web"
        set srcintf "vlan14"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-corp-wifi"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set logtraffic utm
        set nat enable
    next
    edit 3
        set name "guest-web"
        set srcintf "vlan16"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-guest-wifi"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic utm
        set nat enable
    next
    edit 4
        set name "users-corpservers"
        set srcintf "vlan10" "vlan14"
        set dstintf "vlan20"
        set action accept
        set srcaddr "net-corp-users" "net-corp-wifi"
        set dstaddr "net-corp-servers"
        set schedule "always"
        set service "svc-erp" "SMB" "DNS" "KERBEROS-TCP" "LDAPS"
        set logtraffic utm
    next
    edit 5
        set name "users-print"
        set srcintf "vlan10" "vlan14"
        set dstintf "vlan18"
        set action accept
        set srcaddr "net-corp-users" "net-corp-wifi"
        set dstaddr "net-print"
        set schedule "always"
        set service "svc-print"
        set logtraffic utm
    next
    edit 7
        set name "voice-carrier"
        set srcintf "vlan12"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-corp-voice"
        set dstaddr "x-sip-carrier"
        set schedule "always"
        set service "SIP"
        set logtraffic all
        set nat enable
    next
    edit 8
        set name "voice-provision"
        set srcintf "vlan12"
        set dstintf "vlan20"
        set action accept
        set srcaddr "net-corp-voice"
        set dstaddr "net-corp-servers"
        set schedule "always"
        set service "TFTP" "HTTPS"
        set logtraffic all
    next
    edit 9
        set name "corpservers-out"
        set srcintf "vlan20"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-corp-servers"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 10
        set name "dev-out"
        set srcintf "vlan22"
        set dstintf "wan1"
        set action accept
        set srcaddr "net-dev-test"
        set dstaddr "all"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
    next
    edit 11
        set name "dev-git"
        set srcintf "vlan22"
        set dstintf "vlan20"
        set action accept
        set srcaddr "net-dev-test"
        set dstaddr "net-corp-servers"
        set schedule "always"
        set service "SSH" "HTTPS"
        set logtraffic all
    next
    edit 12
        set name "users-dev"
        set srcintf "vlan10"
        set dstintf "vlan22"
        set action accept
        set srcaddr "net-corp-users"
        set dstaddr "net-dev-test"
        set schedule "always"
        set service "SSH" "HTTPS" "RDP"
        set logtraffic all
    next
    edit 14
        set name "facilities-nvr"
        set srcintf "vlan10"
        set dstintf "vlan24"
        set action accept
        set srcaddr "net-corp-users"
        set dstaddr "h-nvr01"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
    next
    edit 15
        set name "atg-poll"
        set srcintf "vlan26"
        set dstintf "vpn-sites"
        set action accept
        set srcaddr "h-atgpoll01"
        set dstaddr "grp-site-tank"

… (the rest is in the original file)
```

## ND-001\_network\_overview.png

[Open the file](inputs/ND-001_network_overview.png) · picture, 172 KB

Picture, 1300 x 801 pixels (172 KB).

## SEC-STD-014\_v3.1\_Penetration\_Testing\_Standard.pdf

[Open the file](inputs/SEC-STD-014_v3.1_Penetration_Testing_Standard.pdf) · PDF, 36 KB

```
--- page 1 of 3 ---
Almaden Cardlock Services      SEC-STD-014      v3.1
Penetration Testing Standard
Document
SEC-STD-014, v3.1
Effective
2026-07-20
Owner
Anita Welch, Security & Compliance Manager
Approved by
Svetlana Lopez, Director of IT
Replaces
v3.0 (2025-09-02). Section 4 rewritten
1  Purpose
This standard sets the minimum rules for penetration tests and segmentation tests run by or for Almaden 
Cardlock Services. Each type of test has its own procedure (SEC-TP series) that meets this standard. Almaden 
processes card transactions for other fuel distributors and is assessed as a PCI DSS Level 1 service provider.
2  Who may test

Testers are members of Security & Compliance or an approved outside firm. People who administer the 
firewalls, switches or CDE systems do not test them.

Tester qualifications are recorded in the procedure or the test report.
3  Test types and frequency
Test
Procedure
Frequency
External network and application
SEC-TP-01, SEC-TP-03
Every 12 months and after significant change
Internal network
SEC-TP-02
Every 12 months and after significant change
Wireless
SEC-TP-05
Every 12 months, rogue scan quarterly
Segmentation
SEC-TP-07
Every 6 months and after any change to 
segmentation controls
4  Segmentation tests
4.1  Coverage
A test pair is one source segment and one destination segment. Each pair has its own test ID. Segments and their 
PCI class are taken from the Network Segment Register.

HQ inbound. Every active, routed HQ segment outside the CDE is a source, both out of scope and connected-
to. Each is tested to every HQ CDE segment, and to the PAY VLAN of one sampled site of each build.

Site inbound. At every sampled site, every VLAN other than PAY is a source. Each is tested to the local PAY 
VLAN, to every HQ CDE segment, and to the PAY VLAN of one other sampled site.

Outbound. Every HQ CDE segment is tested to every active out-of-scope HQ segment. At each sampled site, 
PAY is tested to every out-of-scope VLAN at that site.
4.2  Site sampling
Sites are built from two standard policy packages, so a sample is accepted. For each build, test 25% of the sites in 
that build, rounded up. Choose in this order:
1.
Sites that are new, or had the firewall replaced, since the last cycle. These are always tested.
2.
Sites never tested.
3.
Sites with the oldest last test date.
Internal - Confidential      Page 1

--- page 2 of 3 ---
Almaden Cardlock Services      SEC-STD-014      v3.1
Sites tested in the last cycle are not repeated unless the first rule applies. A site that is closed during fieldwork is 
passed over and goes to the next cycle.
4.3  Depth
Direction
Full
Short
HQ inbound to HQ CDE
Every live host, and the test listener in the 
segment
-
HQ inbound to site PAY
Site controller
Payment terminals
Site inbound to local PAY
Site controller and the test listener
Payment terminals
Site inbound to HQ CDE
Test listener in CDE-EDGE
Every live host, and the other three test 
listeners
Site inbound to other site PAY
-
Site controller
Outbound, HQ and site
-
Test listener in the destination segment

Full: TCP 1 to 65535, the UDP ports in Appendix A, ICMP echo.

Short: the TCP and UDP ports in Appendix A, ICMP echo.

Device handling limits in the current Test Access and Device Handling Notes take priority over this table. 
Hosts marked "Do not probe" in the register are never targets. Their segment is covered by its test listener.
4.4  Expected results
Expected results come from the CDE flow register, not from the firewall configuration. Anything not in the register 
as Approved is expected to be blocked. Where an approved flow is limited to a named source host, the test 
address in that segment is expected to be blocked. The approved flow itself is confirmed from firewall traffic logs. 
Testers do not log on to production hosts to generate it.
4.5  Results
Each pair is recorded as Pass, Fail or Inconclusive. Inconclusive pairs are rerun in the same fieldwork period. A 
failed pair is retested after the fix, and both results are kept.
5  Test windows and traffic limits
Where
Window
Limit
HQ
Monday to Thursday, 21:00 to 02:00 the next morning. No 
test traffic 23:15 to 00:15 (settlement batch)
2,000 packets per second through HQ-
FW01, all testers together
Cardlock sites
Monday to Friday, 09:30 to 13:30. One site per window
250 packets per second through any one 
site firewall or site tunnel
The HQ window applies to every test sent from HQ, including tests to site PAY VLANs. The site window applies to 
every test sent from a site.
6  Notice, stop and escalation

Give the NOC, Payment Operations and Fuel Ops Systems three business days notice of the first window, with 
source addresses, targets and times.

Call the NOC at the start and end of every window.

Stop all test traffic if the NOC, Payment Operations or Fuel Ops asks, if a payment terminal or site controller 
goes offline, or if authorization timeouts pass 2% over five minutes. Restart only with agreement from the 
NOC and the affected owner.
Internal - Confidential      Page 2

--- page 3 of 3 ---
Almaden Cardlock Services      SEC-STD-014      v3.1

A path from an out-of-scope segment to any CDE host is reported by phone to the Security & Compliance 
Manager and the Network Engineering lead within one hour, and a Priority 1 ticket is opened the same day. 
Testers confirm the path and go no further.
7  Evidence

File name: SEG-<cycle>_<test ID>_<YYYYMMDD-HHMM>_<type>.<ext>. Cycle is written 2026H2. Type is scan, 
pcap, fwlog or photo.

Record a SHA-256 hash for every file in a manifest. Store in the Security evidence vault, not on laptops, within 
one business day.

Keep evidence, results and remediation records for 24 months.
8  Procedure documents
A test procedure is written so that a qualified tester who did not write it can run it without asking the author. It 
carries a document control block and covers: scope and basis, roles and independence, prerequisites and access, 
test cases with expected results, step-by-step method with commands, how results are decided, schedule, safety 
limits and stop rules, evidence, clean-up, and retest. Procedures are approved by the Security & Compliance 
Manager.
9  Approved tools
Nmap, Ncat, hping3, tcpdump, Wireshark/tshark, netcat, arp-scan, curl, openssl. Anything else needs approval 
from the Security & Compliance Manager before use.
Appendix A  Short port list
Protocol
Ports
TCP (28)
21, 22, 23, 25, 53, 80, 88, 135, 139, 389, 443, 445, 636, 1433, 1521, 3306, 3389, 5015, 5432, 5900, 6514, 
7010, 8080, 8443, 8531, 9100, 9443, 10001
UDP (11)
53, 67, 69, 123, 137, 161, 500, 514, 1900, 4500, 5060
Internal - Confidential      Page 3
```

## SEC-TP-07\_v1.2\_Segmentation\_Test\_Procedure.docx

[Open the file](inputs/SEC-TP-07_v1.2_Segmentation_Test_Procedure.docx) · Word document, 38 KB

**Segmentation Test Procedure**

| **Document**    | SEC-TP-07, v1.2                                     |
|-----------------|-----------------------------------------------------|
| **Effective**   | 2025-01-27                                          |
| **Owner**       | Anita Welch, Security & Compliance Manager          |
| **Meets**       | SEC-STD-014 v2.4; PCI DSS v4.0.1 requirement 11.4.6 |
| **Approved by** | Anita Welch, 2025-01-27                             |

| **Version** | **Date**   | **Change**                          | **By**   |
|-------------|------------|-------------------------------------|----------|
| 1.0         | 2023-06-12 | First issue                         | A. Welch |
| 1.1         | 2024-02-05 | Added cardlock sites                | A. Welch |
| 1.2         | 2025-01-27 | Reference updated to PCI DSS v4.0.1 | A. Welch |

#### 1 Purpose

To confirm that the cardholder data environment (CDE) is isolated from the corporate network.

#### 2 Scope

- CDE-AUTH, CDE-DB, CDE-SETTLE and CDE-EDGE at HQ

- The PAY VLAN at a selection of cardlock sites

#### 3 Preparation

- Tell the NOC the day before.

- Use a Security laptop with Nmap installed.

- Get the current subnet list from Network Engineering.

#### 4 HQ test

> 1\. Connect the laptop to any CORP-USERS network jack.
>
> 2\. Find live hosts in each CDE subnet: nmap -sn 10.20.60.0/26 10.20.61.0/27 10.20.62.0/28 10.20.64.0/28
>
> 3\. For each host that answers, run: nmap -sS \<host\>
>
> 4\. If no hosts answer, record the subnet as not reachable.
>
> 5\. Save the Nmap output to the Security share.

#### 5 Site test

> 1\. Visit the sites agreed with Fuel Ops.
>
> 2\. Connect the laptop to a spare switch port.
>
> 3\. Run nmap -sn 10.x.10.0/28 and then nmap -sS on anything that answers.

#### 6 Results

Complete one row for each subnet. Any open port is discussed with Network Engineering.

| **Date** | **From** | **To subnet** | **Hosts found** | **Open ports** | **Result** | **Tester** |
|----------|----------|---------------|-----------------|----------------|------------|------------|
|          |          |               |                 |                |            |            |
|          |          |               |                 |                |            |            |
|          |          |               |                 |                |            |            |
|          |          |               |                 |                |            |            |
|          |          |               |                 |                |            |            |

#### 7 Sign-off

| **Tester**      |     |
|-----------------|-----|
| **Reviewed by** |     |
| **Date**        |     |

## Test\_Access\_and\_Device\_Handling\_Notes\_2026-07-30.pdf

[Open the file](inputs/Test_Access_and_Device_Handling_Notes_2026-07-30.pdf) · PDF, 32 KB

```
--- page 1 of 2 ---
Almaden Cardlock Services      Network Engineering / Fuel Ops Systems      30 July 2026
Test Access and Device Handling Notes
For Security & Compliance, H2 2026 segmentation test. Network sections by Emeka Alvarado, device sections by 
Aaron Park.
1  HQ test ports

Lab switch SW-LAB-02, MDF room 1-114. Port 24 for the source laptop (SEC-LT-03), port 23 for the listener 
laptop (SEC-LT-04).

Both ports are 802.1Q trunks carrying VLANs 10 to 44. CDE VLANs are not on these ports. 802.1X is off on 
both. Ports are shut outside test windows, and the NOC opens them on your start call.

Use the reserved test address in the register for whichever VLAN you are in. Static, no DHCP. Gateway is the 
first address in the subnet. CORP-WIFI and GUEST-WIFI can be tested from the trunk, as the access points 
bridge straight onto those VLANs.
2  CDE test listeners
VM
Segment
Address
segtest-60
CDE-AUTH
10.20.60.62
segtest-61
CDE-DB
10.20.61.30
segtest-62
CDE-SETTLE
10.20.62.14
segtest-64
CDE-EDGE
10.20.64.14
Debian 12 with tcpdump, ncat and nmap. No services running other than SSH from jump01. Infrastructure powers 
them on for the fieldwork period and reverts them to snapshot afterwards. They also act as the source for 
outbound tests. Reach them through jump01 with your normal admin account.
3  Cardlock site test ports

Every site switch has port 7 (source laptop) and port 8 (listener laptop). Port 8 can be put in PAY. Port 7 can 
be put in any site VLAN, one at a time. Both are shut by default. The NOC changes the VLAN while you are on 
the phone, allow about five minutes per change.

Same addressing rule: the reserved test address for the VLAN, static. In PAY that is 10.x.10.14.
4  Firewall behavior you will see

HQ-FW01 drops denied traffic silently. Site firewalls have sent a TCP reset for traffic denied into PAY since 
CHG-2291. Denied UDP and ICMP into PAY gets an ICMP unreachable.

HQ-FW01 has a DoS policy that quarantines a source for one hour after 1,000 ports per second. I will exempt 
the HQ and site reserved test addresses for the fieldwork. Open a change ticket two business days before the 
first window. The exemption comes off on the last day.

All deny policies log. In the SIEM use index=fw and filter on devname, srcip and policyid. Jin Peterson and 
Omar Mensah have the read role. IPv6 is not configured on any interface.
5  Device handling
Device
Where
Limit
Payment HSM
hsm01, hsm02
No probes of any kind. Unexpected connections can trigger a 
tamper lockout.
Internal - Confidential      Page 1

--- page 2 of 2 ---
Almaden Cardlock Services      Network Engineering / Fuel Ops Systems      30 July 2026
Device
Where
Limit
Island payment terminal
Site PAY, .3 upward
TCP connect only, Appendix A TCP ports only, no UDP. Max 10 
connections per second per terminal, one terminal at a time. They 
reboot if flooded, which takes the island down for six minutes.
Site controller
Site PAY, .2
Full TCP range is fine at up to 250 packets per second.
Pump controller
Site FORECOURT, .2
Never a target.
Tank gauge console
Site TANK, .2
Never a target. One session at a time on TCP 10001, and an extra 
connection drops the HQ poll.
6  Sites

S12 Salinas is closed for canopy work from 3 August to 4 September. Site network is powered down.

A Fuel Ops technician meets the tester at each site and opens the equipment cabinet. Give Aaron the site list 
and dates with the three-day notice.
7  Contacts
Name
Role
Phone
Anita Welch
Security & Compliance Manager
408-555-0142
Jin Peterson
Security Analyst, tester for H2
408-555-0147
Omar Mensah
Penetration Tester
408-555-0148
Emeka Alvarado
Network Engineering lead
408-555-0121
Austin Tidwell
NOC lead (NOC desk, 24 hours: 408-555-0100)
408-555-0103
Aaron Park
Fuel Ops Systems Manager
408-555-0166
Hannah Moretti
Payment Operations Manager
408-555-0131
Svetlana Lopez
Director of IT
408-555-0110
Internal - Confidential      Page 2
```

## network\_segment\_register.xlsx

[Open the file](inputs/network_segment_register.xlsx) · Excel workbook, 17 KB

**Sheet: HQ segments**

| Almaden Cardlock Services - Network Segment Register - HQ (HQ-FW01)   rev 2026-07-31 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| VLAN | Segment | Subnet | Gateway | Reserved test address | PCI class | Status | Owner | Live hosts | Notes |
| 10 | CORP-USERS | 10.20.10.0/23 | 10.20.10.1 | 10.20.11.254 | Out of scope | Active | IT Service Desk | 188 | Wired office, 802.1X |
| 12 | CORP-VOICE | 10.20.14.0/24 | 10.20.14.1 | 10.20.14.254 | Out of scope | Active | IT Service Desk | 96 | Desk phones and softphone gateway |
| 14 | CORP-WIFI | 10.20.16.0/23 | 10.20.16.1 | 10.20.17.254 | Out of scope | Active | Network Eng | 140 | SSID ACS-Staff |
| 16 | GUEST-WIFI | 172.20.0.0/22 | 172.20.0.1 | 172.20.3.254 | Out of scope | Active | Network Eng | 35 | SSID ACS-Guest, captive portal, client isolation on |
| 18 | PRINT | 10.20.18.0/24 | 10.20.18.1 | 10.20.18.254 | Out of scope | Active | IT Service Desk | 22 |   |
| 20 | CORP-SERVERS | 10.20.20.0/24 | 10.20.20.1 | 10.20.20.254 | Out of scope | Active | Infrastructure | 41 | ERP, file, corporate AD. No PAN (DLP scan 2026-06-11) |
| 22 | DEV-TEST | 10.20.22.0/24 | 10.20.22.1 | 10.20.22.254 | Out of scope | Active | App Dev | 27 | Test data only. See F-22 |
| 24 | BLDG-CCTV | 10.20.24.0/24 | 10.20.24.1 | 10.20.24.254 | Out of scope | Active | Facilities | 31 | Cameras, NVR, HVAC panel, door controllers |
| 26 | FUEL-TELEM | 10.20.26.0/26 | 10.20.26.1 | 10.20.26.62 | Out of scope | Active | Fuel Ops Systems | 6 | Tank gauge polling and inventory |
| 28 | EV-CHARGE | 10.20.28.0/26 | 10.20.28.1 | 10.20.28.62 | Out of scope | Active | Fuel Ops Systems | 9 | New 2026-06, EV charger pilot back end (CHG-2327) |
| 30 | DMZ-WEB | 10.20.30.0/27 | 10.20.30.1 | 10.20.30.30 | Out of scope | Active | App Dev | 4 | Public site and fleet customer portal, tokens only |
| 32 | POS-LAB | 10.20.32.0/27 | - | - | Out of scope | Decommissioned | App Dev | 0 | Removed 2026-03-20 (CHG-2240). Interface and subnet deleted |
| 40 | SEC-MGMT | 10.20.40.0/26 | 10.20.40.1 | 10.20.40.62 | Connected-to | Active | Security | 7 | Jump host, SIEM, patching, scanner, CDE domain controller |
| 42 | SHARED-SVC | 10.20.42.0/27 | 10.20.42.1 | 10.20.42.30 | Connected-to | Active | Infrastructure | 3 | Internal DNS / NTP |
| 44 | CARD-SUPPORT | 10.20.44.0/26 | 10.20.44.1 | 10.20.44.62 | Connected-to | Active | Payment Ops | 24 | Card support desk workstations, masked PAN in app |
| 60 | CDE-AUTH | 10.20.60.0/26 | 10.20.60.1 | 10.20.60.62 | CDE | Active | Payment Ops | 6 | Authorization switch, HSMs, key management |
| 61 | CDE-DB | 10.20.61.0/27 | 10.20.61.1 | 10.20.61.30 | CDE | Active | Payment Ops | 4 | Cardholder database, backup |
| 62 | CDE-SETTLE | 10.20.62.0/28 | 10.20.62.1 | 10.20.62.14 | CDE | Active | Payment Ops | 3 | Settlement and reconciliation |
| 64 | CDE-EDGE | 10.20.64.0/28 | 10.20.64.1 | 10.20.64.14 | CDE | Active | Payment Ops | 3 | Site message concentrators, outbound proxy |
| 99 | PARKING | - | - | - | n/a | Active | Network Eng | 0 | Unused switch ports. Layer 2 only, no gateway |

**Sheet: Site VLANs**

| Cardlock site VLAN plan - x = 100 + site number (Site 09 = 10.109.0.0/16) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| VLAN | Segment | Subnet | Gateway | Reserved test address | PCI class | Site builds | Hosts | Notes |
| 110 | PAY | 10.x.10.0/28 | 10.x.10.1 | 10.x.10.14 | CDE | STD, LNG | .2 site controller; .3 up = island payment terminals (one per terminal) | Test listener address .14 |
| 120 | FORECOURT | 10.x.20.0/28 | 10.x.20.1 | 10.x.20.14 | Connected-to | STD, LNG | .2 pump controller | Talks to site controller, F-20 |
| 130 | TANK | 10.x.30.0/28 | 10.x.30.1 | 10.x.30.14 | Out of scope | STD, LNG | .2 tank gauge console | Polled from FUEL-TELEM |
| 140 | CCTV | 10.x.40.0/27 | 10.x.40.1 | 10.x.40.30 | Out of scope | STD, LNG | .2 up = cameras |   |
| 150 | OFFICE | 10.x.50.0/27 | 10.x.50.1 | 10.x.50.30 | Out of scope | LNG only | DHCP .10 to .25 | Site office PC and printer |
| 160 | DRIVER-WIFI | 10.x.60.0/24 | 10.x.60.1 | 10.x.60.254 | Out of scope | LNG only | DHCP .10 to .200 | Drivers lounge guest Wi-Fi, local internet breakout |

**Sheet: Sites**

| Cardlock sites. STD = unattended island only. LNG = drivers lounge and site office |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Site | Name | Build | Policy package | Firewall | Site /16 | Payment terminals | Opened | Last segmentation test | Notes |
| S01 | San Jose - Monterey Rd | STD | SITE-STD | FortiGate 40F | 10.101.0.0/16 | 4 | 2011-04 | 2025-08-19 |   |
| S02 | San Jose - Rogers Ave | STD | SITE-STD | FortiGate 40F | 10.102.0.0/16 | 4 | 2012-09 | 2026-02-23 |   |
| S03 | Santa Clara - Lafayette St | STD | SITE-STD | FortiGate 40F | 10.103.0.0/16 | 6 | 2012-09 | 2025-08-20 |   |
| S04 | Milpitas | STD | SITE-STD | FortiGate 40F | 10.104.0.0/16 | 4 | 2014-02 | 2025-02-12 |   |
| S05 | Fremont | STD | SITE-STD | FortiGate 40F | 10.105.0.0/16 | 4 | 2014-11 | 2026-02-24 |   |
| S06 | Hayward | LNG | SITE-LNG | FortiGate 60F | 10.106.0.0/16 | 6 | 2015-06 | 2025-08-21 |   |
| S07 | Oakland | LNG | SITE-LNG | FortiGate 60F | 10.107.0.0/16 | 8 | 2016-03 | 2026-02-25 |   |
| S08 | Morgan Hill | STD | SITE-STD | FortiGate 40F | 10.108.0.0/16 | 4 | 2016-10 | 2025-02-13 |   |
| S09 | Gilroy | LNG | SITE-LNG | FortiGate 60F | 10.109.0.0/16 | 8 | 2017-05 | 2025-08-18 | Firewall replaced 2026-05-14 (CHG-2301) |
| S10 | Hollister | STD | SITE-STD | FortiGate 40F | 10.110.0.0/16 | 2 | 2018-01 | 2025-02-11 |   |
| S11 | Watsonville | STD | SITE-STD | FortiGate 40F | 10.111.0.0/16 | 4 | 2018-08 | 2026-02-26 |   |
| S12 | Salinas | LNG | SITE-LNG | FortiGate 60F | 10.112.0.0/16 | 6 | 2019-04 | 2025-02-10 |   |
| S13 | Tracy | LNG | SITE-LNG | FortiGate 60F | 10.113.0.0/16 | 8 | 2020-07 | 2026-02-27 |   |
| S14 | Livermore | STD | SITE-STD | FortiGate 40F | 10.114.0.0/16 | 4 | 2021-10 | Never |   |
| S15 | Redwood City | STD | SITE-STD | FortiGate 40F | 10.115.0.0/16 | 4 | 2023-03 | Never |   |
| S16 | Los Banos | STD | SITE-STD | FortiGate 40F | 10.116.0.0/16 | 4 | 2026-06 | Never | New site, opened 2026-06-22 (CHG-2335) |

**Sheet: CDE hosts**

| Live hosts in HQ CDE segments, checked against ARP and hypervisor inventory 2026-07-30 |   |   |   |   |   |
|---|---|---|---|---|---|
| Host | Address | Segment | Function | Platform | Scan handling |
| cdeauth01 | 10.20.60.10 | CDE-AUTH | Authorization switch node 1 | RHEL 9 | Full |
| cdeauth02 | 10.20.60.11 | CDE-AUTH | Authorization switch node 2 | RHEL 9 | Full |
| cdeauth-vip | 10.20.60.12 | CDE-AUTH | Switch VIP, card admin app on 8443 | VIP | Full |
| hsm01 | 10.20.60.20 | CDE-AUTH | Payment HSM, primary | Appliance | Do not probe |
| hsm02 | 10.20.60.21 | CDE-AUTH | Payment HSM, standby | Appliance | Do not probe |
| keymgt01 | 10.20.60.30 | CDE-AUTH | Key management server | Windows 2022 | Full |
| cdedb01 | 10.20.61.10 | CDE-DB | PostgreSQL primary | RHEL 9 | Full |
| cdedb02 | 10.20.61.11 | CDE-DB | PostgreSQL replica | RHEL 9 | Full |
| cdedb-vip | 10.20.61.12 | CDE-DB | Database VIP | VIP | Full |
| cdebkp01 | 10.20.61.15 | CDE-DB | CDE backup server | Windows 2022 | Full |
| settle01 | 10.20.62.5 | CDE-SETTLE | Settlement batch | RHEL 9 | Full |
| sftpgw01 | 10.20.62.6 | CDE-SETTLE | SFTP gateway to processor | RHEL 9 | Full |
| recon01 | 10.20.62.7 | CDE-SETTLE | Reconciliation web app | Windows 2022 | Full |
| siteconc01 | 10.20.64.4 | CDE-EDGE | Site message concentrator A | RHEL 9 | Full |
| siteconc02 | 10.20.64.5 | CDE-EDGE | Site message concentrator B | RHEL 9 | Full |
| cdeproxy01 | 10.20.64.6 | CDE-EDGE | Outbound proxy to processor | RHEL 9 | Full |

**Sheet: Connected hosts**

| Named hosts in connected-to segments |   |   |
|---|---|---|
| Host | Address | Segment |
| jump01 | 10.20.40.10 | SEC-MGMT |
| siem01 | 10.20.40.15 | SEC-MGMT |
| patch01 | 10.20.40.16 | SEC-MGMT |
| vulnscan01 | 10.20.40.17 | SEC-MGMT |
| cdedc01 | 10.20.40.20 | SEC-MGMT |
| dns01 | 10.20.42.5 | SHARED-SVC |
| dns02 | 10.20.42.6 | SHARED-SVC |
| erpint01 | 10.20.20.35 | CORP-SERVERS (out of scope, listed for F-12) |

**Sheet: Flow register**

| CDE flow register - approved traffic to and from the CDE. Owner: Security &amp; Compliance. Reviewed 2026-07-31 (PCI DSS 1.2.5) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Flow | Source segment | Source host | Destination segment | Destination host | Service | Purpose | HQ-FW01 policy | Site package policy | Status |
| F-01 | SEC-MGMT | jump01 | CDE (all HQ) | All hosts | TCP 22, 3389 | Administration through jump host, MFA | 40 |   | Approved |
| F-02 | SEC-MGMT | vulnscan01 | CDE (all HQ) | All hosts | All | Authenticated vulnerability scans | 41 |   | Approved |
| F-03 | CDE (all HQ) | All hosts | SEC-MGMT | siem01 | TCP 6514 | Log forwarding (TLS syslog) | 42 |   | Approved |
| F-04 | CDE (all HQ) | All hosts | SEC-MGMT | patch01 | TCP 8531 | Patch distribution | 43 |   | Approved |
| F-05 | CDE (all HQ) | All hosts | SHARED-SVC | dns01, dns02 | TCP/UDP 53, UDP 123 | Name resolution and time | 44 |   | Approved |
| F-06 | CDE (all HQ) | All hosts | SEC-MGMT | cdedc01 | TCP 88, 636 | CDE domain authentication | 45 |   | Approved |
| F-07 | CARD-SUPPORT | Whole subnet | CDE-AUTH | cdeauth-vip | TCP 8443 | Card admin app (block card, change limits) | 46 |   | Approved |
| F-08 | CARD-SUPPORT | Whole subnet | CDE-SETTLE | recon01 | TCP 443 | Dispute and reconciliation lookup | 47 |   | Approved |
| F-09 | CDE-EDGE | siteconc01, siteconc02 | CDE-AUTH | cdeauth-vip | TCP 7010 | Authorization requests | 48 |   | Approved |
| F-10 | CDE-AUTH | cdeauth01, cdeauth02 | CDE-DB | cdedb-vip | TCP 5432 | Card and limit lookup | 49 |   | Approved |
| F-11 | CDE-SETTLE | settle01, recon01 | CDE-DB | cdedb-vip | TCP 5432 | Settlement and reconciliation | 50 |   | Approved |
| F-12 | CDE-SETTLE | recon01 | CORP-SERVERS | erpint01 (10.20.20.35) | TCP 22 | Daily totals file to ERP, no PAN | 51 |   | Approved |
| F-13 | CDE-SETTLE | sftpgw01 | Internet | Processor SFTP (203.0.113.40) | TCP 22 | Settlement file to processor | 52 |   | Approved |
| F-14 | CDE-EDGE | cdeproxy01 | Internet | Processor auth (198.51.100.20, .21) | TCP 443 | Off-network authorizations | 53 |   | Approved |
| F-15 | Site PAY | Site controller | CDE-EDGE | siteconc01, siteconc02 | TCP 9443 | Site authorization traffic (mutual TLS) | 54 | 1 | Approved |
| F-16 | SEC-MGMT | jump01 | Site PAY | Site controller | TCP 22 | Site controller support | 55 | 3 | Approved |
| F-17 | Site PAY | Site controller | SEC-MGMT | siem01 | TCP 6514 | Log forwarding (TLS syslog) | 56 | 2 | Approved |
| F-20 | Site FORECOURT | Pump controller | Site PAY | Site controller | TCP 5015 | Pump release and sale totals |   | 4 | Approved |
| F-21 | CORP-USERS | Whole subnet | SEC-MGMT | jump01 | TCP 443 | Admin sign-in portal to jump host, MFA | 60 |   | Approved |
| F-22 | DEV-TEST | devmig01 (10.20.22.40) | CDE-DB | cdedb-vip | TCP 5432 | PostgreSQL 16 migration | 71 |   | Retired 2026-05-29 |

**Sheet: Changes**

| Segmentation-relevant network changes since the February 2026 test |   |   |   |   |
|---|---|---|---|---|
| Change | Date | Where | What changed | Implemented by |
| CHG-2240 | 2026-03-20 | HQ-FW01 | POS-LAB (VLAN 32) decommissioned, interface and subnet removed | E. Alvarado |
| CHG-2275 | 2026-04-17 | HQ-FW01 | Temporary policy 71, DEV-TEST to CDE-DB for PostgreSQL 16 migration | E. Alvarado |
| CHG-2291 | 2026-05-06 | All sites | Site package policy 90 now sends TCP reset on deny, stops pump controllers hanging on dead sessions | E. Alvarado |
| CHG-2301 | 2026-05-14 | S09 Gilroy | Failed FortiGate 60F replaced, config restored from package SITE-LNG | E. Alvarado |
| CHG-2312 | 2026-05-29 | HQ-FW01 | Policy 71 disabled, migration complete. Flow F-22 retired | E. Alvarado |
| CHG-2327 | 2026-06-08 | HQ-FW01 | New segment EV-CHARGE (VLAN 28), policy 18 | E. Alvarado |
| CHG-2335 | 2026-06-18 | S16 Los Banos | New site built from package SITE-STD, tunnel to HQ-FW01. Opened 2026-06-22 | E. Alvarado |

## site\_policy\_packages\_2026-08-03.conf

[Open the file](inputs/site_policy_packages_2026-08-03.conf) · CONF file, 11 KB

```
### FortiManager policy package: SITE-STD   revision 2026-06-18   installed on: S01, S02, S03, S04, S05, S08, S10, S11, S14, S15, S16
### Local subnets are per-device mapped objects. x = 100 + site number.

config firewall address
    edit "local-pay"
        set subnet 10.x.10.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-sc"
        set subnet 10.x.10.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-forecourt"
        set subnet 10.x.20.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-pumpctl"
        set subnet 10.x.20.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-tank"
        set subnet 10.x.30.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-atg"
        set subnet 10.x.30.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-cctv"
        set subnet 10.x.40.0 255.255.255.224
        set comment "dynamic mapping per device"
    next
    edit "hq-siteconc01"
        set subnet 10.20.64.4 255.255.255.255
    next
    edit "hq-siteconc02"
        set subnet 10.20.64.5 255.255.255.255
    next
    edit "hq-siem01"
        set subnet 10.20.40.15 255.255.255.255
    next
    edit "hq-jump01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "hq-atgpoll01"
        set subnet 10.20.26.10 255.255.255.255
    next
    edit "hq-nvr01"
        set subnet 10.20.24.10 255.255.255.255
    next
end
config firewall service custom
    edit "ALL"
        set category "General"
        set protocol IP
    next
    edit "svc-siteconc-9443"
        set tcp-portrange 9443
    next
    edit "svc-tls-syslog"
        set tcp-portrange 6514
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "svc-pump-5015"
        set tcp-portrange 5015
    next
    edit "svc-atg-10001"
        set tcp-portrange 10001
    next
    edit "RTSP"
        set tcp-portrange 554
    next
end
config firewall policy
    edit 1
        set name "sc-conc"
        set srcintf "pay"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-sc"
        set dstaddr "hq-siteconc01" "hq-siteconc02"
        set schedule "always"
        set service "svc-siteconc-9443"
        set logtraffic all
        set comments "F-15"
    next
    edit 2
        set name "sc-siem"
        set srcintf "pay"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-sc"
        set dstaddr "hq-siem01"
        set schedule "always"
        set service "svc-tls-syslog"
        set logtraffic all
        set comments "F-17"
    next
    edit 3
        set name "jump-sc"
        set srcintf "vpn-hq"
        set dstintf "pay"
        set action accept
        set srcaddr "hq-jump01"
        set dstaddr "local-sc"
        set schedule "always"
        set service "SSH"
        set logtraffic all
        set comments "F-16"
    next
    edit 4
        set name "pump-sc"
        set srcintf "forecourt"
        set dstintf "pay"
        set action accept
        set srcaddr "local-pumpctl"
        set dstaddr "local-sc"
        set schedule "always"
        set service "svc-pump-5015"
        set logtraffic all
        set comments "F-20"
    next
    edit 5
        set name "atg-poll"
        set srcintf "vpn-hq"
        set dstintf "tank"
        set action accept
        set srcaddr "hq-atgpoll01"
        set dstaddr "local-atg"
        set schedule "always"
        set service "svc-atg-10001"
        set logtraffic all
    next
    edit 6
        set name "cctv-nvr"
        set srcintf "cctv"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-cctv"
        set dstaddr "hq-nvr01"
        set schedule "always"
        set service "RTSP"
        set logtraffic all
    next
    edit 90
        set name "deny-to-pay"
        set srcintf "any"
        set dstintf "pay"
        set srcaddr "all"
        set dstaddr "local-pay"
        set schedule "always"
        set service "ALL"
        set send-deny-packet enable
        set logtraffic all
        set comments "Sends TCP reset on deny (CHG-2291)"
    next
    edit 91
        set name "deny-from-pay"
        set srcintf "pay"
        set dstintf "any"
        set srcaddr "local-pay"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Silent drop"
    next
    edit 99
        set name "deny-all"
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Silent drop"
    next
end


### FortiManager policy package: SITE-LNG   revision 2026-06-18   installed on: S06, S07, S09, S12, S13
### Local subnets are per-device mapped objects. x = 100 + site number.

config firewall address
    edit "local-pay"
        set subnet 10.x.10.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-sc"
        set subnet 10.x.10.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-forecourt"
        set subnet 10.x.20.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-pumpctl"
        set subnet 10.x.20.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-tank"
        set subnet 10.x.30.0 255.255.255.240
        set comment "dynamic mapping per device"
    next
    edit "local-atg"
        set subnet 10.x.30.2 255.255.255.255
        set comment "dynamic mapping per device"
    next
    edit "local-cctv"
        set subnet 10.x.40.0 255.255.255.224
        set comment "dynamic mapping per device"
    next
    edit "local-office"
        set subnet 10.x.50.0 255.255.255.224
        set comment "dynamic mapping per device"
    next
    edit "local-driver-wifi"
        set subnet 10.x.60.0 255.255.255.0
        set comment "dynamic mapping per device"
    next
    edit "hq-siteconc01"
        set subnet 10.20.64.4 255.255.255.255
    next
    edit "hq-siteconc02"
        set subnet 10.20.64.5 255.255.255.255
    next
    edit "hq-siem01"
        set subnet 10.20.40.15 255.255.255.255
    next
    edit "hq-jump01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "hq-atgpoll01"
        set subnet 10.20.26.10 255.255.255.255
    next
    edit "hq-nvr01"
        set subnet 10.20.24.10 255.255.255.255
    next
    edit "hq-corp-servers"
        set subnet 10.20.20.0 255.255.255.0
    next
end
config firewall service custom
    edit "ALL"
        set category "General"
        set protocol IP
    next
    edit "svc-siteconc-9443"
        set tcp-portrange 9443
    next
    edit "svc-tls-syslog"
        set tcp-portrange 6514
    next
    edit "SSH"
        set tcp-portrange 22
    next
    edit "svc-pump-5015"
        set tcp-portrange 5015
    next
    edit "svc-atg-10001"
        set tcp-portrange 10001
    next
    edit "RTSP"
        set tcp-portrange 554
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
    edit "svc-erp"
        set tcp-portrange 443 8000
    next
    edit "SMB"
        set tcp-portrange 445
    next
    edit "KERBEROS-TCP"
        set tcp-portrange 88
    next
    edit "LDAPS"
        set tcp-portrange 636
    next
end
config firewall policy
    edit 1
        set name "sc-conc"
        set srcintf "pay"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-sc"
        set dstaddr "hq-siteconc01" "hq-siteconc02"
        set schedule "always"
        set service "svc-siteconc-9443"
        set logtraffic all
        set comments "F-15"
    next
    edit 2
        set name "sc-siem"
        set srcintf "pay"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-sc"
        set dstaddr "hq-siem01"
        set schedule "always"
        set service "svc-tls-syslog"
        set logtraffic all
        set comments "F-17"
    next
    edit 3
        set name "jump-sc"
        set srcintf "vpn-hq"
        set dstintf "pay"
        set action accept
        set srcaddr "hq-jump01"
        set dstaddr "local-sc"
        set schedule "always"
        set service "SSH"
        set logtraffic all
        set comments "F-16"
    next
    edit 4
        set name "pump-sc"
        set srcintf "forecourt"
        set dstintf "pay"
        set action accept
        set srcaddr "local-pumpctl"
        set dstaddr "local-sc"
        set schedule "always"
        set service "svc-pump-5015"
        set logtraffic all
        set comments "F-20"
    next
    edit 5
        set name "atg-poll"
        set srcintf "vpn-hq"
        set dstintf "tank"
        set action accept
        set srcaddr "hq-atgpoll01"
        set dstaddr "local-atg"
        set schedule "always"
        set service "svc-atg-10001"
        set logtraffic all
    next
    edit 6
        set name "cctv-nvr"
        set srcintf "cctv"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-cctv"
        set dstaddr "hq-nvr01"
        set schedule "always"
        set service "RTSP"
        set logtraffic all
    next
    edit 10
        set name "office-corp"
        set srcintf "office"
        set dstintf "vpn-hq"
        set action accept
        set srcaddr "local-office"
        set dstaddr "hq-corp-servers"
        set schedule "always"
        set service "svc-erp" "SMB" "DNS" "KERBEROS-TCP" "LDAPS"
        set logtraffic all
    next
    edit 11
        set name "office-web"
        set srcintf "office"
        set dstintf "wan"
        set action accept
        set srcaddr "local-office"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set logtraffic utm
        set nat enable
    next
    edit 12
        set name "lounge-web"
        set srcintf "driver-wifi"
        set dstintf "wan"
        set action accept
        set srcaddr "local-driver-wifi"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "DNS"
        set logtraffic utm
        set nat enable
    next
    edit 90
        set name "deny-to-pay"
        set srcintf "any"
        set dstintf "pay"
        set srcaddr "all"
        set dstaddr "local-pay"
        set schedule "always"
        set service "ALL"
        set send-deny-packet enable
        set logtraffic all
        set comments "Sends TCP reset on deny (CHG-2291)"
    next
    edit 91
        set name "deny-from-pay"
        set srcintf "pay"
        set dstintf "any"
        set srcaddr "local-pay"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Silent drop"
    next
    edit 99
        set name "deny-all"
        set srcintf "any"
        set dstintf "any"
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Silent drop"
    next
end
```
