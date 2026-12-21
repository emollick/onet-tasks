# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW01\_Change\_Script\_2026-02-22.txt

[Open the file](output/FW01_Change_Script_2026-02-22.txt) · text, 19 KB

```
# FW01 change script - February 2026 firewall review (NS-04)
# FortiGate 60F, FortiOS 7.4.8 build 2795
# Start point: FW01 as in backup FW01_7-4_2795_202602080610.conf
# Window: Sunday February 22, 2026, 2:00 to 5:00 a.m.
#
# Paste top to bottom from ADMIN-WS at the MGMT console, logged in as asantiago.
# Policy 41 stays on top until the new set is complete, then comes out in Block 6.
# Do not start without the full backup. The copy with passwords stripped
# cannot be used to restore.
# Way back: restore the full backup. FW01 restarts.

# --------------------------------------------------------------------
# BLOCK 1. NEW ADDRESSES, GROUPS AND SERVICES
# --------------------------------------------------------------------
config firewall address
    edit "HKING-PC"
        set subnet 10.20.10.21 255.255.255.255
    next
    edit "AP-PC"
        set subnet 10.20.10.32 255.255.255.255
    next
    edit "JRAMOS-PC"
        set subnet 10.20.10.35 255.255.255.255
    next
    edit "HREED-PC"
        set subnet 10.20.10.36 255.255.255.255
    next
    edit "DOCK-PC1"
        set subnet 10.20.30.11 255.255.255.255
    next
    edit "DOCK-PC2"
        set subnet 10.20.30.12 255.255.255.255
    next
    edit "DOCK-PC3"
        set subnet 10.20.30.13 255.255.255.255
    next
    edit "RIPEN-PC"
        set subnet 10.20.30.14 255.255.255.255
    next
    edit "TIMECLOCK"
        set subnet 10.20.30.15 255.255.255.255
    next
    edit "CARD-TERM-1"
        set subnet 10.20.50.11 255.255.255.255
    next
    edit "CARD-TERM-2"
        set subnet 10.20.50.12 255.255.255.255
    next
    edit "CARD-TERM-3"
        set subnet 10.20.50.13 255.255.255.255
    next
    edit "AP-01"
        set subnet 10.20.99.11 255.255.255.255
    next
    edit "AP-02"
        set subnet 10.20.99.12 255.255.255.255
    next
    edit "AP-03"
        set subnet 10.20.99.13 255.255.255.255
    next
    edit "AP-04"
        set subnet 10.20.99.14 255.255.255.255
    next
    edit "DNS-QUAD9-1"
        set subnet 9.9.9.9 255.255.255.255
    next
    edit "DNS-QUAD9-2"
        set subnet 149.112.112.112 255.255.255.255
    next
    edit "CARD-PROCESSOR"
        set subnet 198.51.100.64 255.255.255.240
        set comment "Straits Merchant Services"
    next
    edit "PAYROLL-CLOUD"
        set subnet 198.51.100.96 255.255.255.240
        set comment "Woodward Payroll"
    next
    edit "CAMERA-CLOUD"
        set subnet 198.51.100.144 255.255.255.240
        set comment "CamView relay service"
    next
    edit "WIFI-CLOUD"
        set subnet 198.51.100.224 255.255.255.240
        set comment "Access point cloud controller"
    next
    edit "O365-SMTP"
        set type fqdn
        set fqdn "smtp.office365.com"
        set cache-ttl 3600
    next
end
config firewall addrgrp
    edit "FINANCE-PCS"
        set member "KHOLLIS-PC" "AP-PC"
    next
    edit "CAMERA-PCS"
        set member "HKING-PC" "JRAMOS-PC" "HREED-PC"
    next
    edit "DOCK-PCS"
        set member "DOCK-PC1" "DOCK-PC2" "DOCK-PC3"
    next
    edit "CARD-TERMINALS"
        set member "CARD-TERM-1" "CARD-TERM-2" "CARD-TERM-3"
    next
    edit "ACCESS-POINTS"
        set member "AP-01" "AP-02" "AP-03" "AP-04"
    next
    edit "DNS-QUAD9"
        set member "DNS-QUAD9-1" "DNS-QUAD9-2"
    next
end
config firewall service custom
    edit "SQL-1433"
        set tcp-portrange 1433
    next
    edit "SMTP-587"
        set tcp-portrange 587
    next
    edit "TEAMS-MEDIA"
        set udp-portrange 3478-3481
    next
end

# --------------------------------------------------------------------
# BLOCK 2. VPN ACCOUNTS AND GROUPS
# --------------------------------------------------------------------
config user local
    edit "jramos"
        set two-factor fortitoken
        set fortitoken "FTKMOB5A11C35D1B"
    next
end
config user group
    edit "VPN-GLRC"
        set member "glrc-tech1"
    next
    edit "VPN-OrchardSoft"
        set member "orchardsoft-sup"
    next
end

# --------------------------------------------------------------------
# BLOCK 3. NEW POLICIES 101 TO 120
# --------------------------------------------------------------------
config firewall policy
    edit 101
        set name "OFFICE-to-ERP01-Client"
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "OFFICE-NET"
        set dstaddr "ERP01"
        set schedule "always"
        set service "ERP-8443"
        set logtraffic all
        set comments "S-02 M Harvey 2026-02"
    next
    edit 102
        set name "OFFICE-to-FILE01-Shares"
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "OFFICE-NET"
        set dstaddr "FILE01"
        set schedule "always"
        set service "SMB"
        set logtraffic all
        set comments "S-03 T Ferguson 2026-02"
    next
    edit 103
        set name "FINANCE-to-ERP01-SQL-Reports"
        set srcintf "OFFICE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "FINANCE-PCS"
        set dstaddr "ERP01"
        set schedule "always"
        set service "SQL-1433"
        set logtraffic all
        set comments "S-04 K Hollis 2026-02"
    next
    edit 104
        set name "HREED-PC-to-REFRIG-Web-Pages"
        set srcintf "OFFICE"
        set dstintf "REFRIG"
        set action accept
        set srcaddr "HREED-PC"
        set dstaddr "REFRIG-CONTROLLERS"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set comments "S-06 H Reed 2026-02"
    next
    edit 105
        set name "DOCK-PCS-to-FILE01-BOL-Scans"
        set srcintf "WAREHOUSE"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "DOCK-PCS"
        set dstaddr "FILE01"
        set schedule "always"
        set service "SMB"
        set logtraffic all
        set comments "S-03 T Ferguson 2026-02"
    next
    edit 106
        set name "RIPEN-PC-to-Ripening-Web-Pages"
        set srcintf "WAREHOUSE"
        set dstintf "REFRIG"
        set action accept
        set srcaddr "RIPEN-PC"
        set dstaddr "RIPENING-CTRL"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set comments "S-06 H Reed 2026-02"
    next
    edit 107
        set name "TIMECLOCK-to-Payroll-Punches"
        set srcintf "WAREHOUSE"
        set dstintf "wan1"
        set action accept
        set srcaddr "TIMECLOCK"
        set dstaddr "PAYROLL-CLOUD"
        set schedule "always"
        set service "HTTPS"
        set logtraffic all
        set nat enable
        set comments "S-17 K Hollis 2026-02"
    next
    edit 108
        set name "TEMP01-ERP01-to-O365-Mail"
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "TEMP01" "ERP01"
        set dstaddr "O365-SMTP"
        set schedule "always"
        set service "SMTP-587"
        set logtraffic all
        set nat enable
        set comments "S-11 J Cunningham 2026-02"
    next
    edit 109
        set name "DC01-to-Resolvers-DNS"
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "DC01"
        set dstaddr "DNS-QUAD9"
        set schedule "always"
        set service "DNS"
        set utm-status enable
        set dnsfilter-profile "default"
        set logtraffic all
        set nat enable
        set comments "S-19 A Santiago 2026-02"
    next
    edit 110
        set name "DC01-to-Internet-Time"
        set srcintf "SERVERS"
        set dstintf "wan1"
        set action accept
        set srcaddr "DC01"
        set dstaddr "all"
        set schedule "always"
        set service "NTP"
        set logtraffic all
        set nat enable
        set comments "S-19 A Santiago 2026-02"
    next
    edit 111
        set name "REFRIG-to-DC01-Time"
        set srcintf "REFRIG"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "REFRIG-CONTROLLERS"
        set dstaddr "DC01"
        set schedule "always"
        set service "NTP"
        set logtraffic all
        set comments "S-10 J Cunningham 2026-02"
    next
    edit 112
        set name "NVR01-to-DC01-DNS-Time"
        set srcintf "CCTV"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NVR01"
        set dstaddr "DC01"
        set schedule "always"
        set service "DNS" "NTP"
        set logtraffic all
        set comments "S-23 H Reed 2026-02"
    next
    edit 113
        set name "MGMT-to-DC01-Domain"
        set srcintf "MGMT"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "MGMT-NET"
        set dstaddr "DC01"
        set schedule "always"
        set service "AD-SERVICES"
        set logtraffic all
        set comments "S-01 A Santiago 2026-02"
    next
    edit 114
        set name "ADMIN-WS-to-PCs-RDP-Support"
        set srcintf "MGMT"
        set dstintf "OFFICE" "WAREHOUSE"
        set action accept
        set srcaddr "ADMIN-WS"
        set dstaddr "OFFICE-NET" "DOCK-PCS" "RIPEN-PC"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set comments "S-24 A Santiago 2026-02"
    next
    edit 115
        set name "ADMIN-WS-to-Internet-Web-Teams"
        set srcintf "MGMT"
        set dstintf "wan1"
        set action accept
        set srcaddr "ADMIN-WS"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS" "TEAMS-MEDIA"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "FGP-Web"
        set ips-sensor "default"
        set logtraffic all
        set nat enable
        set comments "S-15 T Ferguson 2026-02"
    next
    edit 116
        set name "GUEST-to-Resolvers-DNS"
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "GUEST-NET"
        set dstaddr "DNS-QUAD9"
        set schedule "always"
        set service "DNS"
        set utm-status enable
        set dnsfilter-profile "default"
        set logtraffic all
        set nat enable
        set comments "S-20 T Ferguson 2026-02"
    next
    edit 117
        set name "VPN-Staff-to-FILE01-Shares"
        set srcintf "RA-VPN"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "RA-VPN-POOL"
        set dstaddr "FILE01"
        set schedule "always"
        set service "SMB"
        set logtraffic all
        set groups "VPN-Staff"
        set comments "S-21 A Santiago 2026-02"
    next
    edit 118
        set name "VPN-Staff-to-DC01-DNS"
        set srcintf "RA-VPN"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "RA-VPN-POOL"
        set dstaddr "DC01"
        set schedule "always"
        set service "DNS"
        set logtraffic all
        set groups "VPN-Staff"
        set comments "S-21 A Santiago 2026-02"
    next
    edit 119
        set name "VPN-Staff-to-OFFICE-RDP"
        set srcintf "RA-VPN"
        set dstintf "OFFICE"
        set action accept
        set srcaddr "RA-VPN-POOL"
        set dstaddr "OFFICE-NET"
        set schedule "always"
        set service "RDP"
        set logtraffic all
        set groups "VPN-Staff"
        set comments "S-21 A Santiago 2026-02"
    next
    edit 120
        set name "VPN-OrchardSoft-to-ERP01-Support"
        set srcintf "RA-VPN"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "RA-VPN-POOL"
        set dstaddr "ERP01"
        set schedule "always"
        set service "RDP" "ERP-8443"
        set logtraffic all
        set groups "VPN-OrchardSoft"
        set comments "S-26 M Harvey 2026-02"
    next
end

# --------------------------------------------------------------------
# BLOCK 4. POLICIES THAT STAY, CHANGED OR KEPT
# --------------------------------------------------------------------
config firewall policy
    edit 10
        set name "OFFICE-to-DC01-Domain"
        set dstaddr "DC01"
        set service "AD-SERVICES"
        set logtraffic all
        set comments "S-01 A Santiago 2026-02"
    next
    edit 15
        set name "CAMERA-PCS-to-NVR01-Viewing"
        set srcaddr "CAMERA-PCS"
        set logtraffic all
        set comments "S-22 H Reed 2026-02"
    next
    edit 1
        set name "OFFICE-to-Internet-Web-Teams"
        set srcaddr "OFFICE-NET"
        set service "HTTP" "HTTPS" "TEAMS-MEDIA"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "FGP-Web"
        set ips-sensor "default"
        set logtraffic all
        set comments "S-15 T Ferguson 2026-02"
    next
    edit 12
        set name "WAREHOUSE-to-DC01-Domain"
        set comments "S-01 A Santiago 2026-02"
    next
    edit 11
        set name "WAREHOUSE-to-ERP01-Client"
        set dstaddr "ERP01"
        set service "ERP-8443"
        set comments "S-02 M Harvey 2026-02"
    next
    edit 2
        set name "DOCK-RIPEN-PCs-to-Internet-Web"
        set srcaddr "DOCK-PCS" "RIPEN-PC"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "FGP-Web"
        set ips-sensor "default"
        set logtraffic all
        set comments "S-16 J Ramos 2026-02"
    next
    edit 13
        set name "ERP01-to-Printers-Labels"
        set srcaddr "ERP01"
        set comments "S-05 J Ramos 2026-02"
    next
    edit 14
        set name "TEMP01-to-REFRIG-Temp-Logging"
        set comments "S-10 J Cunningham 2026-02"
    next
    edit 33
        set name "EDI01-to-Partners-AS2"
        set comments "S-08 M Harvey 2026-02"
    next
    edit 34
        set comments "S-09 M Harvey 2026-02"
    next
    edit 43
        set comments "S-18 A Santiago 2026-02"
    next
    edit 3
        set name "SERVERS-to-Internet-Web-Updates"
        set srcaddr "SERVERS-NET"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "FGP-Web"
        set ips-sensor "default"
        set logtraffic all
        set comments "S-19 A Santiago 2026-02"
    next
    edit 35
        set name "NVR01-to-CamView-Relay"
        set srcaddr "NVR01"
        set dstaddr "CAMERA-CLOUD"
        set logtraffic all
        set comments "S-23 H Reed 2026-02"
    next
    edit 7
        set name "CARD-TERMS-to-Processor-Payments"
        set srcaddr "CARD-TERMINALS"
        set dstaddr "CARD-PROCESSOR"
        set comments "S-13 K Hollis 2026-02"
    next
    edit 6
        set name "VOICE-to-Provider-Phones"
        set comments "S-14 T Ferguson 2026-02"
    next
    edit 42
        set name "ADMIN-WS-to-SERVERS-Admin"
        set comments "S-24 A Santiago 2026-02"
    next
    edit 37
        set name "APs-to-WiFi-Cloud-Management"
        set srcaddr "ACCESS-POINTS"
        set dstaddr "WIFI-CLOUD"
        set service "HTTPS"
        set logtraffic all
        set comments "S-25 A Santiago 2026-02"
    next
    edit 5
        set name "GUEST-to-Internet-Web"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "certificate-inspection"
        set av-profile "default"
        set webfilter-profile "FGP-Guest"
        set ips-sensor "default"
        set logtraffic all
        set comments "S-20 T Ferguson 2026-02"
    next
    edit 44
        set comments "S-20 T Ferguson 2026-02"
    next
    edit 20
        set name "EDI-Partners-to-EDI01-AS2"
        set srcaddr "EDI-PARTNERS"
        set utm-status enable
        set ips-sensor "protect_http_server"
        set comments "S-07 M Harvey 2026-02"
    next
    edit 26
        set name "VPN-Staff-to-ERP01-Client"
        set dstintf "SERVERS"
        set srcaddr "RA-VPN-POOL"
        set dstaddr "ERP01"
        set service "ERP-8443"
        set comments "S-21 A Santiago 2026-02"
    next
    edit 27
        set name "VPN-GLRC-to-Racks-Web-Pages"
        set dstintf "REFRIG"
        set srcaddr "RA-VPN-POOL"
        set dstaddr "RACK-A" "RACK-B"
        set service "HTTPS"
        set groups "VPN-GLRC"
        set comments "S-12 H Reed 2026-02"
    next
end

# --------------------------------------------------------------------
# BLOCK 5. POLICY ORDER
# --------------------------------------------------------------------
config firewall policy
    move 10 before 41
    move 101 after 10
    move 102 after 101
    move 103 after 102
    move 104 after 103
    move 15 after 104
    move 1 after 15
    move 12 after 1
    move 11 after 12
    move 105 after 11
    move 106 after 105
    move 107 after 106
    move 2 after 107
    move 13 after 2
    move 14 after 13
    move 33 after 14
    move 34 after 33
    move 43 after 34
    move 108 after 43
    move 109 after 108
    move 110 after 109
    move 3 after 110
    move 111 after 3
    move 112 after 111
    move 35 after 112
    move 7 after 35
    move 6 after 7
    move 113 after 6
    move 42 after 113
    move 114 after 42
    move 115 after 114
    move 37 after 115
    move 116 after 37
    move 5 after 116
    move 44 after 5
    move 20 after 44
    move 26 after 20
    move 117 after 26
    move 118 after 117
    move 119 after 118
    move 27 after 119
    move 120 after 27
end

# --------------------------------------------------------------------
# BLOCK 6. POLICIES THAT COME OUT
# --------------------------------------------------------------------
config firewall policy
    delete 41
    delete 40
    delete 8
    delete 16
    delete 18
    delete 21
    delete 22
    delete 23
    delete 24
    delete 30
    delete 31
    delete 36
    delete 38
end

# --------------------------------------------------------------------
# BLOCK 7. FORWARDS, TOLEDO TUNNEL, OLD OBJECTS AND VPN LEFTOVERS
# --------------------------------------------------------------------
config firewall vip
    delete "VIP-ERP01-RDP"
    delete "VIP-NVR01"
    delete "VIP-FTP01"
    delete "VIP-RACK-A"
end
config router static
    delete 2
    delete 3
end
config vpn ipsec phase2-interface
    delete "TOLEDO-p2"
end
config vpn ipsec phase1-interface
    delete "TOLEDO"
end
config firewall address
    delete "ERP-OLD"
    delete "FTP01"
    delete "TOLEDO-LAN"
end
config user group
    delete "VPN-Vendors"
end
config user local
    delete "camview-install"
end

# --------------------------------------------------------------------
# BLOCK 8. LOGGING, INTERFACE ACCESS AND ADMINISTRATORS
# --------------------------------------------------------------------
config log setting
    set fwpolicy-implicit-log enable
    set local-in-deny-unicast enable
end
config system interface
    edit "wan1"
        set allowaccess ping
    next
    edit "OFFICE"
        set allowaccess ping
    next
end
config system admin
    delete "netserv"
    edit "admin"
        set trusthost1 10.20.99.0 255.255.255.0
    next
end

# END OF SCRIPT. Go to the Checks tab of the review workbook.
```

