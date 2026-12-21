# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-STD-014\_Rev4.1\_Network\_Device\_Security\_Baseline.pdf

[Open the file](inputs/NET-STD-014_Rev4.1_Network_Device_Security_Baseline.pdf) · PDF, 15 KB

```
--- page 1 of 5 ---
NET-STD-014 Rev 4.1   Internal use
Page 1
Sandhills Provision Company   Information Security
Network Device Security Baseline
Standard
Revision
Effective
Owner
Approved
NET-STD-014
4.1
April 6, 2026
Janet Washington, Security
Assurance
Kelly Riley, Security
Architecture
1. Purpose and scope
This standard sets the minimum security configuration for Cisco routers and switches at every plant, distribution
center and office. Security Assurance audits one site a month against it. Wireless controllers and firewalls have
their own standards.
2. Device classes
The site inventory gives each device a class. RTR is a WAN router. CORE is a layer 3 core switch. ACC is an
access switch, OT cabinets included. The "Applies to" column in section 4 uses these classes; ALL means all
three.
An asterisk means the control applies to an access switch only if the switch carries a VLAN marked as
DHCP-served in the site VLAN plan.
3. How to judge a control
3.1 Judge each control from the collected device output. The date on the show clock line is the evidence date.
3.2 If a setting does not appear in the running configuration, the platform default is in force. Judge the default
and say that it is the default.
3.3 A control with several parts passes only if every part is met, on every line, port or interface it covers.
3.4 Use one of four results.
Result
Use when
Pass
The device meets the control.
Fail
The device does not meet the control and no exception covers the gap.
Excepted
The device does not meet the control, and an approved exception for that device and control covers the
whole gap and has not expired on the evidence date. Give the exception number.
N/A
The control does not apply to the device class, or the asterisk condition is not met.

--- page 2 of 5 ---
NET-STD-014 Rev 4.1   Internal use
Page 2
Sandhills Provision Company   Information Security
4. Controls
AC Accounts and authentication
Control
Applies to
Severity
Requirement
AC-01
ALL
High
AAA is on (aaa new-model). The default login list uses group ISE-TACACS
first, then local.
AC-02
ALL
Medium
The default lists authorize exec sessions and level 15 commands through
ISE-TACACS, and record start-stop accounting for exec sessions and level 15
commands.
AC-03
ALL
Medium
Both ISE TACACS+ servers (Appendix A) are defined and are members of
group ISE-TACACS.
AC-04
ALL
High
The only local account is sp-brkglass, privilege 15, stored as a type 8 or type 9
secret.
AC-05
ALL
High
The enable secret is type 8 or type 9. No enable password line.
AC-06
ALL
Medium
service password-encryption is on and no password or shared key is stored
in clear text. SNMP communities are judged under MP-07, not here.
AC-07
ALL
Low
Logins are blocked for at least 120 seconds after no more than 5 failures,
counted over at least 60 seconds.
AC-08
ALL
Low
The login banner is the approved text in Appendix B.
MP Management plane
Control
Applies to
Severity
Requirement
MP-01
ALL
High
Every VTY line accepts SSH only.
MP-02
ALL
High
Every VTY line has an inbound access-class that permits only the management
networks in Appendix A and logs the final deny.
MP-03
ALL
Medium
Idle sessions on the console and every VTY line end in 10 minutes or less. A
timeout of 0 fails.
MP-04
RTR
Low
The AUX line is closed: no exec and transport input none.
MP-05
ALL
Medium
SSH version 2 only, RSA host key of 2048 bits or more, authentication timeout
60 seconds or less, 3 retries or fewer.
MP-06
ALL
High
The HTTP and HTTPS servers are both off.
MP-07
ALL
High
SNMP is version 3 only, every group and user at authPriv with SHA and
AES-128 or stronger. No v1 or v2c communities.
MP-08
ALL
Medium
Every SNMP group and community is bound to an access list that permits only
the NMS hosts in Appendix A.
MP-09
ALL
Low
TACACS+, syslog, NTP and SNMP traps are sourced from the management
interface given in the site inventory.

--- page 3 of 5 ---
NET-STD-014 Rev 4.1   Internal use
Page 3
Sandhills Provision Company   Information Security
LG Logging and time
Control
Applies to
Severity
Requirement
LG-01
ALL
Medium
Syslog goes to both SIEM collectors (Appendix A) and to no other host, at level
informational or more detailed.
LG-02
ALL
Low
The local log buffer is 64000 bytes or larger, at level informational or more
detailed.
LG-03
ALL
Low
Log and debug timestamps show date, time, milliseconds and time zone.
LG-04
ALL
Medium
NTP uses both enterprise servers (Appendix A) with authentication on and a
trusted key on each server line. The clock is synchronized.
LG-05
ALL
Low
Configuration change logging is on, sent to syslog, with keys hidden (archive /
log config).
SV Services and interfaces
Control
Applies to
Severity
Requirement
SV-01
ALL
Medium
None of these is on: TCP small servers, UDP small servers, finger, service
config, Smart Install client. Catalyst 9000 and ISR platforms have no Smart
Install client.
SV-02
ALL
Medium
IP source routing is turned off by an explicit no ip source-route.
SV-03
RTR, CORE
Medium
Every routed interface, tunnel and SVI that has an IP address has redirects,
unreachables and proxy ARP turned off. Loopbacks are left out.
SV-04
RTR
Medium
CDP and LLDP are off on every carrier-facing interface.
L2 Switching
Control
Applies to
Severity
Requirement
L2-01
CORE, ACC
Medium
Every unused port is shut down and in VLAN 999. A port is unused if it has no
description or is described UNUSED or SPARE. The out-of-band management
port only has to be shut down.
L2-02
CORE, ACC
Medium
No port can negotiate a trunk. Access ports are set to mode access. Trunks,
port-channels included, are set to mode trunk with switchport nonegotiate.
L2-03
CORE, ACC
Medium
Every trunk uses native VLAN 998 and carries an explicit list of allowed VLANs.
L2-04
ACC *
Medium
DHCP snooping is on for every DHCP-served VLAN on the switch. Only uplinks
to the core are trusted.
L2-05
ACC *
Medium
Dynamic ARP inspection is on for every DHCP-served VLAN on the switch.
Only uplinks to the core are trusted.
L2-06
ACC
Medium
Every in-use access port in a DHCP-served VLAN enforces 802.1X or MAB.
Every in-use access port in a static VLAN enforces port security: 2 addresses
or fewer, violation restrict or shutdown.
L2-07
ACC
Low
Every in-use access port has PortFast and BPDU guard, set globally or on the
port.
L2-08
CORE, ACC
Low
VTP is transparent or off.
L2-09
CORE, ACC
Low
No port is assigned to VLAN 1. Interface Vlan1 has no address and is shut
down.

--- page 4 of 5 ---
NET-STD-014 Rev 4.1   Internal use
Page 4
Sandhills Provision Company   Information Security
RT Routing, WAN and OT boundary
Control
Applies to
Severity
Requirement
RT-01
RTR, CORE
High
OSPF interfaces are passive by default. Every interface that forms an
adjacency authenticates with an HMAC-SHA-256 key chain.
RT-02
RTR
Medium
Every eBGP neighbor has a password and a maximum-prefix limit.
RT-03
RTR
High
The Internet interface has an inbound access list that permits only IKE (UDP
500 and 4500) and ESP from the Omaha hubs (Appendix A), plus ICMP
echo-reply, unreachable and time-exceeded. It ends in a logged deny.
RT-04
RTR
High
Site tunnels use IKEv2 and IPsec with AES-256, SHA-256 or stronger, and DH
group 19, 20 or 21 for both IKE and PFS.
RT-05
CORE
High
Each OT SVI has an inbound and an outbound access list. Every permit
matches a conduit in the site conduit register, or is return traffic for one. Each
list ends in a logged deny.
SW Software
Control
Applies to
Severity
Requirement
SW-01
ALL
High
The running release is at or above the minimum for the platform (Appendix C).
* See section 2.
5. Severity, repeats and due dates
5.1 Each Fail is one finding. Its base severity is the one in section 4.
5.2 A finding is a repeat if the same device failed the same control number at its last audit, whether or not that
finding was closed afterwards. A repeat goes up one level: Low to Medium, Medium to High, High to Critical.
5.3 The due date is counted in calendar days from the date of the workpaper, using the final severity.
Final severity
Critical
High
Medium
Low
Days to fix
14
30
90
180
6. Scores and ratings
6.1 Conformance is Pass plus Excepted, divided by Pass plus Excepted plus Fail. N/A is left out. Give it for each
device and, with all sampled devices pooled, for the site. Use one decimal place.
Device rating
Basis (final severities)
Conforming
No findings.
Conforming with findings
Findings are all Medium or Low.
Non-conforming
At least one High or Critical finding.
6.2 The site takes the lowest rating of any sampled device.
7. The audit workpaper
The workpaper is one Excel workbook, kept for three years. It holds:
Checklist. One row for every control on every sampled device, N/A rows included, with the result and the
evidence. Evidence quotes the configuration line or command output relied on. Where a line is missing, say
where it was looked for.

--- page 5 of 5 ---
NET-STD-014 Rev 4.1   Internal use
Page 5
Sandhills Provision Company   Information Security
Findings. One row per Fail: finding number (site, year and month, sequence, as in P07-2608-01), device,
control, what is wrong, base severity, repeat or not, final severity, due date, corrective configuration, and effect
on service when it is applied. Corrective configuration is the actual commands for that device. Write
<FROM-VAULT> in place of any password or key.
Scorecard. Counts of each result, conformance and rating for each device and the site, with the number of
findings at each final severity.
Appendix A. Enterprise addresses
Use
Address
Management networks
10.2.10.0/24 (management servers), 10.2.12.0/26 (jump hosts)
ISE TACACS+
10.2.10.21, 10.2.10.22
NMS hosts
10.2.10.40, 10.2.10.41
SIEM collectors
10.2.10.51, 10.2.10.52 (10.2.10.15 retired December 2025)
NTP servers
10.2.10.11, 10.2.10.12
Omaha VPN hubs
203.0.113.10, 203.0.113.74
Appendix B. Approved login banner
*******************************************************************
  SANDHILLS PROVISION COMPANY - AUTHORIZED USE ONLY
  This system is the property of Sandhills Provision Company.
  Access is limited to authorized users for company business.
  All activity is logged and monitored and may be disclosed to
  law enforcement. Disconnect now if you are not authorized.
*******************************************************************
Appendix C. Minimum software
Platform
Minimum release
Set
ISR 4300
IOS XE 17.12.04
April 2026
Catalyst 9300, 9300X
IOS XE 17.12.04
April 2026
Catalyst 9200, 9200L
IOS XE 17.12.04
April 2026
Catalyst 2960-X
IOS 15.2(7)E11
April 2026
Revision history
Rev
Date
Change
4.1
Apr 6, 2026
New minimum releases in Appendix C. RT-05 rewritten to point to the site conduit register.
4.0
Jan 5, 2026
AC-02 now covers level 15 commands. AC-04 and AC-05 require type 8 or 9. MP-05 key
size raised from 1024 to 2048. LG-03 requires milliseconds and time zone. L2-02 extended
to trunks. L2-08 and AC-08 added. Retired SIEM collector removed. Control numbers
otherwise unchanged.
3.2
Feb 10, 2025
Conduit and Smart Install wording. Used for all 2025 audits.
3.0
Mar 4, 2024
LG-05 and L2-05 added.
```

