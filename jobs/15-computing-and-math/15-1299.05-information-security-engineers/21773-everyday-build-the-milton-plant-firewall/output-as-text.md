# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Milton\_install\_sheet.docx

[Open the file](output/Milton_install_sheet.docx) · Word document, 40 KB

**Tuesday, December 1, 2026, 6 to 9 PM.** Sean is at the Milton rack with wds-mil-fw01. Henry loads wds-mfb-fw01, which is live. Stay on the phone with each other throughout. Change no. \_\_\_\_\_\_\_\_\_\_\_\_

Circuit: RVF.MLTN.0417.ETH, our address 203.0.113.42/30, gateway 203.0.113.41. Ridge & Valley support, 24 hours: 570-555-0142.

#### 1. Before 6 PM

| **Who** | **Do this**                                                                                                                                                                                                                                                          | **Done** |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| Both    | Save a copy of your file on your own laptop and swap in the vault values: five in Sean’s, one in Henry’s. Search for \<\<VAULT; there should be no hits. If a value contains ", \\ or ?, tell Silvia: the command line misreads those and the value needs replacing. | ☐        |
| Henry   | Back up wds-mfb-fw01 (admin menu \> Configuration \> Backup). Confirm it still matches November 16: show router static ends at entry 3 and no policy is numbered 300 to 399. Run get vpn ipsec tunnel summary and note that VPN-DR is 1/1.                           | ☐        |
| Henry   | Make the back-out file: copy the \#\~ lines from the end of your file and remove the \#\~ and the space after it.                                                                                                                                                      | ☐        |
| Sean    | Find the signed RVF test sheet in the electrical room. Check the console cable works (9600, 8-N-1). Set the terminal to wait 100 ms per line.                                                                                                                        | ☐        |

#### 2. Order of work

|     | **Time** | **Who** | **Step**                                                                                                                                                                                                                                                                                                                                                                                                                    | **Done** |
|-----|----------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| 1   | 6:00     | Sean    | Mount and power the firewall with **wan1 and internal1 unplugged**. On the console, get system status shows v7.4.8, build2795, S/N FGT80FTK26014417. Save the output of show as the “before” copy.                                                                                                                                                                                                                          | ☐        |
| 2   | 6:15     | Sean    | Paste **section 1 only**. show system virtual-switch should no longer list “internal”. Then paste the rest. If a line returns “Command fail” or “parse error”, stop, note the line, and go to Back out, Milton step 2. One exception: if only delete "fortilink" fails, note it and carry on. Its ports are shut either way. The last block changes the admin password and may log you out. Log in again with FW-ADMIN-MIL. | ☐        |
| 3   | 6:40     | Sean    | Set the clock: execute date 2026-12-01, then execute time hh:mm:ss, Eastern.                                                                                                                                                                                                                                                                                                                                                | ☐        |
| 4   | 6:45     | Sean    | Plug internal1 into mil-sw01 port 48, then wan1 into ONT port 1. Run check 1, then start check 2.                                                                                                                                                                                                                                                                                                                           | ☐        |
| 5   | 7:00     | Henry   | Once check 1 passes, paste your file over SSH, down to “end of the change”. If a line errors, stop, type end until you are back at the main prompt, then go to Back out, Mifflinburg step 2.                                                                                                                                                                                                                                | ☐        |
| 6   | 7:15     | Both    | The tunnel comes up by itself within two minutes. Run checks 3 to 12.                                                                                                                                                                                                                                                                                                                                                       | ☐        |
| 7   | 8:15     | Both    | Decide. If checks 1 to 12 pass, keep it. If one fails and the cause is not clear, back out.                                                                                                                                                                                                                                                                                                                                 | ☐        |
| 8   | 8:30     | Both    | Back up both firewalls again. Delete the file copies that hold vault values, and any terminal log of the paste.                                                                                                                                                                                                                                                                                                             | ☐        |

#### 3. Back out

If only the tunnel fails, look at the shared key first. diagnose debug application ike -1 and diagnose debug enable show why; diagnose debug reset and diagnose debug disable turn it off.

[TABLE]

#### 4. Checks

[TABLE]

**Sean’s laptop for the firewall web page:** mil-sw01 port 47, set to 10.30.99.50/24, gateway 10.30.99.1. The plan leaves that address free. **Do not ping Mifflinburg from Milton as a test:** it is not on the flow list, so it fails even when the tunnel is good.

#### 5. After the window, as equipment arrives

| **When**                          | **Check**                                                                                                                                    | **OK** |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|--------|
| mil-spool01 is on                 | SFTP login from wds-compose01 (F-05), backup test (F-26), https://10.30.10.11 from a Mifflinburg office PC (F-32).                           | ☐      |
| Phones, APs, cameras, badge panel | Phones register; call both ways and hear both sides. All four APs join wds-wlc01, all eight cameras show on wds-nvr01, a badge opens a door. | ☐      |
| Mon, Dec 7                        | AIS laptop at 10.30.30.50, gateway 10.30.30.1, DNS 10.20.10.11 and .12: opens websites. Inserters connect to AIS (F-08).                     | ☐      |
| Sat, Dec 19, or after             | Web from 10.30.30.50 is denied by policy 999. Policy 129 has expired and can be deleted.                                                     | ☐      |

## wds-mfb-fw01\_milton.txt

[Open the file](output/wds-mfb-fw01_milton.txt) · text, 19 KB