## FW01\_Firewall\_Review\_2026-02.xlsx

[Open the file](output/FW01_Firewall_Review_2026-02.xlsx) · Excel workbook, 41 KB

**Sheet: Summary**

| FW01 firewall review, February 2026 |   |   |
|---|---|---|
| Fort &amp; Green Produce Co.  Review under NS-04 rev 3, section 3. FortiGate 60F, FortiOS 7.4.8. Based on the configuration backup of Sunday, February 8, 2026 and hit counts from November 10, 2025 to February 8, 2026. |   |   |
| Planned for the change window of Sunday, February 22, 2026, 2:00 to 5:00 a.m. Not in effect before then. |   |   |
| Result |   |   |
| Reviewed | 35 |   |
| Keep | 3 | 34, 43, 44 |
| Change | 19 | 14 get a tighter match, profiles or logging; 5 get a new name only (6, 12, 14, 33, 42). |
| Remove | 13 | 41, 40, 8, 16, 18, 21, 22, 23, 24, 30, 31, 36, 38 |
| New | 20 | 101 to 120 |
| From Feb 22 | 42 | policies, listed in order on the New policy set tab |
| NS-04 | What the review found | What changes on February 22 |
| 1.1, 1.8 | Policy 41, put in for the ERP cutover, allows everything between six VLANs and sits first. It took traffic from the policies below it, so seven of them show 0 hits although the services they are for are in daily use. | Removed. The registered traffic it carried is now allowed line by line, by 7 existing and 10 new policies. |
| 1.1, 1.7 | 13 other enabled accept policies use service ALL. 17 of the 35 policies do not log every session, and denied traffic is not logged. | No accept policy uses service ALL. Every policy logs all sessions. Denied traffic is logged. |
| 1.2 | Four services are open to any address on the Internet: remote desktop to ERP01, the camera recorder, the rack A controller page and AS2. Confirmed by the outside scan of February 3. | The first three are closed. AS2 stays, for the three EDI parties only. |
| 1.3 | Card terminals can reach any HTTPS site, and DC01. | Card terminals reach the card processor only. |
| 1.4 | REFRIG can reach the whole Internet. CCTV can reach any HTTPS site. | REFRIG has no Internet access. NVR01 reaches the CamView relay only. |
| 1.6 | No policy carries the antivirus, IPS, web or DNS filter profiles. | Profiles are on all five web policies, both DNS policies and the AS2 policy. |
| 1.8 | Two disabled policies, four old forwards, the Toledo tunnel with its routes, and objects for retired hosts are still on the box. | All deleted. See the Object changes tab. |
| 2.1 | FW01 can be managed from the Internet (HTTPS, SSH) and from the OFFICE VLAN (HTTP, HTTPS, SSH). | Managed from the MGMT VLAN only. All other interfaces answer ping only. |
| 2.2 | Login netserv (Downriver Netserv, contract ended 06/30/2025) still has full rights. netserv and admin have no trusted hosts. | netserv is deleted. admin is limited to 10.20.99.0/24. |
| 2.3 | VPN accounts jramos and camview-install have no token. Vendors share one policy that opens three VLANs. | jramos gets the spare token. camview-install is deleted. Each vendor has its own policy. |
| How the register was read |   |   |
| The notes on S-10 and S-23 (controllers and NVR01 use DC01 for time, NVR01 also for DNS) are treated as part of those lines. Temperature records need the clocks. |   |   |
| "Office PCs" in S-21 and S-24 is the whole OFFICE VLAN, which holds PCs only. "Warehouse PCs" in S-24 is DOCK-PC1 to DOCK-PC3 and RIPEN-PC. |   |   |
| S-12 and S-26 do not list DNS, so the two vendors connect by address: RACK-A 10.20.60.11, RACK-B 10.20.60.12, ERP01 10.20.20.15. |   |   |
| Source and destination detail was available for policies 41, 1, 2 and 3 only. The other policies were reviewed on configuration, hit counts and the register. |   |   |
| Five policies whose match is right are renamed because NS-04 3.4 asks for the purpose in the name. Under 3.3 that makes them changed, not kept. |   |   |
| Sign-off |   |   |
| Reviewed by |   | Date: |
| Approved by |   | Date: |

