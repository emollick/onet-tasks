# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 60-bpt-fw\_sysctl.conf

[Open the file](inputs/60-bpt-fw_sysctl.conf) · CONF file, 1 KB

```
# /etc/sysctl.d/60-bpt-fw.conf   both nodes   sryan 2026-08-06

net.ipv4.ip_forward = 1
net.ipv4.ip_nonlocal_bind = 1
net.ipv4.conf.all.rp_filter = 1
net.ipv4.conf.default.rp_filter = 1
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.all.send_redirects = 0
net.ipv4.conf.default.send_redirects = 0
net.ipv4.conf.all.accept_source_route = 0
net.ipv4.conf.all.arp_ignore = 1
net.ipv4.conf.all.arp_announce = 2
net.ipv6.conf.all.disable_ipv6 = 1
net.ipv6.conf.default.disable_ipv6 = 1

# conntrack. Times follow the ASA "timeout" lines
net.netfilter.nf_conntrack_max = 1048576
net.netfilter.nf_conntrack_tcp_timeout_established = 3600
net.netfilter.nf_conntrack_udp_timeout = 120
net.netfilter.nf_conntrack_udp_timeout_stream = 120
net.netfilter.nf_conntrack_icmp_timeout = 10
net.netfilter.nf_conntrack_tcp_loose = 0
net.netfilter.nf_conntrack_log_invalid = 0
```

## RE\_ Firewall cutover - loose ends.eml

[Open the file](inputs/RE_%20Firewall%20cutover%20-%20loose%20ends.eml) · email, 3 KB

```
From: Soo-ah Singh <soo-ah.singh@pequonnockdocs.com>
To: Wei Flores <wei.flores@pequonnockdocs.com>
Cc: Deborah Rice <deborah.rice@pequonnockdocs.com>, Scott Ryan <scott.ryan@pequonnockdocs.com>, Svetlana Kaplan <svetlana.kaplan@pequonnockdocs.com>, Linda Thomas <linda.thomas@pequonnockdocs.com>, Carol Lynch <carol.lynch@pequonnockdocs.com>
Date: Thu, 13 Aug 2026 08:41:17 -0400
Subject: RE: Firewall cutover - loose ends

Wei,

Adding you, the thread below has what people have told me so far.

From me: ISP ticket is LW-558102, Lightway will clear ARP on their router at 22:30 when I call. The core switch already points 10.20.60-99 at 10.20.70.2, so nothing changes there. Config, hit counts and the July connection summary are from Monday's export. The ASA has not been reloaded since March.

Our own team still SSH to the ASA from desks on 10.10.5.0. We can live with the jump hosts.

Soo-ah

________________________________
From: Svetlana Kaplan
Sent: Wednesday, August 12, 2026 4:19 PM
To: Soo-ah Singh; Linda Thomas
Cc: Scott Ryan; Carol Lynch
Subject: RE: Firewall cutover - loose ends

Harborline relay: the job is built. BPTCXFR1 will send the archive by SFTP (22) to BPTMFTE1, and the edge sends it on by SFTP to the bank, same address as now, 192.0.2.66. I could not test it because the ASA has no rule for either leg and I was told not to ask for new ones this close to the swap. Please put both legs in the new firewall.

Once the bank is ready I will move the job. The first send through the relay would be Tuesday's, 05:00. I would like to see that one arrive before anybody takes the old path away.

Svetlana

________________________________
From: Linda Thomas
Sent: Wednesday, August 12, 2026 2:02 PM
To: Soo-ah Singh; Svetlana Kaplan
Subject: RE: Firewall cutover - loose ends

Two from my side.

Harborline's network people add 203.0.113.10 to their allowlist on Monday, August 24 at 8 in the morning. They would not do a weekend. Our current address comes off their list at month end.

Housatonic Valley Water will not be on SFTP before November 9. I have asked twice. They send one file a night and their bills have to be in the mail the next day, so please do not cut them off.

Linda

________________________________
From: Carol Lynch
Sent: Tuesday, August 11, 2026 5:37 PM
To: Soo-ah Singh
Subject: RE: Firewall cutover - loose ends

Kernbach look after the fourteen inserters and nothing else on my floor. Their engineers come in from one machine, 192.168.150.10. Remote desktop for the controller, VNC for the operator screen, SSH for the drives.

The inserters report to Kernbach's broker and fetch firmware from their repository, both at their end of the tunnel. Our uptime credits depend on the reporting, so it has to survive the weekend.

Carol

________________________________
From: Soo-ah Singh
Sent: Tuesday, August 11, 2026 11:20 AM
To: Svetlana Kaplan; Linda Thomas; Carol Lynch; Aaron Pruitt; Scott Ryan
Subject: Firewall cutover - loose ends

All,

We replace the production firewall on Saturday night, August 22, 22:00 to 02:00. Tell me by Wednesday about anything that is changing on your side around that date, or that you think we may not know about.

Aaron has already sent me the transmission calendar.

Soo-ah Singh
Network Operations, Pequonnock Document Services
```

## SEC-STD-014\_network-firewall-standard\_v3.1.pdf