```
# ====================================================================
# wds-mfb-fw01   Mifflinburg edge firewall   additions for Milton
# FortiGate 100F, FortiOS 7.4.8. THIS BOX IS LIVE.
# Change window: Tuesday, December 1, 2026, 6 to 9 PM
# Standard: ITS-014 rev 3. Flows: Milton flow list, final 11/16/2026
# Written against the running config of November 16, 2026
#
# Load over SSH from MGMT, top to bottom.
# One vault value to swap in on your own copy: VPN-PSK-MFB-MIL
#
# One existing object changes: GRP-VPN-PEERS gains one member.
# Everything else is new: VPN-MIL, routes 4 and 5, policies 301-332 and
# the objects they use. Policy numbers: 300 + flow number.
# The way back is at the end of this file, commented out.
# ====================================================================

# --------------------------------------------------------------------
# 1. Addresses
# --------------------------------------------------------------------
config firewall address
    edit "HOST-PEER-MIL"
        set comment "Milton firewall, public"
        set subnet 203.0.113.42 255.255.255.255
    next
    edit "NET-MIL-SERVERS"
        set subnet 10.30.10.0 255.255.255.0
    next
    edit "NET-MIL-OFFICE"
        set subnet 10.30.20.0 255.255.255.0
    next
    edit "NET-MIL-PROD"
        set subnet 10.30.30.0 255.255.255.0
    next
    edit "NET-MIL-VOICE"
        set subnet 10.30.40.0 255.255.255.0
    next
    edit "NET-MIL-MGMT"
        set subnet 10.30.99.0 255.255.255.0
    next
    edit "HOST-mil-spool01"
        set comment "Print spool"
        set subnet 10.30.10.11 255.255.255.255
    next
    edit "HOST-mil-off-mrios"
        set comment "Site manager PC, DHCP reservation"
        set subnet 10.30.20.51 255.255.255.255
    next
    edit "HOST-mil-off-shift"
        set comment "Shift desk PC, DHCP reservation"
        set subnet 10.30.20.52 255.255.255.255
    next
    edit "HOST-mil-cam01"
        set comment "Dock door"
        set subnet 10.30.50.31 255.255.255.255
    next
    edit "HOST-mil-cam02"
        set comment "Dock interior"
        set subnet 10.30.50.32 255.255.255.255
    next
    edit "HOST-mil-cam03"
        set comment "Main entrance"
        set subnet 10.30.50.33 255.255.255.255
    next
    edit "HOST-mil-cam04"
        set comment "Press room"
        set subnet 10.30.50.34 255.255.255.255
    next
    edit "HOST-mil-cam05"
        set comment "Inserter line east"
        set subnet 10.30.50.35 255.255.255.255
    next
    edit "HOST-mil-cam06"
        set comment "Inserter line west"
        set subnet 10.30.50.36 255.255.255.255
    next
    edit "HOST-mil-cam07"
        set comment "Tray staging"
        set subnet 10.30.50.37 255.255.255.255
    next
    edit "HOST-mil-cam08"
        set comment "Waste/shred cage"
        set subnet 10.30.50.38 255.255.255.255
    next
    edit "HOST-mil-door01"
        set comment "Badge panel"
        set subnet 10.30.50.21 255.255.255.255
    next
    edit "HOST-wds-mil-fw01"
        set comment "Milton firewall, MGMT address"
        set subnet 10.30.99.1 255.255.255.255
    next
    edit "HOST-mil-sw01"
        set comment "Core/access switch"
        set subnet 10.30.99.2 255.255.255.255
    next
    edit "HOST-mil-sw02"
        set comment "Plant floor switch"
        set subnet 10.30.99.3 255.255.255.255
    next
    edit "HOST-mil-ap01"
        set comment "AP office"
        set subnet 10.30.99.11 255.255.255.255
    next
    edit "HOST-mil-ap02"
        set comment "AP press room"
        set subnet 10.30.99.12 255.255.255.255
    next
    edit "HOST-mil-ap03"
        set comment "AP inserter line"
        set subnet 10.30.99.13 255.255.255.255
    next
    edit "HOST-mil-ap04"
        set comment "AP dock"
        set subnet 10.30.99.14 255.255.255.255
    next
    edit "HOST-mil-ups01"
        set comment "UPS card"
        set subnet 10.30.99.20 255.255.255.255
    next
end
config firewall addrgrp
    edit "GRP-MIL-CAMERAS"
        set member "HOST-mil-cam01" "HOST-mil-cam02" "HOST-mil-cam03" "HOST-mil-cam04" "HOST-mil-cam05" "HOST-mil-cam06" "HOST-mil-cam07" "HOST-mil-cam08"
    next
    edit "GRP-MIL-NVR-VIEWERS"
        set member "HOST-mil-off-mrios" "HOST-mil-off-shift"
        set comment "Two PCs only, F-18"
    next
    edit "GRP-MIL-APS"
        set member "HOST-mil-ap01" "HOST-mil-ap02" "HOST-mil-ap03" "HOST-mil-ap04"
    next
    edit "GRP-MIL-MGMT-DEVICES"
        set member "HOST-wds-mil-fw01" "HOST-mil-sw01" "HOST-mil-sw02" "HOST-mil-ap01" "HOST-mil-ap02" "HOST-mil-ap03" "HOST-mil-ap04" "HOST-mil-ups01"
        set comment "Firewall, switches, APs, UPS"
    next
end

# --------------------------------------------------------------------
# 2. Let the Milton peer reach IKE and ESP on wan1
# append adds one member and keeps HOST-PEER-DR. Do not change it to set.
# --------------------------------------------------------------------
config firewall addrgrp
    edit "GRP-VPN-PEERS"
        append member "HOST-PEER-MIL"
    next
end

# --------------------------------------------------------------------
# 3. Services
# UDP only, as the flow list asks. The built-in SNMP and NTP services
# also open TCP, and SNMP opens 162. Existing policies keep the built-ins.
# --------------------------------------------------------------------
config firewall service custom
    edit "SVC-SNMP-161"
        set udp-portrange 161
    next
    edit "SVC-NTP-123"
        set udp-portrange 123
    next
end

# --------------------------------------------------------------------
# 4. Tunnel to Milton (ITS-014 section 6)
# VPN-DR keeps its 2022 settings.
# --------------------------------------------------------------------
config vpn ipsec phase1-interface
    edit "VPN-MIL"
        set interface "wan1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device disable
        set proposal aes256gcm-prfsha384
        set comments "Mifflinburg to Milton, ITS-014 rev 3"
        set dhgrp 20
        set dpd on-idle
        set remote-gw 203.0.113.42
        set psksecret "<<VAULT:VPN-PSK-MFB-MIL>>"
    next
end
config vpn ipsec phase2-interface
    edit "VPN-MIL"
        set phase1name "VPN-MIL"
        set proposal aes256gcm
        set pfs enable
        set dhgrp 20
        set auto-negotiate enable
        set keylifeseconds 3600
        set src-subnet 10.20.0.0 255.255.0.0
        set dst-subnet 10.30.0.0 255.255.0.0
    next
end
config system interface
    edit "VPN-MIL"
        set alias "Milton plant"
    next
end

# --------------------------------------------------------------------
# 5. Routes
# --------------------------------------------------------------------
config router static
    edit 4
        set dst 10.30.0.0 255.255.0.0
        set device "VPN-MIL"
        set comment "Milton"
    next
    edit 5
        set dst 10.30.0.0 255.255.0.0
        set distance 254
        set blackhole enable
        set comment "Hold MIL traffic when tunnel is down"
    next
end

# --------------------------------------------------------------------
# 6. Policies
# Policy 300+n carries flow F-n. Flows that stay inside Milton or go
# from Milton to the internet have no policy here.
# New policies land below 999, where they would never match.
# The move lines put them above it.
# --------------------------------------------------------------------
config firewall policy
    edit 301
        set name "MIL-SERVERS-AD"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SG-AD-CLIENT"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-01 Logon, DNS, time"
    next
    edit 302
        set name "MIL-OFFICE-SERVERS-FILE"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-OFFICE"
        set dstaddr "HOST-wds-file01"
        set schedule "always"
        set service "SMB"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-02 Shared drives"
    next
    edit 303
        set name "MIL-OFFICE-SERVERS-MES"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-OFFICE"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-03 Job tracking screens"
    next
    edit 304
        set name "MIL-PROD-SERVERS-MES"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-PROD"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS" "SVC-MES-8443"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-04 Operator screens and piece scans"
    next
    edit 305
        set name "SERVERS-MIL-SERVERS-SFTP"
        set srcintf "SERVERS"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "HOST-wds-compose01"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "SSH"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-05 Print-ready AFP and insert run files. Live client data"
    next
    edit 313
        set name "MIL-VOICE-VOICE-PHONES"
        set srcintf "VPN-MIL"
        set dstintf "VOICE"
        set action accept
        set srcaddr "NET-MIL-VOICE"
        set dstaddr "HOST-wds-pbx01"
        set schedule "always"
        set service "SVC-SIP-5060" "SVC-RTP" "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-13 Phones register, audio, provisioning"
    next
    edit 314
        set name "VOICE-MIL-VOICE-CALLS"
        set srcintf "VOICE"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "HOST-wds-pbx01"
        set dstaddr "NET-MIL-VOICE"
        set schedule "always"
        set service "SVC-SIP-5060" "SVC-RTP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-14 Inbound calls to phones"
    next
    edit 315
        set name "MIL-VOICE-SERVERS-NTP"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-VOICE"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SVC-NTP-123"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-15 Phone clocks"
    next
    edit 316
        set name "FACILITY-MIL-FACILITY-VIDEO"
        set srcintf "FACILITY"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "HOST-wds-nvr01"
        set dstaddr "GRP-MIL-CAMERAS"
        set schedule "always"
        set service "SVC-RTSP-554" "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-16 Recorder pulls video"
    next
    edit 317
        set name "MIL-FACILITY-FACILITY-BADGE"
        set srcintf "VPN-MIL"
        set dstintf "FACILITY"
        set action accept
        set srcaddr "HOST-mil-door01"
        set dstaddr "HOST-wds-door01"
        set schedule "always"
        set service "SVC-BADGE-3001"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-17 Badge panel to badge server"
    next
    edit 318
        set name "MIL-OFFICE-FACILITY-NVR"
        set srcintf "VPN-MIL"
        set dstintf "FACILITY"
        set action accept
        set srcaddr "GRP-MIL-NVR-VIEWERS"
        set dstaddr "HOST-wds-nvr01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-18 View Milton cameras. Two PCs only"
    next
    edit 320
        set name "MGMT-MIL-MGMT-ADMIN"
        set srcintf "MGMT"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-MIL-MGMT"
        set schedule "always"
        set service "SSH" "HTTPS" "SVC-FWGUI-10443" "PING"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-20 Admin of firewall, switches, APs, UPS"
    next
    edit 321
        set name "MGMT-MIL-MGMT-MONITOR"
        set srcintf "MGMT"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "HOST-wds-mon01"
        set dstaddr "NET-MIL-MGMT"
        set schedule "always"
        set service "SVC-SNMP-161" "PING"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-21 Monitoring"
    next
    edit 322
        set name "MIL-MGMT-SERVERS-SYSLOG"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "GRP-MIL-MGMT-DEVICES"
        set dstaddr "HOST-wds-siem01"
        set schedule "always"
        set service "SYSLOG"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-22 Syslog"
    next
    edit 323
        set name "MIL-MGMT-SERVERS-DNSNTP"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "GRP-MIL-MGMT-DEVICES"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "DNS" "SVC-NTP-123"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-23 Time and names"
    next
    edit 324
        set name "MIL-MGMT-MGMT-CAPWAP"
        set srcintf "VPN-MIL"
        set dstintf "MGMT"
        set action accept
        set srcaddr "GRP-MIL-APS"
        set dstaddr "HOST-wds-wlc01"
        set schedule "always"
        set service "SVC-CAPWAP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-24 APs to controller"
    next
    edit 325
        set name "MIL-MGMT-SERVERS-RADIUS"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "HOST-wds-mil-fw01"
        set dstaddr "HOST-wds-nps01"
        set schedule "always"
        set service "RADIUS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-25 Admin logins on wds-mil-fw01"
    next
    edit 326
        set name "SERVERS-MIL-SERVERS-BACKUP"
        set srcintf "SERVERS"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "HOST-wds-backup01"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "SMB" "SVC-VEEAM"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-26 Nightly backup"
    next
    edit 327
        set name "MIL-SERVERS-WSUS"
        set srcintf "VPN-MIL"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set dstaddr "HOST-wds-patch01"
        set schedule "always"
        set service "SVC-WSUS-8531"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-27 Windows updates"
    next
    edit 328
        set name "MGMT-MIL-SUPPORT"
        set srcintf "MGMT"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set schedule "always"
        set service "RDP" "SVC-WINRM-5986"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-28 Desktop and server support"
    next
    edit 332
        set name "OFFICE-MIL-SERVERS-STATUS"
        set srcintf "OFFICE"
        set dstintf "VPN-MIL"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-32 Job status page for client services"
    next
    move 301 before 999
    move 302 before 999
    move 303 before 999
    move 304 before 999
    move 305 before 999
    move 313 before 999
    move 314 before 999
    move 315 before 999
    move 316 before 999
    move 317 before 999
    move 318 before 999
    move 320 before 999
    move 321 before 999
    move 322 before 999
    move 323 before 999
    move 324 before 999
    move 325 before 999
    move 326 before 999
    move 327 before 999
    move 328 before 999
    move 332 before 999
end

# ---- end of the change. Nothing below this line runs. ----

# --------------------------------------------------------------------
# BACK OUT - full removal
# Ahead of the window, copy the lines below that start with #~ to a
# separate file and replace the #~ and the space after it with nothing.
# Load that file only to back out. It returns the box to its state
# before this change, without a restart.
# --------------------------------------------------------------------
#~ config firewall policy
#~     delete 301
#~     delete 302
#~     delete 303
#~     delete 304
#~     delete 305
#~     delete 313
#~     delete 314
#~     delete 315
#~     delete 316
#~     delete 317
#~     delete 318
#~     delete 320
#~     delete 321
#~     delete 322
#~     delete 323
#~     delete 324
#~     delete 325
#~     delete 326
#~     delete 327
#~     delete 328
#~     delete 332
#~ end
#~ config router static
#~     delete 4
#~     delete 5
#~ end
#~ config vpn ipsec phase2-interface
#~     delete "VPN-MIL"
#~ end
#~ config vpn ipsec phase1-interface
#~     delete "VPN-MIL"
#~ end
#~ config firewall addrgrp
#~     edit "GRP-VPN-PEERS"
#~         unselect member "HOST-PEER-MIL"
#~     next
#~     delete "GRP-MIL-CAMERAS"
#~     delete "GRP-MIL-NVR-VIEWERS"
#~     delete "GRP-MIL-APS"
#~     delete "GRP-MIL-MGMT-DEVICES"
#~ end
#~ config firewall address
#~     delete "HOST-PEER-MIL"
#~     delete "NET-MIL-SERVERS"
#~     delete "NET-MIL-OFFICE"
#~     delete "NET-MIL-PROD"
#~     delete "NET-MIL-VOICE"
#~     delete "NET-MIL-MGMT"
#~     delete "HOST-mil-spool01"
#~     delete "HOST-mil-off-mrios"
#~     delete "HOST-mil-off-shift"
#~     delete "HOST-mil-cam01"
#~     delete "HOST-mil-cam02"
#~     delete "HOST-mil-cam03"
#~     delete "HOST-mil-cam04"
#~     delete "HOST-mil-cam05"
#~     delete "HOST-mil-cam06"
#~     delete "HOST-mil-cam07"
#~     delete "HOST-mil-cam08"
#~     delete "HOST-mil-door01"
#~     delete "HOST-wds-mil-fw01"
#~     delete "HOST-mil-sw01"
#~     delete "HOST-mil-sw02"
#~     delete "HOST-mil-ap01"
#~     delete "HOST-mil-ap02"
#~     delete "HOST-mil-ap03"
#~     delete "HOST-mil-ap04"
#~     delete "HOST-mil-ups01"
#~ end
#~ config firewall service custom
#~     delete "SVC-SNMP-161"
#~     delete "SVC-NTP-123"
#~ end
# ---- end of file ----
```

