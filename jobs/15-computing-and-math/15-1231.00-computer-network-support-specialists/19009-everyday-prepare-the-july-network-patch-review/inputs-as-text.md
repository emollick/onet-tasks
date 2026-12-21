# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## feed\_digest\_2026-06-20\_to\_07-19.pdf

[Open the file](inputs/feed_digest_2026-06-20_to_07-19.pdf) · PDF, 23 KB

```
--- page 1 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 1
Feed digest
Folder: Patch and security  |  20 Jun to 19 Jul 2026  |  29 saved items, oldest first  |  exported Mon 20 Jul 2026 08:12
1. CISA adds CrushFTP vulnerability to the Known Exploited Vulnerabilities Catalog
CISA Alerts  |  Mon 22 Jun 2026
CVE-2026-37015, CrushFTP authentication bypass (CVSS 9.8), has been added to KEV based on evidence of active
exploitation. CrushFTP 10 before 10.9.4 and 11 before 11.5.2 are affected when the DMZ proxy is not in use.
2. Security Bulletin: IBM Aspera High-Speed Transfer Server is affected by improper
access control in the Node API
IBM Security Bulletins  |  Tue 23 Jun 2026
An authenticated transfer user could read files outside the docroot through the Node API. CVE-2026-29420. CVSS
base score 8.1.
Affected product
Affected versions
Remediation
IBM Aspera High-Speed Transfer Server
4.4.0 to 4.4.6
Upgrade to 4.4.7 or later (available since 21 May
2026)
Workarounds and mitigations: none. IBM is not aware of exploitation.
3. Cisco IOS XE Software Web UI Privilege Escalation Vulnerability
(cisco-sa-iosxe-webui-pe-7KqRtn)
Cisco Security Advisories  |  Wed 24 Jun 2026
Severity: High. CVSS 8.8. CVE-2026-20417. A flaw in the web UI of Cisco IOS XE Software could allow an
authenticated, remote attacker with a low-privileged account to run commands as level 15.
Vulnerable products. Devices running an affected release with the HTTP Server feature enabled. Check with show
running-config | include ip http server|secure|active. If neither ip http server nor ip http secure-server is present, the
device is not vulnerable.
Release train
First fixed release
17.9
17.9.9
17.12
17.12.7
17.15
17.15.5
17.18 and later
Not affected
Workarounds. Disable the HTTP Server feature with no ip http server and no ip http secure-server. Cisco PSIRT is not
aware of any malicious use.

--- page 2 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 2
4. Cisco IOS and IOS XE Software SNMP Denial of Service Vulnerability
(cisco-sa-snmp-dos-4hWzPc)
Cisco Security Advisories  |  Wed 24 Jun 2026
Severity: High. CVSS 7.7. CVE-2026-20423. An authenticated, remote attacker with valid SNMP credentials could
cause the device to reload by sending a crafted request.
Vulnerable products. Any device on an affected release with SNMP enabled. All versions of SNMP (1, 2c and 3) are
affected. Catalyst 9200, 9300, 9400, 9500 and 9600 Series are confirmed affected.
Release train
First fixed release
17.9
17.9.9
17.12
17.12.7
17.15
17.15.5
Workarounds. None. As a mitigation, limit SNMP to trusted management hosts. Not known to be exploited. In a switch
stack the upgrade reloads all members together unless the platform supports xFSU for that release pair. There is no
xFSU path from 17.12.6 to 17.12.7.
5. Security Advisory for Stored Cross-Site Scripting on Some Fully Managed Switches,
PSV-2026-0042
NETGEAR Security  |  Wed 24 Jun 2026
CVSS 4.8, Medium. CVE-2026-37340. Needs an authenticated administrator. NETGEAR has released fixes for:
Model
Fixed firmware
M4250 series
13.0.5.20
M4300 series (including XSM4324CS)
12.0.19.28
M4350 series
14.0.4.16
M4500 series
7.0.3.21
The switch restarts to load the new image.
6. UniFi Network Application path traversal
Ubiquiti Community, Security Advisory Bulletin 071  |  Thu 25 Jun 2026
A malicious actor with access to the network where the UniFi Network Application runs could read files on the host and
take over an administrator account. CVE-2026-37502. CVSS 9.1, Critical.
Affected
Fixed
UniFi Network Application 10.1.89 and earlier
10.1.93 or later on the 10.1 line
UniFi Network Application 10.2.x release candidates
10.2.97 or later
Take a backup in Settings before updating. Access points do not restart for this update.

--- page 3 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 3
7. Avid NEXIS 2026.6 released
Avid Knowledge Base  |  Thu 25 Jun 2026
NEXIS 2026.6 is available for E2, E2 SSD, E4, E5 and F-series. New in this release:
- NEXIS Client support for macOS 26 (Tahoe). Earlier clients, including 2025.10 and 2025.12, are supported on macOS
14 and 15 only.
- Storage Manager and System Director must both be on 2026.6 before any 2026.6 client is deployed.
- macOS 14 support is dropped from the 2026.6 client.
- Faster workspace rebalancing on E5.
The release has no security fixes. Allow a full outage of the NEXIS system for the engine update. 2025.10 remains in
full support until 31 October 2027.
8. USN-8214-1: OpenSSH vulnerability
Ubuntu Security Notices  |  Fri 26 Jun 2026
OpenSSH could be made to expose sensitive information if it received specially crafted input during key exchange.
CVE-2026-37611. Ubuntu priority: medium. CVSS 5.9.
Release
Package version with fix
Ubuntu 25.10
openssh-server 1:10.0p1-5ubuntu5.3
Ubuntu 24.04 LTS
openssh-server 1:9.6p1-3ubuntu13.18
Ubuntu 22.04 LTS
openssh-server 1:8.9p1-3ubuntu0.17
A standard system update will make all the necessary changes.
9. Stable Channel Update for Desktop
Chrome Releases  |  Fri 26 Jun 2026
The Stable channel has been updated to 149.0.7827.155/.156 for Windows and Mac. Includes one high-severity fix:
CVE-2026-37720, use after free in WebGPU. Google is aware that an exploit for CVE-2026-37720 exists in the
wild. Later milestones include the fix. CISA scores it 8.8.
10. VMSA-2026-0011: VMware ESXi updates address an out-of-bounds write in VMXNET3
(CVE-2026-38105)
Broadcom Security Advisories  |  Tue 30 Jun 2026
Severity: Important. CVSSv3 8.2. A malicious actor with local administrative privileges on a virtual machine may be able
to execute code on the host. Broadcom has information to suggest that exploitation of this issue has occurred in
the wild.
Product
Version
Fixed version
Workaround
VMware ESXi
9.0
ESXi-9.0.2.0200-25311874
None
VMware ESXi
8.0
ESXi80U3k-25309982
None
VMware ESXi
7.0
ESXi70U3za-25308117
None
VMware vCenter Server
Any
Not affected
-
Hosts restart to apply the patch. VMs can be moved off with vMotion first. No VMware Tools update is needed.

--- page 4 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 4
11. KB4841: Vulnerability resolved in Veeam Backup & Replication 12.3.2.4302
Veeam Knowledge Base  |  Wed 1 Jul 2026
CVE-2026-38190. Severity: Critical. CVSS 9.9. A vulnerability allowing remote code execution by authenticated domain
users. This vulnerability only impacts domain-joined backup servers.
Affected: Veeam Backup & Replication 12.3.2.4165 and all earlier version 12 builds. Fixed: 12.3.2.4302. Version 13 is
not affected. Adding a backup server to a production domain goes against Veeam's security best practice guide; a
workgroup or a separate management domain is recommended.
12. DSA-2026-271: Security Update for Dell iDRAC9 Vulnerabilities
Dell Security Advisories  |  Thu 2 Jul 2026
Impact: Medium. CVSS 6.7. CVE-2026-38242, improper input validation. A high-privileged attacker with remote access
could run commands on the iDRAC.
Product
Affected
Remediated
iDRAC9, 15th and 16th generation PowerEdge (R450, R550,
R650, R750, R660, R760 and others)
Before 7.20.80.50
7.20.80.50 or later
iDRAC9, 14th generation PowerEdge
Before 7.00.00.184
7.00.00.184 or later
The iDRAC restarts. The host server is not affected by the iDRAC restart.
13. CISA adds SonicWall SMA1000 vulnerability to KEV
CISA Alerts  |  Thu 2 Jul 2026
CVE-2026-38266, SonicWall SMA1000 Appliance Management Console deserialization of untrusted data (CVSS 9.8).
SonicWall firewalls are not affected.
14. 7-Zip 26.02 and CVE-2026-38317
7-Zip  |  Mon 6 Jul 2026
The 7-Zip 26.02 release notes have been amended to list a security fix. A heap overflow in the RAR5 decoder could
allow code execution when a user opens a crafted archive. CVSS 7.8. All versions before 26.02 are affected. 26.02 has
been available for download since 11 June. 7-Zip has no automatic update.
15. Synology-SA-26:09 DSM
Synology Product Security  |  Tue 7 Jul 2026
Severity: Important. CVSS3 base score 8.1. CVE-2026-38355. A vulnerability in the file sharing component allows
remote authenticated users to run arbitrary code.
Product
Severity
Fixed release
DSM 7.3.2
Important
Upgrade to 7.3.2-86009 Update 5 or above
DSM 7.2.2
Important
Upgrade to 7.2.2-72806 Update 8 or above
DSM 7.2.1
Important
Upgrade to 7.2.1-69057 Update 13 or above
DSMUC 3.1
Not affected
-
Mitigation: none. Released the same day. The NAS restarts, and DSM can't be rolled back to an earlier update.

--- page 5 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 5
16. PRTG Network Monitor 26.2.122 stable release
Paessler  |  Tue 7 Jul 2026
Fixes a reflected cross-site scripting flaw in the web interface (CVE-2026-38360, CVSS 6.1, Medium) in all versions
before 26.2.122.1410. Also: new Redfish sensor, faster map rendering. Paessler only ships fixes in the latest stable
version, so there is no separate patch for 26.1. The PRTG core server and probe services restart during the update.
17. About the security content of macOS Sequoia 15.7.8 and macOS Tahoe 26.6
Apple security releases  |  Wed 8 Jul 2026
Name
Available for
CVE
macOS Tahoe 26.6
Macs running macOS Tahoe
28 CVE entries, including CVE-2026-28990
macOS Sequoia 15.7.8
Macs running macOS Sequoia
19 CVE entries, including CVE-2026-28990
Safari 26.6
macOS Sequoia and Sonoma
Included in 15.7.8
WebKit. Impact: processing maliciously crafted web content may lead to arbitrary code execution. Apple is aware of a
report that this issue may have been exploited in an extremely sophisticated attack against specific targeted individuals.
CVE-2026-28990.
18. UniFi Access Point firmware 8.6.11 for U7 series
Ubiquiti Community, Releases  |  Wed 8 Jul 2026
For U7 Pro, U7 Pro Max, U7 Pro XGS, U7 Lite and U7 Outdoor. Improves MLO stability with recent phones and fixes 6
GHz channel selection after a DFS event. U6 and U5 models stay on the 6.7 line. 6.7.31 is the current release there.
19. HPSBHF04188: HP Anyware Graphics Agent for Windows, local privilege escalation
HP Security Bulletins  |  Thu 9 Jul 2026
Severity: High. CVSS 7.8. CVE-2026-38420. A standard user on the workstation can gain SYSTEM through the agent's
update service.
Product
Affected
Updated version
HP Anyware Graphics Agent for Windows 25.10
25.10.3 and earlier
25.10.4
HP Anyware Graphics Agent for Windows 26.06
26.06.0
26.06.1
HP Anyware Agent for macOS, HP Anyware Agent for Linux
Not affected
-
Clients do not need updating. The workstation needs a restart.

--- page 6 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 6
20. PBSX-26-11: Fake review links aimed at post houses
Post & Broadcast Security Exchange  |  Fri 10 Jul 2026
TLP:CLEAR. Three member facilities in New York and Toronto report emails that look like a client sharing a cut for
review ("Notes on ep 4, please watch before 3pm"). The link opens a convincing copy of a cloud review page that asks
the visitor to install a player or paste a command into Terminal. On a Mac this installs an information stealer that takes
browser passwords, session cookies and Keychain items. On Windows it installs a remote access tool. The senders are
real client mailboxes that were taken over earlier.
Domains seen (defanged)
cutreview-player[.]top
dailies-viewer-login[.]click
screeners-secureplay[.]top
codecpack-prores-update[.]com
What members are doing. Blocking the domains at DNS. Telling producers and assistants never to install a player or
paste anything into Terminal from a review link, and to ring the client if a link is unexpected. Anyone who already did
should get IT to pull the machine off the network and change passwords from a different one.
21. FG-IR-26-241: Out-of-bounds write in SSL-VPN
Fortinet PSIRT  |  Tue 14 Jul 2026
Severity: Critical. CVSSv3 9.6. CVE-2026-38612. An out-of-bounds write in the FortiOS SSL-VPN daemon may allow a
remote unauthenticated attacker to execute code or commands via crafted HTTP requests.
Version
Affected
Solution
FortiOS 8.0
Not affected
-
FortiOS 7.6
7.6.0 through 7.6.2
Upgrade to 7.6.3 or above
FortiOS 7.4
7.4.0 through 7.4.12
Upgrade to 7.4.13 or above
FortiOS 7.2
7.2 all versions
Migrate to a fixed release
Workaround. Disable SSL-VPN. Disabling web mode is NOT a valid workaround. Where SSL-VPN can't be turned off,
limiting the source addresses allowed to connect reduces exposure but does not remove it.
Note. SSL-VPN tunnel mode is not available in FortiOS 7.6.3 and later. Migrate tunnel users to IPsec VPN before
upgrading to that line.
7.4.11 to 7.4.13 is a supported direct upgrade. 7.4.13 was released 14 July 2026. In an HA cluster with uninterruptible
upgrade enabled, the secondary upgrades first. SSL-VPN users must reconnect after failover.
22. FG-IR-26-236: Improper privilege handling in the FortiOS CLI
Fortinet PSIRT  |  Tue 14 Jul 2026
Severity: Medium. CVSSv3 6.5. CVE-2026-38607. An authenticated administrator with a read-only profile may run
restricted diagnose commands.
Version
Affected
Solution
FortiOS 7.6
7.6.0 through 7.6.5
Upgrade to 7.6.6 or above
FortiOS 7.4
7.4.0 through 7.4.11
Upgrade to 7.4.12 or above

--- page 7 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 7
23. July 2026 security updates
Microsoft Security Response Center  |  Tue 14 Jul 2026
The July release has fixes for 118 vulnerabilities. Nine are rated Critical. One is listed as exploited.
Product
KB
Build after update
Windows 11, version 25H2 / 24H2
KB5094135
26200.8702 / 26100.8702
Windows 10, version 22H2 (ESU)
KB5094118
19045.7417
Windows Server 2025
KB5094140
26100.33210
Windows Server 2022
KB5094128
20348.5386
Windows Server 2019
KB5094121
17763.9038
CVE
What
CVSS
Exploited
Affects
CVE-2026-38551
Windows CLFS driver, elevation of
privilege
7.8
Yes
All versions above
CVE-2026-38560
Windows Kerberos KDC, remote code
execution
8.1
No
Domain controllers
CVE-2026-38566
Windows LDAP client, remote code
execution
8.8
No
All versions above
CVE-2026-38574
Remote Desktop Gateway, denial of
service
7.5
No
Servers with the RD Gateway
role
Updates are cumulative. A device that missed June only needs the July package. A restart is required.
24. APSB26-71: Security update available for Adobe After Effects
Adobe Product Security  |  Tue 14 Jul 2026
Priority 3. An out-of-bounds write when opening a crafted project file could lead to arbitrary code execution in the
context of the current user. CVE-2026-38590. CVSS 7.8.
Product
Affected
Updated
Platform
After Effects 2026
26.2.1 and earlier
26.3
Windows and macOS
After Effects 2025
25.6.4 and earlier
25.6.6
Windows and macOS
Adobe is not aware of any exploits in the wild.
25. SEVD-2026-195-03: APC Network Management Card 2
Schneider Electric Security Notifications  |  Tue 14 Jul 2026
CVSS 7.5, High. CVE-2026-38533. A crafted request to the web interface may restart the card.
Product
Affected
Remediation
Network Management Card 2 (NMC2): AP9630, AP9631, AP9635
AOS 7.1.8 and earlier
AOS 7.2.0
Network Management Card 3 (NMC3): AP9640, AP9641, AP9643
Not affected
-
26. Reminder: Windows 10 ESU year one ends 13 October
Windows IT Pro Blog  |  Wed 15 Jul 2026
Extended Security Updates for Windows 10, version 22H2 are sold to organizations one year at a time. Year one
coverage ends on 13 October 2026. Devices need a year two licence activated after that date to keep receiving monthly
updates. Year two licences are available now through volume licensing and partners. ESU can be bought for up to
three years, with the last update in October 2028.

--- page 8 of 8 ---
Patch and security feeds, 20 Jun to 19 Jul 2026
Page 8
27. Windows 11, version 24H2 known issue: stutter and dropped audio with NDI after
KB5094135
Windows release health  |  Thu 16 Jul 2026
Status: Confirmed. After installing the July 2026 security update (KB5094135), streaming with NDI between PCs may
stutter or lose audio when the sender is using screen capture. The problem shows up when NDI uses its default
Reliable UDP (RUDP) connection.
Workaround. On the PCs that receive the NDI feed, open NDI Access Manager from NDI Tools, go to Advanced, and
change Receive Mode from the default to Single TCP or UDP (Legacy). Restart the NDI applications. Removing the
update is not recommended.
Next steps. A fix will be in a later Windows update. Affected: Windows 11 24H2 and 25H2. Servers are not affected.
28. FortiGate SSL-VPN bug went from patch to mass exploitation in two days
PerimeterWire  |  Thu 16 Jul 2026
Attackers began scanning for CVE-2026-38612 within 24 hours of Tuesday's fix, and CISA added it to its exploited list
today. Incident responders told PerimeterWire the attackers are after a lasting foothold. On breached units they found
new local administrator accounts, extra users added to the SSL-VPN group, and a full configuration download in the
event log within minutes of entry.
"Upgrading shuts the door, but it doesn't tell you who came in first," one responder said. The advice is to check admin
and local user lists against a known good backup, read the event log back to 14 July for configuration downloads, and
change local and LDAP bind passwords if anything looks off.
29. QSA-26-37: Vulnerability in QTS and QuTS hero
QNAP Security Advisories  |  Fri 17 Jul 2026
Severity: Important. CVSS 8.6. CVE-2026-38671. A command injection flaw could allow remote attackers who have
gained a user account to run arbitrary commands.
Affected product
Fixed version
QTS 5.2.x
QTS 5.2.9.3411 build 20260717 and later
QuTS hero h5.2.x
QuTS hero h5.2.9.3412 build 20260717 and later
QuTS hero h5.3.x
QuTS hero h5.3.4.3410 build 20260717 and later
Recommendation: update the system, and don't expose the NAS to the internet. QNAP has no reports of exploitation.
The NAS restarts.
```