**Sheet: Policy review**

| Policy review: every policy on FW01, in today's order |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Decisions: keep, change or remove (NS-04 3.2 and 3.3). Hit counts are November 10, 2025 to February 8, 2026. "From" and "to" are interfaces. |   |   |   |   |   |   |   |   |   |   |
| Pos | ID | Name today | Allows today | Hits | Last used | Decision | What changes | Reason | Register line | Name from Feb 22 |
| 1 | 41 | TEMP-ERP-CUTOVER | OFFICE, WAREHOUSE, SERVERS, REFRIG, CCTV, MGMT to OFFICE, WAREHOUSE, SERVERS, REFRIG, CCTV, MGMT<br>all to all<br>ALL | 1701660 | 02/08/2026 05:54 | Remove | Deleted. | Temporary policy for the ERP cutover of 11/08/2025. Cutover support ended 12/05/2025 and the policy was never taken out. It allows everything between six VLANs. Its registered traffic moves to policies 10 to 15, 42, 101 to 106, 111 to 114. | None |   |
| 2 | 1 | OFFICE-to-Internet | OFFICE to wan1<br>all to all<br>ALL | 1036028 | 02/07/2026 14:59 | Change | Source OFFICE-NET. Web and Teams ports only. Web profiles on. Logs all. | Any port to anywhere, no profiles. S-15 lists tcp 80, tcp 443 and udp 3478-3481. | S-15 | OFFICE-to-Internet-Web-Teams |
| 3 | 2 | WAREHOUSE-to-Internet | WAREHOUSE to wan1<br>all to all<br>ALL | 96509 | 02/07/2026 12:48 | Change | Source DOCK-PC1 to 3 and RIPEN-PC. Web ports only. Web profiles on. Logs all. | Whole VLAN, any port. S-16 covers four PCs; scanners stay off the Internet. The time clock moves to new policy 107. | S-16 | DOCK-RIPEN-PCs-to-Internet-Web |
| 4 | 3 | SERVERS-to-Internet | SERVERS to wan1<br>all to all<br>ALL | 469247 | 02/08/2026 05:55 | Change | Source SERVERS-NET. Web ports only. Web profiles on. Logs all. | Any port to anywhere, no profiles. It also sat above 33, 34 and 43 and took their traffic. Mail, DNS and time move to new policies 108 to 110. | S-19 | SERVERS-to-Internet-Web-Updates |
| 5 | 40 | KH-Bank-Portal | OFFICE to wan1<br>KHOLLIS-PC to all<br>HTTPS | 0 | Never in period | Remove | Deleted. | Never used: policy 1 above it takes the same traffic. An uninspected web policy for one PC is not on the register. KHOLLIS-PC keeps web access through policy 1 (S-15). | None |   |
| 6 | 5 | GUEST-to-Internet | GUEST to wan1<br>GUEST-NET to all<br>ALL | 418822 | 02/07/2026 14:52 | Change | Web ports only. Guest profiles on. Logs all. | Any port, no profiles, no logging. DNS moves to new policy 116, to the public resolvers only. | S-20 | GUEST-to-Internet-Web |
| 7 | 44 | GUEST-Block-Internal | DENY. GUEST to OFFICE, SERVERS, WAREHOUSE, VOICE, POS, REFRIG, CCTV, MGMT<br>GUEST-NET to INTERNAL-NETS<br>ALL | 1163 | 02/07/2026 11:20 | Keep | Comment only. | Blocks guests from internal VLANs and is working. Match and logging meet NS-04 1.5 and 1.7. | S-20 | GUEST-Block-Internal |
| 8 | 6 | VOICE-to-Provider | VOICE to wan1<br>VOICE-NET to VOICE-PROVIDER<br>SIP-TLS, RTP-VOICE, HTTPS, DNS, NTP | 96411 | 02/08/2026 05:58 | Change | Name and comment only. | Source, destination and ports match the register line. Renamed to state the purpose. | S-14 | VOICE-to-Provider-Phones |
| 9 | 7 | POS-to-Internet | POS to wan1<br>POS-NET to all<br>HTTPS | 24870 | 02/07/2026 11:47 | Change | Source the three card terminals. Destination the card processor. | Allows HTTPS to any site. NS-04 1.3 allows the processor and nothing else. | S-13 | CARD-TERMS-to-Processor-Payments |
| 10 | 8 | POS-to-DC01 | POS to SERVERS<br>POS-NET to DC01<br>DNS, NTP | 0 | Never in period | Remove | Deleted. | Not used, and not hidden by policy 41, which does not include POS. Terminals call the processor by address. NS-04 1.3. | None |   |
| 11 | 10 | OFFICE-to-SERVERS | OFFICE to SERVERS<br>OFFICE-NET to all<br>ALL | 0 | Never in period | Change | Destination DC01. Service AD-SERVICES. Logs all. | 0 hits because policy 41 sits above it and took the traffic. Opened every server on every port. Now serves domain services; ERP, file shares and finance SQL are new policies 101 to 103. | S-01 | OFFICE-to-DC01-Domain |
| 12 | 11 | WAREHOUSE-to-ERP | WAREHOUSE to SERVERS<br>WAREHOUSE-NET to ERP-OLD<br>TELNET | 0 | Never in period | Change | Destination ERP01. Service tcp 8443. | 0 hits: it still points at ERP-OLD on telnet, retired 11/28/2025. Policy 41 above it carried the scanners to ERP01 on tcp 8443. | S-02 | WAREHOUSE-to-ERP01-Client |
| 13 | 12 | WAREHOUSE-to-DC01 | WAREHOUSE to SERVERS<br>WAREHOUSE-NET to DC01<br>AD-SERVICES | 0 | Never in period | Change | Name and comment only. | 0 hits because policy 41 sits above it and took the traffic. Matches the register line. Renamed to state the purpose. | S-01 | WAREHOUSE-to-DC01-Domain |
| 14 | 13 | ERP-to-Label-Printers | SERVERS to WAREHOUSE<br>ERP-OLD to LABEL-PRINTERS<br>PRINT-9100 | 0 | Never in period | Change | Source ERP01. | 0 hits: it still has ERP-OLD as the source, retired 11/28/2025. Policy 41 above it carried the labels from ERP01. | S-05 | ERP01-to-Printers-Labels |
| 15 | 14 | TEMP01-to-REFRIG | SERVERS to REFRIG<br>TEMP01 to REFRIG-CONTROLLERS<br>MODBUS-TCP, HTTPS | 0 | Never in period | Change | Name and comment only. | 0 hits because policy 41 sits above it and took the traffic. Matches the register line. Renamed to state the purpose. | S-10 | TEMP01-to-REFRIG-Temp-Logging |
| 16 | 15 | OFFICE-to-NVR | OFFICE to CCTV<br>OFFICE-NET to NVR01<br>HTTPS, NVR-8000 | 0 | Never in period | Change | Source HKING-PC, JRAMOS-PC and HREED-PC. Logs all. | 0 hits because policy 41 sits above it and took the traffic. Opened the recorder to the whole OFFICE VLAN. S-22 names three PCs. | S-22 | CAMERA-PCS-to-NVR01-Viewing |
| 17 | 16 | OFFICE-to-MGMT | OFFICE to MGMT<br>OFFICE-NET to all<br>ALL | 0 | Never in period | Remove | Deleted. | Opens the MGMT VLAN to all of OFFICE. No OFFICE to MGMT traffic in the period, through this policy or policy 41. IT works from ADMIN-WS. | None |   |
| 18 | 18 | SERVERS-to-OFFICE | SERVERS to OFFICE<br>all to all<br>ALL | 0 | Never in period | Remove | Deleted. | Opens OFFICE to every server on every port, unlogged. No SERVERS to OFFICE traffic in the period, through this policy or policy 41. | None |   |
| 19 | 42 | ADMIN-WS-to-SERVERS | MGMT to SERVERS<br>ADMIN-WS to SERVERS-NET<br>RDP, SSH, HTTPS | 0 | Never in period | Change | Name and comment only. | 0 hits because policy 41 sits above it and took the traffic. Matches the server part of S-24. Renamed to state the purpose. PC support is new policy 114. | S-24 | ADMIN-WS-to-SERVERS-Admin |
| 20 | 20 | In-EDI-AS2 | wan1 to SERVERS<br>all to VIP-EDI01-AS2<br>AS2-4080 | 13944 | 02/08/2026 05:41 | Change | Source the three EDI parties. IPS profile on. | Open to any address. All three parties send from fixed addresses. NS-04 1.2 and 1.6. | S-07 | EDI-Partners-to-EDI01-AS2 |
| 21 | 21 | In-ERP-RDP | wan1 to SERVERS<br>all to VIP-ERP01-RDP<br>RDP | 88216 | 02/08/2026 06:02 | Remove | Deleted, with forward VIP-ERP01-RDP. | Remote desktop to ERP01, open to any address. S-28 closed 12/05/2025. Still being hit on 02/08/2026; hit counts do not show by whom. OrchardSoft support is on VPN (S-26). | None (S-28 closed) |   |
| 22 | 22 | In-NVR | wan1 to CCTV<br>all to VIP-NVR01<br>NVR-8000 | 15307 | 02/08/2026 05:57 | Remove | Deleted, with forward VIP-NVR01. | Camera recorder open to any address. S-29 closed 09/30/2025, replaced by the CamView relay (S-23). Still being hit on 02/08/2026. | None (S-29 closed) |   |
| 23 | 23 | In-FTP | DISABLED. wan1 to SERVERS<br>all to VIP-FTP01<br>FTP | 0 | Never in period | Remove | Deleted, with forward VIP-FTP01. | Disabled since 06/13/2025. FTP01 is retired. NS-04 1.8. | None (S-30 closed) |   |
| 24 | 24 | In-RACK-A | wan1 to REFRIG<br>all to VIP-RACK-A<br>HTTPS | 9128 | 02/08/2026 04:36 | Remove | Deleted, with forward VIP-RACK-A. | Rack controller page open to any address. Great Lakes Reefer Controls has used the VPN since 09/15/2025 (S-12). Still being hit on 02/08/2026. | None |   |
| 25 | 26 | VPN-Staff | RA-VPN to SERVERS, OFFICE<br>all to all<br>ALL<br>Group VPN-Staff | 2216 | 02/07/2026 21:15 | Change | Source the VPN address pool. Destination ERP01 on tcp 8443. | Opened all of SERVERS and OFFICE on every port. S-21 lists four destinations with different ports, so the other three are new policies 117 to 119. | S-21 | VPN-Staff-to-ERP01-Client |
| 26 | 27 | VPN-Vendors | RA-VPN to SERVERS, REFRIG, CCTV<br>all to all<br>ALL<br>Group VPN-Vendors | 64 | 01/29/2026 10:08 | Change | Group VPN-GLRC. Destination RACK-A and RACK-B on tcp 443. | One policy opened three VLANs on every port to all vendors. Each vendor now has its own group and policy. OrchardSoft is new policy 120. | S-12 | VPN-GLRC-to-Racks-Web-Pages |
| 27 | 30 | to-Toledo | OFFICE, SERVERS to TOLEDO<br>all to TOLEDO-LAN<br>ALL | 0 | Never in period | Remove | Deleted, with the tunnel and routes. | Toledo closed 10/31/2025. No hits. | None (S-27 closed) |   |
| 28 | 31 | from-Toledo | TOLEDO to OFFICE, SERVERS<br>TOLEDO-LAN to all<br>ALL | 0 | Never in period | Remove | Deleted, with the tunnel and routes. | Toledo closed 10/31/2025. No hits. | None (S-27 closed) |   |
| 29 | 33 | EDI01-to-Partners | SERVERS to wan1<br>EDI01 to EDI-PARTNERS<br>HTTPS, AS2-4080 | 0 | Never in period | Change | Name and comment only. Now above policy 3. | 0 hits because policy 3 sits above it and took the traffic. Matches the register line. Renamed to state the purpose. | S-08 | EDI01-to-Partners-AS2 |
| 30 | 34 | EDI01-to-Growers-SFTP | SERVERS to wan1<br>EDI01 to GROWERS-COOP<br>SSH | 0 | Never in period | Keep | Comment only. Now above policy 3. | Seasonal, May 1 to October 31. 0 hits is expected in winter. Matches the register line. | S-09 | EDI01-to-Growers-SFTP |
| 31 | 43 | BKP01-to-Cloud-Backup | SERVERS to wan1<br>BKP01 to CLOUD-BACKUP<br>HTTPS | 0 | Never in period | Keep | Comment only. Now above policy 3. | 0 hits because policy 3 sits above it and took the traffic. Matches the register line. | S-18 | BKP01-to-Cloud-Backup |
| 32 | 35 | CCTV-to-Internet | CCTV to wan1<br>all to all<br>HTTPS | 26518 | 02/08/2026 06:07 | Change | Source NVR01. Destination the CamView relay. Logs all. | Whole VLAN to any HTTPS site. S-23 allows the recorder to the relay service only. | S-23 | NVR01-to-CamView-Relay |
| 33 | 36 | REFRIG-to-Internet | REFRIG to wan1<br>all to all<br>ALL | 4 | 11/19/2025 09:31 | Remove | Deleted. | Whole VLAN to anywhere on any port. No register line gives REFRIG Internet access. 4 hits, all on 11/19/2025. NS-04 1.4. | None |   |
| 34 | 37 | MGMT-to-Internet | MGMT to wan1<br>all to all<br>ALL | 151230 | 02/08/2026 06:08 | Change | Source the four access points. Destination the access point cloud on tcp 443. Logs all. | Whole VLAN to anywhere on any port. ADMIN-WS web access is new policy 115 (S-15). | S-25 | APs-to-WiFi-Cloud-Management |
| 35 | 38 | TEST-AS | DISABLED. any to any<br>all to all<br>ALL | 0 | Never in period | Remove | Deleted. | Disabled test policy, any to any, from 3/2025. NS-04 1.8. | None |   |