## wds-mil-fw01.txt

[Open the file](output/wds-mil-fw01.txt) · text, 41 KB

```
# ====================================================================
# wds-mil-fw01   Milton edge firewall   full build from factory default
# FortiGate 80F, S/N FGT80FTK26014417, FortiOS 7.4.8 build 2795
# Change window: Tuesday, December 1, 2026, 6 to 9 PM
# Standard: ITS-014 rev 3. Flows: Milton flow list, final 11/16/2026
#
# Load over the console, top to bottom, wan1 and internal1 unplugged.
# Five vault values to swap in on your own copy:
#   VPN-PSK-MFB-MIL, RAD-NPS-MIL, SNMPV3-WDSMON-AUTH,
#   SNMPV3-WDSMON-PRIV, FW-ADMIN-MIL
# The admin accounts come last because changing the password you are
# logged in with can end the console session.
#
# Policy numbers: 100 + flow number. F-08 is policy 108.
# ====================================================================

# --------------------------------------------------------------------
# 1. Remove the factory LAN, DHCP scopes and FortiLink
# The policy, the scopes and the NTP server hold these interfaces,
# so they go first.
# --------------------------------------------------------------------
config firewall policy
    delete 1
end
config system dhcp server
    delete 1
    delete 2
end
config system ntp
    unset interface
    set server-mode disable
end
config system virtual-switch
    delete "internal"
end
config system interface
    delete "fortilink"
end

# --------------------------------------------------------------------
# 2. Base settings (ITS-014 section 3) and SIP helper (section 10)
# --------------------------------------------------------------------
config system global
    set admin-https-ssl-versions tlsv1-2 tlsv1-3
    set admin-lockout-duration 900
    set admin-lockout-threshold 3
    set admin-sport 10443
    set admintimeout 10
    set alias "Milton edge"
    set hostname "wds-mil-fw01"
    set pre-login-banner enable
    set strong-crypto enable
    set timezone "US/Eastern"
end
config system auto-install
    set auto-install-config disable
    set auto-install-image disable
end
config system settings
    set default-voip-alg-mode kernel-helper-based
    set sip-expectation disable
    set sip-nat-trace disable
end
config system session-helper
    delete 13
end
config system dns
    set primary 96.45.45.45
    set secondary 96.45.46.46
    set protocol dot
    set server-hostname "globalsdns.fortinet.net"
end

# --------------------------------------------------------------------
# 3. Interfaces
# wan1 is the RVF circuit. internal1 is the trunk. Everything else is shut.
# --------------------------------------------------------------------
config system interface
    edit "wan1"
        set mode static
        set ip 203.0.113.42 255.255.255.252
        unset allowaccess
        set alias "Fiber - primary"
        set description "Ridge & Valley Fiber, RVF.MLTN.0417.ETH"
        set lldp-reception disable
        set role wan
    next
    edit "wan2"
        set mode static
        unset allowaccess
        set status down
    next
    edit "internal1"
        set alias "Trunk - mil-sw01 port 48"
        set role lan
        set status up
    next
    edit "internal2"
        set status down
    next
    edit "internal3"
        set status down
    next
    edit "internal4"
        set status down
    next
    edit "internal5"
        set status down
    next
    edit "internal6"
        set status down
    next
    edit "a"
        set status down
    next
    edit "b"
        set status down
    next
    edit "SERVERS"
        set vdom "root"
        set interface "internal1"
        set vlanid 10
        set ip 10.30.10.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "OFFICE"
        set vdom "root"
        set interface "internal1"
        set vlanid 20
        set ip 10.30.20.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "PROD"
        set vdom "root"
        set interface "internal1"
        set vlanid 30
        set ip 10.30.30.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "VOICE"
        set vdom "root"
        set interface "internal1"
        set vlanid 40
        set ip 10.30.40.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "FACILITY"
        set vdom "root"
        set interface "internal1"
        set vlanid 50
        set ip 10.30.50.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "GUEST"
        set vdom "root"
        set interface "internal1"
        set vlanid 60
        set ip 192.168.61.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
    next
    edit "MGMT"
        set vdom "root"
        set interface "internal1"
        set vlanid 99
        set ip 10.30.99.1 255.255.255.0
        set allowaccess ping https ssh snmp
        set device-identification enable
        set role lan
    next
end

# --------------------------------------------------------------------
# 4. DHCP scopes
# Scope number = VLAN number. SERVERS, FACILITY and MGMT have none.
# --------------------------------------------------------------------
config system dhcp server
    edit 20
        set lease-time 691200
        set default-gateway 10.30.20.1
        set netmask 255.255.255.0
        set interface "OFFICE"
        config ip-range
            edit 1
                set start-ip 10.30.20.50
                set end-ip 10.30.20.200
            next
        end
        set dns-service specify
        set dns-server1 10.20.10.11
        set dns-server2 10.20.10.12
        set domain "corp.whitedeerstatement.com"
        config reserved-address
            edit 1
                set ip 10.30.20.51
                set mac 6c:2b:59:a1:4e:07
                set description "mil-off-mrios"
            next
            edit 2
                set ip 10.30.20.52
                set mac 6c:2b:59:a1:4e:3b
                set description "mil-off-shift"
            next
        end
    next
    edit 30
        set lease-time 691200
        set default-gateway 10.30.30.1
        set netmask 255.255.255.0
        set interface "PROD"
        config ip-range
            edit 1
                set start-ip 10.30.30.101
                set end-ip 10.30.30.130
            next
        end
        set dns-service specify
        set dns-server1 10.20.10.11
        set dns-server2 10.20.10.12
        set domain "corp.whitedeerstatement.com"
    next
    edit 40
        set lease-time 86400
        set default-gateway 10.30.40.1
        set netmask 255.255.255.0
        set interface "VOICE"
        config ip-range
            edit 1
                set start-ip 10.30.40.50
                set end-ip 10.30.40.150
            next
        end
        set ntp-service specify
        set ntp-server1 10.20.10.11
        set ntp-server2 10.20.10.12
        config options
            edit 1
                set code 66
                set type string
                set value "https://10.20.40.10/prov"
            next
        end
    next
    edit 60
        set lease-time 14400
        set default-gateway 192.168.61.1
        set netmask 255.255.255.0
        set interface "GUEST"
        config ip-range
            edit 1
                set start-ip 192.168.61.50
                set end-ip 192.168.61.250
            next
        end
        set dns-service specify
        set dns-server1 9.9.9.9
        set dns-server2 149.112.112.112
    next
end

# --------------------------------------------------------------------
# 5. Addresses
# Mifflinburg and FQDN objects are copied from wds-mfb-fw01, same names.
# --------------------------------------------------------------------
config firewall address
    edit "HOST-PEER-MFB"
        set comment "Mifflinburg firewall, public"
        set subnet 198.51.100.18 255.255.255.255
    next
    edit "NET-MFB-OFFICE"
        set subnet 10.20.20.0 255.255.254.0
    next
    edit "NET-MFB-MGMT"
        set subnet 10.20.99.0 255.255.255.0
    next
    edit "HOST-wds-dc01"
        set subnet 10.20.10.11 255.255.255.255
    next
    edit "HOST-wds-dc02"
        set subnet 10.20.10.12 255.255.255.255
    next
    edit "HOST-wds-file01"
        set subnet 10.20.10.20 255.255.255.255
    next
    edit "HOST-wds-compose01"
        set comment "Document composition, print-ready AFP"
        set subnet 10.20.10.31 255.255.255.255
    next
    edit "HOST-wds-mes01"
        set comment "Job and piece tracking"
        set subnet 10.20.10.34 255.255.255.255
    next
    edit "HOST-wds-siem01"
        set subnet 10.20.10.45 255.255.255.255
    next
    edit "HOST-wds-patch01"
        set comment "WSUS"
        set subnet 10.20.10.50 255.255.255.255
    next
    edit "HOST-wds-backup01"
        set comment "Veeam"
        set subnet 10.20.10.60 255.255.255.255
    next
    edit "HOST-wds-pbx01"
        set subnet 10.20.40.10 255.255.255.255
    next
    edit "HOST-wds-nvr01"
        set subnet 10.20.50.10 255.255.255.255
    next
    edit "HOST-wds-door01"
        set comment "Badge system server"
        set subnet 10.20.50.12 255.255.255.255
    next
    edit "HOST-wds-wlc01"
        set comment "Wireless controller"
        set subnet 10.20.99.20 255.255.255.255
    next
    edit "HOST-wds-mon01"
        set comment "SNMP/ping monitoring"
        set subnet 10.20.99.30 255.255.255.255
    next
    edit "FQDN-AIS-CONNECT1"
        set type fqdn
        set comment "Inserter vendor remote support"
        set fqdn "connect1.aisinserting.com"
    next
    edit "FQDN-AIS-CONNECT2"
        set type fqdn
        set comment "Inserter vendor remote support"
        set fqdn "connect2.aisinserting.com"
    next
    edit "FQDN-METER-REFILL"
        set type fqdn
        set comment "Postage refill"
        set fqdn "refill.tricountymeter.com"
    next
    edit "FQDN-EDR-INGEST"
        set type fqdn
        set comment "EDR agent"
        set fqdn "ingest-us.sentrypointedr.com"
    next
    edit "NET-MIL-SERVERS"
        set subnet 10.30.10.0 255.255.255.0
    next
    edit "NET-MIL-OFFICE"
        set subnet 10.30.20.0 255.255.255.0
    next
    edit "NET-MIL-PROD"
        set subnet 10.30.30.0 255.255.255.0
    next
    edit "NET-MIL-VOICE"
        set subnet 10.30.40.0 255.255.255.0
    next
    edit "NET-MIL-MGMT"
        set subnet 10.30.99.0 255.255.255.0
    next
    edit "NET-MIL-GUEST"
        set subnet 192.168.61.0 255.255.255.0
    next
    edit "NET-MIL-PROD-DHCP"
        set type iprange
        set comment "PROD operator stations, DHCP range"
        set start-ip 10.30.30.101
        set end-ip 10.30.30.130
    next
    edit "HOST-mil-spool01"
        set comment "Print spool"
        set subnet 10.30.10.11 255.255.255.255
    next
    edit "HOST-mil-off-mrios"
        set comment "Site manager PC, DHCP reservation"
        set subnet 10.30.20.51 255.255.255.255
    next
    edit "HOST-mil-off-shift"
        set comment "Shift desk PC, DHCP reservation"
        set subnet 10.30.20.52 255.255.255.255
    next
    edit "HOST-mil-prn01"
        set comment "Cut-sheet press"
        set subnet 10.30.30.21 255.255.255.255
    next
    edit "HOST-mil-prn02"
        set comment "Cut-sheet press"
        set subnet 10.30.30.22 255.255.255.255
    next
    edit "HOST-mil-ins01"
        set comment "AIS inserter"
        set subnet 10.30.30.31 255.255.255.255
    next
    edit "HOST-mil-ins02"
        set comment "AIS inserter"
        set subnet 10.30.30.32 255.255.255.255
    next
    edit "HOST-mil-ins03"
        set comment "AIS inserter, flats line"
        set subnet 10.30.30.33 255.255.255.255
    next
    edit "HOST-mil-meter01"
        set comment "Postage meter"
        set subnet 10.30.30.41 255.255.255.255
    next
    edit "HOST-ais-laptop"
        set comment "AIS commissioning laptop. Leaves 12/18/2026"
        set subnet 10.30.30.50 255.255.255.255
    next
    edit "HOST-mil-cam01"
        set comment "Dock door"
        set subnet 10.30.50.31 255.255.255.255
    next
    edit "HOST-mil-cam02"
        set comment "Dock interior"
        set subnet 10.30.50.32 255.255.255.255
    next
    edit "HOST-mil-cam03"
        set comment "Main entrance"
        set subnet 10.30.50.33 255.255.255.255
    next
    edit "HOST-mil-cam04"
        set comment "Press room"
        set subnet 10.30.50.34 255.255.255.255
    next
    edit "HOST-mil-cam05"
        set comment "Inserter line east"
        set subnet 10.30.50.35 255.255.255.255
    next
    edit "HOST-mil-cam06"
        set comment "Inserter line west"
        set subnet 10.30.50.36 255.255.255.255
    next
    edit "HOST-mil-cam07"
        set comment "Tray staging"
        set subnet 10.30.50.37 255.255.255.255
    next
    edit "HOST-mil-cam08"
        set comment "Waste/shred cage"
        set subnet 10.30.50.38 255.255.255.255
    next
    edit "HOST-mil-door01"
        set comment "Badge panel"
        set subnet 10.30.50.21 255.255.255.255
    next
    edit "HOST-wds-mil-fw01"
        set comment "Milton firewall, MGMT address"
        set subnet 10.30.99.1 255.255.255.255
    next
    edit "HOST-mil-sw01"
        set comment "Core/access switch"
        set subnet 10.30.99.2 255.255.255.255
    next
    edit "HOST-mil-sw02"
        set comment "Plant floor switch"
        set subnet 10.30.99.3 255.255.255.255
    next
    edit "HOST-mil-ap01"
        set comment "AP office"
        set subnet 10.30.99.11 255.255.255.255
    next
    edit "HOST-mil-ap02"
        set comment "AP press room"
        set subnet 10.30.99.12 255.255.255.255
    next
    edit "HOST-mil-ap03"
        set comment "AP inserter line"
        set subnet 10.30.99.13 255.255.255.255
    next
    edit "HOST-mil-ap04"
        set comment "AP dock"
        set subnet 10.30.99.14 255.255.255.255
    next
    edit "HOST-mil-ups01"
        set comment "UPS card"
        set subnet 10.30.99.20 255.255.255.255
    next
end
config firewall addrgrp
    edit "GRP-VPN-PEERS"
        set member "HOST-PEER-MFB"
    next
    edit "GRP-DCS"
        set member "HOST-wds-dc01" "HOST-wds-dc02"
    next
    edit "GRP-AIS-CONNECT"
        set member "FQDN-AIS-CONNECT1" "FQDN-AIS-CONNECT2"
    next
    edit "GRP-MIL-INSERTERS"
        set member "HOST-mil-ins01" "HOST-mil-ins02" "HOST-mil-ins03"
    next
    edit "GRP-MIL-PRINTERS"
        set member "HOST-mil-prn01" "HOST-mil-prn02"
    next
    edit "GRP-MIL-CAMERAS"
        set member "HOST-mil-cam01" "HOST-mil-cam02" "HOST-mil-cam03" "HOST-mil-cam04" "HOST-mil-cam05" "HOST-mil-cam06" "HOST-mil-cam07" "HOST-mil-cam08"
    next
    edit "GRP-MIL-NVR-VIEWERS"
        set member "HOST-mil-off-mrios" "HOST-mil-off-shift"
        set comment "Two PCs only, F-18"
    next
    edit "GRP-MIL-APS"
        set member "HOST-mil-ap01" "HOST-mil-ap02" "HOST-mil-ap03" "HOST-mil-ap04"
    next
    edit "GRP-MIL-MGMT-DEVICES"
        set member "HOST-wds-mil-fw01" "HOST-mil-sw01" "HOST-mil-sw02" "HOST-mil-ap01" "HOST-mil-ap02" "HOST-mil-ap03" "HOST-mil-ap04" "HOST-mil-ups01"
        set comment "Firewall, switches, APs, UPS"
    next
end

# --------------------------------------------------------------------
# 6. Services and the AIS schedule
# SVC-SNMP-161 and SVC-NTP-123 are UDP only, as the flow list asks.
# The built-in SNMP and NTP services also open TCP, and SNMP opens 162.
# --------------------------------------------------------------------
config firewall service custom
    edit "SVC-KPASSWD-464"
        set tcp-portrange 464
        set udp-portrange 464
    next
    edit "SVC-GC-3268"
        set tcp-portrange 3268-3269
    next
    edit "SVC-LDAPS-636"
        set tcp-portrange 636
    next
    edit "SVC-RPC-DYN"
        set tcp-portrange 49152-65535
    next
    edit "SVC-MES-8443"
        set tcp-portrange 8443
    next
    edit "SVC-IPDS-5001"
        set tcp-portrange 5001
    next
    edit "SVC-WSUS-8531"
        set tcp-portrange 8531
    next
    edit "SVC-VEEAM"
        set tcp-portrange 2500-3300 6160 6162
    next
    edit "SVC-WINRM-5986"
        set tcp-portrange 5986
    next
    edit "SVC-FWGUI-10443"
        set tcp-portrange 10443
    next
    edit "SVC-SIP-5060"
        set tcp-portrange 5060-5061
        set udp-portrange 5060-5061
    next
    edit "SVC-RTP"
        set udp-portrange 10000-20000
    next
    edit "SVC-RTSP-554"
        set tcp-portrange 554
    next
    edit "SVC-BADGE-3001"
        set tcp-portrange 3001
    next
    edit "SVC-CAPWAP"
        set udp-portrange 5246-5247
    next
    edit "SVC-SNMP-161"
        set udp-portrange 161
    next
    edit "SVC-NTP-123"
        set udp-portrange 123
    next
end
config firewall service group
    edit "SG-AD-CLIENT"
        set member "DNS" "NTP" "KERBEROS" "LDAP" "SMB" "DCE-RPC" "SVC-KPASSWD-464" "SVC-GC-3268" "SVC-LDAPS-636" "SVC-RPC-DYN"
        set comment "Domain member to DC, incl. DNS and NTP"
    next
end
config firewall schedule onetime
    edit "SCH-AIS-COMMISSIONING"
        set start 00:00 2026/12/07
        set end 23:59 2026/12/18
    next
end

# --------------------------------------------------------------------
# 7. Inspection profiles
# Copied line for line from wds-mfb-fw01, running config 11/16/2026.
# --------------------------------------------------------------------
config antivirus profile
    edit "WDS-AV"
        set comment "Standard rev 3"
        config http
            set av-scan block
        end
        config ftp
            set av-scan block
        end
        config imap
            set av-scan block
        end
        config pop3
            set av-scan block
        end
        config smtp
            set av-scan block
        end
    next
end
config webfilter profile
    edit "WDS-WF-OFFICE"
        set comment "Standard rev 3"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 86
                    set action block
                next
                edit 4
                    set category 88
                    set action block
                next
                edit 5
                    set category 90
                    set action block
                next
                edit 6
                    set category 91
                    set action block
                next
                edit 7
                    set category 59
                    set action block
                next
                edit 8
                    set category 72
                    set action block
                next
                edit 9
                    set category 83
                    set action block
                next
                edit 10
                    set category 14
                    set action block
                next
                edit 11
                    set category 8
                    set action block
                next
                edit 12
                    set category 11
                    set action block
                next
            end
        end
    next
    edit "WDS-WF-GUEST"
        set comment "Standard rev 3"
        config ftgd-wf
            unset options
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 86
                    set action block
                next
                edit 4
                    set category 59
                    set action block
                next
                edit 5
                    set category 72
                    set action block
                next
                edit 6
                    set category 83
                    set action block
                next
                edit 7
                    set category 14
                    set action block
                next
                edit 8
                    set category 8
                    set action block
                next
            end
        end
    next
end
config dnsfilter profile
    edit "WDS-DNSF"
        set comment "Standard rev 3"
        config ftgd-dns
            set options error-allow
            config filters
                edit 1
                    set category 26
                    set action block
                next
                edit 2
                    set category 61
                    set action block
                next
                edit 3
                    set category 88
                    set action block
                next
                edit 4
                    set category 90
                    set action block
                next
            end
        end
        set block-botnet enable
    next
end
config ips sensor
    edit "WDS-IPS-EGRESS"
        set comment "Internet-bound traffic"
        set block-malicious-url enable
        set scan-botnet-connections block
        config entries
            edit 1
                set severity medium high critical
                set status enable
                set action block
            next
        end
    next
    edit "WDS-IPS-SITE"
        set comment "Inter-VLAN and site-to-site"
        config entries
            edit 1
                set severity high critical
                set status enable
                set action block
            next
        end
    next
end
config application list
    edit "WDS-APP-STD"
        set comment "Standard rev 3"
        set other-application-log enable
        config entries
            edit 1
                set category 2 6 7
                set action block
            next
        end
    next
end
config firewall ssl-ssh-profile
    edit "WDS-CERT-INSPECT"
        set comment "Certificate inspection, no decryption"
        config https
            set ports 443
            set status certificate-inspection
        end
        config ftps
            set status disable
        end
        config imaps
            set status disable
        end
        config pop3s
            set status disable
        end
        config smtps
            set status disable
        end
        config ssh
            set status disable
        end
    next
end

# --------------------------------------------------------------------
# 8. Tunnel to Mifflinburg (ITS-014 section 6)
# --------------------------------------------------------------------
config vpn ipsec phase1-interface
    edit "VPN-MFB"
        set interface "wan1"
        set ike-version 2
        set keylife 28800
        set peertype any
        set net-device disable
        set proposal aes256gcm-prfsha384
        set comments "Milton to Mifflinburg, ITS-014 rev 3"
        set dhgrp 20
        set dpd on-idle
        set remote-gw 198.51.100.18
        set psksecret "<<VAULT:VPN-PSK-MFB-MIL>>"
    next
end
config vpn ipsec phase2-interface
    edit "VPN-MFB"
        set phase1name "VPN-MFB"
        set proposal aes256gcm
        set pfs enable
        set dhgrp 20
        set auto-negotiate enable
        set keylifeseconds 3600
        set src-subnet 10.30.0.0 255.255.0.0
        set dst-subnet 10.20.0.0 255.255.0.0
    next
end
config system interface
    edit "VPN-MFB"
        set alias "Mifflinburg"
    next
end

# --------------------------------------------------------------------
# 9. Routes
# --------------------------------------------------------------------
config router static
    edit 1
        set gateway 203.0.113.41
        set device "wan1"
        set comment "Default"
    next
    edit 2
        set dst 10.20.0.0 255.255.0.0
        set device "VPN-MFB"
        set comment "Mifflinburg"
    next
    edit 3
        set dst 10.20.0.0 255.255.0.0
        set distance 254
        set blackhole enable
        set comment "Hold MFB traffic when tunnel is down"
    next
end

# --------------------------------------------------------------------
# 10. What the outside can reach (ITS-014 section 9)
# Loaded before wan1 is plugged in.
# --------------------------------------------------------------------
config firewall local-in-policy
    edit 1
        set intf "wan1"
        set srcaddr "GRP-VPN-PEERS"
        set dstaddr "all"
        set action accept
        set service "IKE" "ESP"
        set schedule "always"
        set comments "VPN peers only"
    next
    edit 99
        set intf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action deny
        set service "ALL"
        set schedule "always"
        set comments "Nothing else to the box from outside"
    next
end

# --------------------------------------------------------------------
# 11. Policies
# Policy 100+n carries flow F-n.
# No policy for F-10 and F-30 (declined) or F-31 (withdrawn).
# No policy for F-25: the RADIUS request comes from the firewall itself,
# and policies do not apply to that. Mifflinburg policy 325 filters it.
# The same is true of the firewall part of F-22 and F-23.
# --------------------------------------------------------------------
config firewall policy
    edit 101
        set name "MIL-MFB-AD"
        set srcintf "OFFICE" "PROD" "SERVERS"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SG-AD-CLIENT"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-01 Logon, DNS, time"
    next
    edit 102
        set name "OFFICE-MFB-FILE"
        set srcintf "OFFICE"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-OFFICE"
        set dstaddr "HOST-wds-file01"
        set schedule "always"
        set service "SMB"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-02 Shared drives"
    next
    edit 103
        set name "OFFICE-MFB-MES"
        set srcintf "OFFICE"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-OFFICE"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-03 Job tracking screens"
    next
    edit 104
        set name "PROD-MFB-MES"
        set srcintf "PROD"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-PROD"
        set dstaddr "HOST-wds-mes01"
        set schedule "always"
        set service "HTTPS" "SVC-MES-8443"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-04 Operator screens and piece scans"
    next
    edit 105
        set name "MFB-SERVERS-SFTP"
        set srcintf "VPN-MFB"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "HOST-wds-compose01"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "SSH"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-05 Print-ready AFP and insert run files. Live client data"
    next
    edit 106
        set name "SERVERS-PROD-IPDS"
        set srcintf "SERVERS"
        set dstintf "PROD"
        set action accept
        set srcaddr "HOST-mil-spool01"
        set dstaddr "GRP-MIL-PRINTERS"
        set schedule "always"
        set service "SVC-IPDS-5001" "SVC-SNMP-161"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-06 Print and press status"
    next
    edit 107
        set name "PROD-SERVERS-RUNFILES"
        set srcintf "PROD"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "GRP-MIL-INSERTERS"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "SMB"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-07 Inserters pick up run files"
    next
    edit 108
        set name "PROD-WAN-AISCONNECT"
        set srcintf "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "GRP-MIL-INSERTERS"
        set dstaddr "GRP-AIS-CONNECT"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
        set comments "F-08 AIS remote support, outbound only"
    next
    edit 109
        set name "PROD-WAN-METER"
        set srcintf "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-mil-meter01"
        set dstaddr "FQDN-METER-REFILL"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
        set comments "F-09 Postage refill"
    next
    edit 111
        set name "OFFICE-WAN-WEB"
        set srcintf "OFFICE"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-MIL-OFFICE"
        set dstaddr "all"
        set schedule "always"
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set av-profile "WDS-AV"
        set webfilter-profile "WDS-WF-OFFICE"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
        set comments "F-11 Web for office staff"
    next
    edit 112
        set name "MIL-WAN-EDR"
        set srcintf "SERVERS" "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-mil-spool01" "NET-MIL-PROD-DHCP"
        set dstaddr "FQDN-EDR-INGEST"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set ips-sensor "WDS-IPS-EGRESS"
        set logtraffic all
        set nat enable
        set comments "F-12 EDR agent check-in"
    next
    edit 113
        set name "VOICE-MFB-PHONES"
        set srcintf "VOICE"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-VOICE"
        set dstaddr "HOST-wds-pbx01"
        set schedule "always"
        set service "SVC-SIP-5060" "SVC-RTP" "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-13 Phones register, audio, provisioning"
    next
    edit 114
        set name "MFB-VOICE-CALLS"
        set srcintf "VPN-MFB"
        set dstintf "VOICE"
        set action accept
        set srcaddr "HOST-wds-pbx01"
        set dstaddr "NET-MIL-VOICE"
        set schedule "always"
        set service "SVC-SIP-5060" "SVC-RTP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-14 Inbound calls to phones"
    next
    edit 115
        set name "VOICE-MFB-NTP"
        set srcintf "VOICE"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-VOICE"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "SVC-NTP-123"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-15 Phone clocks"
    next
    edit 116
        set name "MFB-FACILITY-VIDEO"
        set srcintf "VPN-MFB"
        set dstintf "FACILITY"
        set action accept
        set srcaddr "HOST-wds-nvr01"
        set dstaddr "GRP-MIL-CAMERAS"
        set schedule "always"
        set service "SVC-RTSP-554" "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-16 Recorder pulls video"
    next
    edit 117
        set name "FACILITY-MFB-BADGE"
        set srcintf "FACILITY"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "HOST-mil-door01"
        set dstaddr "HOST-wds-door01"
        set schedule "always"
        set service "SVC-BADGE-3001"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-17 Badge panel to badge server"
    next
    edit 118
        set name "OFFICE-MFB-NVR"
        set srcintf "OFFICE"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "GRP-MIL-NVR-VIEWERS"
        set dstaddr "HOST-wds-nvr01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-18 View Milton cameras. Two PCs only"
    next
    edit 119
        set name "GUEST-WAN-WEB"
        set srcintf "GUEST"
        set dstintf "wan1"
        set action accept
        set srcaddr "NET-MIL-GUEST"
        set dstaddr "all"
        set schedule "always"
        set service "DNS" "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set webfilter-profile "WDS-WF-GUEST"
        set dnsfilter-profile "WDS-DNSF"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
        set comments "F-19 Guest Wi-Fi"
    next
    edit 120
        set name "MFB-MGMT-ADMIN"
        set srcintf "VPN-MFB"
        set dstintf "MGMT"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-MIL-MGMT"
        set schedule "always"
        set service "SSH" "HTTPS" "SVC-FWGUI-10443" "PING"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-20 Admin of firewall, switches, APs, UPS"
    next
    edit 121
        set name "MFB-MGMT-MONITOR"
        set srcintf "VPN-MFB"
        set dstintf "MGMT"
        set action accept
        set srcaddr "HOST-wds-mon01"
        set dstaddr "NET-MIL-MGMT"
        set schedule "always"
        set service "SVC-SNMP-161" "PING"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-21 Monitoring"
    next
    edit 122
        set name "MGMT-MFB-SYSLOG"
        set srcintf "MGMT"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "GRP-MIL-MGMT-DEVICES"
        set dstaddr "HOST-wds-siem01"
        set schedule "always"
        set service "SYSLOG"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-22 Syslog"
    next
    edit 123
        set name "MGMT-MFB-DNSNTP"
        set srcintf "MGMT"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "GRP-MIL-MGMT-DEVICES"
        set dstaddr "GRP-DCS"
        set schedule "always"
        set service "DNS" "SVC-NTP-123"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-23 Time and names"
    next
    edit 124
        set name "MGMT-MFB-CAPWAP"
        set srcintf "MGMT"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "GRP-MIL-APS"
        set dstaddr "HOST-wds-wlc01"
        set schedule "always"
        set service "SVC-CAPWAP"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-24 APs to controller"
    next
    edit 126
        set name "MFB-SERVERS-BACKUP"
        set srcintf "VPN-MFB"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "HOST-wds-backup01"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "SMB" "SVC-VEEAM"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-26 Nightly backup"
    next
    edit 127
        set name "MIL-MFB-WSUS"
        set srcintf "OFFICE" "PROD" "SERVERS"
        set dstintf "VPN-MFB"
        set action accept
        set srcaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set dstaddr "HOST-wds-patch01"
        set schedule "always"
        set service "SVC-WSUS-8531"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-27 Windows updates"
    next
    edit 128
        set name "MFB-MIL-SUPPORT"
        set srcintf "VPN-MFB"
        set dstintf "OFFICE" "PROD" "SERVERS"
        set action accept
        set srcaddr "NET-MFB-MGMT"
        set dstaddr "NET-MIL-OFFICE" "NET-MIL-PROD" "NET-MIL-SERVERS"
        set schedule "always"
        set service "RDP" "SVC-WINRM-5986"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-28 Desktop and server support"
    next
    edit 129
        set name "PROD-WAN-AISLAPTOP"
        set srcintf "PROD"
        set dstintf "wan1"
        set action accept
        set srcaddr "HOST-ais-laptop"
        set dstaddr "all"
        set schedule "SCH-AIS-COMMISSIONING"
        set schedule-timeout enable
        set service "HTTP" "HTTPS"
        set utm-status enable
        set ssl-ssh-profile "WDS-CERT-INSPECT"
        set av-profile "WDS-AV"
        set webfilter-profile "WDS-WF-OFFICE"
        set ips-sensor "WDS-IPS-EGRESS"
        set application-list "WDS-APP-STD"
        set logtraffic all
        set nat enable
        set comments "F-29 AIS commissioning, 12/7/2026 through 12/18/2026 only"
    next
    edit 132
        set name "MFB-SERVERS-STATUS"
        set srcintf "VPN-MFB"
        set dstintf "SERVERS"
        set action accept
        set srcaddr "NET-MFB-OFFICE"
        set dstaddr "HOST-mil-spool01"
        set schedule "always"
        set service "HTTPS"
        set utm-status enable
        set ips-sensor "WDS-IPS-SITE"
        set logtraffic all
        set comments "F-32 Job status page for client services"
    next
    edit 999
        set name "DENY-ALL-LOG"
        set srcintf "any"
        set dstintf "any"
        set action deny
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set logtraffic all
        set comments "Keep last"
    next
end

# --------------------------------------------------------------------
# 12. Time, SNMP, RADIUS, syslog
# Everything the firewall sends to Mifflinburg leaves from 10.30.99.1.
# No SNMP traps: no flow for UDP 162 is on the list.
# --------------------------------------------------------------------
config system ntp
    set ntpsync enable
    set type custom
    config ntpserver
        edit 1
            set server "10.20.10.11"
        next
        edit 2
            set server "10.20.10.12"
        next
    end
    set source-ip 10.30.99.1
end
config system snmp sysinfo
    set status enable
    set description "Milton edge firewall"
    set contact-info "it@whitedeerstatement.com"
    set location "Milton IDF, rack 1"
end
config system snmp user
    edit "wds-mon"
        set source-ip 10.30.99.1
        set security-level auth-priv
        set auth-proto sha256
        set auth-pwd "<<VAULT:SNMPV3-WDSMON-AUTH>>"
        set priv-proto aes256
        set priv-pwd "<<VAULT:SNMPV3-WDSMON-PRIV>>"
    next
end

… (the rest is in the original file)
```
