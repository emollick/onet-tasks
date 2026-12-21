# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Store\_118\_fix\_design.docx

[Open the file](output/Store_118_fix_design.docx) · Word document, 168 KB

For the change board on Monday 20 April 2026, and the device owners. Window: Thursday 23 April, 10 PM to 4 AM. Version 1.0, 17 April 2026. The switch commands are in SW-118-01_change_2026-04-23.txt.

#### 1. In short

Today any office PC at store 118 can reach every device on the shared device network, and from one hacked camera we reached the scales, the refrigeration controller and two HQ servers. On 23 April we patch what can be patched (12 cameras, 5 printers, 2 UPS cards and the switch) and move 26 devices into six closed segments. After that each device can only talk to the systems its owner listed. The refrigeration controller keeps its address and gets the old segment to itself.

(picture)

What can talk to what after the change. Not drawn: ping from PRTG to everything, admin from the jump host, the monthly Nessus scan, and email, name lookups and HQ time going out. Section 4 has every rule.

##### What the board is asked to approve

1.  **The window**, including one outage of about 20 minutes for the whole store (10:10 to 10:30 PM) while the switch restarts. Registers and phones are down too. The POS settings are not touched; Kathryn, please confirm the restart does not need its own PCI-07 change.

2.  **The risk that stays**: the door controller until 5 May, the refrigeration controller until October 2026 and the scales until February 2027 stay vulnerable inside their segments (section 7).

3.  **The segment numbers** 210 to 215 as the pattern for all 41 stores, so that the standard can be updated before this is copied.

##### One thing to settle before Thursday

The switch has a second full-admin account, **lm-store**. The standard allows only netadmin, and nothing in the folder explains it. The flaw in D-09 is used to create accounts like this, and the switch has been open to it. **Sergio: whose is it, and since when?** If nobody can say, treat it as a possible break-in and look into that before this change. If it is ours, it is removed on the night.

##### Where this differs from NET-STD-014, for the board to note

The scales need an access list on their ports, a type the standard does not name; it is called ACL-SCALES-PORT. Port 24 keeps the "DO NOT BOUNCE" warning in its description. Office and access point ports (1 to 4, 19 to 22) still lack BPDU guard; they are outside this change and need their own.

#### 2. What we do about each finding

| **ID** | **What it is**                                    | **What we do**                                                                                                                                                                                                                                     | **After the night**                     |
|--------|---------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------|
| D-01   | Refrigeration controller (E2)                     | No fix exists. It stays at its address, alone in VLAN 20. Only UltraSite and Frostline can reach it, on 1025. Thomas checks that our March test file is gone.                                                                                      | **Boxed in** until the E3, Oct 2026     |
| D-02   | 12 cameras, takeover with no login                | Firmware 6.50.5.21 on all 12, including CAM-118-12, which runs a different version today. CAM-118-04 gets a factory reset first, because we had root on it. Only the NVR and the jump host can open a camera, and cameras cannot reach each other. | **Closed**                              |
| D-03   | Cameras, shared root password                     | A different root password on each camera, kept in the vault. The NVR gets its own non-root login. HTTP off.                                                                                                                                        | **Closed**                              |
| D-04   | 5 scales, Windows file sharing and remote desktop | No usable fix. File sharing (445) only from the scale server, remote desktop from nobody. Between scales only the sync on 5010, so one infected scale cannot reach the others on 445.                                                              | **Boxed in** until new scales, Feb 2027 |
| D-05   | 3 label printers                                  | Firmware V75.20.21Z, new panel PIN. Print port 9100 only from the label server.                                                                                                                                                                    | **Closed**                              |
| D-06   | 2 laser printers                                  | Firmware 5.7.1.1, admin password set. Port 9100 only from the print server. HP web services off, and the calls to HP blocked.                                                                                                                      | **Closed**                              |
| D-07   | 2 UPS cards                                       | Firmware AOS 7.0.8, new login, SNMPv3. Telnet, HTTP and the old SNMP off.                                                                                                                                                                          | **Closed**                              |
| D-08   | Door controller                                   | The weak web page can only be opened from the jump host (and the scanner). The integrator loads 1.297 on 5 May.                                                                                                                                    | **Boxed in** until Tue 5 May            |
| D-09   | Switch, web page takeover                         | Software 16.12.10a. Web page off for good.                                                                                                                                                                                                         | **Closed**                              |
| D-10   | Switch, Smart Install, telnet, old SNMP           | All three off. SSH only from the jump host and the backup server, SNMPv3 only from PRTG. The passwords we pulled in March are replaced: netadmin, enable and the TACACS+ key.                                                                      | **Closed**                              |
| D-11   | Flat network                                      | Six new segments plus the old one for the E2, each with lists in both directions. Old DVR port and other unused ports shut.                                                                                                                        | **Closed**                              |

If a firmware load fails on the night, the device still moves behind its access list and is patched later. The finding then stays open, boxed in.

#### 3. Old and new addresses

| **VLAN** | **Name**      | **What is in it** | **Gateway**  | **Why on its own**                                   |
|----------|---------------|-------------------|--------------|------------------------------------------------------|
| 20       | STORE-DEVICES | E2 only           | 10.118.20.1  | Address must not change (Thomas)                     |
| 210      | CAMERAS       | 12 cameras        | 10.118.210.1 | Only ever talk to the NVR                            |
| 211      | NVR           | NVR               | 10.118.211.1 | The one box people open, kept apart from the cameras |
| 212      | SCALES        | 5 scales          | 10.118.212.1 | Cannot be patched                                    |
| 213      | PRINTERS      | 3 label, 2 laser  | 10.118.213.1 | Jobs come from two servers only                      |
| 214      | UPS           | 2 UPS cards       | 10.118.214.1 | Can cut power to the switch and the NVR              |
| 215      | DOOR          | Door controller   | 10.118.215.1 | Vulnerable until 5 May                               |

Mask is 255.255.255.0 everywhere. The last number stays the same, except for the NVR: the standard starts fixed addresses at .10, so .5 is not allowed.