## NET-STD-014\_exceptions\_and\_findings\_register.xlsx

[Open the file](inputs/NET-STD-014_exceptions_and_findings_register.xlsx) · Excel workbook, 8 KB

**Sheet: Exceptions**

| NET-STD-014 exception register   exported 2026-08-10 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exception | Site | Devices | Control | What is excepted | Compensating measure | Requested by | Approved by | Approved | Expires |
| EX-2024-019 | P04 Fremont | FRE-CORE-SW01 | SW-01 | Held at 17.6.5 until stack member replaced | None needed, stack out of path of Internet edge | E. Ryan | K. Riley | 2024-07-15 | 2025-01-31 |
| EX-2024-027 | P07 York | YRK-WAN-RTR01 | MP-07 | SNMPv2c for carrier-managed monitoring | Community bound to carrier NOC host | S. Munoz | K. Riley | 2024-10-01 | 2025-09-30 |
| EX-2025-006 | P03 Sioux City | SUX-IDF2-SW01 | L2-05 | DAI off on VLAN 40, static scales and labelers | MAB on all VLAN 40 ports | S. Munoz | K. Riley | 2025-02-18 | 2026-02-28 |
| EX-2025-014 | P09 Norfolk | NFK-OT-SW01, NFK-OT-SW02 | SW-01 | 2960-X below minimum release, replacement in FY27 budget | Management access from jump hosts only | S. Munoz | K. Riley | 2025-05-12 | 2027-03-31 |
| EX-2025-022 | P07 York | YRK-CORE-SW01 | MP-06 | HTTPS server on for controller onboarding | HTTPS authenticates to ISE through AAA | S. Munoz | K. Riley | 2025-09-08 | 2026-06-30 |
| EX-2025-031 | P04 Fremont | FRE-WAN-RTR01 | RT-04 | DH group 14 for IKE and PFS until Omaha hubs are replaced | AES-256 and SHA-256 in place, certificate authentication | S. Munoz | K. Riley | 2025-12-11 | 2026-12-31 |
| EX-2025-032 | P07 York | YRK-WAN-RTR01 | RT-04 | DH group 14 for IKE and PFS until Omaha hubs are replaced | AES-256 and SHA-256 in place, certificate authentication | S. Munoz | K. Riley | 2025-12-11 | 2026-12-31 |
| EX-2025-033 | P09 Norfolk | NFK-WAN-RTR01 | RT-04 | DH group 14 for IKE and PFS until Omaha hubs are replaced | AES-256 and SHA-256 in place, certificate authentication | S. Munoz | K. Riley | 2025-12-11 | 2026-12-31 |
| EX-2026-004 | P07 York | YRK-IDF3-SW01, YRK-IDF4-SW01, YRK-IDF5-SW01 | L2-05 | DAI off on VLAN 40 only, static scales and labelers are not in the snooping table | MAB on all VLAN 40 ports | T. Wong | K. Riley | 2026-02-24 | 2027-02-28 |
| EX-2026-009 | P07 York | YRK-OT-SW01, YRK-OT-SW02, YRK-OT-SW03 | SW-01 | 2960-X below minimum release, replacement scheduled for the January 2027 shutdown | Management access from jump hosts only, no user ports | S. Munoz | K. Riley | 2026-04-20 | 2027-03-31 |
| EX-2026-012 | P03 Sioux City | SUX-CORE-SW01 | LG-01 | Third syslog host for site historian pilot | Pilot host inside management network | I. Smith | K. Riley | 2026-05-18 | 2026-11-30 |

**Sheet: Last audit findings**

| Findings from each site's last NET-STD-014 audit   exported 2026-08-10 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Finding | Site | Device | Control | Severity | Finding text | Audit date | Status | Closed |
| P03-2506-02 | P03 Sioux City | SUX-CORE-SW01 | AC-05 | High | Enable secret type 5 | 2025-06-20 | Closed | 2025-07-15 |
| P03-2506-05 | P03 Sioux City | SUX-IDF1-SW01 | L2-01 | Medium | 11 unused ports enabled | 2025-06-20 | Closed | 2025-08-29 |
| P04-2507-01 | P04 Fremont | FRE-WAN-RTR01 | RT-02 | Medium | No maximum-prefix on eBGP neighbor | 2025-07-18 | Closed | 2025-09-30 |
| P04-2507-03 | P04 Fremont | FRE-OT-SW01 | SV-01 | Medium | Smart Install client enabled | 2025-07-18 | Closed | 2025-08-11 |
| P07-2508-01 | P07 York | YRK-WAN-RTR01 | MP-04 | Low | AUX line left at defaults | 2025-08-22 | Open |   |
| P07-2508-02 | P07 York | YRK-WAN-RTR01 | LG-01 | Medium | Second SIEM collector missing | 2025-08-22 | Closed | 2025-10-02 |
| P07-2508-03 | P07 York | YRK-CORE-SW01 | AC-04 | High | Second local account yrkadmin. Removed. | 2025-08-22 | Closed | 2025-09-12 |
| P07-2508-04 | P07 York | YRK-CORE-SW01 | MP-03 | Medium | Console timeout set to 0 | 2025-08-22 | Closed | 2025-09-12 |
| P07-2508-05 | P07 York | YRK-IDF1-SW01 | L2-07 | Low | BPDU guard not set on access ports | 2025-08-22 | Closed | 2025-11-06 |
| P07-2508-06 | P07 York | YRK-IDF3-SW01 | MP-07 | High | v2c community yrkplant-ro | 2025-08-22 | Open |   |
| P07-2508-07 | P07 York | YRK-IDF3-SW01 | LG-02 | Low | Log buffer 8192 bytes | 2025-08-22 | Closed | 2025-11-06 |
| P07-2508-08 | P07 York | YRK-OT-SW01 | SV-01 | Medium | Smart Install client enabled | 2025-08-22 | Open |   |
| P07-2508-09 | P07 York | YRK-OT-SW01 | LG-05 | Low | No configuration change logging | 2025-08-22 | Open |   |
| P09-2509-01 | P09 Norfolk | NFK-CORE-SW01 | MP-02 | High | VTY 5-15 without access-class | 2025-09-19 | Closed | 2025-10-03 |
| P09-2509-04 | P09 Norfolk | NFK-IDF2-SW01 | L2-04 | Medium | Snooping off on VLAN 50 | 2025-09-19 | Closed | 2025-12-12 |

## P07\_York\_network\_inventory.xlsx

[Open the file](inputs/P07_York_network_inventory.xlsx) · Excel workbook, 9 KB

**Sheet: Devices**

| Plant 07, York NE (site code YRK)   network inventory   updated 2026-07-28, T. Wong |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Device | Class | Serves | Model | Serial | Management interface | Management address | Location | Installed | August 2026 sample |
| YRK-WAN-RTR01 | RTR | WAN router, MPLS and Internet backup | ISR4331/K9 | FLM2438W0NK | Loopback0 | 10.47.255.1 | MDF rack A2 | 2021 | Yes |
| YRK-CORE-SW01 | CORE | Layer 3 core, stack of 2 | C9300-24S | FJC2521T0QD | Loopback0 | 10.47.255.2 | MDF rack A1 | 2021 | Yes |
| YRK-IDF1-SW01 | ACC | Admin building | C9200L-48P-4G | JAE26410V5P | Vlan90 | 10.47.90.11 | IDF1 admin bldg 2nd fl | 2022 | Yes |
| YRK-IDF2-SW01 | ACC | Welfare, cafeteria, locker rooms | C9200L-48P-4G | JAE26410V61 | Vlan90 | 10.47.90.12 | IDF2 welfare bldg | 2022 | No |
| YRK-IDF3-SW01 | ACC | Fabrication and box room | C9200L-48P-4G | JAE26410V7C | Vlan90 | 10.47.90.13 | IDF3 fabrication mezz | 2022 | Yes |
| YRK-IDF4-SW01 | ACC | Harvest floor | C9200L-48P-4G | JAE26410V7F | Vlan90 | 10.47.90.14 | IDF4 harvest mezz | 2022 | No |
| YRK-IDF5-SW01 | ACC | Ground beef and packaging | C9200L-48P-4G | JAE26410V82 | Vlan90 | 10.47.90.15 | IDF5 packaging | 2022 | No |
| YRK-IDF6-SW01 | ACC | Cold storage and shipping dock | C9200L-48P-4G | JAE26431K0T | Vlan90 | 10.47.90.16 | IDF6 dock office | 2022 | No |
| YRK-OT-SW01 | ACC | Refrigeration controls, engine room | WS-C2960X-24TS-L | FCW2017B1RD | Vlan90 | 10.47.90.21 | Engine room cabinet 2 | 2016 | Yes |
| YRK-OT-SW02 | ACC | Fabrication line controls | WS-C2960X-24TS-L | FCW2017B1QX | Vlan90 | 10.47.90.22 | Fab MCC room | 2016 | No |
| YRK-OT-SW03 | ACC | Wastewater and rendering controls | WS-C2960X-24TS-L | FCW2143A0HH | Vlan90 | 10.47.90.23 | Wastewater bldg | 2018 | No |

**Sheet: VLANs**

| Plant 07, York NE   VLAN plan |   |   |   |   |   |
|---|---|---|---|---|---|
| VLAN | Name | Subnet | DHCP-served | Used for | Note |
| 1 | default | Not used |   |   |   |
| 10 | OFFICE | 10.47.10.0/24 | Yes | PCs, printers |   |
| 20 | VOICE | 10.47.20.0/24 | Yes | IP phones |   |
| 30 | OT-PLC | 10.47.30.0/24 | No | PLCs, remote I/O, drives | Static only |
| 31 | OT-HMI | 10.47.31.0/24 | No | HMIs, historian collector, engineering laptops | Static only |
| 40 | FLOOR-DEVICES | 10.47.40.0/24 | Yes | Scales, labelers, kiosks, time clocks | Scales and labelers hold static addresses .20-.59 |
| 50 | CCTV-BADGE | 10.47.50.0/24 | Yes | Cameras, badge controllers |   |
| 60 | WIFI-AP | 10.47.60.0/24 | Yes | Access points |   |
| 90 | NETMGMT | 10.47.90.0/24 | No | Switch management | Static only |
| 998 | NATIVE-UNUSED | none | No | Native VLAN on trunks, no hosts |   |
| 999 | PARKING | none | No | Unused ports |   |