## inventory\_2026-07-17.xlsx

[Open the file](inputs/inventory_2026-07-17.xlsx) · Excel workbook, 14 KB

**Sheet: Infrastructure**

| Asset | Type | Make / model | Firmware / OS | Location | VLAN / zone | Reachable from internet | Config notes | Used by | Last patched |
|---|---|---|---|---|---|---|---|---|---|
| FW-01 | Firewall | Fortinet FortiGate 100F | FortiOS 7.4.11 | MR rack 1 | WAN edge | Yes | HA active-passive with FW-02 (primary). SSL-VPN tunnel mode on wan1:10443 for remote clients and staff, web mode off. DNS filter on. Admin GUI/SSH on MGMT only. No FortiManager. | Whole house, remote sessions | 2026-03-29 |
| FW-02 | Firewall | Fortinet FortiGate 100F | FortiOS 7.4.11 | MR rack 1 | WAN edge | Yes | HA secondary, config synced from FW-01 | Whole house, remote sessions | 2026-03-29 |
| SW-CORE | Switch stack | Cisco Catalyst C9300X-24Y, 2-member stack | IOS XE 17.12.6 | MR rack 1 | MGMT | No | Install mode. SNMPv3 to PRTG. ip http server / secure-server off. | Whole house, NEXIS uplinks | 2026-03-29 |
| SW-ACC-01 | Access switch | Cisco Catalyst C9200L-48P-4X | IOS XE 17.12.6 | 6th fl closet A | MGMT | No | SNMPv3 to PRTG. HTTP/HTTPS server off. | Edit and colour rooms | 2026-03-29 |
| SW-ACC-02 | Access switch | Cisco Catalyst C9200L-48P-4X | IOS XE 17.12.6 | 6th fl closet B | MGMT | No | SNMPv3 to PRTG. HTTP/HTTPS server off. | Mix A, Mix B, VFX, QC | 2026-03-29 |
| SW-ACC-03 | Access switch | Cisco Catalyst C9200L-48P-4X | IOS XE 17.12.6 | 5th fl closet | MGMT | No | SNMPv3 to PRTG. HTTP/HTTPS server off. | Offices, front desk, APs | 2026-03-29 |
| SW-ACC-04 | Access switch | Cisco Catalyst C9200L-24P-4X | IOS XE 17.9.7 | 5th fl lounge | MGMT | No | Put in by the AV contractor in April. SNMPv3 to PRTG. HTTPS server still on (ip http secure-server), nobody uses it. | Client lounge, screening room | - |
| SW-STOR-01 | 10G switch | NETGEAR M4300-24X (XSM4324CS) | 12.0.19.20 | MR rack 2 | MGMT | No | NAS and ingest traffic. Web UI on MGMT, one local admin. | NAS-01, NAS-02, ingest cart | 2026-03-29 |
| SW-STOR-02 | 10G switch | NETGEAR M4300-24X (XSM4324CS) | 12.0.19.20 | MR rack 2 | MGMT | No | Stack partner of SW-STOR-01 | NAS-01, NAS-02, ingest cart | 2026-03-29 |
| AP-01 to AP-06 | Wi-Fi AP (6) | Ubiquiti U6-Pro | 6.7.31 | 5th and 6th fl | OFFICE / GUEST | No | Adopted to UNIFI01. Guest and office SSIDs only, nothing on CONTENT. | Laptops, guests | 2026-05-31 |
| ESX-01 | Hypervisor | Dell PowerEdge R650 | ESXi 8.0 U3i, build 25067014 | MR rack 2 | MGMT | No | iDRAC9 7.20.60.50 on MGMT. Shared datastore on SAN-01, vMotion works. Runs DC01, XFER01, UNIFI01, VCSA01. | All VMs | 2026-03-29 |
| ESX-02 | Hypervisor | Dell PowerEdge R650 | ESXi 8.0 U3i, build 25067014 | MR rack 2 | MGMT | No | iDRAC9 7.20.60.50 on MGMT. Runs DC02, LIC01, PRTG01. Either host can carry everything. | All VMs | 2026-03-29 |
| SAN-01 | SAS array | Dell PowerVault ME5012 | ME5.1.2.1.2 | MR rack 2 | MGMT | No | Direct SAS to both hosts | All VMs | 2025-12-28 |
| VCSA01 | VM | VMware vCenter Server 8.0 U3 | 8.0 U3i | VM | MGMT | No |   | ESX-01, ESX-02 | 2026-03-29 |
| DC01 | VM | Windows Server 2022 Std | 20348.5242 (June) | VM | SERVERS | No | AD DS, DNS, DHCP. Holds FSMO roles. | Every login | 2026-06-28 |
| DC02 | VM | Windows Server 2022 Std | 20348.5242 (June) | VM | SERVERS | No | AD DS, DNS | Every login | 2026-06-28 |
| XFER01 | VM | Windows Server 2022 Std | 20348.5242 (June) | VM | DMZ | Yes | Aspera HSTS for client deliveries (TCP/UDP 33001 and 443 published). No other inbound. | Client deliveries | 2026-06-28 |
| LIC01 | VM | Windows Server 2019 Std | 17763.8911 (June) | VM | SERVERS | No | Avid floating licences | Edit rooms | 2026-06-28 |
| PRTG01 | VM | Windows Server 2022 Std | 20348.5242 (June) | VM | SERVERS | No | PRTG Network Monitor, web UI on MGMT only | IT | 2026-06-28 |
| UNIFI01 | VM | Ubuntu Server 22.04 LTS | 5.15 kernel, unattended-upgrades on | VM | MGMT | No | UniFi Network Application, UI on MGMT only, no remote access via UniFi cloud | APs | auto |
| BKP01 | Server | Dell PowerEdge R450, Windows Server 2022 Std | 20348.5242 (June) | MR rack 2 | MGMT | No | Physical. Workgroup, NOT joined to the domain. Veeam B&amp;R. iDRAC9 7.20.60.50. Weekly full runs Sat night, done by 06:00 Sun. | Backups | 2026-06-28 |
| NEXIS-01 | Shared storage | Avid NEXIS E2 | 2025.10 | MR rack 3 | CONTENT | No | All picture and sound media. 40G to SW-CORE. | Edit, mix and colour rooms | 2026-02-22 |
| NAS-01 | NAS | Synology RS3621xs+ | DSM 7.2.2-72806 Update 6 | MR rack 2 | SERVERS | No | Office shares, sound effects library, Veeam repository copy. QuickConnect off. | Offices, Mix A, Mix B | 2026-06-28 |
| NAS-02 | NAS | QNAP TS-h1283XU-RP | QuTS hero h5.2.8.3350 | MR rack 2 | CONTENT | No | Shuttle drive ingest and camera originals. myQNAPcloud off, no internet route. | Ingest, conform | 2026-04-26 |
| UPS-01 | UPS | APC SMX3000RMLV2U, card AP9641 (NMC3) | AOS 3.2.1 | MR rack 1 | MGMT | No |   | Machine room | 2025-12-28 |
| UPS-02 | UPS | APC SMX3000RMLV2U, card AP9641 (NMC3) | AOS 3.2.1 | MR rack 2 | MGMT | No |   | Machine room | 2025-12-28 |
| CAM-01 to CAM-05 | IP camera (5) | Axis M3086-V | AXIS OS 12.6.97 | Doors, machine room | CAMERAS | No | Recorded on AXIS S2208 | Building security | 2026-03-29 |
| PRN-01 | Printer | HP LaserJet Enterprise M507dn | FutureSmart 5.9 | 5th fl | OFFICE | No |   | Offices | 2025-12-28 |