**Sheet: Access review**

| Administrators, interface access and VPN accounts |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| NS-04 3.2. Planned for the change window of Sunday, February 22, 2026, 2:00 to 5:00 a.m. Not in effect before then. |   |   |   |   |   |   |
| Administrator accounts (NS-04 2.2) |   |   |   |   |   |   |
| Account | Who | Rights | Trusted hosts and token today | Decision | From Feb 22 | Reason |
| admin | Built-in account | super\_admin | No trusted hosts. No token. | Change | Trusted host 10.20.99.0/24 | NS-04 2.2. Could log in from any address FW01 answers on, the Internet included. |
| asantiago | Abebe Santiago | super\_admin | 10.20.99.0/24. FortiToken FTKMOB5A11C36E84. | Keep | No change | Meets NS-04 2.2. |
| netserv | Downriver Netserv | super\_admin | No trusted hosts. No token. | Remove | Deleted | Contract ended 06/30/2025 (S-31 closed). NS-04 2.2. |
| Interface access (NS-04 2.1) |   |   |   |   |   |   |
| Interface | What it is | Address | Answers today | Decision | From Feb 22 | Reason |
| wan1 | Internet, fiber | 203.0.113.34/29 | ping, https, ssh | Change | ping | NS-04 2.1. HTTPS and SSH login were open to the Internet. The February 3 scan shows both. |
| wan2 | Second WAN port, shut down | None | nothing | Keep | No change | Meets NS-04 2.1. |
| internal | Trunk to SW01 | None | nothing | Keep | No change | Meets NS-04 2.1. |
| OFFICE | VLAN 10 | 10.20.10.1/24 | ping, https, ssh, http | Change | ping | NS-04 2.1. Management is from the MGMT VLAN only. |
| SERVERS | VLAN 20 | 10.20.20.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| WAREHOUSE | VLAN 30 | 10.20.30.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| VOICE | VLAN 40 | 10.20.40.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| POS | VLAN 50 | 10.20.50.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| REFRIG | VLAN 60 | 10.20.60.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| CCTV | VLAN 70 | 10.20.70.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| GUEST | VLAN 80 | 10.20.80.1/24 | ping | Keep | No change | Meets NS-04 2.1. |
| MGMT | VLAN 99 | 10.20.99.1/24 | ping, https, ssh | Keep | No change | The one management interface under NS-04 2.1. |
| RA-VPN | Remote access VPN | None | nothing | Keep | No change | Meets NS-04 2.1. |
| TOLEDO | Tunnel to Toledo | None | nothing | Remove | Deleted | Goes with the tunnel. Site closed 10/31/2025 (S-27 closed). |
| Once every administrator has trusted hosts, FortiOS also limits ping to FW01's own addresses to those hosts. After February 22, expect ping to FW01 to be answered from the MGMT VLAN only. |   |   |   |   |   |   |
| VPN accounts (NS-04 2.3) |   |   |   |   |   |   |
| Account | Person or company | Group today | Token today | Decision | From Feb 22 | Reason |
| hking | Helen King | VPN-Staff | FTKMOB5A11C2F4B8 | Keep | No change | Active on the register, own account, has a token. |
| khollis | Kelly Hollis | VPN-Staff | FTKMOB5A11C30A6D | Keep | No change | Active on the register, own account, has a token. |
| mharvey | Monique Harvey | VPN-Staff | FTKMOB5A11C31E92 | Keep | No change | Active on the register, own account, has a token. |
| jramos | Jose Ramos | VPN-Staff | None | Change | FortiToken FTKMOB5A11C35D1B | Active account set up 12/18/2025 without a token. Gets the spare one. Jose activates it on his phone before his next VPN login. |
| hreed | Hector Reed | VPN-Staff | FTKMOB5A11C3273F | Keep | No change | Active on the register, own account, has a token. |
| asantiago | Abebe Santiago | VPN-Staff | FTKMOB5A11C2E071 | Keep | No change | Active on the register, own account, has a token. |
| glrc-tech1 | Great Lakes Reefer Controls | VPN-Vendors | FTKMOB5A11C33B50 | Change | Group VPN-GLRC | Account and token stay. Own group, so policy 27 opens only RACK-A and RACK-B (S-12). |
| orchardsoft-sup | OrchardSoft | VPN-Vendors | FTKMOB5A11C340C6 | Change | Group VPN-OrchardSoft | Account and token stay. Own group, so policy 120 opens only ERP01 (S-26). |
| camview-install | Camera installer | VPN-Vendors | None | Remove | Deleted | Install finished. Register shows the account closed 10/10/2025. It had no token. |
| VPN groups |   |   |   |   |   |   |
| Group | Used by | Members today |   | Decision | From Feb 22 | Reason |
| VPN-Staff | Policies 26, 117, 118, 119 | hking, khollis, mharvey, jramos, hreed, asantiago |   | Keep | No change | All six are active on the register. |
| VPN-Vendors | Policy 27 today | glrc-tech1, orchardsoft-sup, camview-install |   | Remove | Deleted | One shared group gives every vendor the same access. NS-04 2.3. The register's VPN accounts tab still names this group and needs the two new names. |
| VPN-GLRC | Policy 27 |   |   | New | glrc-tech1 | S-12. |
| VPN-OrchardSoft | Policy 120 |   |   | New | orchardsoft-sup | S-26. |

**Sheet: New policy set**