**Sheet: IT-OT Conduits**

| Plant 07, York NE   IT-OT conduit register   reviewed 2026-06-15, S. Anderson, OT Engineering |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Conduit | Purpose | Starts from | Goes to | Service | Approved by | Approved |
| C-01 | Historian replication | 10.2.30.15 (OMA historian) | 10.47.31.10 (YRK-HIS01) | TCP 5450 | S. Anderson | 2024-05-20 |
| C-02 | Remote engineering through the OT jump host | 10.2.12.10 (OMA-OTJUMP01) | 10.47.31.0/24 | TCP 3389 | S. Anderson | 2024-05-20 |
| C-03 | MES recipe and count exchange | 10.2.30.40 (MES) | 10.47.30.0/24 | TCP 44818 | S. Anderson | 2024-05-20 |
| C-04 | Time | 10.47.30.0/24, 10.47.31.0/24 | 10.2.10.11, 10.2.10.12 | UDP 123 | S. Anderson | 2024-05-20 |
| C-05 | HMI patching | 10.47.31.0/24 | 10.2.30.60 (WSUS) | TCP 8530 | S. Anderson | 2024-09-09 |
| C-06 | HMI to PLC, both directions | 10.47.31.0/24 | 10.47.30.0/24 | IP, all | S. Anderson | 2024-05-20 |
| C-07 | Availability ping | 10.2.10.40, 10.2.10.41 (NMS) | 10.47.30.0/24, 10.47.31.0/24 | ICMP echo | S. Anderson | 2025-02-03 |

## YRK-CORE-SW01.txt

[Open the file](inputs/YRK-CORE-SW01.txt) · text, 37 KB

```
! netaudit-collect 2.3   job NA-2026-0810-P07   read-only (svc-netaudit)
! target YRK-CORE-SW01 (10.47.255.2)   from OMA-JUMP02 (10.2.12.18)
! started 2026-08-10 09:21:05 CDT
!
YRK-CORE-SW01#terminal length 0

YRK-CORE-SW01#show clock
09:21:05.846 CDT Mon Aug 10 2026

YRK-CORE-SW01#show version
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], Catalyst L3 Switch Software (CAT9K_IOSXE), Version 17.12.4, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2024 by Cisco Systems, Inc.
Compiled Tue 23-Jul-24 09:42 by mcpre

ROM: IOS-XE ROMMON
YRK-CORE-SW01 uptime is 37 weeks, 2 days, 5 hours, 48 minutes
Uptime for this control processor is 37 weeks, 2 days, 5 hours, 48 minutes
System returned to ROM by Reload Command
System image file is "flash:packages.conf"
Last reload reason: Reload Command

cisco C9300-24S (X86) processor with 1331521K/6147K bytes of memory.
Processor board ID FJC2521T0QD
10 Virtual Ethernet interfaces
56 Gigabit Ethernet interfaces
2048K bytes of non-volatile configuration memory.
8388608K bytes of physical memory.
1638400K bytes of Crash Files at crashinfo:.
11264000K bytes of Flash at flash:.

Model Number                       : C9300-24S
System Serial Number               : FJC2521T0QD

Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 28    C9300-24S          17.12.04          CAT9K_IOSXE           INSTALL
     2 28    C9300-24S          17.12.04          CAT9K_IOSXE           INSTALL

Configuration register is 0x102

YRK-CORE-SW01#show running-config
Building configuration...

Current configuration : 18981 bytes
!
! Last configuration change at 14:37:09 CDT Mon Mar 16 2026 by yrkadmin
! NVRAM config last updated at 14:37:09 CDT Mon Mar 16 2026 by yrkadmin
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname YRK-CORE-SW01
!
boot-start-marker
boot system switch all flash:packages.conf
boot-end-marker
!
!
logging buffered 128000 informational
no logging console
enable secret 9 $9$PnOS0o25HxsRvO$N5OqaV484ClB2rFYhIaTnkVomNv2sX/kqs63MdLr.n5
!
aaa new-model
!
!
aaa group server tacacs+ ISE-TACACS
 server name ISE-OMA-1
 server name ISE-OMA-2
!
aaa authentication login default group ISE-TACACS local
aaa authentication enable default group ISE-TACACS enable
aaa authorization config-commands
aaa authorization exec default group ISE-TACACS local 
aaa authorization commands 15 default group ISE-TACACS local 
aaa accounting exec default start-stop group ISE-TACACS
aaa accounting commands 15 default start-stop group ISE-TACACS
!
aaa session-id common
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision c9300-24s
switch 2 provision c9300-24s
!
ip routing
!
login block-for 120 attempts 5 within 60
login on-failure log
login on-success log
ip domain name sandhillsprovision.com
no ip source-route
!
!
vtp mode transparent
key chain OSPF-KC
 key 1
  key-string 7 075872456608103F39411F5F577E7F147B052F
  cryptographic-algorithm hmac-sha-256
!
crypto pki trustpoint TP-self-signed-3397745060
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-3397745060
 revocation-check none
 rsakeypair TP-self-signed-3397745060
!
crypto pki certificate chain TP-self-signed-3397745060
 certificate self-signed 01 nvram:IOS-Self-Sig#1.cer
!
license boot level network-advantage addon dna-advantage
memory free low-watermark processor 134384
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
spanning-tree vlan 1-4094 priority 4096
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
username sp-brkglass privilege 15 secret 9 $9$4506HnJy.ZAjgj$b/nZ2Y/Reg3km5TATBW71uFyv.DohV6i38.2O6Zx.AT
username yrkadmin privilege 15 secret 5 $1$fksO$Iz9UncTsXDy1NLSOZBdU5j
!
redundancy
 mode sso
!
vlan internal allocation policy ascending
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 30
 name OT-PLC
!
vlan 31
 name OT-HMI
!
vlan 40
 name FLOOR-DEVICES
!
vlan 50
 name CCTV-BADGE
!
vlan 60
 name WIFI-AP
!
vlan 90
 name NETMGMT
!
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKING
!
interface Loopback0
 description Router ID / management
 ip address 10.47.255.2 255.255.255.255
!
interface Port-channel1
 description to YRK-IDF1-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel2
 description to YRK-IDF2-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel3
 description to YRK-IDF3-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel4
 description to YRK-IDF4-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel5
 description to YRK-IDF5-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel6
 description to YRK-IDF6-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel11
 description to YRK-OT-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel12
 description to YRK-OT-SW02
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel13
 description to YRK-OT-SW03
 switchport trunk native vlan 998
 switchport mode trunk
 switchport nonegotiate
!
interface Port-channel20
 description to YRK-WLC01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,40,60,90
 switchport mode trunk
 switchport nonegotiate
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
 negotiation auto
!
interface GigabitEthernet1/0/1
 description to YRK-IDF1-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface GigabitEthernet1/0/2
 description to YRK-IDF2-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
!
interface GigabitEthernet1/0/3
 description to YRK-IDF3-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
!
interface GigabitEthernet1/0/4
 description to YRK-IDF4-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
!
interface GigabitEthernet1/0/5
 description to YRK-IDF5-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 5 mode active
!
interface GigabitEthernet1/0/6
 description to YRK-IDF6-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 6 mode active
!
interface GigabitEthernet1/0/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/9
 description to YRK-OT-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 11 mode active
!
interface GigabitEthernet1/0/10
 description to YRK-OT-SW02
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 12 mode active
!
interface GigabitEthernet1/0/11
 description to YRK-OT-SW03
 switchport trunk native vlan 998
 switchport mode trunk
 switchport nonegotiate
 channel-group 13 mode active
!
interface GigabitEthernet1/0/12
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/13
 description to YRK-WLC01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,40,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 20 mode active
!
interface GigabitEthernet1/0/14
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description to YRK-WAN-RTR01 Gi0/0/2
 no switchport
 ip address 10.47.254.2 255.255.255.252
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip ospf authentication key-chain OSPF-KC
 ip ospf network point-to-point
!
interface GigabitEthernet1/1/1
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/1
 description to YRK-IDF1-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 1 mode active
!
interface GigabitEthernet2/0/2
 description to YRK-IDF2-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 2 mode active
!
interface GigabitEthernet2/0/3
 description to YRK-IDF3-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 3 mode active
!
interface GigabitEthernet2/0/4
 description to YRK-IDF4-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 4 mode active
!
interface GigabitEthernet2/0/5
 description to YRK-IDF5-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 5 mode active
!
interface GigabitEthernet2/0/6
 description to YRK-IDF6-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 6 mode active
!
interface GigabitEthernet2/0/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/9
 description to YRK-OT-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 11 mode active
!
interface GigabitEthernet2/0/10
 description to YRK-OT-SW02
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 12 mode active
!
interface GigabitEthernet2/0/11
 description to YRK-OT-SW03
 switchport trunk native vlan 998
 switchport mode trunk
 switchport nonegotiate
 channel-group 13 mode active
!
interface GigabitEthernet2/0/12
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/13
 description to YRK-WLC01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,40,60,90
 switchport mode trunk
 switchport nonegotiate
 channel-group 20 mode active
!
interface GigabitEthernet2/0/14
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/15
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/1
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/2
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet2/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan10
 description OFFICE
 ip address 10.47.10.1 255.255.255.0
 ip helper-address 10.2.10.31
 ip helper-address 10.2.10.32
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan20
 description VOICE
 ip address 10.47.20.1 255.255.255.0
 ip helper-address 10.2.10.31
 ip helper-address 10.2.10.32
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan30
 description OT-PLC
 ip address 10.47.30.1 255.255.255.0
 ip access-group OT-IN in
 ip access-group OT-OUT out
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan31
 description OT-HMI
 ip address 10.47.31.1 255.255.255.0
 ip access-group OT-IN in
 ip access-group OT-OUT out
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan40
 description FLOOR-DEVICES
 ip address 10.47.40.1 255.255.255.0
 ip helper-address 10.2.10.31
 ip helper-address 10.2.10.32
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan50
 description CCTV-BADGE
 ip address 10.47.50.1 255.255.255.0
 ip helper-address 10.2.10.31
 ip helper-address 10.2.10.32
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan60
 description WIFI-AP
 ip address 10.47.60.1 255.255.255.0
 ip helper-address 10.2.10.31
 ip helper-address 10.2.10.32
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
interface Vlan90
 description NETMGMT
 ip address 10.47.90.1 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
!
router ospf 47
 router-id 10.47.255.2
 passive-interface default
 no passive-interface GigabitEthernet1/0/24
 network 10.47.0.0 0.0.255.255 area 47
!
ip forward-protocol nd
no ip http server
ip http authentication aaa
ip http secure-server
ip http client source-interface Loopback0
ip ssh time-out 60
ip ssh version 2
ip ssh server algorithm mac hmac-sha2-256-etm@openssh.com hmac-sha2-512-etm@openssh.com
ip ssh server algorithm encryption aes256-gcm aes256-ctr
!
ip access-list standard MGMT-VTY
 10 permit 10.2.10.0 0.0.0.255
 20 permit 10.2.12.0 0.0.0.63
 30 deny   any log
ip access-list standard SNMP-NMS
 10 permit 10.2.10.40
 20 permit 10.2.10.41
 30 deny   any log
ip access-list extended OT-IN
 10 remark C-01 historian
 11 permit tcp host 10.47.31.10 eq 5450 host 10.2.30.15 established
 20 remark C-02 OT jump host
 21 permit tcp 10.47.31.0 0.0.0.255 eq 3389 host 10.2.12.10 established
 30 remark C-03 MES
 31 permit tcp 10.47.30.0 0.0.0.255 eq 44818 host 10.2.30.40 established
 40 remark C-04 NTP
 41 permit udp 10.47.30.0 0.0.1.255 host 10.2.10.11 eq ntp
 42 permit udp 10.47.30.0 0.0.1.255 host 10.2.10.12 eq ntp
 50 remark C-05 patching
 51 permit tcp 10.47.31.0 0.0.0.255 host 10.2.30.60 eq 8530
 60 remark C-06 HMI-PLC
 61 permit ip 10.47.30.0 0.0.0.255 10.47.31.0 0.0.0.255
 62 permit ip 10.47.31.0 0.0.0.255 10.47.30.0 0.0.0.255
 70 remark C-07 NMS ping
 71 permit icmp 10.47.30.0 0.0.1.255 10.2.10.40 0.0.0.1 echo-reply
 80 remark temp Elkhorn Refrig commissioning 3/16 TW
 81 permit tcp host 10.47.31.25 eq 3389 10.47.10.0 0.0.0.255 established
 100 deny ip any any log
ip access-list extended OT-OUT
 10 remark C-01 historian
 11 permit tcp host 10.2.30.15 host 10.47.31.10 eq 5450
 20 remark C-02 OT jump host
 21 permit tcp host 10.2.12.10 10.47.31.0 0.0.0.255 eq 3389
 30 remark C-03 MES
 31 permit tcp host 10.2.30.40 10.47.30.0 0.0.0.255 eq 44818
 40 remark C-04 NTP
 41 permit udp host 10.2.10.11 eq ntp 10.47.30.0 0.0.1.255
 42 permit udp host 10.2.10.12 eq ntp 10.47.30.0 0.0.1.255
 50 remark C-05 patching
 51 permit tcp host 10.2.30.60 eq 8530 10.47.31.0 0.0.0.255 established
 60 remark C-06 HMI-PLC
 61 permit ip 10.47.30.0 0.0.0.255 10.47.31.0 0.0.0.255
 62 permit ip 10.47.31.0 0.0.0.255 10.47.30.0 0.0.0.255
 70 remark C-07 NMS ping
 71 permit icmp 10.2.10.40 0.0.0.1 10.47.30.0 0.0.1.255 echo
 80 remark temp Elkhorn Refrig commissioning 3/16 TW
 81 permit tcp 10.47.10.0 0.0.0.255 host 10.47.31.25 eq 3389
 100 deny ip any any log
!
logging source-interface Loopback0
logging host 10.2.10.15
logging host 10.2.10.51
!
snmp-server group NMS-RO v3 priv read NMS-VIEW access SNMP-NMS
snmp-server view NMS-VIEW iso included
snmp-server trap-source Loopback0
snmp-server location Plant 07 York NE, MDF rack A1
snmp-server contact Network Operations 402-555-0148
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server enable traps cpu threshold
snmp-server enable traps port-security
snmp-server enable traps errdisable
snmp-server host 10.2.10.40 version 3 priv oma-nms 
snmp-server host 10.2.10.41 version 3 priv oma-nms 
ip tacacs source-interface Loopback0
!
tacacs server ISE-OMA-1
 address ipv4 10.2.10.21
 key 7 0529283E317E1959183D34043F5A5309187C1A3B66
 timeout 5
tacacs server ISE-OMA-2
 address ipv4 10.2.10.22
 key 7 121C04333E3C3E2A0E3E2E0205120923163E5B0A07
 timeout 5
!
!
control-plane
!
banner login ^C
*******************************************************************
  SANDHILLS PROVISION COMPANY - AUTHORIZED USE ONLY
  This system is the property of Sandhills Provision Company.

… (the rest is in the original file)
```