**Sheet: Workstations**

| Host | Room / user | Model | OS | Version / build | VLAN / zone | Version lock | Last seen | Notes |
|---|---|---|---|---|---|---|---|---|
| EDIT-01 | Edit 1 | Mac Studio M2 Ultra | macOS Sequoia | 15.7.7 | CONTENT |   | 2026-07-17 |   |
| EDIT-02 | Edit 2 | Mac Studio M2 Ultra | macOS Sequoia | 15.7.7 | CONTENT |   | 2026-07-17 |   |
| EDIT-03 | Edit 3 | Mac Studio M2 Ultra | macOS Sequoia | 15.7.7 | CONTENT | until 2026-08-07 | 2026-07-17 | Tidewater S2, delivers 7 Aug |
| EDIT-04 | Edit 4 | Mac Studio M2 Ultra | macOS Sequoia | 15.7.7 | CONTENT | until 2026-08-07 | 2026-07-17 | Tidewater S2, delivers 7 Aug |
| EDIT-05 | Edit 5 | HP Z6 G5 | Windows 11 Pro 24H2 | 26100.8347 (May) | CONTENT | ended 2026-07-10 | 2026-07-17 | The Long Weekend delivered 10 Jul. Missed June, see June carry forward. |
| EDIT-06 | Edit 6 | HP Z6 G5 | Windows 11 Pro 24H2 | 26100.8347 (May) | CONTENT | ended 2026-07-10 | 2026-07-17 | As EDIT-05 |
| COLOR-01 | Color 1 | HP Z8 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 |   |
| COLOR-02 | Color 2 | HP Z8 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT | until 2026-08-14 | 2026-07-17 | Saltmarsh feature grade, delivers 14 Aug |
| MIX-A | Mix A | Mac Studio M2 Ultra | macOS Sequoia | 15.7.7 | CONTENT |   | 2026-07-17 |   |
| MIX-B | Mix B | Mac Studio M2 Max | macOS Sequoia | 15.7.7 | CONTENT |   | 2026-07-17 |   |
| VFX-01 | VFX 1 | HP Z6 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 |   |
| VFX-02 | VFX 2 | HP Z6 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 |   |
| VFX-03 | VFX 3 | HP Z6 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 |   |
| QC-01 | QC | HP Z4 G5 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 | Receives the NDI feed from STREAM-01 |
| STREAM-01 | Client lounge stream | HP Z2 Mini G9 | Windows 11 Pro 24H2 | 26100.8521 (June) | CONTENT |   | 2026-07-17 | NDI sender (screen capture). Feeds QC-01 and the lounge screen, which has its own hardware decoder. |
| DCP-01 | DCP mastering | HP Z4 G4 | Windows 10 Pro 22H2 | 19045.7292 (June) | CONTENT |   | 2026-07-17 | ESU year 1 key applied Oct 2025. DCP software not qualified on Windows 11 by its vendor yet. |
| LAP-01 | Rebecca Hall | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-02 | Amanda Parker | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-03 | Homer Banks | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-04 | Producer desk 1 | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-05 | Producer desk 2 | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-06 | Bookkeeper | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| LAP-07 | Bonnie McDonald | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8347 (May) | OFFICE |   | 2026-06-26 | On leave, back Mon 27 Jul. Laptop is with her and switched off. |
| LAP-08 | Loaner | Dell Latitude 5450 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| FRONT-01 | Front desk | Dell OptiPlex 7020 | Windows 11 Pro 24H2 | 26100.8521 (June) | OFFICE |   | 2026-07-17 |   |
| MBP-01 | Vikram Yang | MacBook Pro 14 M3 | macOS Sequoia | 15.7.7 | OFFICE |   | 2026-07-17 |   |
| MBP-02 | Timothy Williamson | MacBook Pro 14 M3 | macOS Sequoia | 15.7.7 | OFFICE |   | 2026-07-17 |   |
| MBP-03 | Ruth Abebe | MacBook Pro 14 M3 | macOS Sequoia | 15.7.7 | OFFICE |   | 2026-07-17 |   |
| MBP-04 | Producer desk 3 | MacBook Pro 14 M5 | macOS Tahoe | 26.5.1 | OFFICE |   | 2026-07-17 | Came with Tahoe. No NEXIS client. |