[Open the file](inputs/SEC-STD-014_network-firewall-standard_v3.1.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SEC-STD-014 Network firewall standard, version 3.1
Page 1
Pequonnock Document Services
SEC-STD-014 Network firewall standard
Version
3.1
Effective
1 March 2026
Owner
Deborah Rice, Director, Information Security
Next review
March 2027
Applies to
Every firewall between networks at Bridgeport and
Allentown
Contact
Tiffany Duncan, Compliance
1. Purpose
1.1  This standard sets what a firewall rule set at Pequonnock must look like. It covers new builds and
changes to existing ones. A rule set that was acceptable on an older platform does not become
acceptable on a new one by being copied.
2. Default position
2.1  Traffic to the firewall itself and traffic through it is dropped unless a rule allows it. This applies between
every pair of networks and in both directions. The order of trust between networks gives no right of
passage.
2.2  Traffic that the firewall itself originates may be allowed without a rule for each service.
2.3  IPv6 is not used at either plant and is dropped.
2.4  Packets that arrive on an Internet interface with a private, loopback or link-local source address are
dropped.
2.5  Dropped packets are logged. Logging is rate limited so that a scan cannot fill the collector.
3. Rules
3.1  A rule names its source, destination, protocol and port. "Any" is allowed only for the Internet side of a
service published to the public and for outbound mail from the relay. User networks may be named as
networks. Servers are named one by one or as a listed group.
3.2  Every rule has a current business use and an owner who is named in the inventory. An old rule without
both is not carried into a new build.
3.3  Every rule carries a comment with an identifier and the owner.
3.4  A rule that depends on an exception, or that is meant to end, shows the end date in its comment.
3.5  The rule set is kept as a text file that loads without warnings.
4. Cardholder data environment (CDE)
4.1  Only flows needed for card work enter or leave the CDE. New flows into it are agreed with Compliance
first.
4.2  No host in the CDE connects to the Internet or is reached from it. Files go through a host in the DMZ.
4.3  Interactive sessions to CDE servers start from a jump host. The card operations console is the only
application open to users.

--- page 2 of 2 ---
SEC-STD-014 Network firewall standard, version 3.1
Page 2
5. Administration and monitoring
5.1  Servers, floor controllers and network devices, including firewalls, are administered only from the jump
hosts.
5.2  Firewall management answers only on the management network.
5.3  Monitoring and backup run from the named servers in the inventory.
5.4  The vulnerability scanner may reach any port on any internal network.
6. Services that need an exception
6.1  FTP, Telnet, TFTP, SMB version 1, VNC, SNMP versions 1 and 2, and any other service that carries a
password or customer data in clear text.
7. Third parties
7.1  A supplier reaches only the devices it maintains, from an address it has given us, on the ports it needs.
A whole supplier network or a whole plant network is not a valid rule.
7.2  The same applies to clients and partners that connect through a tunnel. A tunnel is a transport and does
not replace a rule.
8. Exceptions
8.1  Exceptions are recorded in the security exceptions register with an end date.
8.2  Only the Director, Information Security can grant or extend an exception. After its end date an exception
gives no authority.
Change record. 3.1 March 2026: section 5.1 jump hosts, section 7.2 tunnels. 3.0 May 2025: section 4 rewritten. 2.4 June
2023: IPv6.
```

## asset-inventory\_2026-08-06.xlsx

[Open the file](inputs/asset-inventory_2026-08-06.xlsx) · Excel workbook, 10 KB

**Sheet: Servers**

| Server inventory, production networks |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Exported 6 Aug 2026 |   |   |   |   |   |   |
| Name | Address | Network | OS | Status | Owner | Role and notes |
| BPTMFTE1 | 10.20.40.10 | dmz | Debian 12 | In service | Svetlana Kaplan | MFT edge. SFTP and FTPS for clients, return files out. Core API on 8022 |
| BPTFTP1 | 10.20.40.12 | dmz | Debian 11 | In service | Svetlana Kaplan | Plain FTP for HVRW only. vsftpd, active and passive both on |
| BPTPRF1 | 10.20.40.20 | dmz | Debian 12 | In service | Svetlana Kaplan | Customer proof portal R7, nginx on 8443. Calls composition API on 8443. SQL link removed in R7, 22 Feb 2026. Sign-on at 192.0.2.200 |
| BPTSMTPR1 | 10.20.40.25 | dmz | Debian 12 | In service | Soo-ah Singh | Mail relay for proof notices. SPF record lists 203.0.113.25 |
| BPTPRF0 | 10.20.40.30 | dmz | CentOS 7 | Retired 27 Feb 2026 | Svetlana Kaplan | Old portal, powered off and recycled |
| BPTDC03 | 10.20.80.11 | prod | Windows 2022 | In service | Scott Ryan | prod domain, DNS, time. Takes time from 192.0.2.123. Forwards DNS to 10.10.1.10/.11 |
| BPTDC04 | 10.20.80.12 | prod | Windows 2022 | In service | Scott Ryan | prod domain, DNS, time. As DC03. Both replicate with ALTDC01 |
| BPTSQL1 | 10.20.80.21 | prod | Windows 2022 | In service | Aaron Pruitt | Job database. Mirror port 5022 |
| BPTJOBT1 | 10.20.80.22 | prod | Windows 2022 | In service | Aaron Pruitt | Job tracker. Second NIC 10.20.61.22 on the floor VLAN, no gateway. Web 443, device events 7310 |
| BPTPUSH1 | 10.20.80.31 | prod | Windows 2022 | In service | Svetlana Kaplan | Scheduled outbound file pushes |
| BPTMFTC1 | 10.20.80.35 | prod | Debian 12 | In service | Svetlana Kaplan | MFT core. Talks to the edge on 8022 both ways, collects from BPTFTP1 over SSH |
| BPTTFTP1 | 10.20.80.40 | prod | Debian 12 | In service | Carol Lynch | Inserter boot images and recipes, tftpd-hpa |
| BPTSPOOL1 | 10.20.80.41 | prod | Windows 2019 | In service | Aaron Pruitt | Print spool. IPDS to presses on 5001, press status in on 8010, IPPS 631 from the card side |
| BPTRIP2 | 10.20.80.44 | prod | Windows 2016 | Retired 20 Apr 2026 | Aaron Pruitt | RIP server. Address released |
| BPTKMS1 | 10.20.80.44 | prod | Debian 12 | In service since 12 May 2026 | Tiffany Duncan | Key management server for card data and archive encryption. KMIP 5696, admin console 8443 |
| BPTCCM1 | 10.20.80.50 | prod | Windows 2022 | In service | Svetlana Kaplan | Composition. API 8443 |
| BPTCCM2 | 10.20.80.51 | prod | Windows 2022 | In service | Svetlana Kaplan | Composition. API 8443 |
| BPTNAS1 | 10.20.80.60 | prod | Appliance | In service | Scott Ryan | Print archive, camera images |
| BPTWSUS1 | 10.20.80.65 | prod | Windows 2022 | In service | Scott Ryan | Windows patches for every server here, 8531 in. Upstream 198.51.100.180 and .181 |
| BPTADR1 | 10.20.80.70 | prod | Windows 2022 | In service | Aaron Pruitt | Address hygiene, monthly download |
| BPTCXFR1 | 10.20.90.15 | cde | Debian 12 | In service | Tiffany Duncan | Card file transfer |
| BPTCCMP1 | 10.20.90.20 | cde | Windows 2022 | In service | Tiffany Duncan | Card statement composition |
| BPTCSQL1 | 10.20.90.21 | cde | Windows 2022 | In service | Tiffany Duncan | Card job database. Holds PAN |
| BPTCWEB1 | 10.20.90.30 | cde | Windows 2022 | In service | Tiffany Duncan | Card operations console. Masked data only, 443 |
| BPTJMP1 | 10.20.99.10 | mgmt | Windows 2022 | In service | Scott Ryan | Jump host |
| BPTJMP2 | 10.20.99.11 | mgmt | Windows 2022 | In service | Scott Ryan | Jump host |
| BPTMON1 | 10.20.99.20 | mgmt | Debian 12 | In service | Soo-ah Singh | Monitoring. SNMPv3 to servers and floor, Prometheus |
| BPTLOG1 | 10.20.99.25 | mgmt | Debian 12 | In service | Soo-ah Singh | Log collector. 6514 TLS, 514 udp, flow export |
| BPTBKP1 | 10.20.99.30 | mgmt | RHEL 9 | In service | Scott Ryan | NetBackup master. Opens to clients on 1556 and 13724 |
| BPTMIR1 | 10.20.99.35 | mgmt | Debian 12 | In service | Scott Ryan | Linux package mirror. Upstream 198.51.100.190 |
| BPTVUL1 | 10.20.99.40 | mgmt | Appliance | In service | Tiffany Duncan | Vulnerability scanner. Runs Sundays 01:00-05:00 |
| - | 10.10.1.10 | corp | Windows 2022 | In service | Scott Ryan | Corporate DNS and DHCP. Holds the handheld scope for the floor |
| - | 10.10.1.11 | corp | Windows 2022 | In service | Scott Ryan | Corporate DNS |
| - | 10.10.1.25 | corp | Debian 12 | In service | Soo-ah Singh | Internal mail relay |
| - | 10.10.1.60 | corp | RHEL 9 | In service | Scott Ryan | ERP application server |
| ALTDC01 | 10.30.80.11 | Allentown | Windows 2022 | In service | Scott Ryan | Domain controller, replicates with DC03 and DC04 |
| ALTSQL1 | 10.30.80.21 | Allentown | Windows 2022 | In service | Aaron Pruitt | Job database mirror |
| ALTBKP1 | 10.30.80.30 | Allentown | RHEL 9 | In service | Scott Ryan | Backup copy target |
| ALTMFTC1 | 10.30.80.35 | Allentown | Debian 12 | Cold standby | Svetlana Kaplan | DR copy of the MFT core, powered on for exercises |
| ALTNAS1 | 10.30.80.60 | Allentown | Appliance | In service | Scott Ryan | Archive copy |
| ALT-SW1 | 10.30.60.21 | Allentown | - | In service | Soo-ah Singh | Floor switch |
| ALT-SW2 | 10.30.60.22 | Allentown | - | In service | Soo-ah Singh | Floor switch |

**Sheet: Floor devices**

| Floor devices |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Kept by Carol Lynch, Plant Engineering |   |   |   |   |   |   |
| Tag | Address | Device | Hall | Serial | Maintained by | Notes |
| INS-01 | 10.20.60.21 | Kernbach K-1800 inserter | A | KB48210 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-02 | 10.20.60.22 | Kernbach K-1800 inserter | A | KB48247 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-03 | 10.20.60.23 | Kernbach K-1800 inserter | A | KB48284 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-04 | 10.20.60.24 | Kernbach K-1800 inserter | A | KB48321 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-05 | 10.20.60.25 | Kernbach K-1800 inserter | A | KB48358 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-06 | 10.20.60.26 | Kernbach K-1800 inserter | A | KB48395 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-07 | 10.20.60.27 | Kernbach K-1800 inserter | A | KB48432 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-08 | 10.20.60.28 | Kernbach K-1800 inserter | A | KB48469 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-09 | 10.20.60.29 | Kernbach K-1800 inserter | A | KB48506 | Kernbach Mailing Systems | RDP, VNC, SSH |
| INS-10 | 10.20.60.30 | Kernbach K-2200 inserter | B | KB48543 | Kernbach Mailing Systems | RDP, VNC |
| INS-11 | 10.20.60.31 | Kernbach K-2200 inserter | B | KB48580 | Kernbach Mailing Systems | RDP, VNC |
| INS-12 | 10.20.60.32 | Kernbach K-2200 inserter | B | KB48617 | Kernbach Mailing Systems | RDP, VNC |
| INS-13 | 10.20.60.33 | Kernbach K-2200 inserter | B | KB48654 | Kernbach Mailing Systems | RDP, VNC |
| INS-14 | 10.20.60.34 | Kernbach K-2200 inserter | B | KB48691 | Kernbach Mailing Systems | RDP, VNC |
| PRS-01 | 10.20.60.51 | Continuous inkjet press | A | OP-7113 | Ostrander Press Services, on site |   |
| PRS-02 | 10.20.60.52 | Continuous inkjet press | A | OP-7122 | Ostrander Press Services, on site |   |
| PRS-03 | 10.20.60.53 | Continuous inkjet press | A | OP-7131 | Ostrander Press Services, on site |   |
| PRS-04 | 10.20.60.54 | Continuous inkjet press | A | OP-7140 | Ostrander Press Services, on site |   |
| PRS-05 | 10.20.60.55 | Continuous inkjet press | A | OP-7149 | Ostrander Press Services, on site |   |
| PRS-06 | 10.20.60.56 | Continuous inkjet press | B | OP-7158 | Ostrander Press Services, on site |   |
| PRS-07 | 10.20.60.57 | Continuous inkjet press | B | OP-7167 | Ostrander Press Services, on site |   |
| PRS-08 | 10.20.60.58 | Continuous inkjet press | B | OP-7176 | Ostrander Press Services, on site |   |
| CAM-01 | 10.20.60.71 | Mail integrity camera | A | MIC2207 | In house | SMBv1 only, firmware end of line |
| CAM-02 | 10.20.60.72 | Mail integrity camera | A | MIC2208 | In house | SMBv1 only, firmware end of line |
| CAM-03 | 10.20.60.73 | Mail integrity camera | A | MIC2209 | In house | SMBv1 only, firmware end of line |
| CAM-04 | 10.20.60.74 | Mail integrity camera | A | MIC2210 | In house | SMBv1 only, firmware end of line |
| CAM-05 | 10.20.60.75 | Mail integrity camera | B | MIC2211 | In house | SMBv1 only, firmware end of line |
| CAM-06 | 10.20.60.76 | Mail integrity camera | B | MIC2212 | In house | SMBv1 only, firmware end of line |
| HH-xx | 10.20.61.100-180 | Handheld scanner, 46 in use | A, B |   | In house | DHCP from 10.10.1.10. Uses job tracker web page |
| LAP-COMM | 10.20.60.90 | Commissioning laptop | B |   | Kernbach | Returned to Kernbach 14 Nov 2024 |

## bpt-fw\_build-sheet\_v0.6.docx

[Open the file](inputs/bpt-fw_build-sheet_v0.6.docx) · Word document, 38 KB

#### Build sheet: bpt-fw-a and bpt-fw-b

Replacement for bpt-prod-fw (ASA 5525-X pair). Change CHG-26-0833. Scott Ryan, Platforms. Version 0.6, 11 August 2026.

##### 1. Hosts

Two Dell R660xs in Seaview Avenue MDF, racks 4 and 6. Debian 13.1, kernel 6.12, nftables 1.1.3. Both are built, patched and reachable from the jump hosts. Active/standby, not load shared.

| Item                 | bpt-fw-a         | bpt-fw-b         |
|----------------------|------------------|------------------|
| Role at start        | Master           | Backup           |
| Outside, own address | 203.0.113.61/26  | 203.0.113.62/26  |
| dmz                  | 10.20.40.4/24    | 10.20.40.5/24    |
| floor                | 10.20.60.4/23    | 10.20.60.5/23    |
| corp transit         | 10.20.70.4/29    | 10.20.70.5/29    |
| prod                 | 10.20.80.4/24    | 10.20.80.5/24    |
| cde                  | 10.20.90.4/24    | 10.20.90.5/24    |
| mgmt                 | 10.20.99.4/24    | 10.20.99.5/24    |
| State sync           | 192.168.254.1/30 | 192.168.254.2/30 |

##### 2. Interfaces

Names are fixed by systemd link files and are the same on both hosts.

| Interface | ASA name | Network          | Notes                                                 |
|-----------|----------|------------------|-------------------------------------------------------|
| ens1f0    | outside  | 203.0.113.0/26   | ISP router is 203.0.113.1                             |
| bond0.40  | dmz      | 10.20.40.0/24    | LACP to bpt-dc-sw1 and sw2                            |
| bond0.60  | floor    | 10.20.60.0/23    |                                                       |
| bond0.70  | corp     | 10.20.70.0/29    | Corporate networks 10.10.0.0/16 sit behind 10.20.70.1 |
| bond0.80  | prod     | 10.20.80.0/24    |                                                       |
| bond0.90  | cde      | 10.20.90.0/24    |                                                       |
| bond0.99  | mgmt     | 10.20.99.0/24    |                                                       |
| ens3f1    | \-       | 192.168.254.0/30 | Direct cable between the two hosts                    |

The gateway address on each network (the ASA address today) moves to the master as a keepalived virtual address, so no server or switch needs a new gateway. Routes: default to 203.0.113.1, and 10.10.0.0/16 to 10.20.70.1. Nothing else.

##### 3. Software

| Package                              | What it does here                      | Settings                                                                                                                                                                                                            |
|--------------------------------------|----------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| nftables                             | Filter and NAT                         | /etc/nftables.conf, loaded by nftables.service at boot. One file, identical on both hosts. Not written yet                                                                                                          |
| keepalived 2.3                       | Failover                               | VRRP on all seven networks, multicast, one sync group. Config attached separately                                                                                                                                   |
| conntrack-tools                      | Copies connection state to the standby | conntrackd, FTFW mode, unicast UDP 3780 over ens3f1                                                                                                                                                                 |
| strongSwan 6.0 (swanctl)             | Three site-to-site tunnels             | IKEv2, local address 203.0.113.2. Policy-based: kernel policies only, no xfrm or vti interfaces. Traffic selectors copied from the ASA crypto map. Keys and proposals unchanged. Peers have no NAT in front of them |
| isc-dhcp-relay                       | Handheld DHCP                          | Listens on bond0.60, forwards to 10.10.1.10                                                                                                                                                                         |
| openssh-server                       | Admin                                  | Keys plus LDAP group                                                                                                                                                                                                |
| prometheus-node-exporter             | Host metrics for BPTMON1               | Port 9100. No SNMP daemon on these hosts                                                                                                                                                                            |
| chrony, rsyslog, unattended-upgrades | Housekeeping                           | Clients only. Time and DNS from the prod domain controllers, logs to BPTLOG1 on 6514, packages from BPTMIR1                                                                                                         |

Kernel settings are in 60-bpt-fw.conf. Routing protocols are not used.

##### 4. State of the lab test

- Tunnels come up against a spare ASA with the production proposals (10 August).

- Failover moves the virtual addresses in under three seconds with an empty ruleset.

- conntrackd replicates entries both ways.

- No traffic test with a real ruleset has been done.

##### 5. On the night, Saturday 22 August

| Time  | Step                                                                  | Who         |
|-------|-----------------------------------------------------------------------|-------------|
| 22:00 | Freeze change on ASA, export connections                              | Soo-ah      |
| 22:15 | Load ruleset on both hosts, check service status                      | Scott       |
| 22:30 | Shut ASA switch ports, start keepalived on both hosts, ISP clears ARP | Soo-ah, ISP |
| 22:40 | Tunnels up, tests                                                     | All         |
| 00:30 | Keep or roll back                                                     | Deborah     |
| 02:00 | Window closes                                                         |             |

Rollback is to stop keepalived and re-enable the ASA ports. The ASA stays racked and powered for 14 days.

## bpt-prod-fw\_conn-summary\_2026-07.csv

[Open the file](inputs/bpt-prod-fw_conn-summary_2026-07.csv) · CSV table, 918 KB

| week\_starting | first\_seen | last\_seen | in\_if | src\_ip | src\_xlate | out\_if | dst\_ip | dst\_xlate | proto | dst\_port | conns | bytes\_src\_to\_dst | bytes\_dst\_to\_src | action | acl |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-07-01 | 2026-07-01 00:02:40 | 2026-07-07 21:30:39 | floor | 10.20.61.115 |   | prod | 10.20.80.12 |   | udp | 123 | 168 | 8156 | 10004 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:04:33 | 2026-07-07 18:08:30 | cde | 10.20.90.15 |   | prod | 10.20.80.12 |   | udp | 123 | 178 | 14285 | 15022 | permit | cde\_in |
| 2026-07-01 | 2026-07-01 00:04:36 | 2026-07-07 06:45:51 | prod | 10.20.80.11 |   | outside | 10.30.80.11 |   | tcp | 3268 | 81 | 973544 | 1056084 | permit | - |
| 2026-07-01 | 2026-07-01 00:05:57 | 2026-07-07 13:16:46 | prod | 10.20.80.50 |   | corp | 10.10.1.25 |   | tcp | 25 | 32 | 294485 | 29723 | permit | - |
| 2026-07-01 | 2026-07-01 00:06:12 | 2026-07-07 23:37:36 | dmz | 10.20.40.12 |   | prod | 10.20.80.12 |   | tcp | 53 | 14 | 9415 | 46219 | permit | dmz\_in |
| 2026-07-01 | 2026-07-01 00:06:48 | 2026-07-07 07:34:58 | floor | 10.20.60.54 |   | prod | 10.20.80.11 |   | udp | 123 | 163 | 10837 | 8247 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:08:12 | 2026-07-07 23:10:08 | prod | 10.20.80.41 |   | floor | 10.20.60.57 |   | tcp | 5001 | 443 | 191291534466 | 55301392 | permit | - |
| 2026-07-01 | 2026-07-01 00:11:26 | 2026-07-07 05:52:29 | floor | 10.20.60.22 |   | prod | 10.20.80.11 |   | udp | 123 | 175 | 15860 | 16812 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:11:51 | 2026-07-01 02:30:10 | outside | 198.19.5.14 |   | dmz | 10.20.40.30 | 203.0.113.30 | tcp | 8443 | 5 | 300 | 0 | deny | outside\_in |
| 2026-07-01 | 2026-07-01 00:14:30 | 2026-07-07 03:05:09 | mgmt | 10.20.99.30 |   | cde | 10.20.90.21 |   | tcp | 13724 | 13 | 5250682 | 7481318484 | permit | - |
| 2026-07-01 | 2026-07-01 00:18:58 | 2026-07-07 13:43:28 | floor | 10.20.60.32 |   | prod | 10.20.80.22 |   | tcp | 7310 | 418 | 179832698 | 0 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:21:55 | 2026-07-07 08:29:11 | mgmt | 10.20.99.35 |   | prod | 10.20.80.11 |   | udp | 53 | 1560 | 144142 | 378739 | permit | - |
| 2026-07-01 | 2026-07-01 00:21:57 | 2026-07-07 06:06:19 | floor | 10.20.60.28 |   | prod | 10.20.80.12 |   | udp | 123 | 161 | 10116 | 10698 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:25:46 | 2026-07-07 00:36:41 | mgmt | 10.20.99.30 |   | cde | 10.20.90.20 |   | tcp | 13724 | 13 | 4286375 | 11351536137 | permit | - |
| 2026-07-01 | 2026-07-01 00:25:58 | 2026-07-07 18:33:08 | cde | 10.20.90.20 |   | prod | 10.20.80.12 |   | tcp | 88 | 89 | 492397 | 597659 | permit | cde\_in |
| 2026-07-01 | 2026-07-01 00:28:16 | 2026-07-07 18:29:36 | prod | 10.20.80.11 |   | outside | 10.30.80.11 |   | udp | 123 | 120 | 9585 | 43273 | permit | - |
| 2026-07-01 | 2026-07-01 00:29:10 | 2026-07-07 04:54:13 | floor | 10.20.60.24 |   | prod | 10.20.80.11 |   | udp | 53 | 389 | 30207 | 85196 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:29:26 | 2026-07-07 04:49:14 | mgmt | 10.20.99.30 |   | prod | 10.20.80.40 |   | tcp | 13724 | 14 | 6677455 | 16207515151 | permit | - |
| 2026-07-01 | 2026-07-01 00:30:23 | 2026-07-07 04:45:01 | mgmt | 10.20.99.30 |   | prod | 10.20.80.11 |   | tcp | 13724 | 15 | 9295009 | 11623540306 | permit | - |
| 2026-07-01 | 2026-07-01 00:30:32 | 2026-07-07 20:58:53 | cde | 10.20.90.20 |   | prod | 10.20.80.11 |   | udp | 123 | 180 | 14414 | 16148 | permit | cde\_in |
| 2026-07-01 | 2026-07-01 00:30:49 | 2026-07-07 00:49:15 | mgmt | 10.20.99.30 |   | prod | 10.20.80.35 |   | tcp | 13724 | 13 | 8619593 | 12727614863 | permit | - |
| 2026-07-01 | 2026-07-01 00:31:14 | 2026-07-07 01:18:51 | mgmt | 10.20.99.30 |   | prod | 10.20.80.12 |   | tcp | 13724 | 14 | 9258016 | 8777923814 | permit | - |
| 2026-07-01 | 2026-07-01 00:33:08 | 2026-07-07 02:43:28 | mgmt | 10.20.99.30 |   | prod | 10.20.80.65 |   | tcp | 13724 | 15 | 9877816 | 13705169577 | permit | - |
| 2026-07-01 | 2026-07-01 00:39:51 | 2026-07-07 04:55:59 | mgmt | 10.20.99.30 |   | dmz | 10.20.40.20 |   | tcp | 1556 | 14 | 7658482 | 12237179740 | permit | - |
| 2026-07-01 | 2026-07-01 00:42:33 | 2026-07-07 04:32:17 | dmz | 10.20.40.20 |   | prod | 10.20.80.11 |   | tcp | 53 | 13 | 10230 | 43000 | permit | dmz\_in |
| 2026-07-01 | 2026-07-01 00:45:45 | 2026-07-07 04:21:05 | mgmt | 10.20.99.30 |   | prod | 10.20.80.31 |   | tcp | 13724 | 14 | 7611115 | 17112278877 | permit | - |
| 2026-07-01 | 2026-07-01 00:50:42 | 2026-07-07 19:52:26 | prod | 10.20.80.41 |   | floor | 10.20.60.56 |   | tcp | 5001 | 484 | 114821673607 | 73189038 | permit | - |
| 2026-07-01 | 2026-07-01 00:54:44 | 2026-07-07 01:21:43 | mgmt | 10.20.99.30 |   | prod | 10.20.80.22 |   | tcp | 1556 | 13 | 5927043 | 16290777950 | permit | - |
| 2026-07-01 | 2026-07-01 00:57:25 | 2026-07-07 02:09:08 | floor | 10.20.60.57 |   | prod | 10.20.80.22 |   | tcp | 7310 | 422 | 161007960 | 0 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 00:59:31 | 2026-07-07 02:38:02 | mgmt | 10.20.99.30 |   | prod | 10.20.80.21 |   | tcp | 13724 | 13 | 5728065 | 9380800692 | permit | - |
| 2026-07-01 | 2026-07-01 01:01:24 | 2026-07-07 22:48:05 | mgmt | 10.20.99.20 |   | prod | 10.20.80.44 |   | udp | 161 | 2160 | 120081 | 717171 | permit | - |
| 2026-07-01 | 2026-07-01 01:03:57 | 2026-07-07 08:29:10 | floor | 10.20.60.76 |   | prod | 10.20.80.11 |   | udp | 53 | 443 | 35449 | 76342 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:04:07 | 2026-07-07 21:37:49 | floor | 10.20.60.27 |   | outside | 192.168.150.20 |   | tcp | 8883 | 8 | 21861920 | 4268326 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:04:53 | 2026-07-07 01:22:11 | mgmt | 10.20.99.30 |   | prod | 10.20.80.41 |   | tcp | 13724 | 11 | 7003560 | 11669444930 | permit | - |
| 2026-07-01 | 2026-07-01 01:04:57 | 2026-07-07 17:34:49 | outside | 10.30.80.11 |   | prod | 10.20.80.12 |   | tcp | 59878 | 26 | 273152 | 318951 | permit | - |
| 2026-07-01 | 2026-07-01 01:05:13 | 2026-07-07 05:51:34 | floor | 10.20.60.56 |   | prod | 10.20.80.11 |   | udp | 123 | 170 | 9074 | 9484 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:07:05 | 2026-07-07 18:19:44 | cde | 10.20.90.20 |   | prod | 10.20.80.12 |   | tcp | 445 | 107 | 340402 | 445430 | permit | cde\_in |
| 2026-07-01 | 2026-07-01 01:08:22 | 2026-07-07 19:38:41 | floor | 10.20.61.118 |   | prod | 10.20.80.11 |   | udp | 123 | 164 | 13196 | 14225 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:08:33 | 2026-07-07 00:48:28 | mgmt | 10.20.99.30 |   | prod | 10.20.80.51 |   | tcp | 1556 | 16 | 6259387 | 14640327316 | permit | - |
| 2026-07-01 | 2026-07-01 01:09:21 | 2026-07-07 05:32:02 | floor | 10.20.60.55 |   | corp | 10.10.1.25 |   | tcp | 25 | 4 | 9852 | 2955 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:15:17 | 2026-07-07 00:52:27 | mgmt | 10.20.99.30 |   | prod | 10.20.80.12 |   | tcp | 1556 | 14 | 4340173 | 11002965678 | permit | - |
| 2026-07-01 | 2026-07-01 01:16:26 | 2026-07-07 03:50:06 | mgmt | 10.20.99.30 |   | prod | 10.20.80.44 |   | tcp | 13724 | 12 | 6844269 | 7511493501 | permit | - |
| 2026-07-01 | 2026-07-01 01:16:35 | 2026-07-07 00:14:26 | mgmt | 10.20.99.30 |   | prod | 10.20.80.35 |   | tcp | 1556 | 12 | 7698762 | 12634334972 | permit | - |
| 2026-07-01 | 2026-07-01 01:18:59 | 2026-07-07 12:04:50 | cde | 10.20.90.30 |   | prod | 10.20.80.44 |   | tcp | 5696 | 690 | 1301083 | 2019638 | permit | cde\_in |
| 2026-07-01 | 2026-07-01 01:19:30 | 2026-07-07 09:50:54 | floor | 10.20.61.121 |   | prod | 10.20.80.11 |   | udp | 123 | 165 | 10447 | 12595 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:23:06 | 2026-07-07 15:23:27 | floor | 10.20.60.25 |   | mgmt | 10.20.99.25 |   | udp | 514 | 2754 | 760359 | 0 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:25:16 | 2026-07-07 09:19:50 | floor | 10.20.60.33 |   | prod | 10.20.80.12 |   | udp | 53 | 416 | 43860 | 46627 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:25:38 | 2026-07-07 19:19:15 | mgmt | 10.20.99.40 |   | prod | 10.20.80.11 |   | udp | 123 | 161 | 8540 | 8024 | permit | - |
| 2026-07-01 | 2026-07-01 01:25:39 | 2026-07-07 11:09:03 | mgmt | 10.20.99.20 |   | prod | 10.20.80.21 |   | udp | 161 | 1898 | 180400 | 839591 | permit | - |
| 2026-07-01 | 2026-07-01 01:26:51 | 2026-07-07 11:47:37 | floor | 10.20.60.23 |   | prod | 10.20.80.11 |   | udp | 53 | 404 | 28842 | 58623 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:29:03 | 2026-07-07 15:49:48 | mgmt | 10.20.99.20 |   | floor | 10.20.60.51 |   | udp | 161 | 1985 | 152663 | 941434 | permit | - |
| 2026-07-01 | 2026-07-01 01:30:31 | 2026-07-07 06:13:52 | floor | 10.20.60.54 |   | prod | 10.20.80.11 |   | udp | 53 | 396 | 36301 | 84157 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:34:32 | 2026-07-07 00:51:57 | prod | 10.20.80.41 |   | floor | 10.20.60.58 |   | tcp | 5001 | 492 | 209528311321 | 74229411 | permit | - |
| 2026-07-01 | 2026-07-01 01:35:46 | 2026-07-07 21:59:36 | prod | 10.20.80.22 |   | corp | 10.10.1.25 |   | tcp | 25 | 35 | 384957 | 42299 | permit | - |
| 2026-07-01 | 2026-07-01 01:35:58 | 2026-07-07 04:06:56 | mgmt | 10.20.99.30 |   | cde | 10.20.90.30 |   | tcp | 13724 | 10 | 6537741 | 5931245107 | permit | - |
| 2026-07-01 | 2026-07-01 01:37:27 | 2026-07-07 18:05:26 | floor | 10.20.60.25 |   | prod | 10.20.80.11 |   | udp | 53 | 415 | 39335 | 55452 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:39:25 | 2026-07-07 10:36:10 | floor | 10.20.60.52 |   | prod | 10.20.80.12 |   | udp | 123 | 160 | 11324 | 7571 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:39:46 | 2026-07-07 17:02:30 | floor | 10.20.60.29 |   | mgmt | 10.20.99.25 |   | udp | 514 | 2702 | 463082 | 0 | permit | floor\_in |
| 2026-07-01 | 2026-07-01 01:39:58 | 2026-07-07 20:21:51 | floor | 10.20.60.53 |   | prod | 10.20.80.41 |   | tcp | 8010 | 916 | 1107721 | 319296 | permit | floor\_in |

… (7,265 more rows in the original file)

## bpt-prod-fw\_show-outputs\_2026-08-10.txt

[Open the file](inputs/bpt-prod-fw_show-outputs_2026-08-10.txt) · text, 40 KB

```
bpt-prod-fw/pri/act# terminal pager 0
bpt-prod-fw/pri/act# show clock
09:12:40.117 EDT Mon Aug 10 2026
bpt-prod-fw/pri/act# show version | include Version|up|Hardware
Cisco Adaptive Security Appliance Software Version 9.14(4)23 
Device Manager Version 7.17(1)152
bpt-prod-fw up 149 days 3 hours
failover cluster up 149 days 3 hours
Hardware:   ASA5525, 8192 MB RAM, CPU Lynnfield 2394 MHz, 1 CPU (4 cores)
bpt-prod-fw/pri/act# show nameif
Interface                Name                     Security
GigabitEthernet0/0       outside                    0
Port-channel1.40         dmz                       40
Port-channel1.60         floor                     60
Port-channel1.70         corp                      70
Port-channel1.80         prod                      80
Port-channel1.90         cde                       90
Port-channel1.99         mgmt                     100
bpt-prod-fw/pri/act# show access-list
access-list cached ACL log flows: total 37, denied 37 (deny-flow-max 4096)
            alert-interval 300
access-list outside_in; 28 elements; name hash: 0xecae6401
access-list outside_in line 1 remark Client deliveries - SFTP
access-list outside_in line 2 extended permit tcp object-group CLIENTS-SFTP object MFT-EDGE1 eq ssh 0x08425fe8 
  access-list outside_in line 2 extended permit tcp host 198.51.100.10 host 10.20.40.10 eq ssh (hitcnt=839) 0x9ddd550e 
  access-list outside_in line 2 extended permit tcp host 198.51.100.18 host 10.20.40.10 eq ssh (hitcnt=341) 0x93318eb5 
  access-list outside_in line 2 extended permit tcp host 198.51.100.26 host 10.20.40.10 eq ssh (hitcnt=435) 0xe6933b06 
  access-list outside_in line 2 extended permit tcp host 198.51.100.34 host 10.20.40.10 eq ssh (hitcnt=1154) 0x1b6a876c 
  access-list outside_in line 2 extended permit tcp host 198.51.100.42 host 10.20.40.10 eq ssh (hitcnt=0) 0xa0b0cf65 
  access-list outside_in line 2 extended permit tcp host 198.51.100.50 host 10.20.40.10 eq ssh (hitcnt=3438) 0x35a38db9 
  access-list outside_in line 2 extended permit tcp host 192.0.2.10 host 10.20.40.10 eq ssh (hitcnt=216) 0x075f9402 
  access-list outside_in line 2 extended permit tcp host 192.0.2.18 host 10.20.40.10 eq ssh (hitcnt=47) 0xe57ba102 
  access-list outside_in line 2 extended permit tcp host 192.0.2.26 host 10.20.40.10 eq ssh (hitcnt=518) 0x634468d4 
  access-list outside_in line 2 extended permit tcp host 192.0.2.34 host 10.20.40.10 eq ssh (hitcnt=59) 0xfc338a24 
  access-list outside_in line 2 extended permit tcp host 192.0.2.42 host 10.20.40.10 eq ssh (hitcnt=651) 0x5f7ccfa6 
access-list outside_in line 3 remark Client deliveries - FTPS explicit, passive range set on the edge
access-list outside_in line 4 extended permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 eq ftp 0x2e7a3c70 
  access-list outside_in line 4 extended permit tcp host 192.0.2.50 host 10.20.40.10 eq ftp (hitcnt=326) 0xe99fd145 
  access-list outside_in line 4 extended permit tcp host 192.0.2.58 host 10.20.40.10 eq ftp (hitcnt=353) 0x3c7cff53 
access-list outside_in line 5 extended permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 range 50000 50199 0xbb901871 
  access-list outside_in line 5 extended permit tcp host 192.0.2.50 host 10.20.40.10 range 50000 50199 (hitcnt=556) 0xa479b991 
  access-list outside_in line 5 extended permit tcp host 192.0.2.58 host 10.20.40.10 range 50000 50199 (hitcnt=513) 0xe86e6d57 
access-list outside_in line 6 remark HVRW nightly - plain FTP, CHG-18-0417
access-list outside_in line 7 extended permit tcp object HVRW object FTP-LEGACY eq ftp 0x8453ac51 
  access-list outside_in line 7 extended permit tcp host 198.51.100.58 host 10.20.40.12 eq ftp (hitcnt=151) 0x34de0d9f 
access-list outside_in line 8 remark Proof portal
access-list outside_in line 9 extended permit tcp any object PROOF-PORTAL eq 8443 0x29bff7e1 
  access-list outside_in line 9 extended permit tcp any host 10.20.40.20 eq 8443 (hitcnt=39527) 0x51483051 
access-list outside_in line 10 extended permit tcp any object PROOF-PORTAL eq www 0x2714c860 
  access-list outside_in line 10 extended permit tcp any host 10.20.40.20 eq www (hitcnt=0) 0xbfed2cb6 
access-list outside_in line 11 extended permit tcp any object PORTAL-OLD eq https 0xf40f7828 
  access-list outside_in line 11 extended permit tcp any host 10.20.40.30 eq https (hitcnt=143) 0xdf950400 
access-list outside_in line 12 remark Stratfield Dental direct upload to RIP CHG-22-1180
access-list outside_in line 13 extended permit tcp object STRATFIELD object RIP2 eq 8443 0xcba8c31c 
  access-list outside_in line 13 extended permit tcp host 198.51.100.26 host 10.20.80.44 eq 8443 (hitcnt=202) 0xc195f5a5 
access-list outside_in line 14 remark Bounces from the mail filter
access-list outside_in line 15 extended permit tcp object MAILFILTER object SMTP-RELAY eq smtp 0xc7996e44 
  access-list outside_in line 15 extended permit tcp host 198.51.100.77 host 10.20.40.25 eq smtp (hitcnt=893) 0xaafd47ce 
access-list outside_in line 16 remark ICMP
access-list outside_in line 17 extended permit icmp any any echo (hitcnt=0) 0x50fb123c 
access-list outside_in line 18 extended permit icmp any any unreachable (hitcnt=0) 0x04277d79 
access-list outside_in line 19 extended permit icmp any any time-exceeded (hitcnt=0) 0xe2ce3736 
access-list outside_in line 20 remark MSP monitoring trial CHG-25-0702
access-list outside_in line 21 extended permit udp host 198.51.100.90 object PROD-NET eq snmp time-range MSP-TRIAL (inactive) 0x7649bcac 
  access-list outside_in line 21 extended permit udp host 198.51.100.90 10.20.80.0 255.255.255.0 eq snmp time-range MSP-TRIAL (hitcnt=0) (inactive) 0x57a5e0ea 
access-list outside_in line 22 remark VPN
access-list outside_in line 23 extended permit esp any any (hitcnt=0) 0xd4c6e026 
access-list outside_in line 24 extended permit udp any any eq isakmp (hitcnt=0) 0xb38bb6bc 
access-list outside_in line 25 extended deny ip any any log informational interval 300 (hitcnt=8206) 0x0829bfe3 
access-list dmz_in; 21 elements; name hash: 0x86b67869
access-list dmz_in line 1 remark MFT edge to core
access-list dmz_in line 2 extended permit tcp object MFT-EDGE1 object MFT-CORE eq 8022 0xcd8b7a3b 
  access-list dmz_in line 2 extended permit tcp host 10.20.40.10 host 10.20.80.35 eq 8022 (hitcnt=14206) 0x4880b053 
access-list dmz_in line 3 remark Portal to composition API
access-list dmz_in line 4 extended permit tcp object PROOF-PORTAL object-group CCM-GRP eq 8443 0xe49a4bf4 
  access-list dmz_in line 4 extended permit tcp host 10.20.40.20 host 10.20.80.50 eq 8443 (hitcnt=144040) 0x1cb81e11 
  access-list dmz_in line 4 extended permit tcp host 10.20.40.20 host 10.20.80.51 eq 8443 (hitcnt=142879) 0x9f64b009 
access-list dmz_in line 5 extended permit tcp object PROOF-PORTAL object SQL1 eq 1433 0xf867440d 
  access-list dmz_in line 5 extended permit tcp host 10.20.40.20 host 10.20.80.21 eq 1433 (hitcnt=0) 0x5d0c8c14 
access-list dmz_in line 6 remark Infrastructure
access-list dmz_in line 7 extended permit udp object DMZ-NET object-group DC-GRP eq domain 0x6739adac 
  access-list dmz_in line 7 extended permit udp 10.20.40.0 255.255.255.0 host 10.20.80.11 eq domain (hitcnt=177697) 0xdd6304a4 
  access-list dmz_in line 7 extended permit udp 10.20.40.0 255.255.255.0 host 10.20.80.12 eq domain (hitcnt=182387) 0x1978408e 
access-list dmz_in line 8 extended permit tcp object DMZ-NET object-group DC-GRP eq domain 0xd8168366 
  access-list dmz_in line 8 extended permit tcp 10.20.40.0 255.255.255.0 host 10.20.80.11 eq domain (hitcnt=1207) 0x44439e9a 
  access-list dmz_in line 8 extended permit tcp 10.20.40.0 255.255.255.0 host 10.20.80.12 eq domain (hitcnt=1272) 0x038d1c01 
access-list dmz_in line 9 extended permit udp object DMZ-NET object-group DC-GRP eq ntp 0xba507fc7 
  access-list dmz_in line 9 extended permit udp 10.20.40.0 255.255.255.0 host 10.20.80.11 eq ntp (hitcnt=24341) 0x4232e9f0 
  access-list dmz_in line 9 extended permit udp 10.20.40.0 255.255.255.0 host 10.20.80.12 eq ntp (hitcnt=24119) 0xadd1405a 
access-list dmz_in line 10 extended permit tcp object DMZ-NET object LOG1 eq 6514 0x14f003a1 
  access-list dmz_in line 10 extended permit tcp 10.20.40.0 255.255.255.0 host 10.20.99.25 eq 6514 (hitcnt=2384) 0x3e9394e9 
access-list dmz_in line 11 extended permit tcp object DMZ-NET object MIR1 eq https 0xd062f1b9 
  access-list dmz_in line 11 extended permit tcp 10.20.40.0 255.255.255.0 host 10.20.99.35 eq https (hitcnt=1251) 0x5cbbb246 
access-list dmz_in line 12 remark old portal
access-list dmz_in line 13 extended permit ip object PORTAL-OLD any 0x5ce130a6 
  access-list dmz_in line 13 extended permit ip host 10.20.40.30 any (hitcnt=0) 0x312ffb15 
access-list dmz_in line 14 extended deny ip any 10.0.0.0 255.0.0.0 log informational interval 300 (hitcnt=0) 0x8ae9d2fb 
access-list dmz_in line 15 remark Return files to clients
access-list dmz_in line 16 extended permit tcp object MFT-EDGE1 object-group CLIENT-RETURN-SFTP eq ssh 0x0bbd40fd 
  access-list dmz_in line 16 extended permit tcp host 10.20.40.10 host 198.51.100.11 eq ssh (hitcnt=236) 0x8ac0e222 
  access-list dmz_in line 16 extended permit tcp host 10.20.40.10 host 198.51.100.51 eq ssh (hitcnt=879) 0xeece5d30 
  access-list dmz_in line 16 extended permit tcp host 10.20.40.10 host 198.51.100.35 eq ssh (hitcnt=101) 0xa179d7fa 
  access-list dmz_in line 16 extended permit tcp host 10.20.40.10 host 192.0.2.59 eq ssh (hitcnt=105) 0x7849977a 
access-list dmz_in line 17 remark Outbound proof notices
access-list dmz_in line 18 extended permit tcp object SMTP-RELAY any eq smtp 0x742195fe 
  access-list dmz_in line 18 extended permit tcp host 10.20.40.25 any eq smtp (hitcnt=18702) 0x6eda487d 
access-list dmz_in line 19 remark Web out
access-list dmz_in line 20 extended permit tcp object DMZ-NET any eq https 0x593da837 
  access-list dmz_in line 20 extended permit tcp 10.20.40.0 255.255.255.0 any eq https (hitcnt=30641) 0xc37160a8 
access-list dmz_in line 21 extended deny ip any any log informational interval 300 (hitcnt=0) 0xf2f353ec 
access-list corp_in; 26 elements; name hash: 0x0d2eb8e3
access-list corp_in line 1 remark Card operations
access-list corp_in line 2 extended permit tcp object CORP-CARDOPS object CWEB1 eq https 0x22227cdf 
  access-list corp_in line 2 extended permit tcp 10.10.40.0 255.255.255.0 host 10.20.90.30 eq https (hitcnt=13248) 0xd68a6d72 
access-list corp_in line 3 extended permit tcp object CORP-CARDOPS object CSQL1 eq 1433 0xe3e2bf98 
  access-list corp_in line 3 extended permit tcp 10.10.40.0 255.255.255.0 host 10.20.90.21 eq 1433 (hitcnt=1011) 0xe5777d0d 
access-list corp_in line 4 remark IT admin CHG-19-0233
access-list corp_in line 5 extended permit ip object CORP-IT object CDE-NET 0x464d3eb4 
  access-list corp_in line 5 extended permit ip 10.10.5.0 255.255.255.0 10.20.90.0 255.255.255.0 (hitcnt=23) 0x24191781 
access-list corp_in line 6 extended deny ip any object CDE-NET log informational interval 300 0x19c89fa9 
  access-list corp_in line 6 extended deny ip any 10.20.90.0 255.255.255.0 log informational interval 300 (hitcnt=19) 0x743ae7e6 
access-list corp_in line 7 remark ERP job costing link
access-list corp_in line 8 extended permit tcp object ERP1 object SQL1 eq 1433 0x6618063b 
  access-list corp_in line 8 extended permit tcp host 10.10.1.60 host 10.20.80.21 eq 1433 (hitcnt=380) 0x1d4aefa5 
access-list corp_in line 9 remark Client services
access-list corp_in line 10 extended permit tcp object CORP-CSR object JOBT1 eq https 0x44065f7e 
  access-list corp_in line 10 extended permit tcp 10.10.20.0 255.255.255.0 host 10.20.80.22 eq https (hitcnt=45095) 0x495ab63f 
access-list corp_in line 11 remark Prepress
access-list corp_in line 12 extended permit tcp object CORP-PREPRESS object-group CCM-GRP eq 8443 0x7a1462e0 
  access-list corp_in line 12 extended permit tcp 10.10.30.0 255.255.255.0 host 10.20.80.50 eq 8443 (hitcnt=12592) 0x851d2baa 
  access-list corp_in line 12 extended permit tcp 10.10.30.0 255.255.255.0 host 10.20.80.51 eq 8443 (hitcnt=12305) 0x3f696faa 
access-list corp_in line 13 extended permit tcp object CORP-PREPRESS object NAS1 eq 445 0x59969ad7 
  access-list corp_in line 13 extended permit tcp 10.10.30.0 255.255.255.0 host 10.20.80.60 eq 445 (hitcnt=8901) 0x24def61e 
access-list corp_in line 14 remark IT admin
access-list corp_in line 15 extended permit tcp object CORP-IT object-group JUMP-HOSTS object-group ADMIN-PORTS 0xf28971a2 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.10 eq ssh (hitcnt=252) 0xf654d602 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.10 eq 3389 (hitcnt=2183) 0xb6d393c7 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.10 eq 5985 (hitcnt=0) 0xc12e880b 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.11 eq ssh (hitcnt=214) 0x674a3c04 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.11 eq 3389 (hitcnt=2134) 0xf566e5f0 
  access-list corp_in line 15 extended permit tcp 10.10.5.0 255.255.255.0 host 10.20.99.11 eq 5985 (hitcnt=0) 0x698fb3a5 
access-list corp_in line 16 extended permit tcp object CORP-IT object PROD-NET object-group ADMIN-PORTS 0x26a27f39 
  access-list corp_in line 16 extended permit tcp 10.10.5.0 255.255.255.0 10.20.80.0 255.255.255.0 eq ssh (hitcnt=0) 0xc7ce8a52 
  access-list corp_in line 16 extended permit tcp 10.10.5.0 255.255.255.0 10.20.80.0 255.255.255.0 eq 3389 (hitcnt=37) 0xd170028c 
  access-list corp_in line 16 extended permit tcp 10.10.5.0 255.255.255.0 10.20.80.0 255.255.255.0 eq 5985 (hitcnt=0) 0x6ef1f79e 
access-list corp_in line 17 remark Staff use the portal by its public name
access-list corp_in line 18 extended permit tcp object CORP-NET object PROOF-PORTAL eq 8443 0x809c6d1f 
  access-list corp_in line 18 extended permit tcp 10.10.0.0 255.255.0.0 host 10.20.40.20 eq 8443 (hitcnt=15859) 0x96d6bc45 
access-list corp_in line 19 remark QA camera review
access-list corp_in line 20 extended permit tcp object CORP-QA object-group CAMERAS eq https 0x41ea482f 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.71 eq https (hitcnt=664) 0xf3c720f9 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.72 eq https (hitcnt=670) 0x66e9edd2 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.73 eq https (hitcnt=656) 0xb7b164d3 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.74 eq https (hitcnt=678) 0x76879497 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.75 eq https (hitcnt=658) 0x1dcf5440 
  access-list corp_in line 20 extended permit tcp 10.10.6.0 255.255.255.0 host 10.20.60.76 eq https (hitcnt=663) 0x31e5dc11 
access-list corp_in line 21 extended deny ip any any log informational interval 300 (hitcnt=653) 0x24da7263 
access-list floor_in; 73 elements; name hash: 0xf2ef26c2
access-list floor_in line 1 remark Job tracker
access-list floor_in line 2 extended permit tcp object FLOOR-NET object JOBT1 eq 7310 0xedbc47e3 
  access-list floor_in line 2 extended permit tcp 10.20.60.0 255.255.254.0 host 10.20.80.22 eq 7310 (hitcnt=250007) 0xdc65a798 
access-list floor_in line 3 extended permit tcp object FLOOR-NET object JOBT1 eq https 0x58efc78c 
  access-list floor_in line 3 extended permit tcp 10.20.60.0 255.255.254.0 host 10.20.80.22 eq https (hitcnt=830702) 0xac879f9a 
access-list floor_in line 4 remark Inserter boot
access-list floor_in line 5 extended permit udp object-group INSERTERS object TFTP1 eq tftp 0x9e7e77e3 
  access-list floor_in line 5 extended permit udp host 10.20.60.21 host 10.20.80.40 eq tftp (hitcnt=18) 0x2fd21271 
  access-list floor_in line 5 extended permit udp host 10.20.60.22 host 10.20.80.40 eq tftp (hitcnt=20) 0xa3f3df66 
  access-list floor_in line 5 extended permit udp host 10.20.60.23 host 10.20.80.40 eq tftp (hitcnt=20) 0x115dc1ca 
  access-list floor_in line 5 extended permit udp host 10.20.60.24 host 10.20.80.40 eq tftp (hitcnt=19) 0x46bd3208 
  access-list floor_in line 5 extended permit udp host 10.20.60.25 host 10.20.80.40 eq tftp (hitcnt=18) 0xab1399a7 
  access-list floor_in line 5 extended permit udp host 10.20.60.26 host 10.20.80.40 eq tftp (hitcnt=15) 0x7242a32a 
  access-list floor_in line 5 extended permit udp host 10.20.60.27 host 10.20.80.40 eq tftp (hitcnt=17) 0x4bd69d04 
  access-list floor_in line 5 extended permit udp host 10.20.60.28 host 10.20.80.40 eq tftp (hitcnt=14) 0x1c9f5a32 
  access-list floor_in line 5 extended permit udp host 10.20.60.29 host 10.20.80.40 eq tftp (hitcnt=22) 0x5e83f9a5 
  access-list floor_in line 5 extended permit udp host 10.20.60.30 host 10.20.80.40 eq tftp (hitcnt=20) 0xd41d1d49 
  access-list floor_in line 5 extended permit udp host 10.20.60.31 host 10.20.80.40 eq tftp (hitcnt=20) 0xc146703d 
  access-list floor_in line 5 extended permit udp host 10.20.60.32 host 10.20.80.40 eq tftp (hitcnt=19) 0x0d5aabe6 
  access-list floor_in line 5 extended permit udp host 10.20.60.33 host 10.20.80.40 eq tftp (hitcnt=25) 0x41686da1 
  access-list floor_in line 5 extended permit udp host 10.20.60.34 host 10.20.80.40 eq tftp (hitcnt=22) 0x3d8aee11 
access-list floor_in line 6 remark Press status to spool
access-list floor_in line 7 extended permit tcp object-group PRESSES object SPOOL1 eq 8010 0xf38e598a 
  access-list floor_in line 7 extended permit tcp host 10.20.60.51 host 10.20.80.41 eq 8010 (hitcnt=21536) 0x466d843e 
  access-list floor_in line 7 extended permit tcp host 10.20.60.52 host 10.20.80.41 eq 8010 (hitcnt=22273) 0xde9519d9 
  access-list floor_in line 7 extended permit tcp host 10.20.60.53 host 10.20.80.41 eq 8010 (hitcnt=19357) 0x9329d99a 
  access-list floor_in line 7 extended permit tcp host 10.20.60.54 host 10.20.80.41 eq 8010 (hitcnt=22005) 0x0c1cad1b 
  access-list floor_in line 7 extended permit tcp host 10.20.60.55 host 10.20.80.41 eq 8010 (hitcnt=20310) 0xd6ac6017 
  access-list floor_in line 7 extended permit tcp host 10.20.60.56 host 10.20.80.41 eq 8010 (hitcnt=21739) 0xcb1e7954 
  access-list floor_in line 7 extended permit tcp host 10.20.60.57 host 10.20.80.41 eq 8010 (hitcnt=20080) 0x31b35843 
  access-list floor_in line 7 extended permit tcp host 10.20.60.58 host 10.20.80.41 eq 8010 (hitcnt=21072) 0x4bff024d 
access-list floor_in line 8 remark Camera images EX-26-004
access-list floor_in line 9 extended permit tcp object-group CAMERAS object NAS1 eq 445 0x754ad9c6 
  access-list floor_in line 9 extended permit tcp host 10.20.60.71 host 10.20.80.60 eq 445 (hitcnt=4201) 0x3eb94ef8 
  access-list floor_in line 9 extended permit tcp host 10.20.60.72 host 10.20.80.60 eq 445 (hitcnt=4627) 0x642a8c26 
  access-list floor_in line 9 extended permit tcp host 10.20.60.73 host 10.20.80.60 eq 445 (hitcnt=4360) 0x9b384ce1 
  access-list floor_in line 9 extended permit tcp host 10.20.60.74 host 10.20.80.60 eq 445 (hitcnt=4192) 0xc8ab6b8e 
  access-list floor_in line 9 extended permit tcp host 10.20.60.75 host 10.20.80.60 eq 445 (hitcnt=4730) 0xea570317 
  access-list floor_in line 9 extended permit tcp host 10.20.60.76 host 10.20.80.60 eq 445 (hitcnt=4675) 0xb9d722f1 
access-list floor_in line 10 remark Infrastructure
access-list floor_in line 11 extended permit udp object FLOOR-NET object-group DC-GRP eq domain 0xea52700f 
  access-list floor_in line 11 extended permit udp 10.20.60.0 255.255.254.0 host 10.20.80.11 eq domain (hitcnt=251241) 0xd3f327d8 
  access-list floor_in line 11 extended permit udp 10.20.60.0 255.255.254.0 host 10.20.80.12 eq domain (hitcnt=248178) 0xdb774147 
access-list floor_in line 12 extended permit udp object FLOOR-NET object-group DC-GRP eq ntp 0xffa0b5dd 
  access-list floor_in line 12 extended permit udp 10.20.60.0 255.255.254.0 host 10.20.80.11 eq ntp (hitcnt=173614) 0x541e700c 

… (the rest is in the original file)
```

## bpt-prod-fw\_show-run\_2026-08-10.txt

[Open the file](inputs/bpt-prod-fw_show-run_2026-08-10.txt) · text, 26 KB

```
bpt-prod-fw/pri/act# show running-config
: Saved

: 
: Serial Number: FCH2047J0KQ
: Hardware:   ASA5525, 8192 MB RAM, CPU Lynnfield 2394 MHz, 1 CPU (4 cores)
:
ASA Version 9.14(4)23 
!
hostname bpt-prod-fw
domain-name pequonnockdocs.com
enable password ***** pbkdf2
service-module 0 keepalive-timeout 4
service-module 0 keepalive-counter 6
names
no mac-address auto

!
interface GigabitEthernet0/0
 description ISP handoff - Lightway circuit LW/ENET/206118
 nameif outside
 security-level 0
 ip address 203.0.113.2 255.255.255.192 standby 203.0.113.3 
!
interface GigabitEthernet0/1
 description Po1 member to bpt-dc-sw1 Te1/0/21
 channel-group 1 mode active
 no nameif
 no security-level
 no ip address
!
interface GigabitEthernet0/2
 description Po1 member to bpt-dc-sw2 Te1/0/21
 channel-group 1 mode active
 no nameif
 no security-level
 no ip address
!
interface GigabitEthernet0/3
 shutdown
 no nameif
 no security-level
 no ip address
!
interface GigabitEthernet0/4
 shutdown
 no nameif
 no security-level
 no ip address
!
interface GigabitEthernet0/5
 shutdown
 no nameif
 no security-level
 no ip address
!
interface GigabitEthernet0/6
 description STATE failover interface
!
interface GigabitEthernet0/7
 description LAN failover interface
!
interface Management0/0
 management-only
 shutdown
 no nameif
 no security-level
 no ip address
!
interface Port-channel1
 description trunk to bpt-dc-sw1/sw2
 lacp max-bundle 8
 no nameif
 no security-level
 no ip address
!
interface Port-channel1.40
 description MFT edge, portal, mail relay
 vlan 40
 nameif dmz
 security-level 40
 ip address 10.20.40.1 255.255.255.0 standby 10.20.40.2 
!
interface Port-channel1.60
 description Production floor halls A and B
 vlan 60
 nameif floor
 security-level 60
 ip address 10.20.60.1 255.255.254.0 standby 10.20.60.2 
!
interface Port-channel1.70
 description Transit to corporate core
 vlan 70
 nameif corp
 security-level 70
 ip address 10.20.70.2 255.255.255.248 standby 10.20.70.3 
!
interface Port-channel1.80
 description Production servers
 vlan 80
 nameif prod
 security-level 80
 ip address 10.20.80.1 255.255.255.0 standby 10.20.80.2 
!
interface Port-channel1.90
 description Cardholder data
 vlan 90
 nameif cde
 security-level 90
 ip address 10.20.90.1 255.255.255.0 standby 10.20.90.2 
!
interface Port-channel1.99
 description Jump hosts, monitoring, backup
 vlan 99
 nameif mgmt
 security-level 100
 ip address 10.20.99.1 255.255.255.0 standby 10.20.99.2 
!
boot system disk0:/asa9-14-4-23-smp-k8.bin
ftp mode passive
clock timezone EST -5
clock summer-time EDT recurring
dns domain-lookup prod
dns server-group DefaultDNS
 name-server 10.20.80.11 
 name-server 10.20.80.12 
 domain-name pequonnockdocs.com
object network MFT-EDGE1
 host 10.20.40.10
 description BPTMFTE1
object network FTP-LEGACY
 host 10.20.40.12
 description BPTFTP1
object network PROOF-PORTAL
 host 10.20.40.20
 description BPTPRF1
object network SMTP-RELAY
 host 10.20.40.25
 description BPTSMTPR1
object network PORTAL-OLD
 host 10.20.40.30
object network DMZ-NET
 subnet 10.20.40.0 255.255.255.0
object network FLOOR-NET
 subnet 10.20.60.0 255.255.254.0
 description Seaview floor, both halls
object network PROD-NET
 subnet 10.20.80.0 255.255.255.0
object network SQL1
 host 10.20.80.21
 description BPTSQL1
object network JOBT1
 host 10.20.80.22
 description BPTJOBT1
object network PUSH1
 host 10.20.80.31
 description BPTPUSH1
object network MFT-CORE
 host 10.20.80.35
 description BPTMFTC1
object network TFTP1
 host 10.20.80.40
 description BPTTFTP1
object network SPOOL1
 host 10.20.80.41
 description BPTSPOOL1
object network RIP2
 host 10.20.80.44
object network CCM1
 host 10.20.80.50
 description BPTCCM1
object network NAS1
 host 10.20.80.60
 description BPTNAS1
object network WSUS1
 host 10.20.80.65
 description BPTWSUS1
object network CDE-NET
 subnet 10.20.90.0 255.255.255.0
 description cardholder data environment
object network CXFR1
 host 10.20.90.15
 description BPTCXFR1
object network CCMP1
 host 10.20.90.20
 description BPTCCMP1
object network CSQL1
 host 10.20.90.21
 description BPTCSQL1
object network CWEB1
 host 10.20.90.30
 description BPTCWEB1
object network MGMT-NET
 subnet 10.20.99.0 255.255.255.0
object network MON1
 host 10.20.99.20
 description BPTMON1
object network LOG1
 host 10.20.99.25
 description BPTLOG1
object network BKP1
 host 10.20.99.30
 description BPTBKP1
object network MIR1
 host 10.20.99.35
 description BPTMIR1
object network VSCAN1
 host 10.20.99.40
 description BPTVUL1
object network CORP-NET
 subnet 10.10.0.0 255.255.0.0
object network CORP-IT
 subnet 10.10.5.0 255.255.255.0
object network CORP-QA
 subnet 10.10.6.0 255.255.255.0
object network CORP-CSR
 subnet 10.10.20.0 255.255.255.0
object network CORP-PREPRESS
 subnet 10.10.30.0 255.255.255.0
object network CORP-CARDOPS
 subnet 10.10.40.0 255.255.255.0
object network CORP-MAIL
 host 10.10.1.25
 description mail relay
object network ERP1
 host 10.10.1.60
 description ERP app server
object network ALT-NET
 subnet 10.30.0.0 255.255.0.0
 description Allentown plant
object network KERN-NET
 subnet 192.168.150.0 255.255.255.0
 description Kernbach Mailing Systems support
object network KERN-IOT
 host 192.168.150.20
 description Kernbach telemetry broker
object network KERN-FW
 host 192.168.150.22
 description Kernbach firmware repository
object network NSCU-NET
 subnet 172.22.5.0 255.255.255.0
 description Nutmeg Shoreline CU
object network CCM1-NSCU
 host 172.31.250.10
 description CCM1 as NSCU sees it
object network HVRW
 host 198.51.100.58
 description Housatonic Valley Regional Water
object network HARBORLINE
 host 192.0.2.66
 description Harborline Bank card archive
object network MAILFILTER
 host 198.51.100.77
 description hosted mail filter
object network STRATFIELD
 host 198.51.100.26
 description Stratfield Dental Plans
object network IDP
 host 192.0.2.200
 description portal sign-on provider
object network PUB-10
 host 203.0.113.10
object network PUB-12
 host 203.0.113.12
object network PUB-14
 host 203.0.113.14
object network PORTAL-PUB
 host 203.0.113.20
object service TCP-443
 service tcp destination eq https 
object service TCP-8443
 service tcp destination eq 8443 
object-group network CLIENTS-SFTP
 description clients that deliver by SFTP
 network-object host 198.51.100.10
 network-object host 198.51.100.18
 network-object host 198.51.100.26
 network-object host 198.51.100.34
 network-object host 198.51.100.42
 network-object host 198.51.100.50
 network-object host 192.0.2.10
 network-object host 192.0.2.18
 network-object host 192.0.2.26
 network-object host 192.0.2.34
 network-object host 192.0.2.42
object-group network CLIENTS-FTPS
 description clients that deliver by explicit FTPS
 network-object host 192.0.2.50
 network-object host 192.0.2.58
object-group network CLIENT-RETURN-SFTP
 description return files pushed from the MFT edge
 network-object host 198.51.100.11
 network-object host 198.51.100.51
 network-object host 198.51.100.35
 network-object host 192.0.2.59
object-group network PUSH-ALLOWLISTED
 description endpoints that only accept us from .12
 network-object host 198.51.100.19
 network-object host 192.0.2.27
 network-object host 198.51.100.210
 network-object host 198.51.100.220
object-group network DC-GRP
 description prod domain controllers / DNS / NTP
 network-object host 10.20.80.11
 network-object host 10.20.80.12
object-group network CCM-GRP
 description composition
 network-object host 10.20.80.50
 network-object host 10.20.80.51
object-group network JUMP-HOSTS
 network-object host 10.20.99.10
 network-object host 10.20.99.11
object-group network INSERTERS
 description Kernbach K-series controllers
 network-object host 10.20.60.21
 network-object host 10.20.60.22
 network-object host 10.20.60.23
 network-object host 10.20.60.24
 network-object host 10.20.60.25
 network-object host 10.20.60.26
 network-object host 10.20.60.27
 network-object host 10.20.60.28
 network-object host 10.20.60.29
 network-object host 10.20.60.30
 network-object host 10.20.60.31
 network-object host 10.20.60.32
 network-object host 10.20.60.33
 network-object host 10.20.60.34
object-group network PRESSES
 network-object host 10.20.60.51
 network-object host 10.20.60.52
 network-object host 10.20.60.53
 network-object host 10.20.60.54
 network-object host 10.20.60.55
 network-object host 10.20.60.56
 network-object host 10.20.60.57
 network-object host 10.20.60.58
object-group network CAMERAS
 description integrity cameras
 network-object host 10.20.60.71
 network-object host 10.20.60.72
 network-object host 10.20.60.73
 network-object host 10.20.60.74
 network-object host 10.20.60.75
 network-object host 10.20.60.76
object-group network OLD-FAX-SERVERS
 description do not use
 network-object host 10.20.80.17
 network-object host 10.20.80.18
object-group service ADMIN-PORTS tcp
 port-object eq ssh
 port-object eq 3389
 port-object eq 5985
object-group service AD-PORTS tcp
 port-object eq 88
 port-object eq 135
 port-object eq 389
 port-object eq 445
object-group service BKP-PORTS tcp
 port-object eq 1556
 port-object eq 13724
access-list outside_in remark Client deliveries - SFTP
access-list outside_in extended permit tcp object-group CLIENTS-SFTP object MFT-EDGE1 eq ssh
access-list outside_in remark Client deliveries - FTPS explicit, passive range set on the edge
access-list outside_in extended permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 eq ftp
access-list outside_in extended permit tcp object-group CLIENTS-FTPS object MFT-EDGE1 range 50000 50199
access-list outside_in remark HVRW nightly - plain FTP, CHG-18-0417
access-list outside_in extended permit tcp object HVRW object FTP-LEGACY eq ftp
access-list outside_in remark Proof portal
access-list outside_in extended permit tcp any object PROOF-PORTAL eq 8443
access-list outside_in extended permit tcp any object PROOF-PORTAL eq www
access-list outside_in extended permit tcp any object PORTAL-OLD eq https
access-list outside_in remark Stratfield Dental direct upload to RIP CHG-22-1180
access-list outside_in extended permit tcp object STRATFIELD object RIP2 eq 8443
access-list outside_in remark Bounces from the mail filter
access-list outside_in extended permit tcp object MAILFILTER object SMTP-RELAY eq smtp
access-list outside_in remark ICMP
access-list outside_in extended permit icmp any any echo
access-list outside_in extended permit icmp any any unreachable
access-list outside_in extended permit icmp any any time-exceeded
access-list outside_in remark MSP monitoring trial CHG-25-0702
access-list outside_in extended permit udp host 198.51.100.90 object PROD-NET eq snmp time-range MSP-TRIAL
access-list outside_in remark VPN
access-list outside_in extended permit esp any any
access-list outside_in extended permit udp any any eq isakmp
access-list outside_in extended deny ip any any log
access-list dmz_in remark MFT edge to core
access-list dmz_in extended permit tcp object MFT-EDGE1 object MFT-CORE eq 8022
access-list dmz_in remark Portal to composition API
access-list dmz_in extended permit tcp object PROOF-PORTAL object-group CCM-GRP eq 8443
access-list dmz_in extended permit tcp object PROOF-PORTAL object SQL1 eq 1433
access-list dmz_in remark Infrastructure
access-list dmz_in extended permit udp object DMZ-NET object-group DC-GRP eq domain
access-list dmz_in extended permit tcp object DMZ-NET object-group DC-GRP eq domain
access-list dmz_in extended permit udp object DMZ-NET object-group DC-GRP eq ntp
access-list dmz_in extended permit tcp object DMZ-NET object LOG1 eq 6514
access-list dmz_in extended permit tcp object DMZ-NET object MIR1 eq https
access-list dmz_in remark old portal
access-list dmz_in extended permit ip object PORTAL-OLD any
access-list dmz_in extended deny ip any 10.0.0.0 255.0.0.0 log
access-list dmz_in remark Return files to clients
access-list dmz_in extended permit tcp object MFT-EDGE1 object-group CLIENT-RETURN-SFTP eq ssh
access-list dmz_in remark Outbound proof notices
access-list dmz_in extended permit tcp object SMTP-RELAY any eq smtp
access-list dmz_in remark Web out
access-list dmz_in extended permit tcp object DMZ-NET any eq https
access-list dmz_in extended deny ip any any log
access-list corp_in remark Card operations
access-list corp_in extended permit tcp object CORP-CARDOPS object CWEB1 eq https
access-list corp_in extended permit tcp object CORP-CARDOPS object CSQL1 eq 1433
access-list corp_in remark IT admin CHG-19-0233
access-list corp_in extended permit ip object CORP-IT object CDE-NET
access-list corp_in extended deny ip any object CDE-NET log
access-list corp_in remark ERP job costing link
access-list corp_in extended permit tcp object ERP1 object SQL1 eq 1433
access-list corp_in remark Client services
access-list corp_in extended permit tcp object CORP-CSR object JOBT1 eq https
access-list corp_in remark Prepress
access-list corp_in extended permit tcp object CORP-PREPRESS object-group CCM-GRP eq 8443
access-list corp_in extended permit tcp object CORP-PREPRESS object NAS1 eq 445
access-list corp_in remark IT admin
access-list corp_in extended permit tcp object CORP-IT object-group JUMP-HOSTS object-group ADMIN-PORTS
access-list corp_in extended permit tcp object CORP-IT object PROD-NET object-group ADMIN-PORTS
access-list corp_in remark Staff use the portal by its public name
access-list corp_in extended permit tcp object CORP-NET object PROOF-PORTAL eq 8443
access-list corp_in remark QA camera review
access-list corp_in extended permit tcp object CORP-QA object-group CAMERAS eq https
access-list corp_in extended deny ip any any log
access-list floor_in remark Job tracker
access-list floor_in extended permit tcp object FLOOR-NET object JOBT1 eq 7310
access-list floor_in extended permit tcp object FLOOR-NET object JOBT1 eq https
access-list floor_in remark Inserter boot
access-list floor_in extended permit udp object-group INSERTERS object TFTP1 eq tftp
access-list floor_in remark Press status to spool
access-list floor_in extended permit tcp object-group PRESSES object SPOOL1 eq 8010
access-list floor_in remark Camera images EX-26-004
access-list floor_in extended permit tcp object-group CAMERAS object NAS1 eq 445
access-list floor_in remark Infrastructure
access-list floor_in extended permit udp object FLOOR-NET object-group DC-GRP eq domain
access-list floor_in extended permit udp object FLOOR-NET object-group DC-GRP eq ntp
access-list floor_in extended permit udp object FLOOR-NET object LOG1 eq syslog
access-list floor_in remark Press alerts
access-list floor_in extended permit tcp object-group PRESSES object CORP-MAIL eq smtp
access-list floor_in remark Kernbach
access-list floor_in extended permit tcp object-group INSERTERS object KERN-IOT eq 8883
access-list floor_in extended permit tcp object-group INSERTERS object KERN-FW eq https
access-list floor_in remark temp - commissioning laptop, hall B CHG-24-0951
access-list floor_in extended permit ip host 10.20.60.90 any
access-list floor_in extended deny ip any any log
access-list cde_in remark Harborline archive direct CHG-21-0388
access-list cde_in extended permit tcp object CXFR1 object HARBORLINE eq ssh
access-list cde_in remark Card files from the edge
access-list cde_in extended permit tcp object CXFR1 object MFT-EDGE1 eq 8022
access-list cde_in remark Card statements to spool (IPPS)
access-list cde_in extended permit tcp object CCMP1 object SPOOL1 eq 631
access-list cde_in remark Key server KMIP CHG-26-0514
access-list cde_in extended permit tcp object CDE-NET object RIP2 eq 5696
access-list cde_in remark Infrastructure
access-list cde_in extended permit udp object CDE-NET object-group DC-GRP eq domain
access-list cde_in extended permit tcp object CDE-NET object-group DC-GRP object-group AD-PORTS
access-list cde_in extended permit udp object CDE-NET object-group DC-GRP eq ntp
access-list cde_in extended permit tcp object CDE-NET object WSUS1 eq 8531
access-list cde_in extended permit tcp object CDE-NET object LOG1 eq 6514
access-list cde_in extended permit tcp object CDE-NET object MIR1 eq https
access-list cde_in remark temp patching Mar 2025
access-list cde_in extended permit tcp object CDE-NET any eq https
access-list cde_in extended deny ip any any log
access-list cde_out remark Into the CDE - QSA reviewed 2025-11
access-list cde_out extended permit tcp object CORP-CARDOPS object CWEB1 eq https
access-list cde_out extended permit tcp object-group JUMP-HOSTS object CDE-NET object-group ADMIN-PORTS
access-list cde_out extended permit udp object MON1 object CDE-NET eq snmp
access-list cde_out extended permit tcp object BKP1 object CDE-NET object-group BKP-PORTS
access-list cde_out extended permit ip object VSCAN1 object CDE-NET
access-list cde_out extended deny ip any any log
access-list VF-KERN extended permit tcp object KERN-NET object FLOOR-NET eq 5900
access-list VF-KERN extended permit tcp object KERN-NET object FLOOR-NET eq 3389
access-list VF-KERN extended permit tcp object KERN-NET object FLOOR-NET eq ssh
access-list VF-KERN extended permit tcp object KERN-IOT eq 8883 object FLOOR-NET
access-list VF-KERN extended permit tcp object KERN-FW eq https object FLOOR-NET
access-list CM-ALT extended permit ip object PROD-NET object ALT-NET
access-list CM-ALT extended permit ip object MGMT-NET object ALT-NET
access-list CM-NSCU extended permit ip object CCM1-NSCU object NSCU-NET
access-list CM-KERN extended permit ip object FLOOR-NET object KERN-NET
access-list JOBT-ASYM extended permit tcp object FLOOR-NET object JOBT1
access-list LONG-IDLE extended permit tcp object ERP1 object SQL1 eq 1433
access-list inside_access_in_old extended permit tcp 10.1.0.0 255.255.0.0 object PROD-NET eq https
access-list inside_access_in_old extended permit tcp 10.1.0.0 255.255.0.0 object PROD-NET eq 445
access-list inside_access_in_old extended permit tcp 10.1.0.0 255.255.0.0 object PROD-NET eq 3389
access-list inside_access_in_old extended permit udp 10.1.0.0 255.255.0.0 object-group DC-GRP eq domain
access-list inside_access_in_old extended permit tcp 10.1.0.0 255.255.0.0 object CDE-NET eq https
access-list inside_access_in_old extended permit ip host 10.1.4.15 any
access-list inside_access_in_old extended permit icmp any any
access-list inside_access_in_old extended deny ip any any
!
time-range MSP-TRIAL
 absolute start 08:00 01 October 2025 end 23:59 31 December 2025
!
pager lines 40
logging enable
logging timestamp
logging standby
logging buffer-size 524288
logging buffered warnings
logging trap informational
logging asdm informational
logging host mgmt 10.20.99.25
logging permit-hostdown
no logging message 106015
no logging message 313001
flow-export destination mgmt 10.20.99.25 2055
mtu outside 1500
mtu dmz 1500
mtu floor 1500
mtu corp 1500
mtu prod 1500
mtu cde 1500
mtu mgmt 1500
failover
failover lan unit primary
failover lan interface FOLINK GigabitEthernet0/7
failover link STATELINK GigabitEthernet0/6
failover interface ip FOLINK 192.168.255.1 255.255.255.252 standby 192.168.255.2
failover interface ip STATELINK 192.168.255.5 255.255.255.252 standby 192.168.255.6
no monitor-interface service-module 
icmp unreachable rate-limit 1 burst-size 1
icmp permit any unreachable outside
icmp permit any time-exceeded outside
icmp permit any echo-reply outside
icmp deny any outside
icmp permit 10.20.99.0 255.255.255.0 mgmt
asdm image disk0:/asdm-7171-152.bin
no asdm history enable
arp timeout 14400
no arp permit-nonconnected
arp rate-limit 16384
nat (prod,outside) source static PROD-NET PROD-NET destination static ALT-NET ALT-NET no-proxy-arp route-lookup
nat (mgmt,outside) source static MGMT-NET MGMT-NET destination static ALT-NET ALT-NET no-proxy-arp route-lookup
nat (floor,outside) source static FLOOR-NET FLOOR-NET destination static KERN-NET KERN-NET no-proxy-arp route-lookup
nat (prod,outside) source static CCM1 CCM1-NSCU destination static NSCU-NET NSCU-NET

… (the rest is in the original file)
```

## client-connection-register.xlsx

[Open the file](inputs/client-connection-register.xlsx) · Excel workbook, 8 KB

**Sheet: Connections**

| Client and partner connection register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Owner Linda Thomas, Client Services. Reviewed 5 Aug 2026. |   |   |   |   |   |   |   |   |   |
| Code | Party | Work | Status | Contract end | How files move | They connect from | They receive at | Our address on their allowlist | Notes |
| FSSB | Fairfield Shore Savings Bank | Statements | Active | 2028-12-31 | SFTP | 198.51.100.10 | 198.51.100.11 | 203.0.113.10 |   |
| NREC | Naugatuck River Electric Cooperative | Bills, archive | Active | 2027-06-30 | SFTP | 198.51.100.18 | 198.51.100.19 | 203.0.113.12 |   |
| SDP | Stratfield Dental Plans | EOBs | Active | 2027-09-30 | SFTP | 198.51.100.26 |   |   | Moved from direct RIP upload to SFTP 18 Apr 2026. Their IT say the old upload script was never switched off, harmless |
| GHMI | Greenfield Hill Mutual Insurance | Policy documents | Ended | 2026-06-30 | SFTP | 198.51.100.34 | 198.51.100.35 | 203.0.113.10 | Not renewed. Data returned 3 Jul, account disabled 10 Jul |
| ASBT | Aspetuck Benefit Trust | 1099-R, annual statements | Active | 2029-03-31 | SFTP | 198.51.100.42 |   |   | Once a year |
| MTPS | Merritt Toll &amp; Parking Services | Toll invoices | Active | 2027-12-31 | SFTP | 198.51.100.50 | 198.51.100.51 | 203.0.113.10 |   |
| HVRW | Housatonic Valley Regional Water | Water bills | Active | 2028-06-30 | FTP | 198.51.100.58 |   |   | SFTP move planned 9 Nov 2026 with their new billing system. No tunnel option on their side. File holds names, addresses, balances |
| LROA | Long Ridge Orthopaedic Associates | Patient statements | Active | 2027-03-31 | SFTP | 192.0.2.10 | 192.0.2.11 | 203.0.113.5 |   |
| SPTC | Saugatuck Property Tax Collection | Tax bills | Active | 2027-06-30 | SFTP | 192.0.2.18 |   |   |   |
| CWG | Candlewood Gas | Bills, archive | Active | 2028-01-31 | SFTP | 192.0.2.26 | 192.0.2.27 | 203.0.113.12 |   |
| TMBC | Trumbull Municipal Billing Consortium | Water and sewer bills | Active | 2026-12-31 | SFTP | 192.0.2.34 |   |   | Renewal in progress |
| SCF | Seaside Community Federal | Member statements | Active | 2027-08-31 | SFTP | 192.0.2.42 |   |   |   |
| KHA | Kettletown Health Alliance | EOBs, ID letters | Active | 2028-05-31 | FTPS | 192.0.2.50 |   |   |   |
| RLA | Ripton Life Assurance | Policy kits | Active | 2027-02-28 | FTPS in, SFTP out | 192.0.2.58 | 192.0.2.59 | 203.0.113.10 |   |
| HARB | Harborline Bank | Card statements, archive | Active | 2029-06-30 | SFTP out, leased line in |   | 192.0.2.66 | 203.0.113.14 | Card data. See Svetlana for the relay project |
| NSCU | Nutmeg Shoreline Credit Union | Member statements | Active | 2027-11-30 | Site-to-site tunnel | 172.22.5.0/24 | 172.22.5.40 | 172.31.250.10 | Tunnel peer 192.0.2.130. Their firewall only knows us as 172.31.250.10 |
| LPB | Lordship Presort Bureau | Supplier | Active | 2027-05-31 | SFTP |   | 198.51.100.220 | 203.0.113.12 | Supplier, not a client |
| TSUP | Tri-State Unclaimed Property Exchange | Filing agent | Active |   | SFTP |   | 198.51.100.210 | 203.0.113.12 | Port 2222 |
| CFA | Cornerstone Filing Agent | Filing agent | Active | 2027-04-30 | SFTP |   | 192.0.2.180 | No restriction |   |
| BRKT | Brackett Point Marina Group | Invoices | Active | 2027-04-30 | Portal upload |   |   |   |   |
| OXLD | Oxford Ledge Schools | Report mailers | Active | 2027-06-30 | Portal upload |   |   |   |   |
| WLTS | West Lot Storage | Invoices | Active | 2026-10-31 | Portal upload |   |   |   | Considering leaving |
| NVCH | Naugatuck Valley Community Housing | Rent notices | Active | 2027-01-31 | Portal upload |   |   |   |   |
| PRDG | Paradise Green Dental Lab | Statements | Ended | 2025-09-30 | Portal upload |   |   |   |   |
| STHB | Steel Harbor Fitness | Invoices | Ended | 2025-12-31 | Portal upload |   |   |   |   |

## keepalived\_bpt-fw-a.conf

[Open the file](inputs/keepalived_bpt-fw-a.conf) · CONF file, 2 KB

```
# /etc/keepalived/keepalived.conf   bpt-fw-a
# sryan 2026-08-06. fw-b is the same with state BACKUP, priority 90 and its own src ip.

global_defs {
    router_id bpt-fw-a
    enable_script_security
    script_user root
    vrrp_garp_master_delay 2
    vrrp_garp_master_repeat 5
}

vrrp_script chk_ipsec {
    script "/usr/local/sbin/chk_charon.sh"
    interval 5
    fall 3
    rise 2
}

vrrp_sync_group VG_ALL {
    group {
        V_OUTSIDE
        V_DMZ
        V_FLOOR
        V_CORP
        V_PROD
        V_CDE
        V_MGMT
    }
    notify_master "/etc/conntrackd/primary-backup.sh primary"
    notify_backup "/etc/conntrackd/primary-backup.sh backup"
    notify_fault  "/etc/conntrackd/primary-backup.sh fault"
    track_script {
        chk_ipsec
    }
}

vrrp_instance V_OUTSIDE {
    state MASTER
    interface ens1f0
    virtual_router_id 10
    priority 110
    advert_int 1
    virtual_ipaddress {
        203.0.113.2/26 dev ens1f0   # firewall, IKE
        203.0.113.5/26 dev ens1f0   # general outbound
        203.0.113.10/26 dev ens1f0   # MFT-EDGE1
        203.0.113.20/26 dev ens1f0   # PROOF-PORTAL
        203.0.113.21/26 dev ens1f0   # FTP-LEGACY
        203.0.113.25/26 dev ens1f0   # SMTP-RELAY
    }
}

vrrp_instance V_DMZ {
    state MASTER
    interface bond0.40
    virtual_router_id 40
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.40.1/24 dev bond0.40
    }
}