## YRK-IDF1-SW01.txt

[Open the file](inputs/YRK-IDF1-SW01.txt) · text, 39 KB

```
! netaudit-collect 2.3   job NA-2026-0810-P07   read-only (svc-netaudit)
! target YRK-IDF1-SW01 (10.47.90.11)   from OMA-JUMP02 (10.2.12.18)
! started 2026-08-10 09:27:48 CDT
!
YRK-IDF1-SW01#terminal length 0

YRK-IDF1-SW01#show clock
09:27:48.655 CDT Mon Aug 10 2026

YRK-IDF1-SW01#show version
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.12.4, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2024 by Cisco Systems, Inc.
Compiled Tue 23-Jul-24 09:42 by mcpre

ROM: IOS-XE ROMMON
YRK-IDF1-SW01 uptime is 37 weeks, 2 days, 4 hours, 20 minutes
Uptime for this control processor is 37 weeks, 2 days, 4 hours, 20 minutes
System returned to ROM by Reload Command
System image file is "flash:packages.conf"
Last reload reason: Reload Command

cisco C9200L-48P-4G (ARM64) processor with 518471K/3071K bytes of memory.
Processor board ID JAE26410V5P
2 Virtual Ethernet interfaces
52 Gigabit Ethernet interfaces
2048K bytes of non-volatile configuration memory.
2015456K bytes of physical memory.
819200K bytes of Crash Files at crashinfo:.
1941504K bytes of Flash at flash:.

Model Number                       : C9200L-48P-4G
System Serial Number               : JAE26410V5P

Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 52    C9200L-48P-4G      17.12.04          CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

YRK-IDF1-SW01#show running-config
Building configuration...

Current configuration : 23545 bytes
!
! Last configuration change at 10:05:51 CDT Thu Apr 23 2026 by t.wong
! NVRAM config last updated at 10:05:51 CDT Thu Apr 23 2026 by t.wong
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname YRK-IDF1-SW01
!
boot-start-marker
boot system switch all flash:packages.conf
boot-end-marker
!
!
logging buffered 16384 informational
no logging console
enable secret 9 $9$83oaW8.eBaV3S9$L9Z45o6Bk2dM5lSgnlrtbPsGW6mGuuU5tblQSe2bPur
!
aaa new-model
!
!
aaa group server tacacs+ ISE-TACACS
 server name ISE-OMA-1
 server name ISE-OMA-2
!
aaa group server radius ISE-RADIUS
 server name ISE-PSN-1
 server name ISE-PSN-2
 ip radius source-interface Vlan90
!
aaa authentication login default group ISE-TACACS local
aaa authentication enable default group ISE-TACACS enable
aaa authentication dot1x default group ISE-RADIUS
aaa authorization config-commands
aaa authorization exec default group ISE-TACACS local 
aaa authorization commands 15 default group ISE-TACACS local 
aaa authorization network default group ISE-RADIUS 
aaa accounting exec default start-stop group ISE-TACACS
aaa accounting commands 15 default start-stop group ISE-TACACS
aaa accounting dot1x default start-stop group ISE-RADIUS
!
aaa session-id common
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision c9200l-48p-4g
!
login block-for 120 attempts 5 within 60
login on-failure log
login on-success log
ip domain name sandhillsprovision.com
no ip source-route
!
ip dhcp snooping vlan 10,20,50,60
no ip dhcp snooping information option
ip dhcp snooping
ip arp inspection vlan 10,20,50,60
!
vtp mode transparent
dot1x system-auth-control
!
crypto pki trustpoint TP-self-signed-2199546404
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-2199546404
 revocation-check none
 rsakeypair TP-self-signed-2199546404
!
crypto pki certificate chain TP-self-signed-2199546404
 certificate self-signed 01 nvram:IOS-Self-Sig#1.cer
!
spanning-tree mode rapid-pvst
spanning-tree portfast default
spanning-tree portfast bpduguard default
spanning-tree extend system-id
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
username sp-brkglass privilege 15 secret 9 $9$HllRKgVBu3U2Rx$R74q1pjxIUOefunhLYA1ONAqZQhvE5K4Tjh/QM8WL3H
!
redundancy
 mode sso
!
vlan internal allocation policy ascending
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 50
 name CCTV-BADGE
!
vlan 60
 name WIFI-AP
!
vlan 90
 name NETMGMT
!
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKING
!
interface Port-channel1
 description to YRK-CORE-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,50,60,90
 switchport mode trunk
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Plant mgr office
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/2
 description Plant mgr asst
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/3
 description Controller
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/4
 description AP clerk 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/5
 description AP clerk 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/6
 description Payroll
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/7
 description HR mgr
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/8
 description HR generalist 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/9
 description HR generalist 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/10
 description Recruiting
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/11
 description Safety mgr
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/12
 description Safety coord
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/13
 description Nurse station 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/14
 description Nurse station 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/15
 description QA mgr
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/16
 description QA lab 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/17
 description QA lab 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/18
 description USDA office 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/19
 description USDA office 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/20
 description Livestock buyer 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/21
 description Livestock buyer 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/22
 description Scheduling 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/23
 description Scheduling 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/24
 description Maint planner
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/25
 description Eng office 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/26
 description Eng office 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/27
 description Front desk
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/28
 description Training rm A
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/29
 description MFP 2nd fl east
 switchport access vlan 10
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/30
 description MFP HR
 switchport access vlan 10
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/31
 description MFP QA lab
 switchport access vlan 10
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/32
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/33
 description AP-YRK-201
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/34
 description AP-YRK-202
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/35
 description AP-YRK-203
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/37
 description Conf rm B wall jack
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
!
interface GigabitEthernet1/0/38
 description Conf rm A wall jack
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/39
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/40
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/41
 description SPARE
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!

… (the rest is in the original file)
```

## YRK-IDF3-SW01.txt

[Open the file](inputs/YRK-IDF3-SW01.txt) · text, 32 KB