**Sheet: Software**

| Host | Software | Installed version | Last seen |
|---|---|---|---|
| EDIT-01 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-01 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-01 | Adobe Premiere Pro | 25.6.5 | 2026-07-17 |
| EDIT-01 | Adobe After Effects | 25.6.4 | 2026-07-17 |
| EDIT-01 | HP Anyware Agent for macOS | 25.10.2 | 2026-07-17 |
| EDIT-02 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-02 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-02 | Adobe Premiere Pro | 25.6.5 | 2026-07-17 |
| EDIT-02 | HP Anyware Agent for macOS | 25.10.2 | 2026-07-17 |
| EDIT-03 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-03 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-04 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-04 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-05 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-05 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-05 | Adobe Premiere Pro | 25.6.4 | 2026-07-17 |
| EDIT-05 | Adobe After Effects | 25.6.4 | 2026-07-17 |
| EDIT-05 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| EDIT-05 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| EDIT-06 | Avid Media Composer | 2025.12.2 | 2026-07-17 |
| EDIT-06 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| EDIT-06 | Adobe Premiere Pro | 25.6.4 | 2026-07-17 |
| EDIT-06 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| EDIT-06 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| COLOR-01 | DaVinci Resolve Studio | 20.3.2 | 2026-07-17 |
| COLOR-01 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| COLOR-01 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| COLOR-01 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| COLOR-02 | DaVinci Resolve Studio | 20.3.2 | 2026-07-17 |
| COLOR-02 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| COLOR-02 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| COLOR-02 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| MIX-A | Avid Pro Tools Ultimate | 2025.12.1 | 2026-07-17 |
| MIX-A | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| MIX-B | Avid Pro Tools Ultimate | 2025.12.1 | 2026-07-17 |
| MIX-B | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| VFX-01 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| VFX-01 | Adobe Premiere Pro | 25.6.5 | 2026-07-17 |
| VFX-01 | Adobe After Effects | 25.6.4 | 2026-07-17 |
| VFX-01 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| VFX-01 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| VFX-02 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| VFX-02 | Adobe Premiere Pro | 25.6.5 | 2026-07-17 |
| VFX-02 | Adobe After Effects | 25.6.4 | 2026-07-17 |
| VFX-02 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| VFX-02 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| VFX-03 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| VFX-03 | Adobe Premiere Pro | 25.6.5 | 2026-07-17 |
| VFX-03 | Adobe After Effects | 26.2.1 | 2026-07-17 |
| VFX-03 | HP Anyware Graphics Agent for Windows | 25.10.2 | 2026-07-17 |
| VFX-03 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| QC-01 | DaVinci Resolve Studio | 20.3.2 | 2026-07-17 |
| QC-01 | Avid NEXIS Client | 2025.10 | 2026-07-17 |
| QC-01 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| QC-01 | NDI Tools | 6.3.1 | 2026-07-17 |
| STREAM-01 | NDI Tools | 6.3.1 | 2026-07-17 |
| DCP-01 | 7-Zip (x64) | 25.01 | 2026-07-17 |
| DCP-01 | easyDCP Creator+ | 4.1.2 | 2026-07-17 |
| LAP-01 | 7-Zip (x64) | 25.01 | 2026-07-17 |