| FW01 policy set from February 22, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fort &amp; Green Produce Co., FortiGate 60F. 42 policies, read top to bottom; the first match applies. Planned for the change window of Sunday, February 22, 2026, 2:00 to 5:00 a.m. Not in effect before then. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All policies are enabled, run at all times and log all sessions. NAT "Yes" means the source is translated to FW01's WAN address, 203.0.113.34. Anything not matched is denied and logged. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pos | ID | Name | From | Source | To | Destination | Service and ports | Action | Security profiles | NAT | Status | Register line | Comment on FW01 |
| 1 | 10 | OFFICE-to-DC01-Domain | OFFICE | OFFICE-NET 10.20.10.0/24 | SERVERS | DC01 10.20.20.10 | AD-SERVICES<br>DNS tcp 53, udp 53<br>DHCP udp 67-68<br>KERBEROS tcp 88, 464, udp 88, 464<br>NTP udp 123<br>DCE-RPC tcp 135<br>LDAP tcp 389, udp 389<br>LDAPS tcp 636<br>SMB tcp 445<br>GC-3268 tcp 3268-3269<br>RPC-DYNAMIC tcp 49152-65535 | Accept | None | No | Changed | S-01 | S-01 A Santiago 2026-02 |
| 2 | 101 | OFFICE-to-ERP01-Client | OFFICE | OFFICE-NET 10.20.10.0/24 | SERVERS | ERP01 10.20.20.15 | ERP-8443 tcp 8443 | Accept | None | No | New | S-02 | S-02 M Harvey 2026-02 |
| 3 | 102 | OFFICE-to-FILE01-Shares | OFFICE | OFFICE-NET 10.20.10.0/24 | SERVERS | FILE01 10.20.20.20 | SMB tcp 445 | Accept | None | No | New | S-03 | S-03 T Ferguson 2026-02 |
| 4 | 103 | FINANCE-to-ERP01-SQL-Reports | OFFICE | FINANCE-PCS<br>KHOLLIS-PC 10.20.10.31<br>AP-PC 10.20.10.32 | SERVERS | ERP01 10.20.20.15 | SQL-1433 tcp 1433 | Accept | None | No | New | S-04 | S-04 K Hollis 2026-02 |
| 5 | 104 | HREED-PC-to-REFRIG-Web-Pages | OFFICE | HREED-PC 10.20.10.36 | REFRIG | REFRIG-CONTROLLERS<br>RACK-A 10.20.60.11<br>RACK-B 10.20.60.12<br>RIPENING-CTRL 10.20.60.21 to 10.20.60.26 | HTTPS tcp 443 | Accept | None | No | New | S-06 | S-06 H Reed 2026-02 |
| 6 | 15 | CAMERA-PCS-to-NVR01-Viewing | OFFICE | CAMERA-PCS<br>HKING-PC 10.20.10.21<br>JRAMOS-PC 10.20.10.35<br>HREED-PC 10.20.10.36 | CCTV | NVR01 10.20.70.10 | HTTPS tcp 443<br>NVR-8000 tcp 8000 | Accept | None | No | Changed | S-22 | S-22 H Reed 2026-02 |
| 7 | 1 | OFFICE-to-Internet-Web-Teams | OFFICE | OFFICE-NET 10.20.10.0/24 | wan1 | Internet (all) | HTTP tcp 80<br>HTTPS tcp 443<br>TEAMS-MEDIA udp 3478-3481 | Accept | SSL: certificate-inspection<br>Antivirus: default<br>IPS: default<br>Web filter: FGP-Web | Yes | Changed | S-15 | S-15 T Ferguson 2026-02 |
| 8 | 12 | WAREHOUSE-to-DC01-Domain | WAREHOUSE | WAREHOUSE-NET 10.20.30.0/24 | SERVERS | DC01 10.20.20.10 | AD-SERVICES<br>DNS tcp 53, udp 53<br>DHCP udp 67-68<br>KERBEROS tcp 88, 464, udp 88, 464<br>NTP udp 123<br>DCE-RPC tcp 135<br>LDAP tcp 389, udp 389<br>LDAPS tcp 636<br>SMB tcp 445<br>GC-3268 tcp 3268-3269<br>RPC-DYNAMIC tcp 49152-65535 | Accept | None | No | Changed | S-01 | S-01 A Santiago 2026-02 |
| 9 | 11 | WAREHOUSE-to-ERP01-Client | WAREHOUSE | WAREHOUSE-NET 10.20.30.0/24 | SERVERS | ERP01 10.20.20.15 | ERP-8443 tcp 8443 | Accept | None | No | Changed | S-02 | S-02 M Harvey 2026-02 |
| 10 | 105 | DOCK-PCS-to-FILE01-BOL-Scans | WAREHOUSE | DOCK-PCS<br>DOCK-PC1 10.20.30.11<br>DOCK-PC2 10.20.30.12<br>DOCK-PC3 10.20.30.13 | SERVERS | FILE01 10.20.20.20 | SMB tcp 445 | Accept | None | No | New | S-03 | S-03 T Ferguson 2026-02 |
| 11 | 106 | RIPEN-PC-to-Ripening-Web-Pages | WAREHOUSE | RIPEN-PC 10.20.30.14 | REFRIG | RIPENING-CTRL 10.20.60.21 to 10.20.60.26 | HTTPS tcp 443 | Accept | None | No | New | S-06 | S-06 H Reed 2026-02 |
| 12 | 107 | TIMECLOCK-to-Payroll-Punches | WAREHOUSE | TIMECLOCK 10.20.30.15 | wan1 | PAYROLL-CLOUD 198.51.100.96/28 | HTTPS tcp 443 | Accept | None | Yes | New | S-17 | S-17 K Hollis 2026-02 |
| 13 | 2 | DOCK-RIPEN-PCs-to-Internet-Web | WAREHOUSE | DOCK-PCS<br>DOCK-PC1 10.20.30.11<br>DOCK-PC2 10.20.30.12<br>DOCK-PC3 10.20.30.13<br>RIPEN-PC 10.20.30.14 | wan1 | Internet (all) | HTTP tcp 80<br>HTTPS tcp 443 | Accept | SSL: certificate-inspection<br>Antivirus: default<br>IPS: default<br>Web filter: FGP-Web | Yes | Changed | S-16 | S-16 J Ramos 2026-02 |
| 14 | 13 | ERP01-to-Printers-Labels | SERVERS | ERP01 10.20.20.15 | WAREHOUSE | LABEL-PRINTERS 10.20.30.21 to 10.20.30.26 | PRINT-9100 tcp 9100 | Accept | None | No | Changed | S-05 | S-05 J Ramos 2026-02 |
| 15 | 14 | TEMP01-to-REFRIG-Temp-Logging | SERVERS | TEMP01 10.20.20.35 | REFRIG | REFRIG-CONTROLLERS<br>RACK-A 10.20.60.11<br>RACK-B 10.20.60.12<br>RIPENING-CTRL 10.20.60.21 to 10.20.60.26 | MODBUS-TCP tcp 502<br>HTTPS tcp 443 | Accept | None | No | Changed | S-10 | S-10 J Cunningham 2026-02 |
| 16 | 33 | EDI01-to-Partners-AS2 | SERVERS | EDI01 10.20.20.25 | wan1 | EDI-PARTNERS<br>EDI-TRADEBRIDGE 192.0.2.16/29<br>EDI-LAKESHORE 192.0.2.40<br>EDI-MERIDIAN 198.51.100.21 | HTTPS tcp 443<br>AS2-4080 tcp 4080 | Accept | None | Yes | Changed | S-08 | S-08 M Harvey 2026-02 |
| 17 | 34 | EDI01-to-Growers-SFTP | SERVERS | EDI01 10.20.20.25 | wan1 | GROWERS-COOP 198.51.100.200 | SSH tcp 22 | Accept | None | Yes | Kept | S-09 | S-09 M Harvey 2026-02 |
| 18 | 43 | BKP01-to-Cloud-Backup | SERVERS | BKP01 10.20.20.40 | wan1 | CLOUD-BACKUP 192.0.2.64/27 | HTTPS tcp 443 | Accept | None | Yes | Kept | S-18 | S-18 A Santiago 2026-02 |
| 19 | 108 | TEMP01-ERP01-to-O365-Mail | SERVERS | TEMP01 10.20.20.35<br>ERP01 10.20.20.15 | wan1 | O365-SMTP smtp.office365.com | SMTP-587 tcp 587 | Accept | None | Yes | New | S-11 | S-11 J Cunningham 2026-02 |
| 20 | 109 | DC01-to-Resolvers-DNS | SERVERS | DC01 10.20.20.10 | wan1 | DNS-QUAD9<br>DNS-QUAD9-1 9.9.9.9<br>DNS-QUAD9-2 149.112.112.112 | DNS tcp 53, udp 53 | Accept | DNS filter: default | Yes | New | S-19 | S-19 A Santiago 2026-02 |
| 21 | 110 | DC01-to-Internet-Time | SERVERS | DC01 10.20.20.10 | wan1 | Internet (all) | NTP udp 123 | Accept | None | Yes | New | S-19 | S-19 A Santiago 2026-02 |
| 22 | 3 | SERVERS-to-Internet-Web-Updates | SERVERS | SERVERS-NET 10.20.20.0/24 | wan1 | Internet (all) | HTTP tcp 80<br>HTTPS tcp 443 | Accept | SSL: certificate-inspection<br>Antivirus: default<br>IPS: default<br>Web filter: FGP-Web | Yes | Changed | S-19 | S-19 A Santiago 2026-02 |
| 23 | 111 | REFRIG-to-DC01-Time | REFRIG | REFRIG-CONTROLLERS<br>RACK-A 10.20.60.11<br>RACK-B 10.20.60.12<br>RIPENING-CTRL 10.20.60.21 to 10.20.60.26 | SERVERS | DC01 10.20.20.10 | NTP udp 123 | Accept | None | No | New | S-10 | S-10 J Cunningham 2026-02 |
| 24 | 112 | NVR01-to-DC01-DNS-Time | CCTV | NVR01 10.20.70.10 | SERVERS | DC01 10.20.20.10 | DNS tcp 53, udp 53<br>NTP udp 123 | Accept | None | No | New | S-23 | S-23 H Reed 2026-02 |
| 25 | 35 | NVR01-to-CamView-Relay | CCTV | NVR01 10.20.70.10 | wan1 | CAMERA-CLOUD 198.51.100.144/28 | HTTPS tcp 443 | Accept | None | Yes | Changed | S-23 | S-23 H Reed 2026-02 |
| 26 | 7 | CARD-TERMS-to-Processor-Payments | POS | CARD-TERMINALS<br>CARD-TERM-1 10.20.50.11<br>CARD-TERM-2 10.20.50.12<br>CARD-TERM-3 10.20.50.13 | wan1 | CARD-PROCESSOR 198.51.100.64/28 | HTTPS tcp 443 | Accept | None | Yes | Changed | S-13 | S-13 K Hollis 2026-02 |
| 27 | 6 | VOICE-to-Provider-Phones | VOICE | VOICE-NET 10.20.40.0/24 | wan1 | VOICE-PROVIDER 192.0.2.128/26 | SIP-TLS tcp 5061<br>RTP-VOICE udp 16384-32767<br>HTTPS tcp 443<br>DNS tcp 53, udp 53<br>NTP udp 123 | Accept | None | Yes | Changed | S-14 | S-14 T Ferguson 2026-02 |
| 28 | 113 | MGMT-to-DC01-Domain | MGMT | MGMT-NET 10.20.99.0/24 | SERVERS | DC01 10.20.20.10 | AD-SERVICES<br>DNS tcp 53, udp 53<br>DHCP udp 67-68<br>KERBEROS tcp 88, 464, udp 88, 464<br>NTP udp 123<br>DCE-RPC tcp 135<br>LDAP tcp 389, udp 389<br>LDAPS tcp 636<br>SMB tcp 445<br>GC-3268 tcp 3268-3269<br>RPC-DYNAMIC tcp 49152-65535 | Accept | None | No | New | S-01 | S-01 A Santiago 2026-02 |
| 29 | 42 | ADMIN-WS-to-SERVERS-Admin | MGMT | ADMIN-WS 10.20.99.50 | SERVERS | SERVERS-NET 10.20.20.0/24 | RDP tcp 3389<br>SSH tcp 22<br>HTTPS tcp 443 | Accept | None | No | Changed | S-24 | S-24 A Santiago 2026-02 |
| 30 | 114 | ADMIN-WS-to-PCs-RDP-Support | MGMT | ADMIN-WS 10.20.99.50 | OFFICE<br>WAREHOUSE | OFFICE-NET 10.20.10.0/24<br>DOCK-PCS<br>DOCK-PC1 10.20.30.11<br>DOCK-PC2 10.20.30.12<br>DOCK-PC3 10.20.30.13<br>RIPEN-PC 10.20.30.14 | RDP tcp 3389 | Accept | None | No | New | S-24 | S-24 A Santiago 2026-02 |
| 31 | 115 | ADMIN-WS-to-Internet-Web-Teams | MGMT | ADMIN-WS 10.20.99.50 | wan1 | Internet (all) | HTTP tcp 80<br>HTTPS tcp 443<br>TEAMS-MEDIA udp 3478-3481 | Accept | SSL: certificate-inspection<br>Antivirus: default<br>IPS: default<br>Web filter: FGP-Web | Yes | New | S-15 | S-15 T Ferguson 2026-02 |
| 32 | 37 | APs-to-WiFi-Cloud-Management | MGMT | ACCESS-POINTS<br>AP-01 10.20.99.11<br>AP-02 10.20.99.12<br>AP-03 10.20.99.13<br>AP-04 10.20.99.14 | wan1 | WIFI-CLOUD 198.51.100.224/28 | HTTPS tcp 443 | Accept | None | Yes | Changed | S-25 | S-25 A Santiago 2026-02 |
| 33 | 116 | GUEST-to-Resolvers-DNS | GUEST | GUEST-NET 10.20.80.0/24 | wan1 | DNS-QUAD9<br>DNS-QUAD9-1 9.9.9.9<br>DNS-QUAD9-2 149.112.112.112 | DNS tcp 53, udp 53 | Accept | DNS filter: default | Yes | New | S-20 | S-20 T Ferguson 2026-02 |
| 34 | 5 | GUEST-to-Internet-Web | GUEST | GUEST-NET 10.20.80.0/24 | wan1 | Internet (all) | HTTP tcp 80<br>HTTPS tcp 443 | Accept | SSL: certificate-inspection<br>Antivirus: default<br>IPS: default<br>Web filter: FGP-Guest | Yes | Changed | S-20 | S-20 T Ferguson 2026-02 |
| 35 | 44 | GUEST-Block-Internal | GUEST | GUEST-NET 10.20.80.0/24 | OFFICE<br>SERVERS<br>WAREHOUSE<br>VOICE<br>POS<br>REFRIG<br>CCTV<br>MGMT | INTERNAL-NETS<br>OFFICE-NET 10.20.10.0/24<br>SERVERS-NET 10.20.20.0/24<br>WAREHOUSE-NET 10.20.30.0/24<br>VOICE-NET 10.20.40.0/24<br>POS-NET 10.20.50.0/24<br>REFRIG-NET 10.20.60.0/24<br>CCTV-NET 10.20.70.0/24<br>MGMT-NET 10.20.99.0/24 | ALL (any port) | Deny | None | No | Kept | S-20 | S-20 T Ferguson 2026-02 |
| 36 | 20 | EDI-Partners-to-EDI01-AS2 | wan1 | EDI-PARTNERS<br>EDI-TRADEBRIDGE 192.0.2.16/29<br>EDI-LAKESHORE 192.0.2.40<br>EDI-MERIDIAN 198.51.100.21 | SERVERS | EDI01 through forward VIP-EDI01-AS2<br>203.0.113.35 tcp 4080 to 10.20.20.25 tcp 4080 | AS2-4080 tcp 4080 | Accept | IPS: protect\_http\_server | No | Changed | S-07 | S-07 M Harvey 2026-02 |
| 37 | 26 | VPN-Staff-to-ERP01-Client | RA-VPN | VPN group VPN-Staff<br>hking, khollis, mharvey, jramos, hreed, asantiago<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | SERVERS | ERP01 10.20.20.15 | ERP-8443 tcp 8443 | Accept | None | No | Changed | S-21 | S-21 A Santiago 2026-02 |
| 38 | 117 | VPN-Staff-to-FILE01-Shares | RA-VPN | VPN group VPN-Staff<br>hking, khollis, mharvey, jramos, hreed, asantiago<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | SERVERS | FILE01 10.20.20.20 | SMB tcp 445 | Accept | None | No | New | S-21 | S-21 A Santiago 2026-02 |
| 39 | 118 | VPN-Staff-to-DC01-DNS | RA-VPN | VPN group VPN-Staff<br>hking, khollis, mharvey, jramos, hreed, asantiago<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | SERVERS | DC01 10.20.20.10 | DNS tcp 53, udp 53 | Accept | None | No | New | S-21 | S-21 A Santiago 2026-02 |
| 40 | 119 | VPN-Staff-to-OFFICE-RDP | RA-VPN | VPN group VPN-Staff<br>hking, khollis, mharvey, jramos, hreed, asantiago<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | OFFICE | OFFICE-NET 10.20.10.0/24 | RDP tcp 3389 | Accept | None | No | New | S-21 | S-21 A Santiago 2026-02 |
| 41 | 27 | VPN-GLRC-to-Racks-Web-Pages | RA-VPN | VPN group VPN-GLRC<br>glrc-tech1<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | REFRIG | RACK-A 10.20.60.11<br>RACK-B 10.20.60.12 | HTTPS tcp 443 | Accept | None | No | Changed | S-12 | S-12 H Reed 2026-02 |
| 42 | 120 | VPN-OrchardSoft-to-ERP01-Support | RA-VPN | VPN group VPN-OrchardSoft<br>orchardsoft-sup<br>RA-VPN-POOL 10.20.200.10 to 10.20.200.60 | SERVERS | ERP01 10.20.20.15 | RDP tcp 3389<br>ERP-8443 tcp 8443 | Accept | None | No | New | S-26 | S-26 M Harvey 2026-02 |
| 43 |   | Implicit deny | any | all | any | all | Any | Deny | None | No | Built in |   | Logged from Feb 22 |