vrrp_instance V_FLOOR {
    state MASTER
    interface bond0.60
    virtual_router_id 60
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.60.1/23 dev bond0.60
    }
}

vrrp_instance V_CORP {
    state MASTER
    interface bond0.70
    virtual_router_id 70
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.70.2/29 dev bond0.70
    }
}

vrrp_instance V_PROD {
    state MASTER
    interface bond0.80
    virtual_router_id 80
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.80.1/24 dev bond0.80
    }
}

vrrp_instance V_CDE {
    state MASTER
    interface bond0.90
    virtual_router_id 90
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.90.1/24 dev bond0.90
    }
}

vrrp_instance V_MGMT {
    state MASTER
    interface bond0.99
    virtual_router_id 99
    priority 110
    advert_int 1
    virtual_ipaddress {
        10.20.99.1/24 dev bond0.99
    }
}
```

## security-exceptions-register.csv

[Open the file](inputs/security-exceptions-register.csv) · CSV table, 1 KB

| exception\_id | scope | reason | requester | approved | expires | compensating\_control |
|---|---|---|---|---|---|---|
| EX-24-017 | 10.20.60.90 any service | Commissioning laptop, hall B | Carol Lynch | 2024-09-30 | 2024-12-31 | Device removal after commissioning |
| EX-25-022 | BPTPRF0 CentOS 7 | Old portal past end of support | Svetlana Kaplan | 2025-03-10 | 2026-03-31 | Portal R7 replaces it |
| EX-25-031 | FTP, HVRW to BPTFTP1 over Internet | Client cannot do SFTP until new billing system | Linda Thomas | 2025-07-01 | 2026-06-30 | Single source address; file removed from server within 10 minutes |
| EX-26-002 | TFTP, inserters to BPTTFTP1 | Controllers have no other boot method | Carol Lynch | 2026-01-15 | 2027-01-31 | Read-only directory; no customer data |
| EX-26-004 | SMBv1, integrity cameras to BPTNAS1 | Firmware end of line | Carol Lynch | 2026-02-02 | 2027-03-31 | Separate share and account |
| EX-26-007 | VNC, Kernbach support to inserters | Operator screen shows only in VNC | Carol Lynch | 2026-03-03 | 2026-12-31 | Tunnel only; session recorded by vendor |
| EX-26-009 | Windows 2019 on BPTSPOOL1 | Press vendor certification | Aaron Pruitt | 2026-04-06 | 2027-04-30 |   |
| EX-26-011 | SFTP, BPTCXFR1 direct to Harborline 192.0.2.66 | Relay through MFT edge not ready | Tiffany Duncan | 2026-05-04 | 2026-08-31 | One destination; logged; tokenised file names |
| EX-26-012 | Debian 11 on BPTFTP1 | Retires with HVRW move | Svetlana Kaplan | 2026-05-18 | 2026-11-30 |   |

## transmission-calendar\_FY26-27.xlsx

[Open the file](inputs/transmission-calendar_FY26-27.xlsx) · Excel workbook, 11 KB

**Sheet: Transmissions**

| Transmission calendar - Bridgeport, FY2026-27 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Maintained by Aaron Pruitt, Production Control. Last update 7 Aug 2026. Server names as in the inventory. |   |   |   |   |   |   |   |   |   |   |   |   |
| Job ID | Job | Client / party | Frequency | Window (ET) | Next run | Direction | Method | Our host | Far end | Port | Status | Notes |
| TX-101 | Statement data pickup | Fairfield Shore Savings Bank | Daily | 18:00-23:00 | 2026-08-22 | In | SFTP | BPTMFTE1 | 198.51.100.10 | 22 | Active |   |
| TX-102 | Statement return file | Fairfield Shore Savings Bank | Mon-Fri | 01:15 | 2026-08-24 | Out | SFTP | BPTMFTE1 | 198.51.100.11 | 22 | Active | Two attempts |
| TX-104 | Bill print data | Naugatuck River Electric Cooperative | Mon-Fri | 17:00-21:00 | 2026-08-24 | In | SFTP | BPTMFTE1 | 198.51.100.18 | 22 | Active |   |
| TX-105 | Bill image archive | Naugatuck River Electric Cooperative | Mon-Fri | 02:30 | 2026-08-24 | Out | SFTP | BPTPUSH1 | 198.51.100.19 | 22 | Active |   |
| TX-107 | EOB data | Stratfield Dental Plans | Mon-Fri | 19:00-22:00 | 2026-08-24 | In | SFTP | BPTMFTE1 | 198.51.100.26 | 22 | Active | On SFTP since 18 Apr 2026, was direct to RIP |
| TX-110 | Policy documents | Greenfield Hill Mutual Insurance | Daily | 21:00-23:00 |   | In | SFTP | BPTMFTE1 | 198.51.100.34 | 22 | Ended | Last production run 30 Jun 2026 |
| TX-111 | Policy return file | Greenfield Hill Mutual Insurance | Daily | 02:10 |   | Out | SFTP | BPTMFTE1 | 198.51.100.35 | 22 | Ended | Final data return 3 Jul 2026 |
| TX-113 | 1099-R and benefit statements | Aspetuck Benefit Trust | Annual | Second week of January | 2027-01-11 | In | SFTP | BPTMFTE1 | 198.51.100.42 | 22 | Active | 212,000 pieces, must mail by 31 Jan |
| TX-115 | Toll invoices | Merritt Toll &amp; Parking Services | Hourly | On the hour | 2026-08-22 | In | SFTP | BPTMFTE1 | 198.51.100.50 | 22 | Active | Runs through the night |
| TX-116 | Toll invoice confirmations | Merritt Toll &amp; Parking Services | Every 4 h | 00:20, 04:20 ... | 2026-08-22 | Out | SFTP | BPTMFTE1 | 198.51.100.51 | 22 | Active |   |
| TX-118 | Patient statements | Long Ridge Orthopaedic Associates | Mon-Fri | 18:00-20:00 | 2026-08-24 | In | SFTP | BPTMFTE1 | 192.0.2.10 | 22 | Active |   |
| TX-119 | Patient statement archive | Long Ridge Orthopaedic Associates | Mon-Fri | 03:40 | 2026-08-24 | Out | SFTP | BPTPUSH1 | 192.0.2.11 | 22 | Active |   |
| TX-121 | Property tax bills | Saugatuck Property Tax Collection | Weekly (Thu) | 08:00-12:00 | 2026-08-27 | In | SFTP | BPTMFTE1 | 192.0.2.18 | 22 | Active |   |
| TX-123 | Gas bills | Candlewood Gas | Mon-Fri | 16:00-20:00 | 2026-08-24 | In | SFTP | BPTMFTE1 | 192.0.2.26 | 22 | Active |   |
| TX-124 | Gas bill archive | Candlewood Gas | Mon-Fri | 02:45 | 2026-08-24 | Out | SFTP | BPTPUSH1 | 192.0.2.27 | 22 | Active |   |
| TX-126 | Water and sewer bills | Trumbull Municipal Billing Consortium | Twice monthly | 1st and 15th or next working day | 2026-09-01 | In | SFTP | BPTMFTE1 | 192.0.2.34 | 22 | Active |   |
| TX-128 | Member statements | Seaside Community Federal | Daily | 20:00-23:00 | 2026-08-22 | In | SFTP | BPTMFTE1 | 192.0.2.42 | 22 | Active |   |
| TX-130 | EOB and ID letters | Kettletown Health Alliance | Mon-Fri | 19:00-22:00 | 2026-08-24 | In | FTPS | BPTMFTE1 | 192.0.2.50 | 21, passive 50000-50199 | Active |   |
| TX-132 | Policy kits | Ripton Life Assurance | Mon-Fri | 19:00-22:00 | 2026-08-24 | In | FTPS | BPTMFTE1 | 192.0.2.58 | 21, passive 50000-50199 | Active |   |
| TX-133 | Policy kit return file | Ripton Life Assurance | Mon-Fri | 02:20 | 2026-08-24 | Out | SFTP | BPTMFTE1 | 192.0.2.59 | 22 | Active |   |
| TX-135 | Water bills | Housatonic Valley Regional Water | Daily | 23:30 | 2026-08-22 | In | FTP | BPTFTP1 | 198.51.100.58 | 21 | Active | Bills print on the 05:00 shift. Client loses its mail slot if the file is late |
| TX-140 | Card statement archive | Harborline Bank | Sun-Fri | 05:00 | 2026-08-23 | Out | SFTP | BPTCXFR1 | 192.0.2.66 | 22 | Active | Bank posts to its cardholder site at 07:00 |
| TX-141 | Card statement data collection | Harborline Bank | Every 30 min |   | 2026-08-22 | In | MFT API | BPTCXFR1 | BPTMFTE1 10.20.40.10 | 8022 | Active | Bank delivers to the edge over its own leased line. CXFR1 collects from there |
| TX-145 | Member statement push | Nutmeg Shoreline Credit Union | Mon-Fri | 02:50 | 2026-08-24 | Out | SFTP | BPTCCM1 | 172.22.5.40 (tunnel) | 22 | Active |   |
| TX-146 | Composition status queries | Nutmeg Shoreline Credit Union | Daily | 06:00-22:00 | 2026-08-22 | In | HTTPS | BPTCCM1 | 172.22.5.18, .19 (tunnel) | 8443 | Active |   |
| TX-150 | Presort manifest | Lordship Presort Bureau | Mon-Fri | 14:00-22:00 | 2026-08-24 | Out | SFTP | BPTPUSH1 | 198.51.100.220 | 22 | Active | Postage discount claim |
| TX-152 | Address update file | National address service | Monthly | First Monday | 2026-09-08 | Out | HTTPS | BPTADR1 | 198.51.100.150 | 443 | Active | Moved a day for Labor Day |
| TX-160 | Unclaimed property reports, CT and NY clients | Tri-State Unclaimed Property Exchange | Quarterly | Last working day of the quarter | 2026-09-30 | Out | SFTP | BPTPUSH1 | 198.51.100.210 | 2222 | Active | Statutory deadline. Late filing penalty passes through to us |
| TX-162 | Year-end tax forms e-file | Cornerstone Filing Agent | Annual | 15 Jan to 31 Mar | 2027-01-15 | Out | SFTP | BPTPUSH1 | 192.0.2.180 | 22 | Active | 1099 and 1095 for nine clients |
| TX-170 | Job database mirror | Internal | Continuous |   | 2026-08-22 | Both | TCP | BPTSQL1 | ALTSQL1 10.30.80.21 | 5022 | Active | Either end can open it |
| TX-171 | Print archive copy | Internal | Every 6 h | 00:00, 06:00 ... | 2026-08-22 | Out | SMB | BPTNAS1 | ALTNAS1 10.30.80.60 | 445 | Active |   |
| TX-172 | Backup copy to Allentown | Internal | Weekly (Sun) | 03:00 | 2026-08-23 | Out | NetBackup | BPTBKP1 | ALTBKP1 10.30.80.30 | 1556, 13724 | Active |   |
| TX-174 | DR failback copy | Internal | Annual | DR exercise, Sat-Sun 17-18 October | 2026-10-17 | In | SFTP | BPTMFTC1 | ALTMFTC1 10.30.80.35 | 22 | Active | Allentown opens the session. Contracted DR evidence for eleven clients |
| TX-180 | Inserter boot and recipe load | Internal | Weekly (Mon) | 05:00-07:00, power-up | 2026-08-24 | Out | TFTP | BPTTFTP1 | INS-01 to INS-14 | 69 | Active | Controllers will not start without it |
| TX-182 | Print streams to presses | Internal | Continuous |   | 2026-08-22 | Out | IPDS | BPTSPOOL1 | PRS-01 to PRS-08 | 5001 | Active |   |
| TX-183 | Card statement print stream | Internal | Daily |   | 2026-08-22 | Out | IPPS | BPTCCMP1 | BPTSPOOL1 | 631 | Active |   |
| TX-184 | Integrity camera images | Internal | Continuous |   | 2026-08-22 | In | SMB | BPTNAS1 | CAM-01 to CAM-06 | 445 | Active |   |
| TX-186 | Job costing link | Internal | Persistent session | Opens 06:00, closes 20:00 | 2026-08-24 | In | SQL | BPTSQL1 | ERP 10.10.1.60 | 1433 | Active | Sits idle for most of a shift. Pool does not reconnect by itself; ERP team restarts it |
| TX-190 | FICO insert proofs | Harborline Bank | One-off |   |   | Out | SFTP | BPTPUSH1 | 192.0.2.66 | 22 | Ended | March 2025 |

**Sheet: Key dates**

| Date | What |
|---|---|
| 2026-08-18 | Change board, 10:00 |
| 2026-08-22 | Last floor shift ends 21:30 |
| 2026-08-22 | Firewall change window opens 22:00 |
| 2026-08-23 | Change window closes 02:00 |
| 2026-08-23 | Floor restarts 05:00, card and water work first |
| 2026-08-24 | Full floor, inserter power-up 05:00 |
| 2026-09-07 | Labor Day, floor closed |
| 2026-09-30 | Quarter end |
| 2026-10-17 | DR exercise with Allentown, two days |
| 2026-11-09 | HVRW first SFTP production file (planned) |
| 2026-11-20 | Peak freeze starts, no infrastructure change until 5 Feb 2027 |