… (38 more rows in the original file)

## kev\_added\_2026-06-20\_to\_07-19.csv

[Open the file](inputs/kev_added_2026-06-20_to_07-19.csv) · CSV table, 3 KB

| cveID | vendorProject | product | vulnerabilityName | dateAdded | requiredAction | dueDate | knownRansomwareCampaignUse |
|---|---|---|---|---|---|---|---|
| CVE-2026-37015 | CrushFTP | CrushFTP | CrushFTP Authentication Bypass Vulnerability | 2026-06-22 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-13 | Known |
| CVE-2026-37188 | Roundcube | Webmail | Roundcube Webmail Cross-Site Scripting Vulnerability | 2026-06-24 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-15 | Unknown |
| CVE-2026-37720 | Google | Chromium WebGPU | Google Chromium WebGPU Use-After-Free Vulnerability | 2026-06-29 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-20 | Unknown |
| CVE-2026-38105 | Broadcom | VMware ESXi | Broadcom VMware ESXi Out-of-Bounds Write Vulnerability | 2026-06-30 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-21 | Known |
| CVE-2026-38266 | SonicWall | SMA1000 Appliances | SonicWall SMA1000 Appliances Deserialization of Untrusted Data Vulnerability | 2026-07-02 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-09 | Unknown |
| CVE-2025-61904 | D-Link | DNR-322L | D-Link DNR-322L Command Injection Vulnerability | 2026-07-06 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-27 | Unknown |
| CVE-2026-28990 | Apple | Multiple Products | Apple Multiple Products WebKit Memory Corruption Vulnerability | 2026-07-09 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-30 | Unknown |
| CVE-2026-37944 | Zimbra | Collaboration Suite (ZCS) | Zimbra Collaboration Suite (ZCS) Server-Side Request Forgery Vulnerability | 2026-07-10 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-31 | Unknown |
| CVE-2026-38551 | Microsoft | Windows | Microsoft Windows Common Log File System (CLFS) Driver Privilege Escalation Vulnerability | 2026-07-14 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-08-04 | Known |
| CVE-2026-38012 | Citrix | NetScaler ADC and Gateway | Citrix NetScaler ADC and Gateway Memory Overread Vulnerability | 2026-07-15 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-22 | Unknown |
| CVE-2026-38612 | Fortinet | FortiOS | Fortinet FortiOS Out-of-Bounds Write Vulnerability | 2026-07-16 | Apply mitigations per vendor instructions, follow applicable BOD 22-01 guidance for cloud services, or discontinue use of the product if mitigations are unavailable. | 2026-07-23 | Unknown |