```
! netaudit-collect 2.3   job NA-2026-0810-P07   read-only (svc-netaudit)
! target YRK-IDF3-SW01 (10.47.90.13)   from OMA-JUMP02 (10.2.12.18)
! started 2026-08-10 09:33:10 CDT
!
YRK-IDF3-SW01#terminal length 0

YRK-IDF3-SW01#show clock
09:33:10.362 CDT Mon Aug 10 2026

YRK-IDF3-SW01#show version
Cisco IOS XE Software, Version 17.09.04a
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.4a, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2023 by Cisco Systems, Inc.
Compiled Fri 20-Oct-23 10:40 by mcpre

ROM: IOS-XE ROMMON
YRK-IDF3-SW01 uptime is 1 year, 11 weeks, 3 days, 9 hours, 2 minutes
Uptime for this control processor is 1 year, 11 weeks, 3 days, 9 hours, 2 minutes
System returned to ROM by Reload Command
System image file is "flash:packages.conf"
Last reload reason: Reload Command

cisco C9200L-48P-4G (ARM64) processor with 518471K/3071K bytes of memory.
Processor board ID JAE26410V7C
2 Virtual Ethernet interfaces
52 Gigabit Ethernet interfaces
2048K bytes of non-volatile configuration memory.
2015456K bytes of physical memory.
819200K bytes of Crash Files at crashinfo:.
1941504K bytes of Flash at flash:.

Model Number                       : C9200L-48P-4G
System Serial Number               : JAE26410V7C

Switch Ports Model              SW Version        SW Image              Mode   
------ ----- -----              ----------        ----------            ----   
*    1 52    C9200L-48P-4G      17.09.04a         CAT9K_LITE_IOSXE      INSTALL

Configuration register is 0x102

YRK-IDF3-SW01#show running-config
Building configuration...

Current configuration : 16961 bytes
!
! Last configuration change at 11:48:33 CDT Tue May 12 2026 by t.wong
! NVRAM config last updated at 11:48:33 CDT Tue May 12 2026 by t.wong
!
version 17.9
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname YRK-IDF3-SW01
!
boot-start-marker
boot system switch all flash:packages.conf
boot-end-marker
!
!
logging buffered 128000 informational
no logging console
enable secret 9 $9$Vdjdydq9oNuWMa$WdjUEZYVNN9Xuz0nQSs1eBRVsjCaWBqtwtAkIfRbd/T
!
aaa new-model
!
!
aaa group server tacacs+ ISE-TACACS
 server name ISE-OMA-1
 server name ISE-OMA-2
!
aaa group server radius ISE-RADIUS
 server name ISE-PSN-1
 server name ISE-PSN-2
 ip radius source-interface Vlan90
!
aaa authentication login default group ISE-TACACS local
aaa authentication enable default group ISE-TACACS enable
aaa authentication dot1x default group ISE-RADIUS
aaa authorization config-commands
aaa authorization exec default group ISE-TACACS local 
aaa authorization commands 15 default group ISE-TACACS local 
aaa authorization network default group ISE-RADIUS 
aaa accounting exec default start-stop group ISE-TACACS
aaa accounting commands 15 default start-stop group ISE-TACACS
aaa accounting dot1x default start-stop group ISE-RADIUS
!
aaa session-id common
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision c9200l-48p-4g
!
login block-for 120 attempts 5 within 60
login on-failure log
login on-success log
ip domain name sandhillsprovision.com
no ip source-route
!
ip dhcp snooping vlan 10,20,40,50,60
no ip dhcp snooping information option
ip dhcp snooping
ip arp inspection vlan 10,20,50,60
!
vtp mode transparent
dot1x system-auth-control
!
crypto pki trustpoint TP-self-signed-3371717444
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-3371717444
 revocation-check none
 rsakeypair TP-self-signed-3371717444
!
crypto pki certificate chain TP-self-signed-3371717444
 certificate self-signed 01 nvram:IOS-Self-Sig#1.cer
!
spanning-tree mode rapid-pvst
spanning-tree portfast default
spanning-tree portfast bpduguard default
spanning-tree extend system-id
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
username sp-brkglass privilege 15 secret 9 $9$Rjioo6pYvD2.mW$dDrhL9ELbQLcdvmPdUeT4iXFacB3sXzKF.2/anHgLp5
!
redundancy
 mode sso
!
vlan internal allocation policy ascending
!
vlan 10
 name OFFICE
!
vlan 20
 name VOICE
!
vlan 40
 name FLOOR-DEVICES
!
vlan 50
 name CCTV-BADGE
!
vlan 60
 name WIFI-AP
!
vlan 90
 name NETMGMT
!
vlan 998
 name NATIVE-UNUSED
!
vlan 999
 name PARKING
!
interface Port-channel1
 description to YRK-CORE-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 ip arp inspection trust
 ip dhcp snooping trust
!
interface GigabitEthernet0/0
 vrf forwarding Mgmt-vrf
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description Fab supv office 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/2
 description Fab supv office 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/3
 description Fab QA desk
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/4
 description Shipping office 1
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/5
 description Shipping office 2
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/6
 description Maint shop PC
 switchport access vlan 10
 switchport mode access
 switchport voice vlan 20
 authentication event fail action next-method
 authentication host-mode multi-domain
 authentication order dot1x mab
 authentication priority dot1x mab
 authentication port-control auto
 authentication periodic
 authentication timer reauthenticate server
 mab
 dot1x pae authenticator
 dot1x timeout tx-period 10
!
interface GigabitEthernet1/0/7
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/8
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/9
 description Scale FAB-01
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/10
 description Scale FAB-02
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/11
 description Scale FAB-03
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/12
 description Scale FAB-04
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/13
 description Scale BOX-01
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/14
 description Scale BOX-02
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/15
 description Labeler BOX-01
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/16
 description Label srv YRK-LBL01
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
 ip dhcp snooping trust
!
interface GigabitEthernet1/0/17
 description Labeler BOX-02
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/18
 description Labeler BOX-03
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/19
 description Labeler GRND-01
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/20
 description Labeler GRND-02
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/21
 description Kiosk line 1
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/22
 description Kiosk line 2
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/23
 description Kiosk line 3
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/24
 description Timeclock N door
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/25
 description Timeclock S door
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/26
 description Refrig monitor PC
 switchport access vlan 40
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/27
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/28
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/29
 description AP-YRK-301
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/30
 description AP-YRK-302
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/31
 description AP-YRK-303
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/32
 description AP-YRK-304
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/33
 description AP-YRK-305
 switchport access vlan 60
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/34
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/35
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/36
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/37
 description Cam fab N
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/38
 description Cam fab S
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/39
 description Cam box room
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/40
 description Cam dock 1-4
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/41
 description Cam dock 5-8
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/42
 description Badge ctrl fab
 switchport access vlan 50
 switchport mode access
 authentication host-mode single-host
 authentication order mab
 authentication port-control auto
 mab
!
interface GigabitEthernet1/0/43
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/44
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/45
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/46
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/47
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/48
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/1
 description to YRK-CORE-SW01 Gi1/0/3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 ip arp inspection trust
 channel-group 1 mode active
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/2
 description to YRK-CORE-SW01 Gi2/0/3
 switchport trunk native vlan 998
 switchport trunk allowed vlan 10,20,40,50,60,90
 switchport mode trunk
 switchport nonegotiate
 ip arp inspection trust
 channel-group 1 mode active
 ip dhcp snooping trust
!
interface GigabitEthernet1/1/3
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/1/4
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan90
 description Switch management
 ip address 10.47.90.13 255.255.255.0
!
ip default-gateway 10.47.90.1
ip forward-protocol nd
no ip http server
no ip http secure-server
!
ip ssh time-out 60
ip ssh version 2
ip ssh server algorithm mac hmac-sha2-256-etm@openssh.com hmac-sha2-512-etm@openssh.com
ip ssh server algorithm encryption aes256-gcm aes256-ctr
!
ip access-list standard MGMT-VTY
 10 permit 10.2.10.0 0.0.0.255
 20 permit 10.2.12.0 0.0.0.63
 30 deny   any log
ip access-list standard SNMP-NMS
 10 permit 10.2.10.40
 20 permit 10.2.10.41
 30 deny   any log
logging source-interface Vlan90
logging host 10.2.10.51
logging host 10.2.10.52
access-list 98 remark Elkhorn Refrig monitor PC
access-list 98 permit 10.47.40.60
access-list 98 permit 10.2.10.40
!
snmp-server group NMS-RO v3 priv read NMS-VIEW access SNMP-NMS
snmp-server view NMS-VIEW iso included
snmp-server community yrkplant-ro RO 98
snmp-server trap-source Vlan90
snmp-server location Plant 07 York NE, IDF3 fabrication mezz
snmp-server contact Network Operations 402-555-0148
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server enable traps cpu threshold
snmp-server enable traps port-security
snmp-server enable traps errdisable
snmp-server host 10.2.10.40 version 3 priv oma-nms 
snmp-server host 10.2.10.41 version 3 priv oma-nms 
ip tacacs source-interface Vlan90
!
tacacs server ISE-OMA-1
 address ipv4 10.2.10.21
 key 7 091D4B103D334E052F065C7B08123209672D453139
 timeout 5
tacacs server ISE-OMA-2
 address ipv4 10.2.10.22
 key 7 0130115355211F3D261D5D032A35331713141E2F1E
 timeout 5
!
radius server ISE-PSN-1
 address ipv4 10.2.10.25 auth-port 1812 acct-port 1813
 key 7 124D1D4F0A3C013E131910313B2523303522270A52
radius server ISE-PSN-2
 address ipv4 10.2.10.26 auth-port 1812 acct-port 1813
 key 7 0336750E523C2E465F5D0A521A0B395920262E3030
!
!
control-plane
!
banner login ^C
*******************************************************************
  SANDHILLS PROVISION COMPANY - AUTHORIZED USE ONLY
  This system is the property of Sandhills Provision Company.
  Access is limited to authorized users for company business.
  All activity is logged and monitored and may be disclosed to
  law enforcement. Disconnect now if you are not authorized.
*******************************************************************
^C
!
line con 0
 exec-timeout 5 0
 logging synchronous
 stopbits 1
line vty 0 4
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
line vty 5 15
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
!
ntp source Vlan90
ntp server 10.2.10.11
ntp server 10.2.10.12
!
!
!
end

YRK-IDF3-SW01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Encryption Algorithms:aes256-gcm,aes256-ctr
MAC Algorithms:hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): YRK-IDF3-SW01.sandhillsprovision.com
Modulus Size : 2048 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDPz6FD0UsoHh8jwhUeqWZ9P53PJoOKNnTB
SgHKtGi0bMtkL0wk9v2kuCi04k7VwXlVCw4VdvGsMg0gQ3ApkdS/3zUNzn0UUXiZy6j0yl00
+ILb5ggzv/Cc/O5DXE4rd2exCu+FEJn6Bxgf8qpL1RYkAjpKKOZku2AYkgEAW5ncbQEfPzs3
WarN/t+tqBMHALRF5p5/Nku1rVogKU6moZyiPAXoJlXt1nVwSKEZFsOsResCWF0sHnT3MU95
9nHxChAvngE2UDfL5H0e+NcfSdCcf+vEojcBl+Fd6Ic0fOqDiSzeiazR9PkzTZOQWyMb0VoS
x0lPliRu8PRNgu8PZ9jn

YRK-IDF3-SW01#show snmp user

User name: oma-nms
Engine ID: 800000090300A0B439E80D00
storage-type: nonvolatile	 active
Authentication Protocol: SHA
Privacy Protocol: AES256
Group-name: NMS-RO

YRK-IDF3-SW01#show logging | include logging:|Logging to
Syslog logging: enabled (0 messages dropped, 35 messages rate-limited, 0 flushes, 0 overruns, xml disabled, filtering disabled)
    Console logging: disabled

… (the rest is in the original file)
```