| **Device**  | **Port** | **Old**       | **New**        | **Device**  | **Port** | **Old**      | **New**            |
|-------------|----------|---------------|----------------|-------------|----------|--------------|--------------------|
| REFR-118-01 | 24       | 10.118.20.10  | no change      | SC-118-01   | 40       | 10.118.20.31 | 10.118.212.31      |
| NVR-118-01  | 39       | 10.118.20.5   | 10.118.211.10  | SC-118-02   | 41       | 10.118.20.32 | 10.118.212.32      |
| CAM-118-01  | 25       | 10.118.20.101 | 10.118.210.101 | SC-118-03   | 42       | 10.118.20.33 | 10.118.212.33      |
| CAM-118-02  | 26       | 10.118.20.102 | 10.118.210.102 | SC-118-04   | 43       | 10.118.20.34 | 10.118.212.34      |
| CAM-118-03  | 27       | 10.118.20.103 | 10.118.210.103 | SC-118-05   | 44       | 10.118.20.35 | 10.118.212.35      |
| CAM-118-04  | 28       | 10.118.20.104 | 10.118.210.104 | LBL-118-01  | 45       | 10.118.20.41 | 10.118.213.41      |
| CAM-118-05  | 29       | 10.118.20.105 | 10.118.210.105 | LBL-118-02  | 46       | 10.118.20.42 | 10.118.213.42      |
| CAM-118-06  | 30       | 10.118.20.106 | 10.118.210.106 | LBL-118-03  | 47       | 10.118.20.43 | 10.118.213.43      |
| CAM-118-07  | 31       | 10.118.20.107 | 10.118.210.107 | PRN-118-01  | 5        | 10.118.20.51 | 10.118.213.51      |
| CAM-118-08  | 32       | 10.118.20.108 | 10.118.210.108 | PRN-118-02  | 6        | 10.118.20.52 | 10.118.213.52      |
| CAM-118-09  | 33       | 10.118.20.109 | 10.118.210.109 | UPS-118-01  | 17       | 10.118.20.61 | 10.118.214.61      |
| CAM-118-10  | 34       | 10.118.20.110 | 10.118.210.110 | UPS-118-02  | 18       | 10.118.20.62 | 10.118.214.62      |
| CAM-118-11  | 35       | 10.118.20.111 | 10.118.210.111 | DOOR-118-01 | 23       | 10.118.20.71 | 10.118.215.71      |
| CAM-118-12  | 36       | 10.118.20.112 | 10.118.210.112 | DVR-118-OLD | 38       | 10.118.20.6  | retired, port shut |
| SW-118-01   | \-       | 10.118.99.1   | no change      |             |          |              |                    |

Port numbers are Gi1/0/x.

#### 4. What may talk to what, and why

Everything not in this table is blocked and logged. Replies are allowed in every case. "Starts" is the side that opens the conversation; the other side cannot open one back.

[TABLE]

##### What stops working on purpose

- Office PC 10.118.10.22 opening cameras CAM-118-09 and -10 directly (39 times in the past month, last on 7 April).

- Remote desktop to the scales, and PCs printing straight to the laser printers (none since Keisha moved them on 2 April).

- Laser printers calling HP, and cameras asking an internet clock for the time.

- Plain web (80) and telnet to the UPS cards. Use HTTPS or SSH from the jump host.

- A device pinging its own gateway. Do not use that as a test on the night, use the ping from PRTG.

Three of these flows stay inside VLAN 20 today, so the flow export cannot confirm them: NVR to cameras, NVR to UPS-118-02, and scale to scale. Their ports come from the owners' emails only. They are first in line for testing on the night.

#### 5. Order of work

##### Ready before Thursday 10 PM