**Sheet: Not in the register**

| Traffic that is not in the register |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| November 10, 2025 to February 8, 2026. None of it is in the new set; it stops on February 22 unless a register line is added first. |   |   |   |   |   |   |   |   |   |   |
| A. To chase before February 22 |   |   |   |   |   |   |   |   |   |   |
| Machine | Address | VLAN | Machine owner | Going to | Port | Sessions | MB | Last seen | What the register says | Question for the owner |
| AP-PC | 10.20.10.32 | OFFICE | Kelly Hollis | Internet | tcp 5938 | 13 | 12 | 01/14/2026 | S-15 allows web and Teams only. tcp 5938 is the TeamViewer port. | Who connects to this PC, and for what? TeamViewer can also run over tcp 443, so the firewall alone will not stop it. If it is not approved, take it off the PC. |
| JCUNNINGHAM-PC | 10.20.10.24 | OFFICE | Julia Cunningham | LBL-PRT-02 10.20.30.22<br>(owner Jose Ramos) | tcp 9100 | 253 | 3.2 | 02/06/2026 | S-05 allows printing to this printer from ERP01 only. | What is printed here, and can it print from ERP01 or an office printer? In regular use, so it will be missed. |
| NVR01 | 10.20.70.10 | CCTV | Hector Reed | FILE01 10.20.20.20<br>(owner Tiffany Ferguson) | tcp 445 | 10 | 60 | 12/12/2025 | S-23 gives NVR01 the relay, and DNS and time from DC01. No file share. | Was this a one-time footage export, or does the recorder need to save to FILE01? |
| DOCK-PC2 | 10.20.30.12 | WAREHOUSE | Jose Ramos | RACK-A 10.20.60.11<br>(owner Hector Reed) | tcp 443 | 8 | 0.4 | 01/17/2026 | S-06 gives RACK-A to HREED-PC only, and RIPEN-PC the ripening rooms. | Who on the dock opens the rack A page, and why? |
| SCAN-01 | 10.20.30.50 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 477 | 5.3 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | What do the scanners call? Confirm the ERP app works without it. |
| SCAN-02 | 10.20.30.51 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 381 | 3.9 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-03 | 10.20.30.52 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 445 | 4.6 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-04 | 10.20.30.53 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 381 | 3.5 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-05 | 10.20.30.54 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 336 | 3.6 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-06 | 10.20.30.55 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 408 | 3.9 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-07 | 10.20.30.56 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 473 | 5.3 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-08 | 10.20.30.57 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 486 | 5.4 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-09 | 10.20.30.58 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 449 | 4.9 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-10 | 10.20.30.59 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 386 | 4.3 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-11 | 10.20.30.60 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 338 | 2.9 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-12 | 10.20.30.61 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 355 | 3.6 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-13 | 10.20.30.62 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 405 | 3.3 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-14 | 10.20.30.63 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 381 | 4.5 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-15 | 10.20.30.64 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 364 | 3.9 | 02/06/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| SCAN-16 | 10.20.30.65 | WAREHOUSE | Jose Ramos | Internet | tcp 443 | 459 | 5.4 | 02/07/2026 | S-16: scanners stay off the Internet; updates go on by cradle. | Same as SCAN-01. |
| B. Still being hit, but the data does not name the machine |   |   |   |   |   |   |   |   |   |   |
| Policy | Where | Interface | Owner to ask | Going to | Port | Hits | MB | Last used | What the register says | Question for the owner |
| 21 In-ERP-RDP | Not in data | wan1 | Monique Harvey | ERP01 from the Internet | tcp 3389 | 88216 | 381 | 02/08/2026 | S-28 closed 12/05/2025. OrchardSoft support is on VPN (S-26). | Is OrchardSoft still using this way in? If not, these are strangers trying the login. Abebe to check the ERP01 sign-in log. |
| 22 In-NVR | Not in data | wan1 | Hector Reed | NVR01 from the Internet | tcp 8000 | 15307 | 43 | 02/08/2026 | S-29 closed 09/30/2025. Replaced by the relay (S-23). | Is every phone with the camera app set to the relay? Any that is not stops working. |
| 24 In-RACK-A | Not in data | wan1 | Hector Reed | RACK-A from the Internet | tcp 8081 | 9128 | 62 | 02/08/2026 | S-12: Great Lakes Reefer Controls no longer uses the 8081 forward. | Does GLRC confirm that nothing of theirs still calls the forward? |
| 36 REFRIG-to-Internet | Not in data | REFRIG | Hector Reed | Internet from REFRIG | not recorded | 4 | 0.022 | 11/19/2025 | No line gives REFRIG Internet access. | What ran on 11/19/2025, 9:29 to 9:31 a.m.? A one-time firmware download? |
| C. Not in the register, nothing to chase |   |   |   |   |   |   |   |   |   |   |
| Machine | Address | VLAN | Machine owner | Going to | Port | Sessions | MB | Last seen | What the register says | Why no action |
| MHARVEY-PC | 10.20.10.41 | OFFICE | Monique Harvey | ERP-OLD 10.20.20.12<br>(owner Abebe Santiago) | tcp 23 | 32 | 0.7 | 11/26/2025 | Telnet went away with ERP-OLD (S-02). | Stopped before ERP-OLD was retired on 11/28/2025. |
| SALES-PC3 | 10.20.10.44 | OFFICE | Monique Harvey | ERP-OLD 10.20.20.12<br>(owner Abebe Santiago) | tcp 23 | 19 | 0.5 | 11/25/2025 | Telnet went away with ERP-OLD (S-02). | Stopped before ERP-OLD was retired on 11/28/2025. |
| HKING-PC | 10.20.10.21 | OFFICE | Helen King | Internet | udp 443 | 11119 | 1148 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| TFERGUSON-PC | 10.20.10.22 | OFFICE | Tiffany Ferguson | Internet | udp 443 | 12154 | 1070 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| FRONTDESK-PC | 10.20.10.23 | OFFICE | Tiffany Ferguson | Internet | udp 443 | 12064 | 1359 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| JCUNNINGHAM-PC | 10.20.10.24 | OFFICE | Julia Cunningham | Internet | udp 443 | 10611 | 1062 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| KHOLLIS-PC | 10.20.10.31 | OFFICE | Kelly Hollis | Internet | udp 443 | 12133 | 1112 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| AP-PC | 10.20.10.32 | OFFICE | Kelly Hollis | Internet | udp 443 | 8754 | 744 | 02/07/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| JRAMOS-PC | 10.20.10.35 | OFFICE | Jose Ramos | Internet | udp 443 | 11173 | 1302 | 02/07/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| HREED-PC | 10.20.10.36 | OFFICE | Hector Reed | Internet | udp 443 | 8323 | 811 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| MHARVEY-PC | 10.20.10.41 | OFFICE | Monique Harvey | Internet | udp 443 | 12214 | 1019 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| SALES-PC1 | 10.20.10.42 | OFFICE | Monique Harvey | Internet | udp 443 | 9420 | 1021 | 02/07/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| SALES-PC2 | 10.20.10.43 | OFFICE | Monique Harvey | Internet | udp 443 | 12049 | 1139 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| SALES-PC3 | 10.20.10.44 | OFFICE | Monique Harvey | Internet | udp 443 | 8789 | 717 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| SALES-PC4 | 10.20.10.45 | OFFICE | Monique Harvey | Internet | udp 443 | 8572 | 1039 | 02/07/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| SALES-PC5 | 10.20.10.46 | OFFICE | Monique Harvey | Internet | udp 443 | 9370 | 1089 | 02/06/2026 | S-15 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| DOCK-PC1 | 10.20.30.11 | WAREHOUSE | Jose Ramos | Internet | udp 443 | 2331 | 204 | 02/07/2026 | S-16 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| DOCK-PC2 | 10.20.30.12 | WAREHOUSE | Jose Ramos | Internet | udp 443 | 1936 | 151 | 02/07/2026 | S-16 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| DOCK-PC3 | 10.20.30.13 | WAREHOUSE | Jose Ramos | Internet | udp 443 | 1674 | 109 | 02/06/2026 | S-16 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |
| RIPEN-PC | 10.20.30.14 | WAREHOUSE | Jose Ramos | Internet | udp 443 | 1998 | 144 | 02/06/2026 | S-16 lists tcp 443, not udp 443. | Browsers try udp 443 (QUIC) first and fall back to tcp 443 by themselves. |