## patch\_policy\_v1.4.docx

[Open the file](inputs/patch_policy_v1.4.docx) · Word document, 39 KB

#### Patch policy

Version 1.4, 6 April 2026. Owner: Vikram Yang. Approved: Homer Banks. Amanda Parker keeps the monthly reviews on file for our client content security assessments.

##### The monthly review

Once a month we go through everything in the Patch and security feed folder and the additions to CISA's Known Exploited Vulnerabilities list (KEV), and check each item against the inventory. Every item gets a line in the review, including the ones that aren't ours. If two items are about the same flaw, they share a line. Anything left open from last month gets a line too.

##### Outcomes

- Patch: we have it, the version and setup we run are affected, and there's a fix to install.

- Already fixed: we have it, but we're on a fixed version.

- N/A: we don't have it, or the way we run it isn't affected. Say which.

- Watch: nothing to install now, but there's a date or a decision coming.

- Block: malware and phishing. Block the domains at the DNS filter and give Rebecca Hall a heads-up for staff, the same day as the review.

##### Priority

| Priority | When it applies                                                                                                                                           | When it goes in                                                                                                                                                                                        |
|----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| P1       | The flaw is being exploited (KEV or the vendor says so) or scores 9.0 or more, and the vulnerable service is in use here and reachable from the internet. | After 20:00 on the first weeknight with no remote session that evening, and no later than 3 days after the review. Until then, use the vendor's workaround, or as much of it as booked sessions allow. |
| P2       | Anything else that is being exploited or scores 7.0 or more.                                                                                              | The next monthly window.                                                                                                                                                                               |
| P3       | Scores under 7.0 and isn't being exploited.                                                                                                               | The next monthly window if that same box is already being worked on. Otherwise the next quarterly window (March, June, September, December).                                                           |

For a bundle such as the monthly Windows update, use the highest score in it that applies to us. KEV due dates are for federal agencies. We go by the table above.

##### Which version

- Stay on the release line we're on and take the fixed version for that line. Moving to a new line is a project of its own.

- Except for P1, a release has to have been out for 10 days or more on the day it's installed. If not, it waits for the next monthly window.

- Machines with a version lock get no OS, driver or application updates until the lock ends, except for P1. After that they go in the next monthly window. CONTENT machines have no web browsing or email, which is why we can live with that.

##### The window

The last Sunday of the month, 07:00 to 14:00, two people on site. The quarterly window is the same Sunday in the quarter's last month.

- One job at a time, so that if something breaks we know what did it.

- Pre-checks first: backups good, configs exported, snapshots taken. Final checks last.

- One domain controller at a time, DC02 first. One ESXi host at a time, with its VMs moved off.

- If a room is booked that day, that room's machine and everything it runs on (core and access switches, NEXIS, NAS-01, domain controllers) is done and checked at least 30 minutes before the booking starts.

- Every job has a check and a way back written down before we start.

##### Usual times

From past windows. Includes the restart and the check afterwards.

| Job                                                       | Minutes |
|-----------------------------------------------------------|---------|
| Pre-checks                                                | 20      |
| FortiGate pair                                            | 45      |
| Core switch stack                                         | 35      |
| Access switches, all four together                        | 25      |
| SW-STOR pair                                              | 25      |
| Synology DSM update                                       | 30      |
| QNAP system update                                        | 35      |
| QNAP app update                                           | 10      |
| Domain controller, Windows update                         | 20      |
| ESXi host, including moving VMs                           | 40      |
| Other Windows server, Windows update                      | 15      |
| iDRAC firmware, with the server already being worked on   | add 10  |
| Application update on a server already being worked on    | add 10  |
| UniFi Network Application                                 | 10      |
| Workstation push, all OS and application updates together | 30      |
| Final checks                                              | 15      |

Laptops take the push from RMM when they're next online.

## patch\_review\_2026-06.xlsx

[Open the file](inputs/patch_review_2026-06.xlsx) · Excel workbook, 11 KB

**Sheet: Review**