## YRK-OT-SW01.txt

[Open the file](inputs/YRK-OT-SW01.txt) · text, 21 KB

```
! netaudit-collect 2.3   job NA-2026-0810-P07   read-only (svc-netaudit)
! target YRK-OT-SW01 (10.47.90.21)   from OMA-JUMP02 (10.2.12.18)
! started 2026-08-10 09:38:31 CDT
!
YRK-OT-SW01#terminal length 0

YRK-OT-SW01#show clock
09:38:31.479 CDT Mon Aug 10 2026

YRK-OT-SW01#show version
Cisco IOS Software, C2960X Software (C2960X-UNIVERSALK9-M), Version 15.2(7)E7, RELEASE SOFTWARE (fc2)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2022 by Cisco Systems, Inc.

ROM: Bootstrap program is C2960X boot loader
BOOTLDR: C2960X Boot Loader (C2960X-HBOOT-M) Version 15.2(7r)E2, RELEASE SOFTWARE (fc1)

YRK-OT-SW01 uptime is 2 years, 30 weeks, 1 day, 14 hours, 55 minutes
System returned to ROM by power-on
System image file is "flash:/c2960x-universalk9-mz.152-7.E7/c2960x-universalk9-mz.152-7.E7.bin"
Last reload reason: power-on

cisco WS-C2960X-24TS-L (APM86XXX) processor (revision K0) with 524288K bytes of memory.
Processor board ID FCW2017B1RD
Last reset from power-on
2 Virtual Ethernet interfaces
1 FastEthernet interface
28 Gigabit Ethernet interfaces
The password-recovery mechanism is enabled.

512K bytes of flash-simulated non-volatile configuration memory.
Base ethernet MAC Address       : 00:D7:8F:4C:2B:00
Model number                    : WS-C2960X-24TS-L
System serial number            : FCW2017B1RD

Switch Ports Model                     SW Version            SW Image                 
------ ----- -----                     ----------            ----------               
*    1 28    WS-C2960X-24TS-L          15.2(7)E7             C2960X-UNIVERSALK9-M     

Configuration register is 0xF

YRK-OT-SW01#show running-config
Building configuration...

Current configuration : 10189 bytes
!
! Last configuration change at 02:14:19 CST Sat Jan 13 2024 by s.munoz
! NVRAM config last updated at 02:14:19 CST Sat Jan 13 2024 by s.munoz
!
version 15.2
no service pad
service timestamps debug uptime
service timestamps log uptime
service password-encryption
!
hostname YRK-OT-SW01
!
boot-start-marker
boot-end-marker
!
!
logging buffered 65536 informational
no logging console
enable secret 5 $1$BsaL$.1FoTKgoxTgyJNnYIlUXJ5
!
aaa new-model
!
!
aaa group server tacacs+ ISE-TACACS
 server name ISE-OMA-1
 server name ISE-OMA-2
!
aaa authentication login default group ISE-TACACS local
aaa authentication enable default group ISE-TACACS enable
aaa authorization config-commands
aaa authorization exec default group ISE-TACACS local 
aaa accounting exec default start-stop group ISE-TACACS
!
aaa session-id common
clock timezone CST -6 0
clock summer-time CDT recurring
switch 1 provision ws-c2960x-24ts-l
!
login block-for 120 attempts 5 within 60
login on-failure log
login on-success log
ip domain name sandhillsprovision.com
no ip source-route
!
crypto pki trustpoint TP-self-signed-1202497275
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-1202497275
 revocation-check none
 rsakeypair TP-self-signed-1202497275
!
crypto pki certificate chain TP-self-signed-1202497275
 certificate self-signed 01 nvram:IOS-Self-Sig#1.cer
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
username sp-brkglass privilege 15 secret 5 $1$G1zh$U5PA0/wDlOl1vkuVwkutjj
!
vlan internal allocation policy ascending
!
interface Port-channel1
 description to YRK-CORE-SW01
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
!
interface FastEthernet0
 no ip address
 shutdown
!
interface GigabitEthernet1/0/1
 description PLC ENG-CP1
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/2
 description PLC ENG-CP2
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/3
 description PLC ENG-CP3
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/4
 description PLC compressor 1
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/5
 description PLC compressor 2
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/6
 description PLC compressor 3
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/7
 description PLC condenser
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/8
 description RIO engine rm
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/9
 description VFD evap fan grp A
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/10
 description VFD evap fan grp B
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/11
 description NH3 detect panel
 switchport access vlan 30
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/12
 description HMI engine rm
 switchport access vlan 31
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/13
 description HMI refrig ctrl YRK-HMI25
 switchport access vlan 31
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/14
 description Historian coll YRK-HIS01
 switchport access vlan 31
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/15
 description Eng laptop dock
 switchport access vlan 31
 switchport mode access
 switchport port-security maximum 2
 switchport port-security violation restrict
 switchport port-security aging time 10
 switchport port-security
 spanning-tree portfast
 spanning-tree bpduguard enable
!
interface GigabitEthernet1/0/16
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/17
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/18
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/19
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/20
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/21
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/22
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/23
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/24
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/25
 description to YRK-CORE-SW01 Gi1/0/9
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/26
 description to YRK-CORE-SW01 Gi2/0/9
 switchport trunk native vlan 998
 switchport trunk allowed vlan 30,31,90
 switchport mode trunk
 channel-group 1 mode active
!
interface GigabitEthernet1/0/27
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface GigabitEthernet1/0/28
 description UNUSED
 switchport access vlan 999
 switchport mode access
 shutdown
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan90
 description Switch management
 ip address 10.47.90.21 255.255.255.0
!
ip default-gateway 10.47.90.1
ip forward-protocol nd
no ip http server
no ip http secure-server
!
ip ssh time-out 60
ip ssh version 2
ip ssh server algorithm mac hmac-sha2-256 hmac-sha2-512
!
ip access-list standard MGMT-VTY
 10 permit 10.2.10.0 0.0.0.255
 20 permit 10.2.12.0 0.0.0.63
 30 deny   any log
ip access-list standard SNMP-NMS
 10 permit 10.2.10.40
 20 permit 10.2.10.41
 30 deny   any log
logging source-interface Vlan90
logging host 10.2.10.51
logging host 10.2.10.52
!
snmp-server group NMS-RO v3 priv read NMS-VIEW access SNMP-NMS
snmp-server view NMS-VIEW iso included
snmp-server trap-source Vlan90
snmp-server location Plant 07 York NE, ammonia engine room cab 2
snmp-server contact Network Operations 402-555-0148
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server enable traps cpu threshold
snmp-server enable traps port-security
snmp-server enable traps errdisable
snmp-server host 10.2.10.40 version 3 priv oma-nms 
snmp-server host 10.2.10.41 version 3 priv oma-nms 
ip tacacs source-interface Vlan90
!
tacacs server ISE-OMA-1
 address ipv4 10.2.10.21
 key 7 05003E59254E1F3B001C35143C1D1702191D050265
 timeout 5
tacacs server ISE-OMA-2
 address ipv4 10.2.10.22
 key 7 091D17393D31162A081414192271121F3115023212
 timeout 5
!
!
control-plane
!
banner login ^C
**************************************************
   MIDPLAINS PACKING - YORK
   Private network. Contact plant IT x4410.
**************************************************
^C
!
line con 0
 exec-timeout 5 0
 logging synchronous
line vty 0 4
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
line vty 5 15
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
!
ntp authentication-key 47 md5 0231280D0E212710667F0C3300 7
ntp authenticate
ntp trusted-key 47
ntp source Vlan90
ntp server 10.2.10.12 key 47
ntp server 10.2.10.11 key 47 prefer
!
!
!
end

YRK-OT-SW01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Encryption Algorithms:aes256-ctr,aes192-ctr,aes128-ctr
MAC Algorithms:hmac-sha2-256,hmac-sha2-512
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): YRK-OT-SW01.sandhillsprovision.com
Modulus Size : 1024 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAAAgQDQgH9xWVEtzWeKjf6dVvzrcYDDuhic8BPD
Uw24Q5/CBv75cqwZ+ZadrmmCyIWHJiUfmUHgCcxc8R4F3MNea57rnr4i5K6Jc8sa562W1bcW
TfG55Z4owqHQYnRTXSfl0vmzqTt0MDQBC7Q+HzpgGkqpC4Ec4f7aZZnbFpDf/mr0ZA==

YRK-OT-SW01#show snmp user

User name: oma-nms
Engine ID: 80000009030000D78F4C2B00
storage-type: nonvolatile	 active
Authentication Protocol: SHA
Privacy Protocol: AES128
Group-name: NMS-RO

YRK-OT-SW01#show logging | include logging:|Logging to
Syslog logging: enabled (0 messages dropped, 12 messages rate-limited, 0 flushes, 0 overruns, xml disabled, filtering disabled)
    Console logging: disabled
    Monitor logging: level debugging, 0 messages logged, xml disabled,
    Buffer logging:  level informational, 84595 messages logged, xml disabled,
    Trap logging: level informational, 84424 message lines logged
        Logging to 10.2.10.51  (udp port 514, audit disabled,
        Logging to 10.2.10.52  (udp port 514, audit disabled,

YRK-OT-SW01#show ntp status
Clock is synchronized, stratum 3, reference is 10.2.10.11
nominal freq is 250.0000 Hz, actual freq is 249.9981 Hz, precision is 2**10
ntp uptime is 8135598708 (1/100 of seconds), resolution is 4016
reference time is EE245FF0.07EE188A (09:34:24.030 CDT Mon Aug 10 2026)
clock offset is 0.478 msec, root delay is 10.98 msec
root dispersion is 30.28 msec, peer dispersion is 1.77 msec
loopfilter state is 'CTRL' (Normal Controlled Loop), drift is 0.000052173 s/s
system poll interval is 1024, last update was 247 sec ago.

YRK-OT-SW01#show ntp associations
  address         ref clock       st   when   poll reach  delay  offset   disp
*~10.2.10.11      10.2.10.5        2    692   1024   377  9.793   0.508  1.115
+~10.2.10.12      10.2.10.5        2    574   1024   377  9.879   0.427  1.937
 * sys.peer, # selected, + candidate, - outlyer, x falseticker, ~ configured

YRK-OT-SW01#show vlan brief

VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active
30   OT-PLC                           active    Gi1/0/1, Gi1/0/2, Gi1/0/3, Gi1/0/4
                                                Gi1/0/5, Gi1/0/6, Gi1/0/7, Gi1/0/8
                                                Gi1/0/9, Gi1/0/10, Gi1/0/11
31   OT-HMI                           active    Gi1/0/12, Gi1/0/13, Gi1/0/14, Gi1/0/15
90   NETMGMT                          active
998  NATIVE-UNUSED                    active
999  PARKING                          active    Gi1/0/16, Gi1/0/17, Gi1/0/18, Gi1/0/19
                                                Gi1/0/20, Gi1/0/21, Gi1/0/22, Gi1/0/23
                                                Gi1/0/24, Gi1/0/27, Gi1/0/28
1002 fddi-default                     act/unsup
1003 token-ring-default               act/unsup
1004 fddinet-default                  act/unsup
1005 trnet-default                    act/unsup

YRK-OT-SW01#show interfaces status

Port         Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1      PLC ENG-CP1        connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/2      PLC ENG-CP2        connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/3      PLC ENG-CP3        connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/4      PLC compressor 1   connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/5      PLC compressor 2   connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/6      PLC compressor 3   connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/7      PLC condenser      connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/8      RIO engine rm      connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/9      VFD evap fan grp A connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/10     VFD evap fan grp B connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/11     NH3 detect panel   connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/12     HMI engine rm      connected    31         a-full a-1000 10/100/1000BaseTX
Gi1/0/13     HMI refrig ctrl YR connected    31         a-full a-1000 10/100/1000BaseTX
Gi1/0/14     Historian coll YRK connected    31         a-full a-1000 10/100/1000BaseTX
Gi1/0/15     Eng laptop dock    notconnect   31           auto   auto 10/100/1000BaseTX
Gi1/0/16     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/17     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/18     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/19     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/20     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/21     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/22     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/23     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/24     UNUSED             disabled     999          auto   auto 10/100/1000BaseTX
Gi1/0/25     to YRK-CORE-SW01 G connected    trunk        full   1000 1000BaseSX
Gi1/0/26     to YRK-CORE-SW01 G connected    trunk        full   1000 1000BaseSX
Gi1/0/27     UNUSED             disabled     999          auto   auto Not Present
Gi1/0/28     UNUSED             disabled     999          auto   auto Not Present
Po1          to YRK-CORE-SW01   connected    trunk      a-full a-1000 N/A

YRK-OT-SW01#show interfaces trunk

Port        Mode             Encapsulation  Status        Native vlan
Po1         on               802.1q         trunking      998

Port        Vlans allowed on trunk
Po1         30,31,90

Port        Vlans allowed and active in management domain
Po1         30,31,90

Port        Vlans in spanning tree forwarding state and not pruned
Po1         30,31,90

YRK-OT-SW01#show interfaces switchport | include Name|Administrative Mode|Negotiation
Name: Gi1/0/1
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/2
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/3
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/4
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/5
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/6
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/7
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/8
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/9
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/10
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/11
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/12
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/13
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/14
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/15
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/16
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/17
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/18
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/19
Administrative Mode: static access
Negotiation of Trunking: Off
Name: Gi1/0/20

… (the rest is in the original file)
```