**Sheet: Checks**

| Checks for Abebe, Sunday, February 22, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Sections A to F, in order, before going home. To see which policy took the traffic: Log &amp; Report &gt; Forward Traffic, Policy ID column. Run Test-NetConnection from PowerShell on the PC named. |   |   |   |   |   |   |
| Go or no-go at 4:15 a.m. If anything in section C still fails, restore the full backup. FW01 restarts; then run section C again. |   |   |   |   |   |   |
| No. | Check | How | Pass when | Policy | Pass or fail | Time and note |
| A. Before you paste |   |   |   |   |   |   |
| A1 | Traffic on policies 7, 20, 26 and 27 | By Friday, February 20. These log every session. Filter the forward log on each and compare with the New policy set tab. | Policy 7 goes to 198.51.100.64/28 only. Policy 20 comes from the three EDI parties only. 26 and 27 use only what the new set allows. Tell Kelly about anything else the same day. | 7, 20, 26, 27 |   |   |
| A2 | Full backup | Take a new full backup to ADMIN-WS. Open it and search for "&lt;removed&gt;". | Not found. The Feb 8 copy that was shared has its passwords and keys stripped and cannot restore FW01. |   |   |   |
| A3 | Nothing changed since Feb 8 | Compare the new backup with the full one from Feb 8. | Only header lines and encrypted values differ. Fine if already done on Kelly's word: policies 21, 22, 24 disabled, wan1 on ping only, netserv deleted. Any other difference: stop and call Andre. |   |   |   |
| A4 | Security licenses | System &gt; FortiGuard: antivirus, IPS, web filter and DNS filter. | All licensed and up to date. No policy uses them today; if the license has lapsed, web pages may be blocked. |   |   |   |
| A5 | Kit in the building | One scanner, label stock, the three card terminals, a phone on mobile data with the camera app and FortiClient, a device for guest Wi-Fi, a badge for the time clock. | All there and charged. |   |   |   |
| A6 | Session log | Connect from ADMIN-WS. Turn on session logging in the terminal, then paste. Keep this session open until B4 passes. | Log file is being written. |   |   |   |
| B. Right after the script |   |   |   |   |   |   |
| B1 | No errors | Search the session log for "fail", "error" and "not found". | None. If netserv was deleted earlier, one "not found" for netserv is expected. |   |   |   |
| B2 | Policy order | Policies in By Sequence view, against the New policy set tab. | 42 policies, same order, 10 first, 120 last. 41 is gone. |   |   |   |
| B3 | Leftovers gone | show firewall vip; show router static; show vpn ipsec phase1-interface; show user local | One forward (VIP-EDI01-AS2), one route, RA-VPN only, no camview-install. |   |   |   |
| B4 | Login still works | Open a second session from ADMIN-WS as asantiago, then as admin. System &gt; Administrators. | Both log in. Only those two accounts exist. |   |   |   |
| C. Must work before trucks load |   |   |   |   |   |   |
| C1 | Scanners | Restart a scanner on the north dock and one on the south dock. Sign in to the ERP app and look up an item. | Both connect and sign in. Log shows tcp 8443 to ERP01. | 12, 11 |   |   |
| C2 | Labels | Print a test label from ERP01 to each of LBL-PRT-01 to LBL-PRT-06. | Six labels come out. | 13 |   |   |
| C3 | Temperature logging | On TEMP01, look at the latest reading for RACK-A, RACK-B and RIPEN-1 to RIPEN-6. | All eight have readings taken after the script ran. Log shows both tcp 502 and tcp 443. | 14 |   |   |
| C4 | Controller clocks | Filter the log on policy 111. Compare the clock on RACK-A with DC01. | Time requests from controllers are allowed within the hour. Clocks agree. | 111 |   |   |
| C5 | Temperature alerts by mail | Send a test alert from TEMP01, and a test mail from ERP01. | Both arrive. If not: diagnose firewall fqdn list-all, and check that smtp.office365.com has addresses. | 108 |   |   |
| C6 | Card terminals | On each of CARD-TERM-1 to 3: the terminal's host test, or a \$1.00 sale and void. | All three approved. Log shows 198.51.100.64/28 only. | 7 |   |   |
| C7 | Dock PC | On DOCK-PC1: sign in to Windows, open the ERP client, save a test file to the BOL share, open a carrier portal. | All four work. | 12, 11, 105, 2 |   |   |
| D. Everything else |   |   |   |   |   |   |
| D1 | Phones | Call out to a mobile and call back in. Talk for a minute. | Both ways ring, with sound both ways. | 6 |   |   |
| D2 | Office PC | Remote desktop from ADMIN-WS to FRONTDESK-PC. Sign in, open the ERP client, a file share and a web page. | All work. | 114, 10, 101, 102, 1 |   |   |
| D3 | Finance SQL | On AP-PC: Test-NetConnection 10.20.20.15 -Port 1433 | TcpTestSucceeded: True. | 103 |   |   |
| D4 | Controller pages | On RIPEN-PC open https://10.20.60.21. On HREED-PC open https://10.20.60.11 (Monday if the laptop is away). | Sign-in pages open. | 106, 104 |   |   |
| D5 | Cameras in the office | On JRAMOS-PC open the camera viewer. | Live picture. | 15 |   |   |
| D6 | Cameras off site | Camera app on a phone, Wi-Fi off. | Live picture through the relay. | 112, 35 |   |   |
| D7 | EDI | Filter the log on policies 20 and 33. On average each sees a session about every 10 minutes. | Accepted sessions both ways since the change. No denied tcp 4080 from a partner address. | 20, 33 |   |   |
| D8 | DNS and time | On DC01: nslookup example.com 9.9.9.9, then w32tm /resync. | Name resolves. Resync succeeds. | 109, 110 |   |   |
| D9 | Server updates | On FILE01 run a Windows Update check. | Completes. | 3 |   |   |
| D10 | Cloud backup | On BKP01 run a small test job to Keweenaw Vault. | Job completes. | 43 |   |   |
| D11 | Time clock | Badge in once. | Punch shows in Woodward Payroll. | 107 |   |   |
| D12 | Access points | Open the access point cloud controller from ADMIN-WS. | All four online. | 115, 37 |   |   |
| D13 | Server administration | Remote desktop from ADMIN-WS to DC01. | Opens. | 113, 42 |   |   |
| D14 | Guest Wi-Fi | Join, and open a web page. | Page opens. | 116, 5 |   |   |
| D15 | Staff VPN | On mobile data, connect as asantiago. Open the ERP client and \\\\FILE01 by name, then remote desktop to an office PC. | All three work. | 26, 117, 118, 119 |   |   |
| D16 | Jose's token | User &amp; Authentication &gt; User Definition &gt; jramos &gt; send the activation code. | Token FTKMOB5A11C35D1B assigned and mail sent. Jose activates it before the code expires. |   |   |   |
| E. Must be blocked |   |   |   |   |   |   |
| E1 | From outside | On mobile data, VPN off: https://203.0.113.34, https://203.0.113.35:8081, remote desktop to 203.0.113.35. | None opens. | Deny |   |   |
| E2 | FW01 from OFFICE | On FRONTDESK-PC open https://10.20.10.1. | Does not open. Ping to FW01 also fails from here; that is expected. | Deny |   |   |
| E3 | Finance SQL from sales | On SALES-PC1: Test-NetConnection 10.20.20.15 -Port 1433 | TcpTestSucceeded: False. | Deny |   |   |
| E4 | Rack page from the dock | On DOCK-PC2: Test-NetConnection 10.20.60.11 -Port 443 | False. | Deny |   |   |
| E5 | Scanner to the Internet | Open a web page on a scanner. | Does not open. | Deny |   |   |
| E6 | Guest to inside | From guest Wi-Fi open https://10.20.20.40. | Does not open. Log shows policy 44. | 44 |   |   |
| E7 | Denied traffic is logged | Filter the forward log on Policy ID 0. | Tests E3 to E5 are there. | Deny |   |   |
| F. Before going home |   |   |   |   |   |   |
| F1 | Denied log | Read everything denied since the change. | Nothing that is on the register. Anything else: note the machine for Kelly. |   |   |   |
| F2 | New backup | Take a full backup. Keep it with the one from A2. | Both on ADMIN-WS. |   |   |   |
| F3 | Report | Send Kelly this tab, filled in. Be reachable from 1:00 a.m. Monday, when trucks load. | Sent. |   |   |   |
| G. After the weekend |   |   |   |   |   |   |
| G1 | Vendor VPN | Hector has Great Lakes Reefer Controls connect; Monique has OrchardSoft connect. By address: 10.20.60.11, 10.20.60.12, 10.20.20.15. | RACK-A, RACK-B and ERP01 open. | 27, 120 |   |   |
| G2 | Bank site | Kelly signs in to the bank from KHOLLIS-PC. | Works. The web profiles are new on this path. | 1 |   |   |
| G3 | Nightly backup | Check the Sunday 22:30 job on Monday morning. | Completed. | 43 |   |   |
| G4 | Outside scan | Repeat the February 3 scan of 203.0.113.34 to .38 before March 2. | No open ports. tcp 4080 shows only to the EDI parties. |   |   |   |