| Coenties Post - monthly patch review - June 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Covers 16 May to 19 June 2026.  Reviewed by V. Yang, Fri 19 Jun 2026.  Approved H. Banks, Mon 22 Jun 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Published | Source / ID | Product | What it is | CVE | CVSS | Exploited? | Our assets affected | Installed | Fixed in | Outcome | Priority | Target version | When | Reason / notes |
| 1 | 2026-05-19 | Chrome Releases | Google Chrome | Stable 148 point release, V8 type confusion | CVE-2026-31877 | 8.8 | No | Office laptops, front desk, MacBooks | 148.x | 148.0.7778.97 | Already fixed | - | - | - | Auto-updates. RMM shows all 13 past the fix. |
| 2 | 2026-05-20 | Cisco cisco-sa-ise-authbyp-Vx3k | Cisco ISE | Auth bypass in the admin API | CVE-2026-32206 | 9.1 | No | None | - | - | N/A | - | - | - | No ISE here. |
| 3 | 2026-05-21 | IBM fix list, Aspera HSTS 4.4.7 | IBM Aspera HSTS | Maintenance release, denial of service in ascp | CVE-2026-29418 | 7.5 | No | XFER01 | 4.4.6 | 4.4.7 | Patch | P2 | 4.4.7 | Window 28 Jun | XFER01 faces the internet but not exploited and under 9.0, so P2. No transfers booked that morning. |
| 4 | 2026-05-27 | Ivanti advisory | Ivanti EPMM | Pre-auth RCE | CVE-2026-33059 | 9.8 | Yes, KEV 27 May | None | - | - | N/A | - | - | - | Not used here. |
| 5 | 2026-06-02 | Synology-SA-26:07 | Synology DSM | Information disclosure in DSM WebAPI | CVE-2026-34710 | 7.5 | No | NAS-01 | 7.2.2-72806 Update 5 | 7.2.2-72806 Update 6 / 7.3.2 Update 3 | Patch | P2 | 7.2.2-72806 Update 6 | Window 28 Jun | Stay on 7.2.2. |
| 6 | 2026-06-03 | Zoom ZSB-26021 | Zoom Workplace | Path traversal in the Windows client | CVE-2026-34902 | 7.1 | No | Office laptops, front desk, MacBooks | 7.0.5 | 7.0.4 | Already fixed | - | - | - | Auto-updates. |
| 7 | 2026-06-04 | Post &amp; Broadcast Security Exchange PBSX-26-08 | Malware | Fake font installers on lookalike foundry sites, drops an info stealer | - | - | Active campaign | Everyone | - | - | Block | Same day | - | Done 19 Jun | Blocked at the DNS filter: grotesk-fontpack\[.\]click, typefoundry-desktop\[.\]top. Heads-up to staff went out the same afternoon via Rebecca. |
| 8 | 2026-06-09 | Microsoft June 2026 updates | Windows 10 / 11, Server 2019 / 2022 | Cumulative updates | CVE-2026-35118 and others | 8.8 | No | All Windows servers and workstations | May builds | Server 2022 20348.5242, Server 2019 17763.8911, Win 11 24H2 26100.8521, Win 10 19045.7292 | Patch | P2 | June cumulative | Window 28 Jun | EDIT-05 and EDIT-06 held, locked until 10 Jul. LAP-07 was off on the day. |
| 9 | 2026-06-09 | Adobe APSB26-58 | Adobe Premiere Pro | Memory corruption opening a crafted project | CVE-2026-35590 | 7.8 | No | EDIT-01, 02, 05, 06, VFX-01 to 03 | 25.6.4 | 25.6.5 / 26.2.2 | Patch | P2 | 25.6.5 | Window 28 Jun | EDIT-05 and EDIT-06 held, locked until 10 Jul. |
| 10 | 2026-06-09 | Fortinet FG-IR-26-188 | FortiWeb | SQL injection in the GUI | CVE-2026-35004 | 9.1 | No | None | - | - | N/A | - | - | - | No FortiWeb. |
| 11 | 2026-06-10 | Apple security releases | macOS Sequoia 15.7.7, Tahoe 26.5.1 | Kernel and ImageIO fixes | CVE-2026-28931 and others | 7.8 | No | 9 Sequoia machines in rooms and on desks, MBP-04 on Tahoe | 15.7.6 / 26.5 | 15.7.7 / 26.5.1 | Patch | P2 | 15.7.7 (MBP-04: 26.5.1) | Window 28 Jun | Rooms stay on Sequoia. NEXIS client isn't qualified on Tahoe. |
| 12 | 2026-06-11 | Axis security advisory ACV-2026-41187 | AXIS OS | Flaw in VAPIX param.cgi, OS 11.x only | CVE-2026-41187 | 6.5 | No | CAM-01 to 05 | 12.6.97 | 11.11.188 | N/A | - | - | - | Cameras are on OS 12, not affected. |
| 13 | 2026-06-16 | Broadcom VMSA-2026-0009 | VMware Aria Operations | Privilege escalation | CVE-2026-36120 | 7.8 | No | None | - | - | N/A | - | - | - | We run plain vSphere, no Aria. |
| 14 | 2026-06-19 | QNAP QSA-26-31 | QNAP HBS 3 Hybrid Backup Sync | Command injection | CVE-2026-36544 | 8.1 | No | NAS-02 | 26.1.4.1104 | 26.2.0.1218 (out 19 Jun) | Patch | P2 | 26.2.0.1218 | Window 26 Jul | Only 9 days old on 28 Jun, so it waits. |

**Sheet: Window**

| Maintenance window - Sunday 28 June 2026, 07:00 to 14:00 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Before the window: PBSX-26-08 domains blocked Fri 19 Jun. Nothing else. |   |   |   |   |   |   |   |   |   |
| Order | Start | End | Min | Job | Asset | From / to | Who notices | Check after | Back out |
| 1 | 07:00 | 07:20 | 20 | Pre-checks | All | Veeam full finished OK. Switch, firewall and NAS configs exported. Snapshots of DC02, DC01, XFER01, LIC01, PRTG01. | Nobody | - | - |
| 2 | 07:20 | 07:50 | 30 | DSM update | NAS-01 | 7.2.2 Update 5 to Update 6 | Office shares and SFX library off about 15 min | Shares mount, Veeam copy job sees the repository | No downgrade in DSM. Restore from the Veeam copy. |
| 3 | 07:50 | 08:10 | 20 | June cumulative | DC02 | KB5091572 | None, DC01 covers | repadmin /replsummary clean, DNS answers | Revert to snapshot before DC01 is touched |
| 4 | 08:10 | 08:30 | 20 | June cumulative | DC01 | KB5091572 | None, DC02 covers | As DC02, FSMO roles still here | Uninstall the KB |
| 5 | 08:30 | 09:00 | 30 | Push to workstations | Win 11, DCP-01, Macs, Premiere | June cumulative, 15.7.7 / 26.5.1, Premiere 25.6.5 | Rooms restart. None booked. | RMM reports back, open Media Composer in Edit 1 and Pro Tools in Mix A | Uninstall the KB from RMM. Macs: Time Machine. |
| 6 | 09:00 | 09:25 | 25 | June cumulative and Aspera | XFER01 | KB5091572, Aspera 4.4.6 to 4.4.7 | Client deliveries off 25 min | Test transfer in and out | Revert snapshot |
| 7 | 09:25 | 09:40 | 15 | June cumulative | BKP01 | KB5091572 | None | Veeam services up, rescan repositories | Uninstall the KB |
| 8 | 09:40 | 09:55 | 15 | June cumulative | LIC01 | KB5091568 | Avid licences off about 5 min | Licences check out | Revert snapshot |
| 9 | 09:55 | 10:10 | 15 | June cumulative | PRTG01 | KB5091572 | None | Sensors polling | Revert snapshot |
| 10 | 10:10 | 10:25 | 15 | Final checks | All | - | - | PRTG all green, test remote session over VPN, snapshots deleted Tue | - |
| On site: V. Yang, T. Tesfaye. Finished 10:20. Sent to Rebecca Mon 22 Jun so she could warn rooms. |   |   |   |   |   |   |   |   |   |

**Sheet: Carry forward**