## YRK-WAN-RTR01.txt

[Open the file](inputs/YRK-WAN-RTR01.txt) · text, 14 KB

```
! netaudit-collect 2.3   job NA-2026-0810-P07   read-only (svc-netaudit)
! target YRK-WAN-RTR01 (10.47.255.1)   from OMA-JUMP02 (10.2.12.18)
! started 2026-08-10 09:14:22 CDT
!
YRK-WAN-RTR01#terminal length 0

YRK-WAN-RTR01#show clock
09:14:22.319 CDT Mon Aug 10 2026

YRK-WAN-RTR01#show version
Cisco IOS XE Software, Version 17.12.04
Cisco IOS Software [Dublin], ISR Software (X86_64_LINUX_IOSD-UNIVERSALK9-M), Version 17.12.4, RELEASE SOFTWARE (fc3)
Technical Support: http://www.cisco.com/techsupport
Copyright (c) 1986-2024 by Cisco Systems, Inc.
Compiled Tue 23-Jul-24 09:42 by mcpre

ROM: IOS-XE ROMMON
YRK-WAN-RTR01 uptime is 37 weeks, 2 days, 6 hours, 11 minutes
Uptime for this control processor is 37 weeks, 2 days, 6 hours, 11 minutes
System returned to ROM by Reload Command
System image file is "bootflash:isr4300-universalk9.17.12.04.SPA.bin"
Last reload reason: Reload Command

cisco ISR4331/K9 (1RU) processor with 1795979K/6147K bytes of memory.
Processor board ID FLM2438W0NK
3 Gigabit Ethernet interfaces
32768K bytes of non-volatile configuration memory.
4194304K bytes of physical memory.
3223551K bytes of flash memory at bootflash:.

Configuration register is 0x2102

YRK-WAN-RTR01#show running-config
Building configuration...

Current configuration : 9060 bytes
!
! Last configuration change at 06:12:40 CDT Sun Jul 19 2026 by s.munoz
! NVRAM config last updated at 06:12:40 CDT Sun Jul 19 2026 by s.munoz
!
version 17.12
service timestamps debug datetime msec localtime show-timezone
service timestamps log datetime msec localtime show-timezone
service password-encryption
!
hostname YRK-WAN-RTR01
!
boot-start-marker
boot system flash bootflash:isr4300-universalk9.17.12.04.SPA.bin
boot-end-marker
!
!
vrf definition INET
 rd 65047:99
 !
 address-family ipv4
 exit-address-family
!
vrf definition Mgmt-intf
 !
 address-family ipv4
 exit-address-family
!
logging buffered 128000 informational
no logging console
enable secret 9 $9$bYy.Er5.nLsyLL$XOD.ep.Ve8r6XTSH2Ou47dAZky1n4GGFyPuHb9Z6xNr
!
aaa new-model
!
!
aaa group server tacacs+ ISE-TACACS
 server name ISE-OMA-1
 server name ISE-OMA-2
!
aaa authentication login default group ISE-TACACS local
aaa authentication enable default group ISE-TACACS enable
aaa authorization config-commands
aaa authorization exec default group ISE-TACACS local 
aaa authorization commands 15 default group ISE-TACACS local 
aaa accounting exec default start-stop group ISE-TACACS
aaa accounting commands 15 default start-stop group ISE-TACACS
!
aaa session-id common
clock timezone CST -6 0
clock summer-time CDT recurring
!
login block-for 60 attempts 5 within 60
login on-failure log
login on-success log
ip domain name sandhillsprovision.com
no ip source-route
!
subscriber templating
multilink bundle-name authenticated
!
key chain OSPF-KC
 key 1
  key-string 7 09184504350A16103B192B030574053F000D40
  cryptographic-algorithm hmac-sha-256
!
crypto pki trustpoint TP-self-signed-1804204035
 enrollment selfsigned
 subject-name cn=IOS-Self-Signed-Certificate-1804204035
 revocation-check none
 rsakeypair TP-self-signed-1804204035
!
crypto pki trustpoint SPC-ISSUING-CA2
 enrollment terminal pem
 fqdn yrk-wan-rtr01.sandhillsprovision.com
 subject-name cn=yrk-wan-rtr01.sandhillsprovision.com,ou=Network,o=Sandhills Provision Company
 revocation-check crl
 rsakeypair YRK-RTR01-IPSEC 3072
!
crypto pki certificate chain TP-self-signed-1804204035
 certificate self-signed 01 nvram:IOS-Self-Sig#1.cer
crypto pki certificate chain SPC-ISSUING-CA2
 certificate 5C0000031A7E nvram:SPC-ISSUING#31A7.cer
 certificate ca 4A00000002 nvram:SPC-ISSUING#2CA.cer
!
license udi pid ISR4331/K9 sn FLM2438W0NK
license boot level securityk9
memory free low-watermark processor 69096
!
spanning-tree extend system-id
!
username sp-brkglass privilege 15 secret 9 $9$QsJW7HnF.d5Bk5$llJdFq27iMshHYBEW/iuYP8S0GlGPAZ2BM0L/uO7aHq
!
redundancy
 mode none
!
archive
 log config
  logging enable
  logging size 500
  notify syslog contenttype plaintext
  hidekeys
!
crypto ikev2 proposal DMVPN-PROP 
 encryption aes-cbc-256
 integrity sha256
 group 14
!
crypto ikev2 policy DMVPN-POL 
 match fvrf INET
 proposal DMVPN-PROP
!
crypto ikev2 profile DMVPN-IKE
 match fvrf INET
 match identity remote fqdn domain sandhillsprovision.com
 identity local fqdn yrk-wan-rtr01.sandhillsprovision.com
 authentication remote rsa-sig
 authentication local rsa-sig
 pki trustpoint SPC-ISSUING-CA2
 dpd 40 5 on-demand
!
cdp run
!
class-map match-any VOICE-BEARER
 match dscp ef 
class-map match-any VOICE-SIGNAL
 match dscp cs3  af31 
!
policy-map WAN-EDGE
 class VOICE-BEARER
  priority percent 20
 class VOICE-SIGNAL
  bandwidth percent 5 
 class class-default
  fair-queue
  random-detect dscp-based
policy-map WAN-SHAPE-100M
 class class-default
  shape average 100000000   
   service-policy WAN-EDGE
!
crypto ipsec transform-set TS-AES256 esp-aes 256 esp-sha256-hmac 
 mode transport
!
crypto ipsec profile DMVPN-IPSEC
 set transform-set TS-AES256 
 set pfs group14
 set ikev2-profile DMVPN-IKE
!
!
interface Loopback0
 description Router ID / management
 ip address 10.47.255.1 255.255.255.255
!
interface Tunnel100
 description DMVPN backup to OMA hubs
 bandwidth 50000
 ip address 10.250.0.47 255.255.255.0
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 ip mtu 1400
 ip nhrp network-id 100
 ip nhrp nhs 10.250.0.1 nbma 203.0.113.10 multicast
 ip nhrp nhs 10.250.0.2 nbma 203.0.113.74 multicast
 ip tcp adjust-mss 1360
 ip ospf authentication key-chain OSPF-KC
 ip ospf network point-to-multipoint
 ip ospf cost 500
 tunnel source GigabitEthernet0/0/1
 tunnel mode gre multipoint
 tunnel key 100
 tunnel vrf INET
 tunnel protection ipsec profile DMVPN-IPSEC
!
interface GigabitEthernet0/0/0
 description MPLS - Great Plains Fiber ckt GPF-88214-NE
 ip address 172.20.47.2 255.255.255.252
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 negotiation auto
 no cdp enable
 no lldp transmit
 no lldp receive
 service-policy output WAN-SHAPE-100M
!
interface GigabitEthernet0/0/1
 description INTERNET - Bluestem Cable ckt 31-KGXX-20947
 vrf forwarding INET
 ip address 198.51.100.46 255.255.255.252
 ip access-group INET-IN in
 no ip redirects
 no ip unreachables
 no ip proxy-arp
 negotiation auto
 no lldp transmit
 no lldp receive
!
interface GigabitEthernet0/0/2
 description LAN to YRK-CORE-SW01 Gi1/0/24
 ip address 10.47.254.1 255.255.255.252
 no ip redirects
 no ip unreachables
 ip ospf authentication key-chain OSPF-KC
 ip ospf network point-to-point
 negotiation auto
!
interface GigabitEthernet0
 vrf forwarding Mgmt-intf
 no ip address
 shutdown
 negotiation auto
!
router ospf 47
 router-id 10.47.255.1
 passive-interface default
 no passive-interface GigabitEthernet0/0/2
 no passive-interface Tunnel100
 network 10.47.254.0 0.0.0.3 area 47
 network 10.47.255.1 0.0.0.0 area 47
 network 10.250.0.0 0.0.0.255 area 0
 default-information originate
!
router bgp 65047
 bgp router-id 10.47.255.1
 bgp log-neighbor-changes
 no bgp default ipv4-unicast
 neighbor 172.20.47.1 remote-as 64620
 neighbor 172.20.47.1 description Great Plains Fiber PE YORKNE01
 neighbor 172.20.47.1 password 7 11283B5D011B5B16123D26062C626524451725
 !
 address-family ipv4
  network 10.47.0.0 mask 255.255.0.0
  neighbor 172.20.47.1 activate
  neighbor 172.20.47.1 send-community
  neighbor 172.20.47.1 prefix-list P07-OUT out
 exit-address-family
!
no ip http server
no ip http secure-server
ip forward-protocol nd
ip route 10.47.0.0 255.255.0.0 Null0 250
ip route vrf INET 0.0.0.0 0.0.0.0 198.51.100.45
ip ssh time-out 60
ip ssh version 2
ip ssh server algorithm mac hmac-sha2-256-etm@openssh.com hmac-sha2-512-etm@openssh.com
ip ssh server algorithm encryption aes256-gcm aes256-ctr
!
ip access-list standard MGMT-VTY
 10 permit 10.2.10.0 0.0.0.255
 20 permit 10.2.12.0 0.0.0.63
 30 deny   any log
ip access-list standard SNMP-NMS
 10 permit 10.2.10.40
 20 permit 10.2.10.41
 30 deny   any log
ip access-list extended INET-IN
 10 permit udp host 203.0.113.10 host 198.51.100.46 eq isakmp
 20 permit udp host 203.0.113.10 host 198.51.100.46 eq non500-isakmp
 30 permit esp host 203.0.113.10 host 198.51.100.46
 40 permit udp host 203.0.113.74 host 198.51.100.46 eq isakmp
 50 permit udp host 203.0.113.74 host 198.51.100.46 eq non500-isakmp
 60 permit esp host 203.0.113.74 host 198.51.100.46
 70 permit icmp any host 198.51.100.46 echo-reply
 80 permit icmp any host 198.51.100.46 unreachable
 90 permit icmp any host 198.51.100.46 time-exceeded
 95 remark temp SSH for Bluestem turn-up CHG0118842
 96 permit tcp any host 198.51.100.46 eq 22
 100 deny ip any any log
!
ip prefix-list P07-OUT seq 5 permit 10.47.0.0/16
logging source-interface Loopback0
logging host 10.2.10.51
logging host 10.2.10.52
!
snmp-server group NMS-RO v3 priv read NMS-VIEW access SNMP-NMS
snmp-server view NMS-VIEW iso included
snmp-server trap-source Loopback0
snmp-server location Plant 07 York NE, MDF rack A2
snmp-server contact Network Operations 402-555-0148
snmp-server enable traps snmp authentication linkdown linkup coldstart warmstart
snmp-server enable traps config
snmp-server enable traps cpu threshold
snmp-server host 10.2.10.40 version 3 priv oma-nms 
snmp-server host 10.2.10.41 version 3 priv oma-nms 
ip tacacs source-interface Loopback0
!
tacacs server ISE-OMA-1
 address ipv4 10.2.10.21
 key 7 105D30033C14082A2A363F12352E2B013A2A0D3017
 timeout 5
tacacs server ISE-OMA-2
 address ipv4 10.2.10.22
 key 7 09456B1A385C43000E2B1C103B3D3119023A422D38
 timeout 5
!
!
control-plane
!
banner login ^C
*******************************************************************
  SANDHILLS PROVISION COMPANY - AUTHORIZED USE ONLY
  This system is the property of Sandhills Provision Company.
  Access is limited to authorized users for company business.
  All activity is logged and monitored and may be disclosed to
  law enforcement. Disconnect now if you are not authorized.
*******************************************************************
^C
!
line con 0
 exec-timeout 5 0
 logging synchronous
 stopbits 1
line aux 0
 stopbits 1
line vty 0 4
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
line vty 5 15
 access-class MGMT-VTY in
 exec-timeout 10 0
 logging synchronous
 transport input ssh
!
ntp authentication-key 47 md5 030652181E0A244D1D03123C4E 7
ntp authenticate
ntp trusted-key 47
ntp source Loopback0
ntp server 10.2.10.12 key 47
ntp server 10.2.10.11 key 47 prefer
!
!
!
end

YRK-WAN-RTR01#show ip ssh
SSH Enabled - version 2.0
Authentication methods:publickey,keyboard-interactive,password
Encryption Algorithms:aes256-gcm,aes256-ctr
MAC Algorithms:hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com
Authentication timeout: 60 secs; Authentication retries: 3
Minimum expected Diffie Hellman key size : 2048 bits
IOS Keys in SECSH format(ssh-rsa, base64 encoded): YRK-WAN-RTR01.sandhillsprovision.com
Modulus Size : 3072 bits
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCghryK0t3qKPIaX2A2FC4lcrSbuK4x0ktm
QtVf08r3lxMqNC9Bf71VHosY0kdnxPwVTcdAqJCYicKMhQUzT9NwCWxPrUEqfn0WXj1ZyGK/
nJh5N8IjHC1aCyF2VvVGkL7SOePZtX9asNfU/QVe+m2kzPBE4+NjCOCPqKGKX0Cf7WTDSXze
WRJDaFUWZ8XBX1ebN8E91Mk4txSq9D8aFe7ht+WyrM7hzvviAidUCBLReyDnpdhSOVAKNzlI
1I/CCmLGM7yzNTqBlYOWWJHDAuLXLPczx0Ox74nLEHmLwSvL1PpiodSpPlNzZGd80c1Do1CP
j7XFf/Nn666Elj+4wxU6VTAKomqC37epW8b5mEnDVBCHVrAF0R/TU27tjlnPl8Jg2tbWQA1U
fTxngwrFgsduyqp1IhHKq4msrRksMa1uFvDP7qvJ00KTfXko4RDHRlh91hGAo7mIzcj8IWzH
TUHFN2ZE/RrsevAUd8MFJybDVq5WRKaBQcvN+jBNzEBnecA=

YRK-WAN-RTR01#show snmp user

User name: oma-nms
Engine ID: 800000090300C4B239A16E00
storage-type: nonvolatile	 active
Authentication Protocol: SHA
Privacy Protocol: AES256
Group-name: NMS-RO

YRK-WAN-RTR01#show logging | include logging:|Logging to
Syslog logging: enabled (0 messages dropped, 33 messages rate-limited, 0 flushes, 0 overruns, xml disabled, filtering disabled)
    Console logging: disabled
    Monitor logging: level debugging, 0 messages logged, xml disabled,
    Buffer logging:  level informational, 17146 messages logged, xml disabled,
    Trap logging: level informational, 69709 message lines logged
        Logging to 10.2.10.51  (udp port 514, audit disabled,
        Logging to 10.2.10.52  (udp port 514, audit disabled,

YRK-WAN-RTR01#show ntp status
Clock is synchronized, stratum 3, reference is 10.2.10.11
nominal freq is 250.0000 Hz, actual freq is 249.9937 Hz, precision is 2**10
ntp uptime is 2257245367 (1/100 of seconds), resolution is 4016
reference time is EE245A37.859BF61A (09:09:59.521 CDT Mon Aug 10 2026)
clock offset is 0.213 msec, root delay is 11.66 msec
root dispersion is 19.86 msec, peer dispersion is 1.97 msec
loopfilter state is 'CTRL' (Normal Controlled Loop), drift is 0.000033647 s/s
system poll interval is 1024, last update was 263 sec ago.

YRK-WAN-RTR01#show ntp associations
  address         ref clock       st   when   poll reach  delay  offset   disp
*~10.2.10.11      10.2.10.5        2    758   1024   377  9.157   0.656  1.898
+~10.2.10.12      10.2.10.5        2    363   1024   377  9.647   0.262  1.558
 * sys.peer, # selected, + candidate, - outlyer, x falseticker, ~ configured

YRK-WAN-RTR01#show ip interface brief
Interface              IP-Address      OK? Method Status                Protocol
GigabitEthernet0/0/0   172.20.47.2     YES NVRAM  up                    up      
GigabitEthernet0/0/1   198.51.100.46   YES NVRAM  up                    up      
GigabitEthernet0/0/2   10.47.254.1     YES NVRAM  up                    up      
GigabitEthernet0       unassigned      YES NVRAM  administratively down down    
Loopback0              10.47.255.1     YES NVRAM  up                    up      
Tunnel100              10.250.0.47     YES NVRAM  up                    up      

YRK-WAN-RTR01#show ip ospf neighbor
Neighbor ID     Pri   State           Dead Time   Address         Interface
10.47.255.2       0   FULL/  -        00:00:36    10.47.254.2     GigabitEthernet0/0/2
10.2.255.11       0   FULL/  -        00:01:44    10.250.0.1      Tunnel100
10.2.255.12       0   FULL/  -        00:01:51    10.250.0.2      Tunnel100

YRK-WAN-RTR01#show cdp interface
GigabitEthernet0/0/1 is up, line protocol is up
  Encapsulation ARPA
  Sending CDP packets every 60 seconds
  Holdtime is 180 seconds
GigabitEthernet0/0/2 is up, line protocol is up
  Encapsulation ARPA
  Sending CDP packets every 60 seconds
  Holdtime is 180 seconds
GigabitEthernet0 is administratively down, line protocol is down
  Encapsulation ARPA
  Sending CDP packets every 60 seconds
  Holdtime is 180 seconds

 cdp enabled interfaces : 3
 interfaces up          : 2
 interfaces down        : 1

YRK-WAN-RTR01#exit
! collection complete, 12 commands, 0 errors
```