**Sheet: Register check**

| Register lines and the policies that serve them |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Every Active or Seasonal line has a policy. No Closed line has one. |   |   |   |   |   |   |
| Line | Service | From | To | Owner | Status | Policies from Feb 22 |
| S-01 | Domain services | OFFICE, WAREHOUSE, MGMT (whole VLANs) | DC01 | Abebe Santiago | Active | 10, 12, 113 |
| S-02 | ERP client | OFFICE, WAREHOUSE (whole VLANs) | ERP01 | Monique Harvey | Active | 101, 11 |
| S-03 | File shares | OFFICE; DOCK-PC1 to DOCK-PC3 | FILE01 | Tiffany Ferguson | Active | 102, 105 |
| S-04 | Finance reports (Excel to SQL) | KHOLLIS-PC, AP-PC | ERP01 | Kelly Hollis | Active | 103 |
| S-05 | Label and pick ticket printing | ERP01 | LBL-PRT-01 to LBL-PRT-06 | Jose Ramos | Active | 13 |
| S-06 | Reefer and ripening controller web pages | HREED-PC to all controllers; RIPEN-PC to RIPEN-1 to RIPEN-6 | REFRIG controllers | Hector Reed | Active | 104, 106 |
| S-07 | EDI inbound (AS2) | The three EDI parties on the Outside parties tab | EDI01, public 203.0.113.35 | Monique Harvey | Active | 20 |
| S-08 | EDI outbound (AS2) | EDI01 | The three EDI parties | Monique Harvey | Active | 33 |
| S-09 | Grower settlement files | EDI01 | West Michigan Growers Co-op | Monique Harvey | Seasonal | 34 |
| S-10 | Temperature logging | TEMP01 | REFRIG controllers (all 8) | Julia Cunningham | Active | 14, 111 |
| S-11 | Alert and invoice mail | TEMP01, ERP01 | smtp.office365.com | Julia Cunningham | Active | 108 |
| S-12 | Reefer vendor remote support | Great Lakes Reefer Controls, VPN account glrc-tech1 | RACK-A, RACK-B | Hector Reed | Active | 27 |
| S-13 | Card payments | CARD-TERM-1 to CARD-TERM-3 | Card processor | Kelly Hollis | Active | 7 |
| S-14 | Phones | VOICE | Hosted voice provider | Tiffany Ferguson | Active | 6 |
| S-15 | Office web and meetings | OFFICE, ADMIN-WS | Internet | Tiffany Ferguson | Active | 1, 115 |
| S-16 | Dock web | DOCK-PC1 to DOCK-PC3, RIPEN-PC | Internet | Jose Ramos | Active | 2 |
| S-17 | Time clock | TIMECLOCK | Payroll service | Kelly Hollis | Active | 107 |
| S-18 | Cloud backup | BKP01 | Cloud backup provider | Abebe Santiago | Active | 43 |
| S-19 | Server updates, DNS and time | SERVERS web to Internet; DC01 DNS to public resolvers; DC01 NTP to Internet | Internet | Abebe Santiago | Active | 109, 110, 3 |
| S-20 | Guest Wi-Fi | GUEST | Internet | Tiffany Ferguson | Active | 116, 5, 44 |
| S-21 | Staff remote access | VPN group VPN-Staff | ERP01, FILE01, DC01, office PCs | Abebe Santiago | Active | 26, 117, 118, 119 |
| S-22 | Camera viewing in the office | HKING-PC, JRAMOS-PC, HREED-PC | NVR01 | Hector Reed | Active | 15 |
| S-23 | Camera viewing off site | NVR01 | CamView relay service | Hector Reed | Active | 112, 35 |
| S-24 | IT administration | ADMIN-WS | SERVERS; OFFICE and WAREHOUSE PCs | Abebe Santiago | Active | 42, 114 |
| S-25 | Access point management | AP-01 to AP-04 | AP cloud controller | Abebe Santiago | Active | 37 |
| S-26 | ERP vendor support | OrchardSoft, VPN account orchardsoft-sup | ERP01 | Monique Harvey | Active | 120 |
| S-27 | Toledo cross-dock tunnel | Toledo 10.21.10.0/24 | OFFICE, SERVERS | Jose Ramos | Closed | None |
| S-28 | ERP cutover, RDP from outside | OrchardSoft | ERP01, public 203.0.113.35 | Monique Harvey | Closed | None |
| S-29 | Camera viewing by port forward | Anywhere | NVR01, public 203.0.113.35 | Hector Reed | Closed | None |
| S-30 | Price list FTP | Customers | FTP01, public 203.0.113.35 | Monique Harvey | Closed | None |
| S-31 | Downriver Netserv remote management | Downriver Netserv | FW01 | Kelly Hollis | Closed | None. Login and WAN access removed |

**Sheet: Object changes**

| Objects, tunnel, routes and settings that change |   |   |   |   |
|---|---|---|---|---|
| Planned for the change window of Sunday, February 22, 2026, 2:00 to 5:00 a.m. Not in effect before then. |   |   |   |   |
| Type | Name | Value | Change | Why |
| Forward | VIP-ERP01-RDP | 203.0.113.35 tcp 3389 to 10.20.20.15 tcp 3389 | Deleted | Only policy 21 used it. |
| Forward | VIP-NVR01 | 203.0.113.35 tcp 8000 to 10.20.70.10 tcp 8000 | Deleted | Only policy 22 used it. |
| Forward | VIP-FTP01 | 203.0.113.35 tcp 21 to 10.20.20.22 tcp 21 | Deleted | Only policy 23 used it. |
| Forward | VIP-RACK-A | 203.0.113.35 tcp 8081 to 10.20.60.11 tcp 443 | Deleted | Only policy 24 used it. |
| VPN tunnel | TOLEDO, TOLEDO-p2 | Gateway 203.0.113.178, 10.21.10.0/24 | Deleted | Only policies 30 and 31 used it. Site closed 10/31/2025. |
| Static route | 2 and 3 | 10.21.10.0/24 to the tunnel, and its blackhole route | Deleted | Go with the tunnel. |
| Address | ERP-OLD | 10.20.20.12 | Deleted | Host retired 11/28/2025. |
| Address | FTP01 | 10.20.20.22 | Deleted | Host retired 06/13/2025. |
| Address | TOLEDO-LAN | 10.21.10.0/24 | Deleted | Only policies 30 and 31 used it. |
| Address | HKING-PC | 10.20.10.21 | Added | Policy 15. |
| Address | AP-PC | 10.20.10.32 | Added | Policy 103. |
| Address | JRAMOS-PC | 10.20.10.35 | Added | Policy 15. |
| Address | HREED-PC | 10.20.10.36 | Added | Policy 104, 15. |
| Address | DOCK-PC1 | 10.20.30.11 | Added | Policy 105, 2, 114. |
| Address | DOCK-PC2 | 10.20.30.12 | Added | Policy 105, 2, 114. |
| Address | DOCK-PC3 | 10.20.30.13 | Added | Policy 105, 2, 114. |
| Address | RIPEN-PC | 10.20.30.14 | Added | Policy 106, 2, 114. |
| Address | TIMECLOCK | 10.20.30.15 | Added | Policy 107. |
| Address | CARD-TERM-1 | 10.20.50.11 | Added | Policy 7. |
| Address | CARD-TERM-2 | 10.20.50.12 | Added | Policy 7. |
| Address | CARD-TERM-3 | 10.20.50.13 | Added | Policy 7. |
| Address | AP-01 | 10.20.99.11 | Added | Policy 37. |
| Address | AP-02 | 10.20.99.12 | Added | Policy 37. |
| Address | AP-03 | 10.20.99.13 | Added | Policy 37. |
| Address | AP-04 | 10.20.99.14 | Added | Policy 37. |
| Address | DNS-QUAD9-1 | 9.9.9.9 | Added | Policy 109, 116. |
| Address | DNS-QUAD9-2 | 149.112.112.112 | Added | Policy 109, 116. |
| Address | CARD-PROCESSOR | 198.51.100.64/28 | Added | Policy 7. |
| Address | PAYROLL-CLOUD | 198.51.100.96/28 | Added | Policy 107. |
| Address | CAMERA-CLOUD | 198.51.100.144/28 | Added | Policy 35. |
| Address | WIFI-CLOUD | 198.51.100.224/28 | Added | Policy 37. |
| Address | O365-SMTP | smtp.office365.com | Added | Policy 108. |
| Address group | FINANCE-PCS | KHOLLIS-PC, AP-PC | Added | Policy 103. |
| Address group | CAMERA-PCS | HKING-PC, JRAMOS-PC, HREED-PC | Added | Policy 15. |
| Address group | DOCK-PCS | DOCK-PC1, DOCK-PC2, DOCK-PC3 | Added | Policy 105, 2, 114. |
| Address group | CARD-TERMINALS | CARD-TERM-1, CARD-TERM-2, CARD-TERM-3 | Added | Policy 7. |
| Address group | ACCESS-POINTS | AP-01, AP-02, AP-03, AP-04 | Added | Policy 37. |
| Address group | DNS-QUAD9 | DNS-QUAD9-1, DNS-QUAD9-2 | Added | Policy 109, 116. |
| Service | SQL-1433 | tcp 1433 | Added | Policy 103. |
| Service | SMTP-587 | tcp 587 | Added | Policy 108. |
| Service | TEAMS-MEDIA | udp 3478-3481 | Added | Policy 1, 115. |
| Log setting | fwpolicy-implicit-log | enable | Changed | Logs traffic that no policy allows. NS-04 1.7. |
| Log setting | local-in-deny-unicast | enable | Changed | Logs refused connections to FW01 itself. NS-04 1.7. |
| VPN users and groups, administrators and interface access are on the Access review tab. |   |   |   |   |