| Open at the end of June |   |   |   |   |
|---|---|---|---|---|
| Item | Asset | What | Why it's open | Goes in |
| June no. 8 | EDIT-05, EDIT-06 | Windows June cumulative | Locked until 10 Jul (The Long Weekend) | Window 26 Jul |
| June no. 8 | LAP-07 | Windows June cumulative | Switched off on the day | Window 26 Jul |
| June no. 9 | EDIT-05, EDIT-06 | Premiere Pro 25.6.4 to 25.6.5 | Locked until 10 Jul | Window 26 Jul |
| June no. 14 | NAS-02 | HBS 3 26.1.4.1104 to 26.2.0.1218 | Release under 10 days old on 28 Jun | Window 26 Jul |

## room\_bookings\_2026-07-20\_to\_08-02.csv

[Open the file](inputs/room_bookings_2026-07-20_to_08-02.csv) · CSV table, 5 KB

| Booking | Date | Day | Room | Start | End | Project | Type | Operator | Notes |
|---|---|---|---|---|---|---|---|---|---|
| B26611 | 2026-07-20 | Mon | Edit 1 | 09:30 | 18:00 | Harbor Bank spots | In house | Freelance |   |
| B26612 | 2026-07-20 | Mon | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26613 | 2026-07-20 | Mon | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26614 | 2026-07-20 | Mon | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26615 | 2026-07-20 | Mon | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 204 premix |
| B26616 | 2026-07-20 | Mon | Edit 2 | 18:00 | 22:00 | Tidewater S2 | Remote over VPN | Freelance | Client in Los Angeles, ep 205 notes |
| B26617 | 2026-07-21 | Tue | Edit 1 | 09:30 | 18:00 | Harbor Bank spots | In house | Freelance |   |
| B26618 | 2026-07-21 | Tue | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26619 | 2026-07-21 | Tue | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26620 | 2026-07-21 | Tue | Edit 2 | 10:00 | 18:00 | Harbor Bank spots | Remote over VPN | Freelance | Agency dialling in |
| B26621 | 2026-07-21 | Tue | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26622 | 2026-07-21 | Tue | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 204 premix |
| B26623 | 2026-07-21 | Tue | Mix B | 11:00 | 19:30 | Harbor Bank spots | In house | Freelance | VO record and mix |
| B26624 | 2026-07-22 | Wed | Edit 1 | 09:30 | 18:00 | Harbor Bank spots | In house | Freelance |   |
| B26625 | 2026-07-22 | Wed | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26626 | 2026-07-22 | Wed | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26627 | 2026-07-22 | Wed | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26628 | 2026-07-22 | Wed | Mix A | 10:00 | 19:00 | Tidewater S2 | Client attending | T. Williamson | Ep 204 final mix |
| B26629 | 2026-07-22 | Wed | Color 1 | 19:00 | 23:00 | Harbor Bank spots | Remote over VPN | Freelance | Agency in Los Angeles |
| B26630 | 2026-07-23 | Thu | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26631 | 2026-07-23 | Thu | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26632 | 2026-07-23 | Thu | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26633 | 2026-07-23 | Thu | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 204 final mix |
| B26634 | 2026-07-23 | Thu | Edit 2 | 18:30 | 22:30 | Tidewater S2 | Remote over VPN | Freelance | Client in Los Angeles, ep 205 lock |
| B26635 | 2026-07-24 | Fri | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26636 | 2026-07-24 | Fri | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26637 | 2026-07-24 | Fri | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26638 | 2026-07-24 | Fri | Mix A | 10:00 | 19:00 | Tidewater S2 | Client attending | T. Williamson | Ep 204 final mix |
| B26639 | 2026-07-24 | Fri | QC | 10:00 | 16:00 | Tidewater S2 | In house | Freelance | Ep 203 QC |
| B26640 | 2026-07-24 | Fri | Client lounge | 14:00 | 17:00 | Harbor Bank spots | Stream | T. Tesfaye | NDI to lounge and QC |
| B26641 | 2026-07-25 | Sat | Edit 3 | 10:00 | 17:00 | Tidewater S2 | In house | Freelance |   |
| B26642 | 2026-07-25 | Sat | Mix A | 10:00 | 18:00 | Tidewater S2 | In house | T. Williamson | Ep 205 premix |
| B26643 | 2026-07-26 | Sun | Mix A | 11:00 | 19:00 | Tidewater S2 | Client attending | T. Williamson | Ep 205 final mix. Showrunner only free Sunday. |
| B26644 | 2026-07-26 | Sun | Color 1 | 15:00 | 20:00 | Harbor Bank spots | In house | R. Abebe |   |
| B26645 | 2026-07-27 | Mon | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26646 | 2026-07-27 | Mon | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26647 | 2026-07-27 | Mon | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26648 | 2026-07-27 | Mon | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 206 |
| B26649 | 2026-07-27 | Mon | QC | 10:00 | 17:00 | Tidewater S2 | In house | Freelance | Ep 204 QC, stream feed 13:00 to 16:00 |
| B26650 | 2026-07-27 | Mon | Client lounge | 13:00 | 16:00 | Harbor Bank spots | Stream | T. Tesfaye | NDI to lounge and QC, agency attending |
| B26651 | 2026-07-28 | Tue | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26652 | 2026-07-28 | Tue | Edit 5 | 09:30 | 18:00 | Corner Store (doc) | In house | Freelance | New job starts |
| B26653 | 2026-07-28 | Tue | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26654 | 2026-07-28 | Tue | DCP | 10:00 | 18:00 | Saltmarsh | In house | T. Tesfaye | Test DCP, reel 1 |
| B26655 | 2026-07-28 | Tue | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26656 | 2026-07-28 | Tue | Mix A | 10:00 | 19:00 | Tidewater S2 | Client attending | T. Williamson | Ep 206 |
| B26657 | 2026-07-29 | Wed | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26658 | 2026-07-29 | Wed | Edit 5 | 09:30 | 18:00 | Corner Store (doc) | In house | Freelance |   |
| B26659 | 2026-07-29 | Wed | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26660 | 2026-07-29 | Wed | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26661 | 2026-07-29 | Wed | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 206 |
| B26662 | 2026-07-29 | Wed | Edit 2 | 18:00 | 22:00 | Tidewater S2 | Remote over VPN | Freelance | Client in Los Angeles, ep 206 notes |
| B26663 | 2026-07-30 | Thu | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26664 | 2026-07-30 | Thu | Edit 5 | 09:30 | 18:00 | Corner Store (doc) | In house | Freelance |   |
| B26665 | 2026-07-30 | Thu | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |
| B26666 | 2026-07-30 | Thu | Edit 4 | 10:00 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26667 | 2026-07-30 | Thu | Mix A | 10:00 | 19:00 | Tidewater S2 | In house | T. Williamson | Ep 206 |
| B26668 | 2026-07-31 | Fri | Edit 3 | 09:30 | 19:00 | Tidewater S2 | In house | Freelance |   |
| B26669 | 2026-07-31 | Fri | Color 2 | 10:00 | 19:00 | Saltmarsh | In house | R. Abebe |   |

… (3 more rows in the original file)