| **Who** | **What**                                                                                                                                                                                                                                                                                                                                                                   |
|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Sergio  | Answer on lm-store. Confirm the VLAN 99 gateway is up (no port is in that VLAN, yet logins and logging use it). 16.12.10a and a 16.12.5b copy on the switch, checked. New secrets in the vault. What account the config backup logs in with, as netadmin changes. DHCP reservation for 10.118.10.21, the rule depends on it.                                               |
| Samuel  | SNMPv3 users in PRTG: **prtg-switch** and **prtg-ups** (SHA, AES-128). PRTG and Nessus lists with the new addresses, **with the five new scale addresses and the E2 on the Nessus skip list** before the scan on Sunday 3 May. Delete the ping of the old DVR. PRTG alerts for the store paused for the night.                                                             |
| Janet   | 12 camera passwords in the vault. Set the NVR to pull video over TCP, the rule covers 554 and not separate UDP streams. Tell the LP desks and Janice Vargas that the NVR address changes. Ask the integrator how he loads firmware on 5 May: a laptop in the store will no longer reach the controller, so it has to come from the jump host or the access control server. |
| Keisha  | Firmware and new addresses for 5 printers ready on the jump host. List of where scale addresses are stored (scale server, and each scale's list of the other four).                                                                                                                                                                                                        |
| Thomas  | UltraSite on hold 10:00 to 10:50 PM. Tell Frostline. Someone to call if the E2 shows an alarm meanwhile.                                                                                                                                                                                                                                                                   |

##### The night

| **Time** | **What**                                                                                                                                                      | **Who**               | **File part**  | **Out of service**                     |
|----------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|----------------|----------------------------------------|
| 10:00    | Checks and "before" picture. UltraSite on hold. Registers closed out                                                                                          | Sergio, Thomas        | 0              |                                        |
| 10:10    | Switch software and restart. Keisha keeps an eye on the E2 panel. Use mobiles, store phones are down                                                          | Sergio                | 1              | **Whole store, 20 min**                |
| 10:30    | Everything back up? E2 polled twice? Hold off by 10:50                                                                                                        | Sergio, Thomas        | 1              | If it fails: back to old software      |
| 10:45    | Switch's own fixes, then build the new segments (nothing moves yet)                                                                                           | Sergio, Samuel        | 2, 3           |                                        |
| 10:45    | Firmware and settings while still on the old network: UPS cards (UPS-118-02 first), cameras                                                                   | Samuel, Janet         |                | Each for a few minutes as it restarts  |
| 11:05    | Scales: new addresses at the scale, 5 min each, then Sergio moves the ports. Restart one scale to see that the address sticks, the write filter could undo it | Keisha, Sergio        | 4A             | Scales, 35 min                         |
| 11:40    | Scale test: one price, totals, sync, one file copy from the server on 445                                                                                     | Keisha                |                | **By 12:30: works, or scales go back** |
| 12:10    | Cameras, NVR and UPS cards get new addresses and move together. NVR camera list and PowerChute, both ends, updated                                            | Janet, Samuel, Sergio | 4B             | No recording, about 40 min             |
| 12:10    | Printer firmware and settings                                                                                                                                 | Keisha                |                |                                        |
| 12:50    | Door controller                                                                                                                                               | Janet, Sergio         | 4C             | Doors still work                       |
| 1:00     | Printers get new addresses and move. Servers updated                                                                                                          | Keisha, Sergio        | 4D             | Printers, 15 min                       |
| 1:15     | Close VLAN 20 around the E2, shut unused ports. Thomas watches two polls. Not done by 1:30: wait until 2:15                                                   | Sergio, Thomas        | 5              | None expected                          |
| **1:45** | **Hands off until 2:15. Scale job runs 2:00 to 2:08**                                                                                                         | Everyone              |                | None                                   |
| 2:15     | Keisha confirms all five scales have the new file. If not: run the job again, then move the scales back and run it once more                                  | Keisha                | A, B1          | 30 min if scales go back               |
| 2:20     | All checks in section 6                                                                                                                                       | Everyone              | 6              |                                        |
| **2:45** | **Keep or back out.** Keep: save the config. Back out: 60 min, done by 3:45                                                                                   | Sergio, Emily         | 7, or back-out |                                        |

**Back-out.** The change file can put back one group at a time: scales, video with UPS, door, printers. The owner then puts the old address back too. The old config stays in the switch's startup memory until the save at the end. If any group goes back to VLAN 20, the list around the E2 has to come off as well, so D-01 stays open until that group has moved. The web page, Smart Install and telnet stay off either way.

#### 6. How we check it worked

| **Must work** | **How**                                                                                                                    | **Who**        |
|---------------|----------------------------------------------------------------------------------------------------------------------------|----------------|
| Scales        | All five have Friday's price file, take a price change (5001), send totals (5002) and sync (5010)                          | Keisha         |
| E2            | Two UltraSite polls in a row after 1:15, and a test alarm email. Frostline connects once over VPN, that night or on Friday | Thomas         |
| Video         | 12 live pictures in the NVR, right time on each. One LP desk and 10.118.10.21 can watch. Test email arrives                | Janet          |
| PowerChute    | NVR shows UPS-118-02 as connected over 443, and gets its status. No real shutdown test                                     | Samuel, Janet  |
| UPS cards     | PRTG reads both with SNMPv3, a test trap arrives                                                                           | Samuel         |
| Door          | Online in the access control server. One badge at the employee entrance                                                    | Janet, Keisha  |
| Printers      | One job per printer from its server, toner status shows, one scan to email from each laser                                 | Keisha         |
| Monitoring    | PRTG pings all 27 devices. Switch answers SNMPv3. Friday: config backup ran                                                | Samuel, Sergio |
| Switch        | Version 16.12.10a, new login works from the jump host, only netadmin left                                                  | Sergio         |

| **Must be blocked**                                                                                               | **From**                                                                         |
|-------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| A camera web page, E2 on 1025, a scale on 445 and 3389, a label printer on 9100, the switch on 80, 443, 23 and 22 | Any office PC (Keisha)                                                           |
| A scale on 445 and 3389, the E2 on 1025, telnet to the switch, the old SNMP strings                               | Jump host (Samuel)                                                               |
| Another camera, a scale, the E2, 10.10.40.35 on 445, 10.10.40.21 on 443: the path we took in March                | Laptop in the port and with the address of CAM-118-04 (Sergio, 5 min)            |
| The other scales on 445 and 3389                                                                                  | Laptop in the port and with the address of SC-118-03 (Sergio, 5 min, after 2:15) |

#### 7. What is still exposed, and until when

[TABLE]

#### 8. Before this goes to the other 40 stores

- **Do not wait for the rollout to turn off the web page and Smart Install elsewhere.** It is block 2A in the change file, three lines with no outage. We suggest a separate change for it now.

- If the old TACACS+ key, switch passwords, SNMP strings or camera root password are used in other stores, they are known there too. Change them.

- Retest store 118 from the office network and from a camera port first, and let the scale job run for a week.

- For each store, change 118 to the store number, then check the device list, ports and store PC against that store. Counts and ports will differ.

## SW-118-01\_change\_2026-04-23.txt

[Open the file](output/SW-118-01_change_2026-04-23.txt) · text, 41 KB

```
! SW-118-01 change file, store 118
! Window: Thu 23 April 2026, 22:00 to 04:00 MDT
! Built from the 10 April capture. Standard: NET-STD-014 rev 3.2
! Order, times and checks are in the design document (Store_118_fix_design.docx)
!
! HOW TO USE THIS FILE
!  - Paste one lettered block at a time. Read the output before the next one.
!  - Work over SSH from the jump host and keep the console cable connected and
!    logged in as your way back.
!  - Fill in the <<MARKERS>> from the vault first. No "?" in any of them, the
!    switch reads it as a request for help:
!      <<SNMP-AUTH>>        new, SNMPv3 user prtg-switch, 8 characters or more
!      <<SNMP-PRIV>>        new, SNMPv3 user prtg-switch, 8 characters or more
!      <<TACACS-KEY>>       new, must also be set for this switch on 10.10.5.15
!      <<NETADMIN-SECRET>>  new
!      <<ENABLE-SECRET>>    new
!      <<OLD-SNMP-RO>>      the RO string in the running config today
!      <<OLD-SNMP-RW>>      the RW string in the running config today
!      <<OLD-TACACS-KEY>>   today's key, back-out only
!  - Do not save to startup before Part 7. Until then the startup config is
!    the untouched old config and is the last-resort back-out.
!  - HANDS OFF 01:45 to 02:15. The 2 AM scale job runs 02:00 to about 02:08.
!  - Gi1/0/24 is the refrigeration controller. Never shut it, never move it.
!  - VLAN 30, its ports and ACL-POS-IN / ACL-POS-OUT are not touched (PCI-07).
!
! ==========================================================================
! PART 0  BEFORE YOU CHANGE ANYTHING                                    22:00
! ==========================================================================
! Ahead of the night: 16.12.10a on flash and its MD5 checked against Cisco's
! download page, a 16.12.5b image on flash as well for the back-out, markers
! filled in.
! Save the output of this block to a file, it is the "before" picture.
terminal length 0
show clock
show version | include Version|uptime|image
dir flash: | include 16.12|free
verify /md5 flash:cat3k_caa-universalk9.16.12.10a.SPA.bin
show archive config differences nvram:startup-config system:running-config
show running-config | include ^username
show logging | include WEBUI|WEBLOGIN|CONFIG_P
show ip interface brief | include Vlan|1/1/1
show interfaces status
show ip arp
show snmp user
! STOP and call if:
!  - The config differences show unsaved changes. Sort those out first, the
!    reload in Part 1 would lose them.
!  - "show running-config | include ^username" lists anything except netadmin
!    and lm-store, or nobody can say what lm-store is for. The web page flaw
!    (D-09) is used to create accounts like that. Treat it as a possible
!    break-in, not as part of this change.
!  - The nightly config backup (10.10.5.41) logs in as netadmin or lm-store.
!    Both change in 2C, so give the backup server its new login first.
!  - The log shows WEBLOGIN_SUCCESS, WEBUI install lines or CONFIG_P "by
!    process SEP_webui_wsma_http" that nobody here did.
!  - Vlan99 is not up/up. The capture shows no port in VLAN 99, yet logins,
!    syslog, time and flow export are all sourced from it.
!
! ==========================================================================
! PART 1  SWITCH SOFTWARE (D-09)                                         22:05
! Whole store offline about 20 minutes, 22:10 to 22:30.
! Thomas must have UltraSite on hold first.
! ==========================================================================
! Done first so that everything after it is never reloaded, and so that the
! old config is still what is in startup.
! 1A  Unpack the image. Nothing goes down yet.
install add file flash:cat3k_caa-universalk9.16.12.10a.SPA.bin
! 1B  TYPE BY HAND. Answer y to the reload question. The switch restarts here.
!     If it does not come back on 16.12.10a, go to back-out E.
install activate
! 1C  After it is back, 22:30. Expect 16.12.10a, the same ports up as before,
!     and the E2 answering a ping.
terminal length 0
show version | include Version|image
show interfaces status
show ip interface brief | include Vlan|1/1/1
ping 10.118.20.10
! 1D  Commit by 22:45. Left uncommitted, the switch reloads itself back to the
!     old version after 2 hours, right before the scale job.
!     Do not run "install remove inactive" tonight.
install commit
show install summary
!
! ==========================================================================
! PART 2  THE SWITCH'S OWN FIXES (D-09, D-10)                            22:45
! ==========================================================================
!
! --------------------------------------------------------------------------
! 2A  Web interface and Smart Install off (D-09, D-10)
! --------------------------------------------------------------------------
configure terminal
no ip http server
no ip http secure-server
no vstack
end
show ip http server status | include status
show vstack config
! Expect: both web servers Disabled, Smart Install disabled.
!
! --------------------------------------------------------------------------
! 2B  SNMPv3 from PRTG only, old strings out (D-10)
! Samuel switches PRTG to user prtg-switch (SHA, AES-128) at the same time.
! --------------------------------------------------------------------------
configure terminal
ip access-list standard ACL-SNMP-PRTG
 remark --- SNMP from PRTG only. S. Reyes, NET-STD-014 ---
 permit 10.10.5.40
 deny   any log
 exit
snmp-server view LM-RO iso included
snmp-server group LM-PRTG v3 priv read LM-RO access ACL-SNMP-PRTG
snmp-server user prtg-switch LM-PRTG v3 auth sha <<SNMP-AUTH>> priv aes 128 <<SNMP-PRIV>>
no snmp-server community <<OLD-SNMP-RO>>
no snmp-server community <<OLD-SNMP-RW>>
end
show snmp user
show running-config | include snmp-server
! Expect: user prtg-switch with SHA and AES128, and no "community" line left.
! The user never shows in the running config, only in "show snmp user".
!
! --------------------------------------------------------------------------
! 2C  New TACACS+ key, enable secret and netadmin secret (D-10)
! The old ones were in the config pulled through Smart Install.
! Set the new key for this switch on 10.10.5.15 first. Keep this session open
! until 2D is tested.
! The "no username" lines ask for [confirm]. The empty line after each one
! answers it, leave those in. If the paste stalls there, press Enter.
! --------------------------------------------------------------------------
configure terminal
tacacs server TAC-HQ1
 key <<TACACS-KEY>>
 exit
enable algorithm-type scrypt secret <<ENABLE-SECRET>>
no username lm-store

no username netadmin

username netadmin privilege 15 algorithm-type scrypt secret <<NETADMIN-SECRET>>
end
show running-config | include ^username|^enable
! Expect: one username line, netadmin, with "secret 9". Enable is "secret 9".
!
! --------------------------------------------------------------------------
! 2D  SSH only, from the jump host and the config backup server (D-10)
! --------------------------------------------------------------------------
configure terminal
ip access-list standard ACL-VTY-SSH
 remark --- SSH from jump host and config backup. NET-STD-014 ---
 permit 10.10.5.60
 permit 10.10.5.41
 deny   any log
 exit
ip ssh version 2
line vty 0 4
 access-class ACL-VTY-SSH in
 transport input ssh
 exit
line vty 5 15
 access-class ACL-VTY-SSH in
 transport input ssh
 exit
end
! TEST NOW: open a second SSH session from the jump host and log in with your
! TACACS+ login. If it fails, use this session to run back-out D.
!
! ==========================================================================
! PART 3  NEW SEGMENTS: VLANS, ACCESS LISTS, GATEWAYS (D-11)             22:55
! Nothing moves yet. The new gateways show down until the first port joins.
! ==========================================================================
!
! --------------------------------------------------------------------------
! 3A  VLANs
! --------------------------------------------------------------------------
configure terminal
vlan 210
 name CAMERAS
 exit
vlan 211
 name NVR
 exit
vlan 212
 name SCALES
 exit
vlan 213
 name PRINTERS
 exit
vlan 214
 name UPS
 exit
vlan 215
 name DOOR
 exit
end
!
! --------------------------------------------------------------------------
! 3B  Access lists
! The 3850 does not track sessions, so every conversation has a line each way.
! "established" lets replies through without letting the device start one.
! --------------------------------------------------------------------------
configure terminal
!
! VLAN 210 CAMERAS
ip access-list extended ACL-CAMERAS-IN
 remark --- NVR pulls video 554 and settings 443, replies. J. Taylor ---
 permit tcp 10.118.210.0 0.0.0.255 eq 554 host 10.118.211.10 established
 permit tcp 10.118.210.0 0.0.0.255 eq 443 host 10.118.211.10 established
 remark --- cameras take time from the NVR. J. Taylor ---
 permit udp 10.118.210.0 0.0.0.255 host 10.118.211.10 eq ntp
 remark --- admin HTTPS from the jump host, replies. device owner, NET-STD-014 ---
 permit tcp 10.118.210.0 0.0.0.255 eq 443 host 10.10.5.60 established
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp 10.118.210.0 0.0.0.255 host 10.10.5.40 echo-reply
 remark --- Nessus monthly scan, replies. S. Reyes ---
 permit tcp 10.118.210.0 0.0.0.255 host 10.10.5.70 established
 permit udp 10.118.210.0 0.0.0.255 host 10.10.5.70
 permit icmp 10.118.210.0 0.0.0.255 host 10.10.5.70
 deny   ip any any log
 exit
ip access-list extended ACL-CAMERAS-OUT
 remark --- NVR pulls video 554 and settings 443. J. Taylor ---
 permit tcp host 10.118.211.10 10.118.210.0 0.0.0.255 eq 554
 permit tcp host 10.118.211.10 10.118.210.0 0.0.0.255 eq 443
 remark --- cameras take time from the NVR, replies. J. Taylor ---
 permit udp host 10.118.211.10 eq ntp 10.118.210.0 0.0.0.255
 remark --- admin HTTPS from the jump host. device owner, NET-STD-014 ---
 permit tcp host 10.10.5.60 10.118.210.0 0.0.0.255 eq 443
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 10.118.210.0 0.0.0.255 echo
 remark --- Nessus monthly scan, all ports. S. Reyes ---
 permit ip host 10.10.5.70 10.118.210.0 0.0.0.255
 deny   ip any any log
 exit
!
! VLAN 211 NVR
ip access-list extended ACL-NVR-IN
 remark --- NVR pulls video 554 and settings 443. J. Taylor ---
 permit tcp host 10.118.211.10 10.118.210.0 0.0.0.255 eq 554
 permit tcp host 10.118.211.10 10.118.210.0 0.0.0.255 eq 443
 remark --- cameras take time from the NVR, replies. J. Taylor ---
 permit udp host 10.118.211.10 eq ntp 10.118.210.0 0.0.0.255
 remark --- NVR client 22609, LP desks at HQ and Janice Vargas office PC, replies. J. Taylor ---
 permit tcp host 10.118.211.10 eq 22609 10.10.22.0 0.0.0.255 established
 permit tcp host 10.118.211.10 eq 22609 host 10.118.10.21 established
 remark --- camera-down email and HQ time. J. Taylor ---
 permit tcp host 10.118.211.10 host 10.10.5.25 eq smtp
 permit udp host 10.118.211.10 host 10.10.5.11 eq ntp
 remark --- PowerChute on the NVR logs in to UPS-118-02. S. Reyes ---
 permit tcp host 10.118.211.10 host 10.118.214.62 eq 443
 remark --- admin HTTPS from the jump host, replies. device owner, NET-STD-014 ---
 permit tcp host 10.118.211.10 eq 443 host 10.10.5.60 established
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp host 10.118.211.10 host 10.10.5.40 echo-reply
 remark --- Nessus monthly scan, replies. S. Reyes ---
 permit tcp host 10.118.211.10 host 10.10.5.70 established
 permit udp host 10.118.211.10 host 10.10.5.70
 permit icmp host 10.118.211.10 host 10.10.5.70
 deny   ip any any log
 exit
ip access-list extended ACL-NVR-OUT
 remark --- NVR pulls video 554 and settings 443, replies. J. Taylor ---
 permit tcp 10.118.210.0 0.0.0.255 eq 554 host 10.118.211.10 established
 permit tcp 10.118.210.0 0.0.0.255 eq 443 host 10.118.211.10 established
 remark --- cameras take time from the NVR. J. Taylor ---
 permit udp 10.118.210.0 0.0.0.255 host 10.118.211.10 eq ntp
 remark --- NVR client 22609, LP desks at HQ and Janice Vargas office PC. J. Taylor ---
 permit tcp 10.10.22.0 0.0.0.255 host 10.118.211.10 eq 22609
 permit tcp host 10.118.10.21 host 10.118.211.10 eq 22609
 remark --- camera-down email and HQ time, replies. J. Taylor ---
 permit tcp host 10.10.5.25 eq smtp host 10.118.211.10 established
 permit udp host 10.10.5.11 eq ntp host 10.118.211.10
 remark --- PowerChute, UPS-118-02 replies and its status on 3052. S. Reyes ---
 permit tcp host 10.118.214.62 eq 443 host 10.118.211.10 established
 permit udp host 10.118.214.62 host 10.118.211.10 eq 3052
 remark --- admin HTTPS from the jump host. device owner, NET-STD-014 ---
 permit tcp host 10.10.5.60 host 10.118.211.10 eq 443
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 host 10.118.211.10 echo
 remark --- Nessus monthly scan, all ports. S. Reyes ---
 permit ip host 10.10.5.70 host 10.118.211.10
 deny   ip any any log
 exit
!
! VLAN 212 SCALES
ip access-list extended ACL-SCALES-IN
 remark --- scale server pushes prices 5001 and 2 AM files 445, replies. K. Martinez ---
 permit tcp 10.118.212.0 0.0.0.255 eq 5001 host 10.10.40.35 established
 permit tcp 10.118.212.0 0.0.0.255 eq 445 host 10.10.40.35 established
 remark --- scales send totals 5002. K. Martinez ---
 permit tcp 10.118.212.0 0.0.0.255 host 10.10.40.35 eq 5002
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp 10.118.212.0 0.0.0.255 host 10.10.5.40 echo-reply
 deny   ip any any log
 exit
ip access-list extended ACL-SCALES-OUT
 remark --- scale server pushes prices 5001 and 2 AM files 445. K. Martinez ---
 permit tcp host 10.10.40.35 10.118.212.0 0.0.0.255 eq 5001
 permit tcp host 10.10.40.35 10.118.212.0 0.0.0.255 eq 445
 remark --- scales send totals 5002, replies. K. Martinez ---
 permit tcp host 10.10.40.35 eq 5002 10.118.212.0 0.0.0.255 established
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 10.118.212.0 0.0.0.255 echo
 remark --- Nessus left out on purpose, the scan makes these fall over. S. Reyes ---
 deny   ip any any log
 exit
!
! Port access list for the five scale ports. Two scales in one VLAN do not
! pass the gateway, so this is what stops 445 and 3389 between them.
! On the 3850 a port list is used INSTEAD of the VLAN list for traffic coming
! in on that port, so it has to carry every line of ACL-SCALES-IN as well.
! Change one, change the other.
ip access-list extended ACL-SCALES-PORT
 remark --- scale to scale sync 5010, both ways. K. Martinez ---
 permit tcp 10.118.212.0 0.0.0.255 10.118.212.0 0.0.0.255 eq 5010
 permit tcp 10.118.212.0 0.0.0.255 eq 5010 10.118.212.0 0.0.0.255 established
 remark --- scale server pushes prices 5001 and 2 AM files 445, replies. K. Martinez ---
 permit tcp 10.118.212.0 0.0.0.255 eq 5001 host 10.10.40.35 established
 permit tcp 10.118.212.0 0.0.0.255 eq 445 host 10.10.40.35 established
 remark --- scales send totals 5002. K. Martinez ---
 permit tcp 10.118.212.0 0.0.0.255 host 10.10.40.35 eq 5002
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp 10.118.212.0 0.0.0.255 host 10.10.5.40 echo-reply
 deny   ip any any log
 exit
!
! VLAN 213 PRINTERS
ip access-list extended ACL-PRINTERS-IN
 remark --- label jobs from the label server, replies. K. Martinez ---
 permit tcp host 10.118.213.41 eq 9100 host 10.10.40.36 established
 permit tcp host 10.118.213.42 eq 9100 host 10.10.40.36 established
 permit tcp host 10.118.213.43 eq 9100 host 10.10.40.36 established
 remark --- laser jobs and toner status from the print server, replies. K. Martinez ---
 permit tcp host 10.118.213.51 eq 9100 host 10.10.6.20 established
 permit tcp host 10.118.213.52 eq 9100 host 10.10.6.20 established
 permit udp host 10.118.213.51 eq snmp host 10.10.6.20
 permit udp host 10.118.213.52 eq snmp host 10.10.6.20
 remark --- laser scan to email through the relay, found by name. K. Martinez ---
 permit tcp host 10.118.213.51 host 10.10.5.25 eq smtp
 permit tcp host 10.118.213.52 host 10.10.5.25 eq smtp
 permit udp host 10.118.213.51 host 10.10.5.10 eq domain
 permit udp host 10.118.213.51 host 10.10.6.10 eq domain
 permit udp host 10.118.213.52 host 10.10.5.10 eq domain
 permit udp host 10.118.213.52 host 10.10.6.10 eq domain
 remark --- admin HTTPS from the jump host, replies. device owner, NET-STD-014 ---
 permit tcp 10.118.213.0 0.0.0.255 eq 443 host 10.10.5.60 established
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp 10.118.213.0 0.0.0.255 host 10.10.5.40 echo-reply
 remark --- Nessus monthly scan, replies. S. Reyes ---
 permit tcp 10.118.213.0 0.0.0.255 host 10.10.5.70 established
 permit udp 10.118.213.0 0.0.0.255 host 10.10.5.70
 permit icmp 10.118.213.0 0.0.0.255 host 10.10.5.70
 deny   ip any any log
 exit
ip access-list extended ACL-PRINTERS-OUT
 remark --- label jobs from the label server. K. Martinez ---
 permit tcp host 10.10.40.36 host 10.118.213.41 eq 9100
 permit tcp host 10.10.40.36 host 10.118.213.42 eq 9100
 permit tcp host 10.10.40.36 host 10.118.213.43 eq 9100
 remark --- laser jobs and toner status from the print server. K. Martinez ---
 permit tcp host 10.10.6.20 host 10.118.213.51 eq 9100
 permit tcp host 10.10.6.20 host 10.118.213.52 eq 9100
 permit udp host 10.10.6.20 host 10.118.213.51 eq snmp
 permit udp host 10.10.6.20 host 10.118.213.52 eq snmp
 remark --- laser scan to email through the relay, found by name, replies. K. Martinez ---
 permit tcp host 10.10.5.25 eq smtp host 10.118.213.51 established
 permit tcp host 10.10.5.25 eq smtp host 10.118.213.52 established
 permit udp host 10.10.5.10 eq domain host 10.118.213.51
 permit udp host 10.10.6.10 eq domain host 10.118.213.51
 permit udp host 10.10.5.10 eq domain host 10.118.213.52
 permit udp host 10.10.6.10 eq domain host 10.118.213.52
 remark --- admin HTTPS from the jump host. device owner, NET-STD-014 ---
 permit tcp host 10.10.5.60 10.118.213.0 0.0.0.255 eq 443
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 10.118.213.0 0.0.0.255 echo
 remark --- Nessus monthly scan, all ports. S. Reyes ---
 permit ip host 10.10.5.70 10.118.213.0 0.0.0.255
 deny   ip any any log
 exit
!
! VLAN 214 UPS
ip access-list extended ACL-UPS-IN
 remark --- PRTG SNMPv3 polling replies, and traps. S. Reyes ---
 permit udp 10.118.214.0 0.0.0.255 eq snmp host 10.10.5.40
 permit udp 10.118.214.0 0.0.0.255 host 10.10.5.40 eq snmptrap
 remark --- HQ time. S. Reyes ---
 permit udp 10.118.214.0 0.0.0.255 host 10.10.5.11 eq ntp
 remark --- PowerChute, UPS-118-02 replies and its status on 3052. S. Reyes ---
 permit tcp host 10.118.214.62 eq 443 host 10.118.211.10 established
 permit udp host 10.118.214.62 host 10.118.211.10 eq 3052
 remark --- admin HTTPS and SSH from the jump host, replies. device owner, NET-STD-014 ---
 permit tcp 10.118.214.0 0.0.0.255 eq 443 host 10.10.5.60 established
 permit tcp 10.118.214.0 0.0.0.255 eq 22 host 10.10.5.60 established
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp 10.118.214.0 0.0.0.255 host 10.10.5.40 echo-reply
 remark --- Nessus monthly scan, replies. S. Reyes ---
 permit tcp 10.118.214.0 0.0.0.255 host 10.10.5.70 established
 permit udp 10.118.214.0 0.0.0.255 host 10.10.5.70
 permit icmp 10.118.214.0 0.0.0.255 host 10.10.5.70
 deny   ip any any log
 exit
ip access-list extended ACL-UPS-OUT
 remark --- PRTG SNMPv3 polling. S. Reyes ---
 permit udp host 10.10.5.40 10.118.214.0 0.0.0.255 eq snmp
 remark --- HQ time, replies. S. Reyes ---
 permit udp host 10.10.5.11 eq ntp 10.118.214.0 0.0.0.255
 remark --- PowerChute on the NVR logs in to UPS-118-02. S. Reyes ---
 permit tcp host 10.118.211.10 host 10.118.214.62 eq 443
 remark --- admin HTTPS and SSH from the jump host. device owner, NET-STD-014 ---
 permit tcp host 10.10.5.60 10.118.214.0 0.0.0.255 eq 443
 permit tcp host 10.10.5.60 10.118.214.0 0.0.0.255 eq 22
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 10.118.214.0 0.0.0.255 echo
 remark --- Nessus monthly scan, all ports. S. Reyes ---
 permit ip host 10.10.5.70 10.118.214.0 0.0.0.255
 deny   ip any any log
 exit
!
! VLAN 215 DOOR
ip access-list extended ACL-DOOR-IN
 remark --- access control server connects on 3001, replies. J. Taylor ---
 permit tcp host 10.118.215.71 eq 3001 host 10.10.40.50 established
 remark --- admin HTTPS from the jump host, replies. device owner, NET-STD-014 ---
 permit tcp host 10.118.215.71 eq 443 host 10.10.5.60 established
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp host 10.118.215.71 host 10.10.5.40 echo-reply
 remark --- Nessus monthly scan, replies. S. Reyes ---
 permit tcp host 10.118.215.71 host 10.10.5.70 established
 permit udp host 10.118.215.71 host 10.10.5.70
 permit icmp host 10.118.215.71 host 10.10.5.70
 deny   ip any any log
 exit
ip access-list extended ACL-DOOR-OUT
 remark --- access control server connects on 3001. J. Taylor ---
 permit tcp host 10.10.40.50 host 10.118.215.71 eq 3001
 remark --- admin HTTPS from the jump host. device owner, NET-STD-014 ---
 permit tcp host 10.10.5.60 host 10.118.215.71 eq 443
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 host 10.118.215.71 echo
 remark --- Nessus monthly scan, all ports. S. Reyes ---
 permit ip host 10.10.5.70 host 10.118.215.71
 deny   ip any any log
 exit
!
! VLAN 20 STORE-DEVICES, the refrigeration controller. Built now, switched on
! in Part 5.
ip access-list extended ACL-STORE-DEVICES-IN
 remark --- UltraSite polling, and Frostline on the contractor VPN, replies. T. Shaw ---
 permit tcp host 10.118.20.10 eq 1025 host 10.10.40.21 established
 permit tcp host 10.118.20.10 eq 1025 10.60.8.0 0.0.0.15 established
 remark --- E2 alarm email through the relay. T. Shaw ---
 permit tcp host 10.118.20.10 host 10.10.5.25 eq smtp
 remark --- PRTG ping, replies. S. Reyes ---
 permit icmp host 10.118.20.10 host 10.10.5.40 echo-reply
 deny   ip any any log
 exit
ip access-list extended ACL-STORE-DEVICES-OUT
 remark --- UltraSite polling, and Frostline on the contractor VPN. T. Shaw ---
 permit tcp host 10.10.40.21 host 10.118.20.10 eq 1025
 permit tcp 10.60.8.0 0.0.0.15 host 10.118.20.10 eq 1025
 remark --- E2 alarm email through the relay, replies. T. Shaw ---
 permit tcp host 10.10.5.25 eq smtp host 10.118.20.10 established
 remark --- PRTG ping. S. Reyes ---
 permit icmp host 10.10.5.40 host 10.118.20.10 echo
 remark --- Nessus left out on purpose, the scan makes these fall over. S. Reyes ---
 deny   ip any any log
 exit
end
!
! --------------------------------------------------------------------------
! 3C  Gateways
! --------------------------------------------------------------------------
configure terminal
interface Vlan210
 description CAMERAS
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.210.1 255.255.255.0
 ip access-group ACL-CAMERAS-IN in
 ip access-group ACL-CAMERAS-OUT out
 no shutdown
 exit
interface Vlan211
 description NVR
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.211.1 255.255.255.0
 ip access-group ACL-NVR-IN in
 ip access-group ACL-NVR-OUT out
 no shutdown
 exit
interface Vlan212
 description SCALES
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.212.1 255.255.255.0
 ip access-group ACL-SCALES-IN in
 ip access-group ACL-SCALES-OUT out
 no shutdown
 exit
interface Vlan213
 description PRINTERS
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.213.1 255.255.255.0
 ip access-group ACL-PRINTERS-IN in
 ip access-group ACL-PRINTERS-OUT out
 no shutdown
 exit
interface Vlan214
 description UPS
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.214.1 255.255.255.0
 ip access-group ACL-UPS-IN in
 ip access-group ACL-UPS-OUT out
 no shutdown
 exit
interface Vlan215
 description DOOR
 ip flow monitor FM-STORE input
 ip flow monitor FM-STORE output
 ip address 10.118.215.1 255.255.255.0
 ip access-group ACL-DOOR-IN in
 ip access-group ACL-DOOR-OUT out
 no shutdown
 exit
end
show vlan brief
show running-config | section interface Vlan21
! Expect: VLANs 210 to 215, and two access-group lines on every new gateway.
!
! ==========================================================================
! PART 4  PORT MOVES
! The owner sets the new address on the device first, then you move the port.
! In between it is off the network, that is normal.
! A device cannot ping its own gateway after the move, the access lists do not
! allow it. Test with the ping from PRTG or the real server.
! ==========================================================================
!
! --------------------------------------------------------------------------
! 4A  Scales                                                         23:05
! Keisha re-addresses at the scale, about 5 minutes each. Wait for all five.
! They must be working by 00:30 or they go back (back-out B1).
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/40
 description SC-118-01
 switchport mode access
 switchport access vlan 212
 ip access-group ACL-SCALES-PORT in
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/41
 description SC-118-02
 switchport mode access
 switchport access vlan 212
 ip access-group ACL-SCALES-PORT in
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/42
 description SC-118-03
 switchport mode access
 switchport access vlan 212
 ip access-group ACL-SCALES-PORT in
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/43
 description SC-118-04
 switchport mode access
 switchport access vlan 212
 ip access-group ACL-SCALES-PORT in
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/44
 description SC-118-05
 switchport mode access
 switchport access vlan 212
 ip access-group ACL-SCALES-PORT in
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
end
show interfaces status | include SC-118
show running-config | include access-group ACL-SCALES-PORT
! Expect: five ports in VLAN 212 and five access-group lines.
! If the switch refuses the port list because of the word "log", run this and
! paste 4A again:
!   configure terminal
!   ip access-list extended ACL-SCALES-PORT
!    no deny ip any any log
!    deny ip any any
!   end
!
! --------------------------------------------------------------------------
! 4B  Cameras, NVR and UPS cards together                            00:10
! They depend on each other: the NVR pulls from the cameras and shuts itself
! down off UPS-118-02. Wait for Janet and Samuel to say all 15 are done.
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/25
 description CAM-118-01
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/26
 description CAM-118-02
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/27
 description CAM-118-03
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/28
 description CAM-118-04
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/29
 description CAM-118-05
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/30
 description CAM-118-06
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/31
 description CAM-118-07
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/32
 description CAM-118-08
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/33
 description CAM-118-09
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/34
 description CAM-118-10
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/35
 description CAM-118-11
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/36
 description CAM-118-12
 switchport mode access
 switchport access vlan 210
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/39
 description NVR-118-01
 switchport mode access
 switchport access vlan 211
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/17
 description UPS-118-01
 switchport mode access
 switchport access vlan 214
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/18
 description UPS-118-02
 switchport mode access
 switchport access vlan 214
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
end
show interfaces status | include CAM-118|NVR-118|UPS-118
show interfaces GigabitEthernet1/0/28 switchport | include Protected
! Expect: 12 ports in 210, one in 211, two in 214. Protected: true.
!
! --------------------------------------------------------------------------
! 4C  Door controller                                                00:50
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/23
 description DOOR-118-01
 switchport mode access
 switchport access vlan 215
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
end
show interfaces status | include DOOR-118
!
! --------------------------------------------------------------------------
! 4D  Label and laser printers                                       01:00
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/45
 description LBL-118-01
 switchport mode access
 switchport access vlan 213
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/46
 description LBL-118-02
 switchport mode access
 switchport access vlan 213
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/47
 description LBL-118-03
 switchport mode access
 switchport access vlan 213
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/5
 description PRN-118-01
 switchport mode access
 switchport access vlan 213
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
interface GigabitEthernet1/0/6
 description PRN-118-02
 switchport mode access
 switchport access vlan 213
 switchport protected
 spanning-tree portfast
 spanning-tree bpduguard enable
 exit
end
show interfaces status | include LBL-118|PRN-118
!
! ==========================================================================
! PART 5  CLOSE VLAN 20 AROUND THE REFRIGERATION CONTROLLER (D-01, D-11)   01:15
! Last, because anything still in VLAN 20 loses its network here.
! No later than 01:30. If it slips, do it after 02:15.
! ==========================================================================
!
! --------------------------------------------------------------------------
! 5A  Check that only the E2 is left
! --------------------------------------------------------------------------
show mac address-table vlan 20
show interfaces status | include connected +20
! Expect: Gi1/0/24 only, MAC 0014.2d4a.71c8 (plus the switch's own CPU entries).
! Anything else: stop and move it first.
!
! --------------------------------------------------------------------------
! 5B  Switch the list on. The E2 link does not drop.
! Thomas watches UltraSite, it polls about every 5 minutes. If the next two
! polls fail, run back-out A at once.
! --------------------------------------------------------------------------
configure terminal
interface Vlan20
 ip access-group ACL-STORE-DEVICES-IN in
 ip access-group ACL-STORE-DEVICES-OUT out
 exit
interface GigabitEthernet1/0/24
 spanning-tree bpduguard enable
 exit
end
show ip access-lists ACL-STORE-DEVICES-OUT
!
! --------------------------------------------------------------------------
! 5C  Unused ports: old DVR, empty port 48, empty uplink slots
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/38
 no description
 switchport mode access
 switchport access vlan 999
 shutdown
 exit
interface GigabitEthernet1/0/48
 switchport mode access
 switchport access vlan 999
 shutdown
 exit
interface GigabitEthernet1/1/2
 switchport mode access
 switchport access vlan 999
 shutdown
 exit
interface GigabitEthernet1/1/3
 switchport mode access
 switchport access vlan 999
 shutdown
 exit
interface GigabitEthernet1/1/4
 switchport mode access
 switchport access vlan 999
 shutdown
 exit
end
!
! *** HANDS OFF FROM 01:45 TO 02:15. SCALE JOB. ***
!
! ==========================================================================
! PART 6  CHECKS ON THE SWITCH                                           02:15
! The owners' checks are in section 6 of the design document.
! ==========================================================================
show version | include Version
show ip http server status | include status
show vstack config
show running-config | include ^username|snmp-server|transport|access-class
show snmp user
show vlan brief
show interfaces status
show interfaces status err-disabled
show ip interface | include Vlan|access list
show ip access-lists
show logging | include IPACCESSLOG|ERR_DISABLE
! Look for:
!  - Hits on the permit lines. A permit line with no hits after its owner has
!    tested is a wrong address somewhere.
!  - Deny log lines. Printers to 15.73.182.64 and cameras to 162.159.200.123
!    mean a setting was missed on the device. Any other deny from a new
!    segment needs a look before saving.
!
! ==========================================================================
! PART 7  SAVE                                                           02:45
! Only after every check has passed and the go is given on the call.
! ==========================================================================
copy running-config startup-config
! Press Enter at the file name question. If you have to leave the back-out as
! it stands instead, save that state once it has been checked.
!
! ==========================================================================
! BACK-OUT
! A to E can be used on their own. After B the owner also puts the old address
! back on the device and the server (old and new list, design document).
! BPDU guard, descriptions and the shut unused ports (5C) can stay as they are.
! Times: full back-out about 60 minutes, start no later than 02:45.
! Never start anything here between 01:45 and 02:15.
! ==========================================================================
!
! --------------------------------------------------------------------------
! A   Open VLAN 20 again. Needed before anything in B if Part 5 was done.
! It also opens the E2 to the whole network again, so put it back on as soon
! as VLAN 20 is down to the E2.
! --------------------------------------------------------------------------
configure terminal
interface Vlan20
 no ip access-group ACL-STORE-DEVICES-IN in
 no ip access-group ACL-STORE-DEVICES-OUT out
 exit
end
!
! --------------------------------------------------------------------------
! B1  Scales back to VLAN 20. About 30 minutes with Keisha at the scales.
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/40
 no ip access-group ACL-SCALES-PORT in
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/41
 no ip access-group ACL-SCALES-PORT in
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/42
 no ip access-group ACL-SCALES-PORT in
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/43
 no ip access-group ACL-SCALES-PORT in
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/44
 no ip access-group ACL-SCALES-PORT in
 switchport access vlan 20
 exit
end
!
! --------------------------------------------------------------------------
! B2  Cameras, NVR and UPS cards back to VLAN 20. All or nothing, the new
! lists only know the new addresses.
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/25
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/26
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/27
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/28
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/29
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/30
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/31
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/32
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/33
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/34
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/35
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/36
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/17
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/18
 no switchport protected
 switchport access vlan 20
 exit
end
configure terminal
interface GigabitEthernet1/0/39
 switchport access vlan 20
 exit
end
!
! --------------------------------------------------------------------------
! B3  Door controller back to VLAN 20
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/23
 switchport access vlan 20
 exit
end
!
! --------------------------------------------------------------------------
! B4  Printers back to VLAN 20
! --------------------------------------------------------------------------
configure terminal
interface GigabitEthernet1/0/45
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/46
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/47
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/5
 no switchport protected
 switchport access vlan 20
 exit
interface GigabitEthernet1/0/6
 no switchport protected
 switchport access vlan 20
 exit
end
!
! --------------------------------------------------------------------------
! C   Take the new segments out. Only when B1 to B4 are all done.
! --------------------------------------------------------------------------
configure terminal
no interface Vlan210
no interface Vlan211
no interface Vlan212
no interface Vlan213
no interface Vlan214
no interface Vlan215
no vlan 210
no vlan 211
no vlan 212
no vlan 213
no vlan 214
no vlan 215
no ip access-list extended ACL-CAMERAS-IN
no ip access-list extended ACL-CAMERAS-OUT
no ip access-list extended ACL-NVR-IN

… (the rest is in the original file)
```
