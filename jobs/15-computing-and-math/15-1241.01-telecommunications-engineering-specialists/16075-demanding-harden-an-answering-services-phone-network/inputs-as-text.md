# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_CallScribe\_network\_requirements.eml

[Open the file](inputs/FW_CallScribe_network_requirements.eml) · email, 3 KB

```
From: Folake Fontenot <ffontenot@harborpointsoftware.com>
To: Zachary Cox <zcox@losantivilleexchange.com>
Cc: Yolanda Shaw <yshaw@losantivilleexchange.com>
Date: Thu, 16 Apr 2026 16:22:00 -0400
Subject: RE: CallScribe 8.4 network requirements (case 60418)

Hi Zachary,

Here is what you asked for. This is for 8.4 as installed on MSGDESK on March 12.

Coming in to MSGDESK
  TCP 443     agent and office browsers, remote agents
  TCP 8443    screen pop websocket, every agent seat including remote
  TCP 22      on-call schedule files from hospitals (OpenSSH on the server). Uploads only.

Going out from MSGDESK
  TCP 5038    to the PBX virtual address. We log in to the manager interface and stay logged in.
  TCP 5500    to PAGEGW
  TCP 587     to your mail relay, 198.51.100.90
  TCP 443     secure text service, 203.0.113.45 and 203.0.113.46
  TCP 443     our licence server, 203.0.113.61. It checks in on the 1st of each month around 3 AM. If it misses twice the console goes read only until it gets through, so please don't lose that one.

Database is on the same box, nothing else needs to reach it.

Patching. When an agent presses Patch we originate Local/<number>@patch-out. Since 8.4 the number goes over in E.164, so +1 and ten digits for the US, +country code for the rest. It doesn't matter how the contact was typed. Three-digit codes go as they are (your behavioral health scripts patch to 988 that way). We never put a 9 or 011 on the front.

PAGEGW. This is our older appliance, Windows Embedded Standard 7. It takes jobs from MSGDESK on 5500 and sends them to the paging carrier over SNPP, TCP 444, to 198.51.100.140. If that doesn't answer for 30 seconds it goes to 198.51.100.172. If neither answers it dials the TAP number on the modem (1-888-555-0190 through your ATA). Name lookups and time come from your router. It doesn't need anything else. I know Zachary asked about putting it on another subnet. The licence on that unit is tied to the IP address and mask as well as the hardware, so a new address means a re-key, and those are running 10 business days from the day we get the form. There won't be more OS patches for it. The replacement (Linux, supported) is on order for you and ships the week of June 15.

Support access. We reach MSGDESK through AnyDesk, which is set to start with Windows. Your 8.4.2 security patch is booked for Wednesday April 29 at 1 PM and I plan to do it that way. If you would rather we came in through your VPN, we can do that with our own key. I would need the details three business days ahead.

Regards,
Folake Fontenot
Support Engineering, Harbor Point Software
```

## LPX\_systems\_register.xlsx

[Open the file](inputs/LPX_systems_register.xlsx) · Excel workbook, 13 KB

**Sheet: Systems**

| LPX systems register. Kept by Z. Cox. No extended support contracts are held on any item. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tag | Name | What it does | OS / software | Address | VLAN | Where | OS support | Support checked | Notes |
| LPX-001 | edge1 | Router, firewall, DHCP, DNS, VPN | Debian 12 | 10.40.x.1 | all | Rack | OK | 2025-08-14 | DNS for all segments. DHCP for voice, agents, office and guest only. |
| LPX-002 | sw-core1 | Core switch, PoE | IOS XE 17.9.5 | 10.40.99.2 | 99 | Rack | OK | 2025-08-14 | The only switch. Layer 2 only, edge1 does the routing. |
| LPX-003 | pbx1 | Phone system | Debian 12, Asterisk 20.15.2 | 10.40.30.11, shares 10.40.30.10 | 30 | Rack | OK | 2025-08-14 | Normally live. Voicemail here, finished recordings go to NAS1. |
| LPX-004 | pbx2 | Phone system standby | Debian 12, Asterisk 20.15.2 | 10.40.30.12, shares 10.40.30.10 | 30 | Rack | OK | 2025-08-14 | Takes over by itself. Last swapped over for patching 8 Mar 2026, about 9 seconds. |
| LPX-005 | MSGDESK | CallScribe 8.4, messages and patient details | Windows Server 2019 | 10.40.30.20 | 30 | Rack | OK | 2025-08-14 | Harbor Point supports it. |
| LPX-006 | PAGEGW | Paging gateway | Windows Embedded Standard 7 | 10.40.30.25 | 30 | Rack | EOL | 2025-08-14 | Page text has patient first name and callback number. Serial modem to ATA1 port 2. RDP from JUMP1 for service. About 31 doctors still on pagers. |
| LPX-007 | NAS1 | Recordings, office share, backups | DSM 7.2 | 10.40.30.30 | 30 | Rack | OK | 2025-08-14 | Recordings and office share are separate shares. Console is HTTPS 5001. |
| LPX-008 | LOG1 | Syslog, metrics, switch config backup, update proxy | Debian 12 | 10.40.30.40 | 30 | Rack | OK | 2025-08-14 | Scrapes 9100 on edge1 and both PBXs. SNMP polls sw-core1 and UPS1, SNMPv3 is supported. Syslog 514, traps 162. Config backup can use SSH or telnet. Squid on 3128 for everything that is not a user PC. Disk has room for a year. |
| LPX-009 | JUMP1 | Admin workstation | Windows 11 Pro 24H2 | 10.40.99.10 | 99 | Rack room desk | OK | 2025-12-02 | RDP sign-in is behind MFA. Zachary and telecom come in here from the VPN. |
| LPX-010 | AP-1 | Wi-Fi, office and guest | UniFi U6 Pro | 10.40.99.20 | 99 | Ceiling, reception | OK | 2025-08-14 | Managed from JUMP1. |
| LPX-011 | UPS1 | Battery | Network card v7.1.2 | 10.40.60.10 | 60 | Rack | OK | 2025-08-14 |   |
| LPX-012 | FIREPANEL | Fire alarm communicator | Panel firmware 4.2 | 10.40.60.20 | 60 | Riser closet | OK | 2025-08-14 | Landlord and fire marshal require it. Reports to the central station at 198.51.100.210 UDP 3061, second receiver 198.51.100.226 same port if the first is down. Central station calls the fire department if it loses both for 5 minutes. |
| LPX-013 | DOORCTL | Front and back doors | Controller fw 3.10 | 10.40.60.30 | 60 | Riser closet | OK | 2025-08-14 | Badge list syncs from vendor cloud, 198.51.100.180 TCP 8883. Doors keep working a week without it. Local web page on 443. |
| LPX-014 | NVR1 | Cameras, 6 channels | Recorder fw V4.61 | 10.40.60.40 | 60 | Rack | OK | 2025-08-14 | Office manager PC views it on 443. Phone app was tried in 2024, nobody uses it. |
| LPX-015 | ATA1 | Fax (2901) and paging modem (2902) | HT802 | 10.40.10.240 static | 10 | Rack | OK | 2025-08-14 |   |
| LPX-016 | COPIER | Copier, scan to email |   | 10.40.40.250 static | 40 | Office hall | OK | 2025-08-14 | Scans go through the mail relay. |
| LPX-017 | LBL-PRN | Label printer |   | 10.40.20.250 | 20 | Agent floor | OK | 2025-08-14 | Agents print direct. |
| LPX-018 | AG-01 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 1 | OK | 2025-08-14 |   |
| LPX-019 | AG-02 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 2 | OK | 2025-08-14 |   |
| LPX-020 | AG-03 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 3 | OK | 2025-08-14 |   |
| LPX-021 | AG-04 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 4 | OK | 2025-08-14 |   |
| LPX-022 | AG-05 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 5 | OK | 2025-08-14 |   |
| LPX-023 | AG-06 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 6 | OK | 2025-08-14 |   |
| LPX-024 | AG-07 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 7 | OK | 2025-08-14 |   |
| LPX-025 | AG-08 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 8 | OK | 2025-08-14 |   |
| LPX-026 | AG-09 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 9 | OK | 2025-08-14 |   |
| LPX-027 | AG-10 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 10 | OK | 2025-08-14 |   |
| LPX-028 | AG-11 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 11 | OK | 2025-08-14 |   |
| LPX-029 | AG-12 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 12 | OK | 2025-08-14 |   |
| LPX-030 | AG-13 | Agent PC | Windows 11 Pro 24H2 | DHCP | 20 | Agent position 13 | OK | 2025-08-14 |   |
| LPX-031 | AG-14 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 14 | OK | 2025-08-14 | Will not take Windows 11, CPU too old. |
| LPX-032 | AG-15 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 15 | OK | 2025-08-14 |   |
| LPX-033 | AG-16 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 16 | OK | 2025-08-14 | Will not take Windows 11, CPU too old. |
| LPX-034 | AG-17 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 17 | OK | 2025-08-14 |   |
| LPX-035 | AG-18 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 18 | OK | 2025-08-14 | Will not take Windows 11, CPU too old. |
| LPX-036 | AG-19 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 19 | OK | 2025-08-14 |   |
| LPX-037 | AG-20 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 20 | OK | 2025-08-14 | Will not take Windows 11, CPU too old. |
| LPX-038 | AG-21 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 21 | OK | 2025-08-14 | Storm seat. |
| LPX-039 | AG-22 | Agent PC | Windows 10 Pro 22H2 | DHCP | 20 | Agent position 22 | OK | 2025-08-14 | Storm seat. Will not take Windows 11, CPU too old. |
| LPX-040 | TR-1 | Training laptop | Windows 11 Pro 24H2 | DHCP | 20 | Training room, small desk switch | OK | 2025-08-14 |   |
| LPX-041 | TR-2 | Training laptop | Windows 11 Pro 24H2 | DHCP | 20 | Training room, small desk switch | OK | 2025-08-14 |   |
| LPX-042 | TR-3 | Training laptop | Windows 11 Pro 24H2 | DHCP | 20 | Training room, small desk switch | OK | 2025-08-14 |   |
| LPX-043 | TR-4 | Training laptop | Windows 11 Pro 24H2 | DHCP | 20 | Training room, small desk switch | OK | 2025-08-14 |   |
| LPX-044 | TR-5 | Training laptop | Windows 11 Pro 24H2 | DHCP | 20 | Training room, small desk switch | OK | 2025-08-14 |   |
| LPX-045 | OF-01 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 1 | OK | 2025-08-14 |   |
| LPX-046 | OF-02 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 2 | OK | 2025-08-14 |   |
| LPX-047 | OF-03 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 3 | OK | 2025-08-14 |   |
| LPX-048 | OF-04 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 4 | OK | 2025-08-14 |   |
| LPX-049 | OF-05 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 5 | OK | 2025-08-14 |   |
| LPX-050 | OF-06 | Office PC | Windows 11 Pro 24H2 | DHCP | 40 | Office 6 | OK | 2025-08-14 |   |
| LPX-051 | OF-LT1 | Office laptop | Windows 11 Pro 24H2 | DHCP | 40 | Wi-Fi | OK | 2025-08-14 |   |
| LPX-052 | OF-LT2 | Office laptop | Windows 11 Pro 24H2 | DHCP | 40 | Wi-Fi | OK | 2025-08-14 |   |
| LPX-053 | OF-LT3 | Office laptop | Windows 11 Pro 24H2 | DHCP | 40 | Wi-Fi | OK | 2025-08-14 |   |
| LPX-054 | Phones | 29 desk and wall phones | Yealink T54W | DHCP | 10 | Everywhere | OK | 2025-08-14 | Extensions 2001-2003, 2101-2122, 2204-2206, 2290. Phones for positions 21 and 22 are in the cupboard until needed. |
| LPX-055 | Remote agents | 12 laptops with softphones, LPX owned | Windows 11 Pro 24H2 | 10.40.80.101-112 | VPN | Home | OK | 2025-08-14 | Same work as the floor. |

**Sheet: Segments**

| VLAN | Name | Subnet | Who is on it |
|---|---|---|---|
| 10 | VOICE | 10.40.10.0/24 | Desk phones, ATA |
| 20 | AGENTS | 10.40.20.0/24 | Agent PCs, training room |
| 30 | SERVERS | 10.40.30.0/24 | PBX pair, MSGDESK, PAGEGW, NAS1, LOG1. All static. |
| 40 | OFFICE | 10.40.40.0/24 | Office PCs, copier, office Wi-Fi |
| 60 | BUILDING | 10.40.60.0/24 | Fire, doors, cameras, UPS |
| 70 | GUEST | 10.40.70.0/24 | Guest Wi-Fi, internet only is the intent |
| 99 | MGMT | 10.40.99.0/24 | Switch, AP, JUMP1 |
| VPN | wg0 | 10.40.80.0/24 | .5 Zachary, .6 telecom, .101-.112 remote agents |

**Sheet: Recurring jobs**

| Job | When | From | To | Port | Notes |
|---|---|---|---|---|---|
| Offsite backup | Nightly 01:30, 80 to 110 min | NAS1 | Vaultline, 203.0.113.80 | TCP 22 | Picks up where it left off if cut |
| Recordings archive | 1st of the month, 04:00 | NAS1 | Vaultline archive, 203.0.113.88 | TCP 443 | Clients are promised 7 years |
| Switch config backup | Nightly 02:15 | LOG1 | sw-core1 | telnet |   |
| OS updates | Nightly 04:00 check, installed by hand | Servers, JUMP1 | LOG1 | TCP 3128 | LOG1 is the only one that goes out |
| 911 address check (933) | First Monday, 10:30 | Ext 2101 | Carrier |   | Reads back Gilbert Ave address |
| Paging standby and modem test | First Monday of Mar, Jun, Sep, Dec | PAGEGW | Paging carrier |   | Unplug primary, send a page, then both |
| WAN changeover test | Second Sunday of Feb and Aug | edge1 |   |   | Last one 8 Feb 2026, good |
| PBX changeover | With patching, about every 2 months | pbx1 / pbx2 |   |   |   |

**Sheet: Change rules**

| Rule | Detail |
|---|---|
| Sunday window | 02:00 to 04:00. Anything that could drop a call, a page or a screen goes here and nowhere else. Duane Green runs the floor overnight and has to say go. |
| Weekday slot | Tuesday, Wednesday and Thursday 03:00 to 05:00, for work that drops nothing. |
| Cover | If our trunk stops answering the carrier, calls roll to Gem City Call Service in Dayton. They can carry us for up to 60 minutes at that hour. They want notice by noon the Thursday before. |
| Loading | From JUMP1 only, two people on the line. |
| Storm seats | Positions 21 and 22 are dark until a storm or flu surge. They must work when someone sits down. |
| Contractors | Bryant Telecom Services (Jerry Bryant) finished with us 31 January 2026. No open work. |

## MCVHS\_Exhibit\_C\_security\_requirements.pdf

[Open the file](inputs/MCVHS_Exhibit_C_security_requirements.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MCV-BAA-2291 Amendment 3, Exhibit C
Page 1
Exhibit C: Information Security Requirements
To the Business Associate and Services Agreement between Mill Creek Valley Health System (“MCVHS”)
and Losantiville Physicians Exchange, Inc. (“Supplier”). Agreement no. MCV-BAA-2291, amendment 3.
Effective May 1, 2026.
1. What this covers
1.1  This exhibit applies to every system that creates, receives, stores or carries MCVHS information for the
Supplier. Calls, voicemail, recordings, pages, text messages and on-call schedules are all MCVHS
information. A system on the same network segment as one of these is also covered.
1.2  If a requirement can’t be met by the effective date, section 8 applies. Silence is treated as a statement
that the requirement is met.
2. Network boundary and segments
2.1  Traffic between the internet and the Supplier’s network, and between the Supplier’s own segments, is
denied unless a rule allows it. This applies in both directions.
2.2  Each rule that allows traffic names the source, destination, protocol and port. A rule may use “any
internet address” as a destination only for web browsing (TCP 80 and 443) from user and guest segments,
for the Supplier’s update server, and for the router’s own DNS and time.
2.3  A service open to the internet accepts traffic from named addresses only. A VPN listener is the one
exception.
2.4  The rules are the same on every internet connection the Supplier has, including standby connections.
2.5  Denied traffic is logged to a separate system and the log is kept for 90 days.
3. Administration and remote access
3.1  Routers, switches, servers and telephone systems accept administration only from the Supplier’s
management segment or from a named management host. Administration that starts outside the building
passes multi-factor authentication first.
3.2  Remote-control software that can be reached without someone at the Supplier allowing the session is
not permitted on a covered system.
3.3  Telnet, unencrypted web administration and SNMP versions 1 and 2c are turned off.
3.4  Access belonging to people who no longer work for the Supplier is removed within one business day.
4. Systems
4.1  Operating systems and software on covered systems, including workstations used to view MCVHS
information, are versions for which the manufacturer is still issuing security updates to the Supplier.
4.2  A covered system that doesn’t meet 4.1 may stay in service only with an approved exception, and only
if it is technically restricted to exchanging traffic with the systems it needs. The restriction has to hold
against other systems on the same segment.
4.3  Telephone servers run a host firewall that denies by default.

--- page 2 of 2 ---
MCV-BAA-2291 Amendment 3, Exhibit C
Page 2
5. Local network
5.1  DHCP snooping and dynamic ARP inspection are in force on every segment that carries voice, user
workstations or servers. Only the port leading to the router and DHCP server may be trusted.
5.2  Each access port accepts no more devices than the Supplier expects to find on it. Ports with no use are
shut.
6. Voice
6.1  Calls to places outside the United States, its territories and Canada are blocked on all systems that can
place a call. Single numbers may be allowed where the Supplier has a current business reason on file. Each
has an end date. Premium-rate numbers are blocked.
6.2  A caller from outside can’t reach an outside line, except through a function the Supplier has
documented, that identifies the caller, and that is limited to the United States, its territories and Canada.
6.3  Call signaling and audio are encrypted where they cross a public network.
7. Incidents
7.1  The Supplier tells MCVHS Third-Party Risk about suspected unauthorized access to a covered system
within 48 hours of finding it, whether or not it has been confirmed. Relevant logs and system images are
kept.
8. Exceptions and sign-off
8.1  Exception requests for the May 1 effective date reach MCVHS Third-Party Risk by noon on Friday,
April 24, 2026. Each states the requirement number, the system, the reason, what is in place meanwhile, the
person responsible and an end date. No end date may be later than 180 days after the effective date.
8.2  An officer of the Supplier signs the compliance statement by May 1, 2026. The statement lists approved
exceptions. An inaccurate statement is a material breach.
Contact and connection details
Item
Detail
Third-Party Risk
Earl Arnold, earnold@mcvhs.org
On-call schedule files
MCVHS sends by SFTP to TCP 2022 at the Supplier’s internet addresses, both of
which MCVHS holds. Sent from 203.0.113.130. If our main data center is down they
come from 203.0.113.194.
MCVHS practices served
19 at signing
```

## ORFV\_SIP\_trunk\_guide\_rev7.2.pdf

[Open the file](inputs/ORFV_SIP_trunk_guide_rev7.2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Ohio River Fiber & Voice, SIP Trunk Connection Guide, rev 7.2
Page 1
SIP Trunk Connection Guide
Ohio River Fiber & Voice. Standard SIP platform. Revision 7.2, January 2026.
1. Your trunk
Item
Value
Trunk ID
OR-513-20817
Customer
Losantiville Physicians Exchange, Inc.
Concurrent calls
46
Customer addresses on file
203.0.113.10 and 198.51.100.34
Sign-in
By IP address. No registration, no password. We accept calls from either
address on file.
Number range
513-555-0100 to 0177 (part), 859-555-0100 to 0129 (part), 859-555-0153,
937-555-0140 to 0149
If your trunk stops answering
Calls go to your overflow number, held by Gem City Call Service
2. Signaling
Site
Address
Protocol
Cincinnati SBC
192.0.2.10
UDP 5060
Columbus SBC
192.0.2.74
UDP 5060
Calls to you normally come from Cincinnati. During maintenance or congestion they come from Columbus
with no notice. You may send calls to either. Each SBC sends you an OPTIONS ping every 30 seconds.
After three missed replies to both SBCs we mark the trunk down and use your overflow number. When
replies resume, the trunk comes back after two good pings.
3. Audio
Media site
Address range
Our UDP ports
Cincinnati
192.0.2.32/27
20000 to 45000
Columbus
192.0.2.96/27
20000 to 45000
Audio doesn’t come from the SBC addresses. Either media site can carry a call whichever SBC set it up.
We send audio to the address and port in your SDP, and we may start sending before we have received
anything from you. The source address can change during a call when we move it between media
servers. G.711 µ-law only. DTMF is RFC 4733 payload 101. T.38 is not offered, so fax runs as G.711.
4. Number format
Call type
Send us
10-digit numbers with an area code
1 + 10 digits
Numbers that start 011
011 + country code + number
Short codes
211, 311, 411, 511, 711, 811, 911, 933, 988, as dialed

--- page 2 of 2 ---
Ohio River Fiber & Voice, SIP Trunk Connection Guide, rev 7.2
Page 2
Call type
Send us
To you
10 digits in the Request-URI
Calls with a leading + or a leading 9 are rejected with a 404.
5. 911
911 is routed on the calling number you send. The address on file for 513-555-0100 is your Gilbert
Avenue suite, second floor. Dial 933 to hear the address read back. 933 does not reach a dispatcher.
6. Security and fraud
Traffic on the Standard platform is plain SIP over UDP and plain RTP. TLS and SRTP are available on
Voice Edge 2. The Standard platform and Voice Edge 2 are separate, so moving is an order and not a
setting.
We pass all calls from your addresses as valid and billable. We don’t screen destinations unless you ask.
Daily spend limits and destination blocks are free on request from an authorized contact.
7. NAT and firewalls
If your phone system is behind NAT, put the public address in SIP headers and SDP at your side. Turn off
SIP ALG or SIP inspection on any router in the path. It rewrites headers our SBCs depend on.
8. Help
NOC, 24 hours: 513-555-0199. Planned work on your side: tell the NOC the trunk ID and the start time,
and we will hold alarms. A test call can be placed to the NOC’s echo line, 513-555-0198.
```

## ORFV\_media\_range\_notice.eml

[Open the file](inputs/ORFV_media_range_notice.eml) · email, 1 KB

```
From: George King <gking@orfv.net>
To: Zachary Cox <zcox@losantivilleexchange.com>
Date: Tue, 14 Apr 2026 10:05:00 -0400
Subject: ORFV SIP trunk OR-513-20817, new media range and your encryption question

Zachary,

Two things on trunk OR-513-20817.

1. We are adding a third media site (Indianapolis). From Tuesday April 28 your calls can have audio from 192.0.2.160/27 as well as the Cincinnati and Columbus ranges in the guide. Signaling does not change. No ports change. We don't send a second notice, so please get it in before then.

2. You asked about TLS and SRTP. The trunk you are on can't do it. It is available on our Voice Edge 2 platform and I can move you, no charge, same numbers. The interval is 25 business days from a signed order, and you would need a certificate on your side and one test night with us. I have put a quote form in the portal for you. I can't shorten that interval, I did ask.

Also, you have no international block (011 and the offshore 1+ area codes) and no daily spend limit on our side. Both are free and take one business day, I only need an email from an authorized contact (Yolanda or Gerald on your account). The block is all or nothing for the trunk, we can't let single numbers through.

George King
Voice Engineering, Ohio River Fiber & Voice
NOC 24x7 513-555-0199
```

## cdr\_outbound\_2026-03.csv

[Open the file](inputs/cdr_outbound_2026-03.csv) · CSV table, 471 KB

| start | src | entry\_context | channel | dialed | sent\_to\_carrier | duration | billsec | disposition | accountcode |
|---|---|---|---|---|---|---|---|---|---|
| 2026-03-01 00:33:48 | 2110 | agents | PJSIP/2110-00009c40 | 17405550113 | 17405550113 | 142 | 133 | ANSWERED |   |
| 2026-03-01 01:10:29 | CallScribe | patch-out | PJSIP/orfv-a-00009c42 | 18125550197 | 18125550197 | 7 | 0 | FAILED |   |
| 2026-03-01 02:12:14 | CallScribe | patch-out | PJSIP/orfv-a-00009c44 | 15135550192 | 15135550192 | 189 | 180 | ANSWERED |   |
| 2026-03-01 02:20:46 | CallScribe | patch-out | PJSIP/orfv-a-00009c47 | 15135550180 | 15135550180 | 90 | 67 | ANSWERED |   |
| 2026-03-01 02:31:01 | CallScribe | patch-out | PJSIP/orfv-a-00009c49 | 17405550130 | 17405550130 | 42 | 0 | NO ANSWER |   |
| 2026-03-01 02:39:06 | 2113 | agents | PJSIP/2113-00009c4b | 915135550155 | 15135550155 | 27 | 15 | ANSWERED |   |
| 2026-03-01 03:13:54 | CallScribe | patch-out | PJSIP/orfv-a-00009c4e | 17655550161 | 17655550161 | 71 | 45 | ANSWERED |   |
| 2026-03-01 03:35:40 | CallScribe | patch-out | PJSIP/orfv-a-00009c50 | 18125550174 | 18125550174 | 308 | 291 | ANSWERED |   |
| 2026-03-01 03:46:13 | 2113 | agents | PJSIP/2113-00009c52 | 17405550161 | 17405550161 | 58 | 46 | ANSWERED |   |
| 2026-03-01 04:15:33 | 2109 | agents | PJSIP/2109-00009c55 | 2835550130 | 12835550130 | 134 | 127 | ANSWERED |   |
| 2026-03-01 04:27:00 | 2106 | agents | PJSIP/2106-00009c57 | 7655550101 | 17655550101 | 47 | 0 | NO ANSWER |   |
| 2026-03-01 04:28:10 | 2101 | agents | PJSIP/2101-00009c59 | 5135550154 | 15135550154 | 21 | 14 | ANSWERED |   |
| 2026-03-01 04:44:36 | 2112 | agents | PJSIP/2112-00009c5c | 7655550125 | 17655550125 | 205 | 197 | ANSWERED |   |
| 2026-03-01 04:45:22 | CallScribe | patch-out | PJSIP/orfv-a-00009c5e | 12835550150 | 12835550150 | 31 | 12 | ANSWERED |   |
| 2026-03-01 05:27:16 | CallScribe | patch-out | PJSIP/orfv-a-00009c60 | 15135550147 | 15135550147 | 56 | 37 | ANSWERED |   |
| 2026-03-01 05:32:58 | 2161 | agents | PJSIP/2161-00009c63 | 915135550158 | 15135550158 | 162 | 152 | ANSWERED |   |
| 2026-03-01 05:42:20 | 2117 | agents | PJSIP/2117-00009c65 | 6145550168 | 16145550168 | 33 | 25 | ANSWERED |   |
| 2026-03-01 06:02:41 | CallScribe | patch-out | PJSIP/orfv-a-00009c67 | 18595550175 | 18595550175 | 50 | 0 | NO ANSWER |   |
| 2026-03-01 06:41:40 | 2108 | agents | PJSIP/2108-00009c6a | 5135550185 | 15135550185 | 179 | 153 | ANSWERED |   |
| 2026-03-01 07:15:20 | 2151 | agents | PJSIP/2151-00009c6c | 17655550175 | 17655550175 | 57 | 0 | NO ANSWER |   |
| 2026-03-01 08:00:01 | CallScribe | patch-out | PJSIP/orfv-a-00009c6e | 17405550108 | 17405550108 | 51 | 0 | NO ANSWER |   |
| 2026-03-01 08:31:18 | 2106 | agents | PJSIP/2106-00009c71 | 3175550139 | 13175550139 | 30 | 19 | ANSWERED |   |
| 2026-03-01 08:43:11 | 2156 | agents | PJSIP/2156-00009c73 | 9375550158 | 19375550158 | 33 | 27 | ANSWERED |   |
| 2026-03-01 08:50:44 | 2835550106 | passthrough | Local/18125550129@outbound-all-00009c75 | 18125550129 | 18125550129 | 102 | 92 | ANSWERED |   |
| 2026-03-01 09:03:05 | CallScribe | patch-out | PJSIP/orfv-a-00009c78 | 12835550147 | 12835550147 | 51 | 44 | ANSWERED |   |
| 2026-03-01 09:27:44 | 2102 | agents | PJSIP/2102-00009c7a | 8125550180 | 18125550180 | 214 | 204 | ANSWERED |   |
| 2026-03-01 09:28:11 | 2152 | agents | PJSIP/2152-00009c7c | 7655550161 | 17655550161 | 4 | 0 | BUSY |   |
| 2026-03-01 09:35:40 | 8125550197 | passthrough | Local/15135550168@outbound-all-00009c7f | 15135550168 | 15135550168 | 71 | 53 | ANSWERED |   |
| 2026-03-01 09:38:53 | 2101 | agents | PJSIP/2101-00009c81 | 8595550176 | 18595550176 | 260 | 238 | ANSWERED |   |
| 2026-03-01 09:52:52 | 2152 | agents | PJSIP/2152-00009c83 | 8125550179 | 18125550179 | 50 | 33 | ANSWERED |   |
| 2026-03-01 09:54:22 | CallScribe | patch-out | PJSIP/orfv-a-00009c86 | 15135550165 | 15135550165 | 46 | 37 | ANSWERED |   |
| 2026-03-01 09:55:44 | 2901 | ata | PJSIP/2901-00009c88 | 8595550130 | 18595550130 | 91 | 84 | ANSWERED |   |
| 2026-03-01 10:00:34 | CallScribe | patch-out | PJSIP/orfv-a-00009c8a | 12835550164 | 12835550164 | 386 | 374 | ANSWERED |   |
| 2026-03-01 10:12:30 | 2112 | agents | PJSIP/2112-00009c8d | 18595550134 | 18595550134 | 93 | 78 | ANSWERED |   |
| 2026-03-01 10:20:27 | 2155 | agents | PJSIP/2155-00009c8f | 5025550113 | 15025550113 | 59 | 0 | NO ANSWER |   |
| 2026-03-01 10:23:12 | 2105 | agents | PJSIP/2105-00009c91 | 8595550162 | 18595550162 | 4 | 0 | BUSY |   |
| 2026-03-01 10:27:59 | CallScribe | patch-out | PJSIP/orfv-a-00009c94 | 15025550129 | 15025550129 | 71 | 60 | ANSWERED |   |
| 2026-03-01 10:42:28 | 2113 | agents | PJSIP/2113-00009c96 | 16145550164 | 16145550164 | 78 | 66 | ANSWERED |   |
| 2026-03-01 10:58:29 | 2835550199 | passthrough | Local/18595550117@outbound-all-00009c98 | 18595550117 | 18595550117 | 27 | 11 | ANSWERED |   |
| 2026-03-01 11:51:30 | CallScribe | patch-out | PJSIP/orfv-a-00009c9b | 17405550120 | 17405550120 | 264 | 248 | ANSWERED |   |
| 2026-03-01 12:17:03 | 2160 | agents | PJSIP/2160-00009c9d | 915135550192 | 15135550192 | 102 | 87 | ANSWERED |   |
| 2026-03-01 12:24:58 | 2101 | agents | PJSIP/2101-00009c9f | 8125550174 | 18125550174 | 449 | 435 | ANSWERED |   |
| 2026-03-01 12:52:30 | 2155 | agents | PJSIP/2155-00009ca2 | 2835550145 | 12835550145 | 41 | 0 | NO ANSWER |   |
| 2026-03-01 13:14:41 | anonymous | callback-line | PJSIP/orfv-a-00009ca4 | 5135550157 | 15135550157 | 175 | 153 | ANSWERED | CB-047 |
| 2026-03-01 13:18:08 | 5135550173 | callback-line | PJSIP/orfv-a-00009ca6 | 5135550144 | 15135550144 | 74 | 57 | ANSWERED | CB-002 |
| 2026-03-01 13:25:06 | CallScribe | patch-out | PJSIP/orfv-a-00009ca9 | 16065550101 | 16065550101 | 185 | 167 | ANSWERED |   |
| 2026-03-01 13:34:24 | 2118 | agents | PJSIP/2118-00009cab | 19375550191 | 19375550191 | 129 | 112 | ANSWERED |   |
| 2026-03-01 13:46:26 | 2151 | agents | PJSIP/2151-00009cad | 9375550151 | 19375550151 | 34 | 15 | ANSWERED |   |
| 2026-03-01 13:51:11 | 2157 | agents | PJSIP/2157-00009cb0 | 5135550154 | 15135550154 | 135 | 109 | ANSWERED |   |
| 2026-03-01 13:51:21 | 2112 | agents | PJSIP/2112-00009cb2 | 9375550128 | 19375550128 | 115 | 96 | ANSWERED |   |
| 2026-03-01 13:56:42 | 8595550189 | callback-line | PJSIP/orfv-a-00009cb4 | 9375550151 | 19375550151 | 40 | 0 | NO ANSWER | CB-037 |
| 2026-03-01 14:07:34 | 6145550179 | callback-line | PJSIP/orfv-a-00009cb7 | 2835550186 | 12835550186 | 76 | 70 | ANSWERED | CB-029 |
| 2026-03-01 14:17:09 | 5135550186 | callback-line | PJSIP/orfv-a-00009cb9 | 3175550189 | 13175550189 | 111 | 101 | ANSWERED | CB-057 |
| 2026-03-01 14:39:14 | CallScribe | patch-out | PJSIP/orfv-a-00009cbb | 19375550122 | 19375550122 | 42 | 0 | NO ANSWER |   |
| 2026-03-01 14:40:25 | 2114 | agents | PJSIP/2114-00009cbe | 8125550102 | 18125550102 | 100 | 88 | ANSWERED |   |
| 2026-03-01 14:49:26 | 2160 | agents | PJSIP/2160-00009cc0 | 8125550132 | 18125550132 | 40 | 0 | NO ANSWER |   |
| 2026-03-01 14:58:26 | 2120 | agents | PJSIP/2120-00009cc2 | 7405550146 | 17405550146 | 201 | 187 | ANSWERED |   |
| 2026-03-01 15:02:23 | 2157 | agents | PJSIP/2157-00009cc5 | 8125550184 | 18125550184 | 150 | 126 | ANSWERED |   |
| 2026-03-01 15:08:42 | 2120 | agents | PJSIP/2120-00009cc7 | 914165550133 | 14165550133 | 42 | 0 | NO ANSWER |   |

… (4,661 more rows in the original file)

## edge1\_collect\_2026-04-17.txt

[Open the file](inputs/edge1_collect_2026-04-17.txt) · text, 20 KB

```
# edge1 collect, Fri Apr 17 2026 14:05 EDT, Z. Cox. Private keys and passwords taken out.

zcox@edge1:~$ cat /etc/debian_version; uname -r; nft --version
12.10
6.1.0-33-amd64
nftables v1.0.6 (Lester Gooch #5)

zcox@edge1:~$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
eno1             UP             203.0.113.10/29 2001:db8:5140::2/64 fe80::a236:9fff:fe1c:7a40/64
eno2             UP             198.51.100.34/30 fe80::a236:9fff:fe1c:7a41/64
eno3             UP             fe80::a236:9fff:fe1c:7a42/64
vl10@eno3        UP             10.40.10.1/24 fe80::a236:9fff:fe1c:7a42/64
vl20@eno3        UP             10.40.20.1/24 2001:db8:5140:120::1/64 fe80::a236:9fff:fe1c:7a42/64
vl30@eno3        UP             10.40.30.1/24 2001:db8:5140:130::1/64 fe80::a236:9fff:fe1c:7a42/64
vl40@eno3        UP             10.40.40.1/24 2001:db8:5140:140::1/64 fe80::a236:9fff:fe1c:7a42/64
vl60@eno3        UP             10.40.60.1/24 fe80::a236:9fff:fe1c:7a42/64
vl70@eno3        UP             10.40.70.1/24 fe80::a236:9fff:fe1c:7a42/64
vl99@eno3        UP             10.40.99.1/24 fe80::a236:9fff:fe1c:7a42/64
wg0              UNKNOWN        10.40.80.1/24

zcox@edge1:~$ ip route; ip rule
default via 203.0.113.9 dev eno1
198.51.100.32/30 dev eno2 proto kernel scope link src 198.51.100.34
203.0.113.8/29 dev eno1 proto kernel scope link src 203.0.113.10
10.40.10.0/24 dev vl10 proto kernel scope link src 10.40.10.1
10.40.20.0/24 dev vl20 proto kernel scope link src 10.40.20.1
10.40.30.0/24 dev vl30 proto kernel scope link src 10.40.30.1
10.40.40.0/24 dev vl40 proto kernel scope link src 10.40.40.1
10.40.60.0/24 dev vl60 proto kernel scope link src 10.40.60.1
10.40.70.0/24 dev vl70 proto kernel scope link src 10.40.70.1
10.40.99.0/24 dev vl99 proto kernel scope link src 10.40.99.1
10.40.80.0/24 dev wg0 proto kernel scope link src 10.40.80.1
0:      from all lookup local
100:    from 203.0.113.10 lookup wan1
101:    from 198.51.100.34 lookup wan2
200:    from all fwmark 0x2 lookup wan2
32766:  from all lookup main
32767:  from all lookup default

zcox@edge1:~$ grep -v "^#" /etc/sysctl.d/90-edge.conf
net.ipv4.ip_forward=1
net.ipv6.conf.all.forwarding=1
net.ipv4.conf.all.rp_filter=2
net.netfilter.nf_conntrack_max=262144

zcox@edge1:~$ nft list ruleset
table ip filter {
	chain input {
		type filter hook input priority filter; policy accept;
		iifname "vl70" ip daddr 10.40.0.0/16 tcp dport 22 drop
	}

	chain forward {
		type filter hook forward priority filter; policy accept;
		iifname "vl70" oifname "vl20" drop
		iifname "vl70" oifname "vl40" drop
		iifname "vl60" oifname "vl20" drop
	}

	chain output {
		type filter hook output priority filter; policy accept;
	}
}
table ip mangle {
	chain prerouting {
		type filter hook prerouting priority mangle; policy accept;
		iifname "eno2" ct state new ct mark set 0x00000002
		iifname "vl*" ct mark 0x00000002 meta mark set 0x00000002
	}

	chain output {
		type route hook output priority mangle; policy accept;
		ct mark 0x00000002 meta mark set 0x00000002
	}
}
table ip nat {
	chain prerouting {
		type nat hook prerouting priority dstnat; policy accept;
		iifname { "eno1", "eno2" } udp dport 5060 dnat to 10.40.30.10
		iifname { "eno1", "eno2" } udp dport 10000-20000 dnat to 10.40.30.10
		iifname { "eno1", "eno2" } tcp dport 2022 dnat to 10.40.30.20:22
		iifname "eno1" tcp dport 2222 dnat to 10.40.30.11:22
	}

	chain postrouting {
		type nat hook postrouting priority srcnat; policy accept;
		oifname { "eno1", "eno2" } masquerade
	}
}

zcox@edge1:~$ cat /etc/dnsmasq.d/lan.conf
interface=vl10,vl20,vl30,vl40,vl60,vl70,vl99,wg0
bind-dynamic
no-resolv
server=9.9.9.9
server=149.112.112.112
dhcp-authoritative
dhcp-range=set:voice,10.40.10.50,10.40.10.199,255.255.255.0,96h
dhcp-range=set:agents,10.40.20.100,10.40.20.199,255.255.255.0,24h
dhcp-range=set:office,10.40.40.100,10.40.40.199,255.255.255.0,24h
dhcp-range=set:guest,10.40.70.20,10.40.70.200,255.255.255.0,2h
dhcp-option=tag:voice,option:ntp-server,10.40.10.1
dhcp-option=tag:voice,66,https://10.40.30.10/prov
log-dhcp

zcox@edge1:~$ cat /etc/radvd.conf
interface vl20 { AdvSendAdvert on; prefix 2001:db8:5140:120::/64 { AdvOnLink on; AdvAutonomous on; }; };
interface vl30 { AdvSendAdvert on; prefix 2001:db8:5140:130::/64 { AdvOnLink on; AdvAutonomous on; }; };
interface vl40 { AdvSendAdvert on; prefix 2001:db8:5140:140::/64 { AdvOnLink on; AdvAutonomous on; }; };

zcox@edge1:~$ cat /var/lib/misc/dnsmasq.leases
1776768241 80:5e:c0:5e:9b:ce 10.40.10.80 SIP-T54W 01:80:5e:c0:5e:9b:ce
1776504884 8c:ec:4b:7c:fe:a5 10.40.40.124 OF-LT1 01:8c:ec:4b:7c:fe:a5
1776783985 80:5e:c0:31:8f:40 10.40.10.60 SIP-T54W 01:80:5e:c0:31:8f:40
1776630011 80:5e:c0:c8:ee:20 10.40.10.98 SIP-T54W 01:80:5e:c0:c8:ee:20
1776640144 80:5e:c0:03:07:0b 10.40.10.71 SIP-T54W 01:80:5e:c0:03:07:0b
1776679884 80:5e:c0:22:cb:38 10.40.10.97 SIP-T54W 01:80:5e:c0:22:cb:38
1776658986 80:5e:c0:d6:ef:cf 10.40.10.109 SIP-T54W 01:80:5e:c0:d6:ef:cf
1776636096 80:5e:c0:5e:34:5c 10.40.10.100 SIP-T54W 01:80:5e:c0:5e:34:5c
1776521650 8c:ec:4b:c4:b2:7c 10.40.20.161 AG-01 01:8c:ec:4b:c4:b2:7c
1776498336 8c:ec:4b:24:e3:f7 10.40.40.116 OF-02 01:8c:ec:4b:24:e3:f7
1776500806 8c:ec:4b:0a:c2:f7 10.40.20.153 AG-19 01:8c:ec:4b:0a:c2:f7
1776515001 8c:ec:4b:3e:e1:86 10.40.20.140 AG-03 01:8c:ec:4b:3e:e1:86
1776754186 80:5e:c0:20:9d:4f 10.40.10.69 SIP-T54W 01:80:5e:c0:20:9d:4f
1776668210 80:5e:c0:5a:24:11 10.40.10.65 SIP-T54W 01:80:5e:c0:5a:24:11
1776528367 8c:ec:4b:40:87:bb 10.40.20.152 AG-04 01:8c:ec:4b:40:87:bb
1776497719 8c:ec:4b:73:a9:cb 10.40.40.115 OF-LT3 01:8c:ec:4b:73:a9:cb
1776510782 8c:ec:4b:27:65:df 10.40.20.143 AG-10 01:8c:ec:4b:27:65:df
1776749892 80:5e:c0:f4:40:ea 10.40.10.108 SIP-T54W 01:80:5e:c0:f4:40:ea
1776505930 8c:ec:4b:cd:dd:ce 10.40.40.129 OF-04 01:8c:ec:4b:cd:dd:ce
1776499985 8c:ec:4b:b3:cd:70 10.40.40.126 OF-05 01:8c:ec:4b:b3:cd:70
1776761898 80:5e:c0:f9:a6:dc 10.40.10.62 SIP-T54W 01:80:5e:c0:f9:a6:dc
1776747516 80:5e:c0:28:4e:99 10.40.10.73 SIP-T54W 01:80:5e:c0:28:4e:99
1776496484 8c:ec:4b:aa:be:00 10.40.20.121 AG-13 01:8c:ec:4b:aa:be:00
1776518672 8c:ec:4b:6d:4d:56 10.40.20.165 AG-08 01:8c:ec:4b:6d:4d:56
1776524510 8c:ec:4b:e3:08:41 10.40.40.108 OF-03 01:8c:ec:4b:e3:08:41
1776513784 8c:ec:4b:08:25:7a 10.40.20.164 AG-02 01:8c:ec:4b:08:25:7a
1776454158 f0:18:98:b5:81:1a 10.40.70.76 iPhone 01:f0:18:98:b5:81:1a
1776503927 8c:ec:4b:5b:b8:26 10.40.20.111 AG-12 01:8c:ec:4b:5b:b8:26
1776694072 80:5e:c0:3c:e2:71 10.40.10.107 SIP-T54W 01:80:5e:c0:3c:e2:71
1776503244 8c:ec:4b:82:95:bf 10.40.40.127 OF-06 01:8c:ec:4b:82:95:bf
1776522527 8c:ec:4b:bf:05:83 10.40.20.138 AG-18 01:8c:ec:4b:bf:05:83
1776454619 f0:18:98:0d:4e:b9 10.40.70.150 iPad 01:f0:18:98:0d:4e:b9
1776533952 8c:ec:4b:89:2d:2c 10.40.20.142 AG-15 01:8c:ec:4b:89:2d:2c
1776526718 8c:ec:4b:0f:99:ad 10.40.40.109 OF-01 01:8c:ec:4b:0f:99:ad
1776671087 80:5e:c0:74:b7:b3 10.40.10.68 SIP-T54W 01:80:5e:c0:74:b7:b3
1776746219 80:5e:c0:e1:5e:16 10.40.10.52 SIP-T54W 01:80:5e:c0:e1:5e:16
1776512366 8c:ec:4b:c0:95:a7 10.40.20.134 TR-3 01:8c:ec:4b:c0:95:a7
1776454371 f0:18:98:fa:af:32 10.40.70.41 * 01:f0:18:98:fa:af:32
1776709439 80:5e:c0:19:97:20 10.40.10.85 SIP-T54W 01:80:5e:c0:19:97:20
1776775640 80:5e:c0:8c:76:b2 10.40.10.82 SIP-T54W 01:80:5e:c0:8c:76:b2
1776530006 8c:ec:4b:ce:9b:1b 10.40.20.135 AG-09 01:8c:ec:4b:ce:9b:1b
1776531427 8c:ec:4b:d8:27:e1 10.40.20.118 AG-16 01:8c:ec:4b:d8:27:e1
1776638023 80:5e:c0:e9:41:d2 10.40.10.105 SIP-T54W 01:80:5e:c0:e9:41:d2
1776735061 80:5e:c0:c3:38:c3 10.40.10.83 SIP-T54W 01:80:5e:c0:c3:38:c3
1776455340 8c:79:f5:16:f6:fe 10.40.70.22 Galaxy-S23 01:8c:79:f5:16:f6:fe
1776455252 f0:18:98:7b:cf:e6 10.40.70.46 iPhone 01:f0:18:98:7b:cf:e6
1776526719 8c:ec:4b:56:c5:18 10.40.20.136 AG-17 01:8c:ec:4b:56:c5:18
1776505092 8c:ec:4b:77:5f:3b 10.40.40.131 OF-LT2 01:8c:ec:4b:77:5f:3b
1776790054 80:5e:c0:d6:7f:02 10.40.10.54 SIP-T54W 01:80:5e:c0:d6:7f:02
1776511984 8c:ec:4b:21:44:2b 10.40.20.156 TR-1 01:8c:ec:4b:21:44:2b
1776673445 80:5e:c0:88:b6:66 10.40.10.96 SIP-T54W 01:80:5e:c0:88:b6:66
1776529420 8c:ec:4b:24:f6:c0 10.40.20.151 AG-07 01:8c:ec:4b:24:f6:c0
1776515362 8c:ec:4b:98:c5:85 10.40.20.146 TR-4 01:8c:ec:4b:98:c5:85
1776735123 80:5e:c0:cd:a4:1a 10.40.10.63 SIP-T54W 01:80:5e:c0:cd:a4:1a
1776514548 8c:ec:4b:7a:42:0f 10.40.20.162 AG-11 01:8c:ec:4b:7a:42:0f
1776494554 8c:ec:4b:95:63:68 10.40.20.115 AG-14 01:8c:ec:4b:95:63:68
1776525297 8c:ec:4b:e9:9a:8d 10.40.20.133 AG-05 01:8c:ec:4b:e9:9a:8d
1776510229 8c:ec:4b:db:32:06 10.40.20.128 TR-5 01:8c:ec:4b:db:32:06
1776635528 80:5e:c0:99:62:34 10.40.10.66 SIP-T54W 01:80:5e:c0:99:62:34
1776527572 8c:ec:4b:48:ef:dd 10.40.20.145 TR-2 01:8c:ec:4b:48:ef:dd
1776527697 8c:ec:4b:eb:36:42 10.40.20.169 AG-06 01:8c:ec:4b:eb:36:42
1776498408 8c:ec:4b:e1:cc:e1 10.40.20.141 AG-20 01:8c:ec:4b:e1:cc:e1
1776720293 80:5e:c0:3e:90:f1 10.40.10.51 SIP-T54W 01:80:5e:c0:3e:90:f1
1776686959 80:5e:c0:a8:56:e2 10.40.10.58 SIP-T54W 01:80:5e:c0:a8:56:e2
1776788728 80:5e:c0:d3:c4:b6 10.40.10.101 SIP-T54W 01:80:5e:c0:d3:c4:b6

zcox@edge1:~$ ip -4 neigh show
203.0.113.9 dev eno1 lladdr 00:17:10:9a:02:1f REACHABLE
198.51.100.33 dev eno2 lladdr 00:01:5c:6b:c4:46 REACHABLE
10.40.30.10 dev vl30 lladdr 0c:c4:7a:58:45:ac REACHABLE
10.40.10.101 dev vl10 lladdr 80:5e:c0:d3:c4:b6 REACHABLE
10.40.20.152 dev vl20 lladdr 8c:ec:4b:40:87:bb REACHABLE
10.40.99.20 dev vl99 lladdr 78:45:58:7f:a3:27 REACHABLE
10.40.10.52 dev vl10 lladdr 80:5e:c0:e1:5e:16 REACHABLE
10.40.10.100 dev vl10 lladdr 80:5e:c0:5e:34:5c STALE
10.40.60.30 dev vl60 lladdr 00:06:8e:c5:c5:4d STALE
10.40.10.241 dev vl10 lladdr 80:5e:c0:5a:cd:41 REACHABLE
10.40.40.245 dev vl40 lladdr 00:04:a3:37:d1:08 REACHABLE
10.40.40.131 dev vl40 lladdr 8c:ec:4b:77:5f:3b STALE
10.40.20.121 dev vl20 lladdr 8c:ec:4b:aa:be:00 STALE
10.40.20.134 dev vl20 lladdr 8c:ec:4b:c0:95:a7 STALE
10.40.10.63 dev vl10 lladdr 80:5e:c0:cd:a4:1a REACHABLE
10.40.70.46 dev vl70 lladdr f0:18:98:7b:cf:e6 REACHABLE
10.40.10.82 dev vl10 lladdr 80:5e:c0:8c:76:b2 STALE
10.40.20.142 dev vl20 lladdr 8c:ec:4b:89:2d:2c REACHABLE
10.40.20.151 dev vl20 lladdr 8c:ec:4b:24:f6:c0 STALE
10.40.30.20 dev vl30 lladdr 3c:52:82:35:ea:4d REACHABLE
10.40.70.41 dev vl70 lladdr f0:18:98:fa:af:32 REACHABLE
10.40.10.96 dev vl10 lladdr 80:5e:c0:88:b6:66 STALE
10.40.10.54 dev vl10 lladdr 80:5e:c0:d6:7f:02 STALE
10.40.40.124 dev vl40 lladdr 8c:ec:4b:7c:fe:a5 REACHABLE
10.40.10.51 dev vl10 lladdr 80:5e:c0:3e:90:f1 REACHABLE
10.40.20.250 dev vl20 lladdr 00:07:4d:52:ed:29 REACHABLE
10.40.30.11 dev vl30 lladdr 0c:c4:7a:58:45:ac REACHABLE
10.40.20.145 dev vl20 lladdr 8c:ec:4b:48:ef:dd STALE
10.40.30.30 dev vl30 lladdr 00:11:32:01:7e:77 REACHABLE
10.40.10.85 dev vl10 lladdr 80:5e:c0:19:97:20 STALE
10.40.40.250 dev vl40 lladdr 58:38:79:56:9b:e4 REACHABLE
10.40.20.111 dev vl20 lladdr 8c:ec:4b:5b:b8:26 REACHABLE
10.40.10.58 dev vl10 lladdr 80:5e:c0:a8:56:e2 REACHABLE
10.40.10.80 dev vl10 lladdr 80:5e:c0:5e:9b:ce REACHABLE
10.40.20.143 dev vl20 lladdr 8c:ec:4b:27:65:df STALE
10.40.30.40 dev vl30 lladdr a0:36:9f:c7:76:37 STALE
10.40.20.118 dev vl20 lladdr 8c:ec:4b:d8:27:e1 STALE
10.40.40.127 dev vl40 lladdr 8c:ec:4b:82:95:bf STALE
10.40.60.20 dev vl60 lladdr 00:40:84:75:c4:36 REACHABLE
10.40.30.25 dev vl30 lladdr 00:d0:c9:7c:c3:26 STALE
10.40.20.136 dev vl20 lladdr 8c:ec:4b:56:c5:18 REACHABLE
10.40.40.108 dev vl40 lladdr 8c:ec:4b:e3:08:41 REACHABLE
10.40.10.69 dev vl10 lladdr 80:5e:c0:20:9d:4f STALE
10.40.40.109 dev vl40 lladdr 8c:ec:4b:0f:99:ad REACHABLE
10.40.20.146 dev vl20 lladdr 8c:ec:4b:98:c5:85 STALE
10.40.10.60 dev vl10 lladdr 80:5e:c0:31:8f:40 STALE
10.40.70.150 dev vl70 lladdr f0:18:98:0d:4e:b9 STALE
10.40.40.116 dev vl40 lladdr 8c:ec:4b:24:e3:f7 REACHABLE
10.40.10.62 dev vl10 lladdr 80:5e:c0:f9:a6:dc STALE
10.40.10.71 dev vl10 lladdr 80:5e:c0:03:07:0b STALE
10.40.20.161 dev vl20 lladdr 8c:ec:4b:c4:b2:7c REACHABLE
10.40.60.40 dev vl60 lladdr c0:56:e3:f5:6b:04 REACHABLE
10.40.60.10 dev vl60 lladdr 00:c0:b7:52:c0:f1 REACHABLE
10.40.70.22 dev vl70 lladdr 8c:79:f5:16:f6:fe REACHABLE
10.40.40.126 dev vl40 lladdr 8c:ec:4b:b3:cd:70 REACHABLE
10.40.10.83 dev vl10 lladdr 80:5e:c0:c3:38:c3 REACHABLE
10.40.10.98 dev vl10 lladdr 80:5e:c0:c8:ee:20 STALE
10.40.10.105 dev vl10 lladdr 80:5e:c0:e9:41:d2 REACHABLE
10.40.10.108 dev vl10 lladdr 80:5e:c0:f4:40:ea STALE
10.40.10.107 dev vl10 lladdr 80:5e:c0:3c:e2:71 STALE
10.40.10.109 dev vl10 lladdr 80:5e:c0:d6:ef:cf STALE
10.40.30.12 dev vl30 lladdr 0c:c4:7a:6e:16:89 STALE
10.40.10.65 dev vl10 lladdr 80:5e:c0:5a:24:11 STALE
10.40.99.10 dev vl99 lladdr 8c:ec:4b:d0:7d:70 REACHABLE
10.40.20.115 dev vl20 lladdr 8c:ec:4b:95:63:68 STALE
10.40.20.135 dev vl20 lladdr 8c:ec:4b:ce:9b:1b REACHABLE
10.40.20.169 dev vl20 lladdr 8c:ec:4b:eb:36:42 REACHABLE
10.40.20.165 dev vl20 lladdr 8c:ec:4b:6d:4d:56 STALE
10.40.20.140 dev vl20 lladdr 8c:ec:4b:3e:e1:86 REACHABLE
10.40.10.66 dev vl10 lladdr 80:5e:c0:99:62:34 REACHABLE
10.40.99.2 dev vl99 lladdr 68:9e:0b:4a:17:63 STALE
10.40.20.164 dev vl20 lladdr 8c:ec:4b:08:25:7a REACHABLE
10.40.10.240 dev vl10 lladdr 00:0b:82:c0:7e:b4 REACHABLE
10.40.20.141 dev vl20 lladdr 8c:ec:4b:e1:cc:e1 REACHABLE
10.40.70.76 dev vl70 lladdr f0:18:98:b5:81:1a STALE
10.40.20.156 dev vl20 lladdr 8c:ec:4b:21:44:2b REACHABLE
10.40.20.138 dev vl20 lladdr 8c:ec:4b:bf:05:83 REACHABLE
10.40.20.162 dev vl20 lladdr 8c:ec:4b:7a:42:0f REACHABLE
10.40.10.68 dev vl10 lladdr 80:5e:c0:74:b7:b3 STALE
10.40.40.129 dev vl40 lladdr 8c:ec:4b:cd:dd:ce STALE
10.40.20.153 dev vl20 lladdr 8c:ec:4b:0a:c2:f7 STALE
10.40.10.97 dev vl10 lladdr 80:5e:c0:22:cb:38 STALE
10.40.20.128 dev vl20 lladdr 8c:ec:4b:db:32:06 STALE
10.40.20.133 dev vl20 lladdr 8c:ec:4b:e9:9a:8d STALE
10.40.40.115 dev vl40 lladdr 8c:ec:4b:73:a9:cb REACHABLE
10.40.10.73 dev vl10 lladdr 80:5e:c0:28:4e:99 REACHABLE

zcox@edge1:~$ sudo ss -tulpn
Netid State  Local Address:Port    Process
udp   UNCONN 0.0.0.0:51820         (kernel wg0)
udp   UNCONN 0.0.0.0:67            users:(("dnsmasq",pid=811))
udp   UNCONN 10.40.0.0/16%vl*:53   users:(("dnsmasq",pid=811))
udp   UNCONN 0.0.0.0:123           users:(("chronyd",pid=702))
tcp   LISTEN 10.40.0.0/16%vl*:53   users:(("dnsmasq",pid=811))
tcp   LISTEN 0.0.0.0:22            users:(("sshd",pid=740))
tcp   LISTEN [::]:22               users:(("sshd",pid=740))
tcp   LISTEN 0.0.0.0:9100          users:(("node_exporter",pid=699))

zcox@edge1:~$ sudo cat /etc/wireguard/wg0.conf
[Interface]
Address = 10.40.80.1/24
ListenPort = 51820
PrivateKey = (removed)

[Peer]
# zcox-laptop
PublicKey = wfqW/mdAzTRBJavsxHRILlNFSaysJbuBageXKei1LqM=
AllowedIPs = 10.40.80.5/32

[Peer]
# telecom-laptop
PublicKey = suKW3a9kitmaJVM08OOBgpd9hYKNUWSEnIRCdkmUueY=
AllowedIPs = 10.40.80.6/32

[Peer]
# jbryant-laptop
PublicKey = xOlNeRlN6R6InVStAm2mg2fQR+IuZgFdqc0//ugPFn0=
AllowedIPs = 10.40.80.7/32

[Peer]
# ra-01
PublicKey = tMyQ20VKuIDcYdNCb+AbwMZJFVVJzDTRJ0MlUyR8ghc=
AllowedIPs = 10.40.80.101/32

[Peer]
# ra-02
PublicKey = BNU4yr08dhXi5yA+dn20+L9tgP+bbVQOHDYNCH6HiCI=
AllowedIPs = 10.40.80.102/32

[Peer]
# ra-03
PublicKey = xEA+WH618ZgUJlUrZYXzFJ9XlnNIdeIPlTe87E4oVCA=
AllowedIPs = 10.40.80.103/32

[Peer]
# ra-04
PublicKey = py4uCV/tVM+4tTAritDGdr0qfJhnTSZ6cmbAGDzC/i0=
AllowedIPs = 10.40.80.104/32

[Peer]
# ra-05
PublicKey = ByYDRFk8FBBFBEBoNg/rYZ9DOgjSf9Q0xm4jzZXwIYA=
AllowedIPs = 10.40.80.105/32

[Peer]
# ra-06
PublicKey = SYTuIezdi4P8t6wvGDqxn28b9E2iOB0yZVdkrGbFSUY=
AllowedIPs = 10.40.80.106/32

[Peer]
# ra-07
PublicKey = g5eY33YLyArEAw9ujCeG/dK0zO8bce8oPtykQAT3yOQ=
AllowedIPs = 10.40.80.107/32

[Peer]
# ra-08
PublicKey = lIVJqiTqtEwcgfShy+ZBVBGUqflI7b39kerIV9Cl9os=
AllowedIPs = 10.40.80.108/32

[Peer]
# ra-09
PublicKey = RuzAB6Xs2ywUziwHjbcG+RMxWGkD0MBB1pjJ9eJ9VAo=
AllowedIPs = 10.40.80.109/32

[Peer]
# ra-10
PublicKey = 3HSpes4ChcvnbuuDX1jjOZA4USjYRof58svZlnPeEpU=
AllowedIPs = 10.40.80.110/32

[Peer]
# ra-11
PublicKey = maVqZVftH86mo2D/YHLsS1dTo9QCC1Te5dm7D+7TThk=
AllowedIPs = 10.40.80.111/32

[Peer]
# ra-12
PublicKey = r6YXtmXqQnvFNysV3+jbAx+92cDV2ZSQ/YiQmJeq850=
AllowedIPs = 10.40.80.112/32

zcox@edge1:~$ sudo wg show
interface: wg0
  public key: mHhryhTmt1ge+zB2Zj+tsdEdcpCvElVaEyf7HyypIxA=
  private key: (hidden)
  listening port: 51820

peer: wfqW/mdAzTRBJavsxHRILlNFSaysJbuBageXKei1LqM=
  endpoint: 198.51.100.61:41822
  allowed ips: 10.40.80.5/32
  latest handshake: 1 day, 4 hours, 12 minutes, 9 seconds ago
  transfer: 1.33 GiB received, 3.67 GiB sent

peer: suKW3a9kitmaJVM08OOBgpd9hYKNUWSEnIRCdkmUueY=
  endpoint: 198.51.100.77:51820
  allowed ips: 10.40.80.6/32
  latest handshake: 6 hours, 40 minutes, 51 seconds ago
  transfer: 1.53 GiB received, 6.76 GiB sent

peer: xOlNeRlN6R6InVStAm2mg2fQR+IuZgFdqc0//ugPFn0=
  endpoint: 203.0.113.217:58113
  allowed ips: 10.40.80.7/32
  latest handshake: 3 days, 12 hours, 19 minutes, 40 seconds ago
  transfer: 21.40 MiB received, 1.19 GiB sent

peer: tMyQ20VKuIDcYdNCb+AbwMZJFVVJzDTRJ0MlUyR8ghc=
  endpoint: 203.0.113.153:57027
  allowed ips: 10.40.80.101/32
  latest handshake: 1 minute, 33 seconds ago
  transfer: 2.91 GiB received, 2.43 GiB sent

peer: BNU4yr08dhXi5yA+dn20+L9tgP+bbVQOHDYNCH6HiCI=
  endpoint: 198.51.100.238:47504
  allowed ips: 10.40.80.102/32
  latest handshake: 1 minute, 42 seconds ago
  transfer: 1.56 GiB received, 5.21 GiB sent

peer: xEA+WH618ZgUJlUrZYXzFJ9XlnNIdeIPlTe87E4oVCA=
  endpoint: 203.0.113.155:45061
  allowed ips: 10.40.80.103/32
  latest handshake: 9 hours, 8 minutes, 3 seconds ago
  transfer: 1.53 GiB received, 9.00 GiB sent

peer: py4uCV/tVM+4tTAritDGdr0qfJhnTSZ6cmbAGDzC/i0=
  endpoint: 198.51.100.240:57528
  allowed ips: 10.40.80.104/32
  latest handshake: 7 seconds ago
  transfer: 2.81 GiB received, 8.19 GiB sent

peer: ByYDRFk8FBBFBEBoNg/rYZ9DOgjSf9Q0xm4jzZXwIYA=
  endpoint: 203.0.113.157:33158
  allowed ips: 10.40.80.105/32
  latest handshake: 9 hours, 9 minutes, 3 seconds ago
  transfer: 0.81 GiB received, 3.99 GiB sent

peer: SYTuIezdi4P8t6wvGDqxn28b9E2iOB0yZVdkrGbFSUY=
  endpoint: 198.51.100.242:58760
  allowed ips: 10.40.80.106/32
  latest handshake: 41 seconds ago
  transfer: 2.92 GiB received, 4.69 GiB sent

peer: g5eY33YLyArEAw9ujCeG/dK0zO8bce8oPtykQAT3yOQ=
  endpoint: 203.0.113.159:35532
  allowed ips: 10.40.80.107/32
  latest handshake: 54 seconds ago
  transfer: 2.57 GiB received, 4.49 GiB sent

peer: lIVJqiTqtEwcgfShy+ZBVBGUqflI7b39kerIV9Cl9os=
  endpoint: 198.51.100.244:32857
  allowed ips: 10.40.80.108/32
  latest handshake: 9 hours, 21 minutes, 3 seconds ago
  transfer: 0.53 GiB received, 1.42 GiB sent

peer: RuzAB6Xs2ywUziwHjbcG+RMxWGkD0MBB1pjJ9eJ9VAo=
  endpoint: 203.0.113.161:58778
  allowed ips: 10.40.80.109/32
  latest handshake: 49 seconds ago
  transfer: 0.52 GiB received, 2.39 GiB sent

peer: 3HSpes4ChcvnbuuDX1jjOZA4USjYRof58svZlnPeEpU=
  endpoint: 198.51.100.246:27428
  allowed ips: 10.40.80.110/32
  latest handshake: 28 seconds ago
  transfer: 1.06 GiB received, 5.90 GiB sent

peer: maVqZVftH86mo2D/YHLsS1dTo9QCC1Te5dm7D+7TThk=
  endpoint: 203.0.113.163:31863
  allowed ips: 10.40.80.111/32
  latest handshake: 1 minute, 44 seconds ago
  transfer: 1.98 GiB received, 1.06 GiB sent

peer: r6YXtmXqQnvFNysV3+jbAx+92cDV2ZSQ/YiQmJeq850=
  endpoint: 198.51.100.248:37890
  allowed ips: 10.40.80.112/32
  latest handshake: 1 minute, 35 seconds ago
  transfer: 1.24 GiB received, 1.98 GiB sent

zcox@edge1:~$ cat /usr/local/sbin/wan-failover
#!/bin/bash
# run by wan-failover.timer every 15 s.  Last proved Sun 8 Feb 2026, both directions good (ZC)
W1GW=203.0.113.9; W2GW=198.51.100.33; W1IP=203.0.113.10; W2IP=198.51.100.34
STATE=/run/wan-active; [ -f $STATE ] || echo 1 > $STATE
up() { ping -q -c3 -W2 -I "$1" "$2" >/dev/null 2>&1; }
if up eno1 $W1GW && up eno1 9.9.9.9; then want=1; else want=2; fi
[ "$want" = "$(cat $STATE)" ] && exit 0
if [ $want = 2 ]; then ip route replace default via $W2GW dev eno2; EXT=$W2IP
else ip route replace default via $W1GW dev eno1; EXT=$W1IP; fi
# active PBX has to put the live WAN address in its SIP and SDP
ssh -i /root/.ssh/lpxfail lpxfail@10.40.30.10 "sudo /usr/local/sbin/set-extaddr $EXT"

… (the rest is in the original file)
```

## edge1\_flows\_2026-04-03\_to\_04-16.csv

[Open the file](inputs/edge1_flows_2026-04-03_to_04-16.csv) · CSV table, 345 KB

| date | first\_seen | last\_seen | in\_if | out\_if | src | proto | dst | dport | nat\_dst | nat\_dport | sessions | bytes\_from\_src | bytes\_to\_src |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-04-03 | 00:00:00 | 08:03:08 | vl20 | vl30 | 10.40.20.143 | tcp | 10.40.30.20 | 443 |   |   | 403 | 2228938 | 107718235 |
| 2026-04-03 | 00:00:00 | 08:03:08 | vl20 | vl30 | 10.40.20.143 | tcp | 10.40.30.20 | 8443 |   |   | 3 | 3248521 | 8850827 |
| 2026-04-03 | 00:00:00 | 08:03:08 | vl20 | eno1 | 10.40.20.143 | tcp | INTERNET (161 hosts) | 443 |   |   | 2880 | 8201010 | 155876566 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.109 | udp | 10.40.30.10 | 5060 |   |   | 1 | 573708 | 697290 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.105 | udp | 10.40.30.10 | 5060 |   |   | 1 | 636817 | 228439 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.54 | udp | 10.40.30.10 | 5060 |   |   | 1 | 650991 | 625612 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.65 | udp | 10.40.30.10 | 5060 |   |   | 1 | 645994 | 352417 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.100 | udp | 10.40.30.10 | 5060 |   |   | 1 | 279504 | 253209 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.101 | udp | 10.40.30.10 | 5060 |   |   | 1 | 865839 | 226820 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.71 | udp | 10.40.30.10 | 5060 |   |   | 1 | 358788 | 853110 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.51 | udp | 10.40.30.10 | 5060 |   |   | 1 | 211708 | 529156 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.58 | udp | 10.40.30.10 | 5060 |   |   | 1 | 635104 | 750292 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.107 | udp | 10.40.30.10 | 5060 |   |   | 1 | 480273 | 688339 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.96 | udp | 10.40.30.10 | 5060 |   |   | 1 | 692160 | 772937 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.69 | udp | 10.40.30.10 | 5060 |   |   | 1 | 641558 | 157407 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.97 | udp | 10.40.30.10 | 5060 |   |   | 1 | 394362 | 492031 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.108 | udp | 10.40.30.10 | 5060 |   |   | 1 | 657734 | 720213 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.82 | udp | 10.40.30.10 | 5060 |   |   | 1 | 334602 | 238379 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.60 | udp | 10.40.30.10 | 5060 |   |   | 1 | 188415 | 804075 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.85 | udp | 10.40.30.10 | 5060 |   |   | 1 | 351225 | 445764 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.62 | udp | 10.40.30.10 | 5060 |   |   | 1 | 706107 | 777322 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.52 | udp | 10.40.30.10 | 5060 |   |   | 1 | 635400 | 763653 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.80 | udp | 10.40.30.10 | 5060 |   |   | 1 | 611066 | 477077 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.241 | udp | 10.40.30.10 | 5060 |   |   | 1 | 324016 | 303580 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.83 | udp | 10.40.30.10 | 5060 |   |   | 1 | 731864 | 403869 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.98 | udp | 10.40.30.10 | 5060 |   |   | 1 | 477434 | 553675 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.66 | udp | 10.40.30.10 | 5060 |   |   | 1 | 161564 | 468269 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.63 | udp | 10.40.30.10 | 5060 |   |   | 1 | 363924 | 590741 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.68 | udp | 10.40.30.10 | 5060 |   |   | 1 | 406402 | 316817 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.73 | udp | 10.40.30.10 | 5060 |   |   | 1 | 317055 | 433518 |
| 2026-04-03 | 00:00:00 | 23:58:48 | vl10 | vl30 | 10.40.10.240 | udp | 10.40.30.10 | 5060 |   |   | 1 | 200130 | 416761 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.105 | udp | 10.40.30.10 | 5060 |   |   | 1 | 405518 | 465383 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.105 | udp | 10.40.30.10 | 10024-14972 |   |   | 51 | 24387458 | 72313332 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.105 | tcp | 10.40.30.20 | 443 |   |   | 293 | 4652928 | 94277738 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.105 | tcp | 10.40.30.20 | 8443 |   |   | 1 | 1930191 | 6487790 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.108 | udp | 10.40.30.10 | 5060 |   |   | 1 | 339922 | 335454 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.108 | udp | 10.40.30.10 | 10024-14991 |   |   | 66 | 68571624 | 32723439 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.108 | tcp | 10.40.30.20 | 443 |   |   | 292 | 5203919 | 81139177 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.108 | tcp | 10.40.30.20 | 8443 |   |   | 4 | 2080091 | 6936955 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.110 | udp | 10.40.30.10 | 5060 |   |   | 1 | 318782 | 366943 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.110 | udp | 10.40.30.10 | 10030-14957 |   |   | 17 | 38901585 | 49357151 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.110 | tcp | 10.40.30.20 | 443 |   |   | 202 | 4703214 | 42130022 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.110 | tcp | 10.40.30.20 | 8443 |   |   | 7 | 2370837 | 6079736 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.111 | udp | 10.40.30.10 | 5060 |   |   | 1 | 331468 | 374097 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.111 | udp | 10.40.30.10 | 10007-14956 |   |   | 47 | 100103141 | 135759105 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.111 | tcp | 10.40.30.20 | 443 |   |   | 248 | 6098833 | 94067437 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.111 | tcp | 10.40.30.20 | 8443 |   |   | 2 | 1686913 | 4798528 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.112 | udp | 10.40.30.10 | 5060 |   |   | 1 | 368184 | 384277 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.112 | udp | 10.40.30.10 | 10034-14968 |   |   | 45 | 128302891 | 70101894 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.112 | tcp | 10.40.30.20 | 443 |   |   | 190 | 4137246 | 70854827 |
| 2026-04-03 | 00:00:00 | 08:18:00 | wg0 | vl30 | 10.40.80.112 | tcp | 10.40.30.20 | 8443 |   |   | 3 | 1711025 | 7182440 |
| 2026-04-03 | 00:00:00 | 23:59:24 | eno1 | vl30 | 192.0.2.10 | udp | 203.0.113.10 | 5060 | 10.40.30.10 | 5060 | 2 | 6226593 | 5276251 |
| 2026-04-03 | 00:00:00 | 23:59:24 | eno1 | vl30 | 192.0.2.74 | udp | 203.0.113.10 | 5060 | 10.40.30.10 | 5060 | 1 | 1924123 | 1745589 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.33 | udp | 203.0.113.10 | 10012-14951 | 10.40.30.10 | same | 137 | 290701165 | 226370566 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.34 | udp | 203.0.113.10 | 10027-14942 | 10.40.30.10 | same | 141 | 234020331 | 299611291 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.35 | udp | 203.0.113.10 | 10006-14983 | 10.40.30.10 | same | 176 | 284948805 | 255795990 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.36 | udp | 203.0.113.10 | 10014-14989 | 10.40.30.10 | same | 166 | 262577737 | 296130150 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.37 | udp | 203.0.113.10 | 10023-14967 | 10.40.30.10 | same | 167 | 214702098 | 300727707 |
| 2026-04-03 | 00:00:00 | 23:58:48 | eno1 | vl30 | 192.0.2.38 | udp | 203.0.113.10 | 10004-14963 | 10.40.30.10 | same | 137 | 293265309 | 199869912 |

… (3,493 more rows in the original file)

## extensions.conf

[Open the file](inputs/extensions.conf) · CONF file, 6 KB

```
; /etc/asterisk/extensions.conf
; Losantiville Physicians Exchange   pbx1 / pbx2 (pbx1 copies to pbx2 every 5 min)
; Asterisk 20.15.2, chan_pjsip
; last full edit J. Bryant 2024-11-19; E.164 line added ZC 2026-03-12 for CallScribe 8.4

[general]
static=yes
writeprotect=yes
autofallthrough=yes
clearglobalvars=no

[globals]
TRUNK_A=orfv-a
TRUNK_B=orfv-b
MAINCID=5135550100
CALLBACKCID=5135550177

;----------------------------------------------------------------------
; INBOUND.  Carrier sends 10 digits in the Request-URI.
;----------------------------------------------------------------------
[from-trunk]
exten => 5135550100,1,Goto(ivr-main,s,1)
exten => 5135550101,1,Goto(ivr-main,s,1)
; client lines, CallScribe works out the account from the DID
exten => _513555011X,1,Goto(client-answer,${EXTEN},1)
exten => _513555012X,1,Goto(client-answer,${EXTEN},1)
exten => _513555013X,1,Goto(client-answer,${EXTEN},1)
exten => _859555010X,1,Goto(client-answer,${EXTEN},1)
exten => _859555012X,1,Goto(client-answer,${EXTEN},1)
exten => _937555014X,1,Goto(client-answer,${EXTEN},1)
; doctors ring this one to call a patient back
exten => 5135550177,1,Goto(callback-line,s,1)
; passthrough accounts, line rings straight through to the practice
exten => 5135550151,1,Goto(passthrough,${EXTEN},1)
exten => 5135550152,1,Goto(passthrough,${EXTEN},1)
exten => 8595550153,1,Goto(passthrough,${EXTEN},1)
; fax
exten => 5135550160,1,Dial(PJSIP/2901,40)
; passthrough accounts need this, do not remove  JB 2023-08-11
include => outbound-all

[ivr-main]
exten => s,1,Answer()
 same => n,Wait(1)
 same => n,Background(lpx-main-greeting)
 same => n,WaitExten(6)
exten => 1,1,Goto(client-answer,5135550100,1)
exten => 2,1,Dial(PJSIP/2204&PJSIP/2205,30)
 same => n,VoiceMail(2204@default,u)
 same => n,Hangup()
exten => t,1,Goto(client-answer,5135550100,1)
exten => i,1,Goto(client-answer,5135550100,1)

[client-answer]
exten => _X.,1,Answer()
 same => n,Set(__LPXDID=${EXTEN})
 same => n,Set(MONFILE=/var/spool/asterisk/monitor/${STRFTIME(${EPOCH},,%Y/%m/%d)}/${EXTEN}-${UNIQUEID}.wav)
 same => n,MixMonitor(${MONFILE},b)
 same => n,Queue(agents,t,,,600)
 same => n,Playback(lpx-please-hold)
 same => n,Queue(agents,t,,,600)
 same => n,Hangup()

[passthrough]
exten => 5135550151,1,Dial(Local/18595550117@outbound-all/n,60)
 same => n,Goto(client-answer,${EXTEN},1)
exten => 5135550152,1,Dial(Local/15135550168@outbound-all/n,60)
 same => n,Goto(client-answer,${EXTEN},1)
exten => 8595550153,1,Dial(Local/18125550129@outbound-all/n,60)
 same => n,Goto(client-answer,${EXTEN},1)

;----------------------------------------------------------------------
; PHYSICIAN CALLBACK LINE  513-555-0177
; Doctor enters a PIN, gets dial tone, calls the patient.  Patient sees
; the practice side number, not the doctor's cell.
;----------------------------------------------------------------------
[callback-line]
exten => s,1,Answer()
 same => n,Wait(1)
 same => n,Set(TRIES=0)
 same => n(ask),Read(PIN,lpx-enter-pin,6,,1,10)
 same => n,Set(WHO=${DB(cbpin/${FILTER(0-9,${PIN})})})
 same => n,GotoIf($["${WHO}" = ""]?bad)
 same => n,Set(CDR(accountcode)=${WHO})
 same => n,Set(CALLERID(num)=${CALLBACKCID})
 same => n,DISA(no-password,outbound-all)
 same => n,Hangup()
 same => n(bad),Set(TRIES=$[${TRIES}+1])
 same => n,GotoIf($[${TRIES} < 3]?ask)
 same => n,Playback(vm-goodbye)
 same => n,Hangup()

;----------------------------------------------------------------------
; PHONES
;----------------------------------------------------------------------
[internal]
exten => _2[0-2]XX,1,Dial(PJSIP/${EXTEN},25)
 same => n,Hangup()
exten => 2290,1,Dial(PJSIP/2290,25)
exten => *97,1,VoiceMailMain(${CALLERID(num)}@default)
exten => *45,1,AddQueueMember(agents,PJSIP/${CALLERID(num)})
 same => n,Playback(agent-loginok)
 same => n,Hangup()
exten => *46,1,RemoveQueueMember(agents,PJSIP/${CALLERID(num)})
 same => n,Playback(agent-loggedoff)
 same => n,Hangup()

[agents]            ; 2101-2122 floor, 2151-2162 remote
include => internal
include => outbound-all

[supervisors]       ; 2001-2003
exten => _*55X.,1,ChanSpy(PJSIP/${EXTEN:3},qw)
include => internal
include => outbound-all

[office]            ; 2204-2206
include => internal
include => outbound-all

[ata]               ; 2901 fax, 2902 TAP modem
include => outbound-all

[breakroom]         ; 2290 wall phone
include => internal
exten => 911,1,Goto(emergency,911,1)

;----------------------------------------------------------------------
; CALLSCRIBE PATCH.  Agent presses Patch, CallScribe originates
; Local/<number>@patch-out over AMI and bridges it to the caller.
;----------------------------------------------------------------------
[patch-out]
exten => _X.,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _+X.,1,Gosub(sub-dialout,s,1(${EXTEN:1}))
 same => n,Hangup()

;----------------------------------------------------------------------
; OUTBOUND.  Carrier wants 1+10 for area code numbers, 011+ for the
; rest of the world, short codes as dialed.
;----------------------------------------------------------------------
[outbound-all]
exten => 911,1,Goto(emergency,911,1)
exten => 9911,1,Goto(emergency,911,1)
exten => 933,1,Gosub(sub-dialout,s,1(933))
 same => n,Hangup()
exten => 988,1,Gosub(sub-dialout,s,1(988))
 same => n,Hangup()
exten => _N11,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _NXXNXXXXXX,1,Gosub(sub-dialout,s,1(1${EXTEN}))
 same => n,Hangup()
exten => _1NXXNXXXXXX,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _91NXXNXXXXXX,1,Gosub(sub-dialout,s,1(${EXTEN:1}))
 same => n,Hangup()
exten => _011.,1,Gosub(sub-dialout,s,1(${EXTEN}))
 same => n,Hangup()
exten => _9011.,1,Gosub(sub-dialout,s,1(${EXTEN:1}))
 same => n,Hangup()

[sub-dialout]
exten => s,1,NoOp(out ${ARG1} from ${CALLERID(num)})
 same => n,GotoIf($["${CALLERID(num)}" = "${CALLBACKCID}"]?go)
 same => n,Set(CALLERID(num)=${IF($["${LPXDID}" = ""]?${MAINCID}:${LPXDID})})
 same => n(go),Dial(PJSIP/${ARG1}@${TRUNK_A},60)
 same => n,GotoIf($["${DIALSTATUS}" = "CHANUNAVAIL" | "${DIALSTATUS}" = "CONGESTION"]?b:done)
 same => n(b),Dial(PJSIP/${ARG1}@${TRUNK_B},60)
 same => n(done),Return()

[emergency]
exten => 911,1,NoOp(*** 911 from ${CALLERID(num)} ***)
 same => n,System(/usr/local/sbin/notify911 "${CALLERID(num)}" &)
 same => n,Set(CALLERID(num)=${MAINCID})
 same => n,Dial(PJSIP/911@${TRUNK_A})
 same => n,Dial(PJSIP/911@${TRUNK_B})
 same => n,Hangup()
```

## oncall\_contacts\_2026-04-17.csv

[Open the file](inputs/oncall_contacts_2026-04-17.csv) · CSV table, 37 KB

| contact\_id | account | practice | role | clinician | seq | method | number | effective\_from | effective\_to | status | updated | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C3005 | 1001 | Clifton Dental | On-call 1 | CL-674 | 1 | VOICE | 283-555-0168 | 2023-05-10 |   | ACTIVE | 2023-05-10 | cell |
| C3010 | 1001 | Clifton Dental | On-call 2 | CL-401 | 2 | VOICE | 606-555-0193 | 2023-09-15 |   | ACTIVE | 2023-09-15 |   |
| C3011 | 1001 | Clifton Dental | Backup | CL-326 | 3 | SMS | 606-555-0144 | 2022-09-09 |   | ACTIVE | 2024-04-24 | no calls before 6 |
| C3013 | 1007 | Florence Urology | On-call 1 | CL-970 | 1 | PAGER | 283-555-0126 | 2022-05-21 |   | ACTIVE | 2024-05-26 | text first, then call |
| C3018 | 1007 | Florence Urology | On-call 2 | CL-922 | 2 | SMS | 1-859-555-0193 | 2025-01-13 |   | ACTIVE | 2026-02-14 | cell |
| C3023 | 1007 | Florence Urology | Backup | CL-633 | 3 | SMS | 859-555-0115 | 2025-04-13 |   | ACTIVE | 2025-04-13 |   |
| C3024 | 1015 | Hamilton Family Medicine | On-call 1 | CL-515 | 1 | VOICE | 513-555-0161 | 2023-10-25 |   | ACTIVE | 2024-08-06 |   |
| C3028 | 1015 | Hamilton Family Medicine | On-call 2 | CL-590 | 2 | SMS | 859-555-0165 | 2023-04-28 |   | ACTIVE | 2023-11-24 |   |
| C3030 | 1023 | Clifton Orthopaedics | On-call 1 | CL-168 | 1 | VOICE | 513.555.0197 | 2023-03-27 |   | ACTIVE | 2023-03-27 |   |
| C3032 | 1023 | Clifton Orthopaedics | On-call 2 | CL-268 | 2 | VOICE | 937-555-0180 | 2024-07-12 |   | ACTIVE | 2025-01-14 | home after 9 |
| C3033 | 1028 | Harrison Home Hospice | On-call 1 | CL-504 | 1 | SMS | 606-555-0168 | 2022-09-17 |   | ACTIVE | 2022-09-17 | home after 9 |
| C3034 | 1028 | Harrison Home Hospice | On-call 2 | CL-485 | 2 | VOICE | 513-555-0108 | 2022-05-21 |   | ACTIVE | 2025-02-27 | text first, then call |
| C3036 | 1028 | Harrison Home Hospice | Backup | CL-335 | 3 | SMS | 1-812-555-0170 | 2022-02-01 |   | ACTIVE | 2022-05-19 |   |
| C3041 | 1039 | Hyde Park Pain Management | On-call 1 | CL-158 | 1 | VOICE | 513-555-0144 | 2024-01-07 |   | ACTIVE | 2025-12-10 | cell |
| C3043 | 1039 | Hyde Park Pain Management | On-call 2 | CL-299 | 2 | SMS | 937-555-0169 | 2022-11-13 |   | ACTIVE | 2025-10-23 | no calls before 6 |
| C3046 | 1044 | Milford Oncology | On-call 1 | CL-288 | 1 | SMS | 614-555-0115 | 2023-04-29 |   | ACTIVE | 2023-04-29 |   |
| C3047 | 1044 | Milford Oncology | On-call 2 | CL-810 | 2 | PAGER | 859-555-0176 | 2022-08-30 |   | INACTIVE | 2025-05-21 |   |
| C3048 | 1053 | Hamilton Pediatrics (MCVHS) | On-call 1 | CL-445 | 1 | VOICE | 859-555-0146 | 2025-07-24 |   | ACTIVE | 2026-02-07 | text first, then call |
| C3050 | 1053 | Hamilton Pediatrics (MCVHS) | On-call 2 | CL-509 | 2 | SMS | 937-555-0113 | 2025-10-12 |   | ACTIVE | 2025-10-12 | home after 9 |
| C3051 | 1060 | Oakley Eye Care | On-call 1 | CL-207 | 1 | VOICE | 812-555-0184 | 2022-04-04 |   | ACTIVE | 2022-04-18 |   |
| C3054 | 1060 | Oakley Eye Care | On-call 2 | CL-340 | 2 | VOICE | 937-555-0105 | 2025-03-31 |   | ACTIVE | 2025-03-31 |   |
| C3059 | 1066 | Lawrenceburg Urology | On-call 1 | CL-794 | 1 | VOICE | 614-555-0198 | 2024-05-09 |   | ACTIVE | 2024-05-09 | call twice |
| C3062 | 1066 | Lawrenceburg Urology | On-call 2 | CL-313 | 2 | PAGER | 765-555-0178 | 2025-10-30 |   | ACTIVE | 2025-10-30 |   |
| C3066 | 1071 | Hyde Park Cardiology Group | On-call 1 | CL-970 | 1 | VOICE | 1-876-555-0142 | 2026-04-13 | 2026-05-10 | ACTIVE | 2026-04-10 | Kingston cell while on mission trip, still first call |
| C3071 | 1071 | Hyde Park Cardiology Group | On-call 2 | CL-838 | 2 | VOICE | 937-555-0189 | 2024-04-08 |   | ACTIVE | 2024-04-08 |   |
| C3075 | 1071 | Hyde Park Cardiology Group | Backup | CL-761 | 3 | VOICE | 283-555-0129 | 2026-01-23 |   | ACTIVE | 2026-02-21 |   |
| C3077 | 1081 | Erlanger Eye Care | On-call 1 | CL-230 | 1 | VOICE | 317-555-0142 | 2022-05-15 |   | ACTIVE | 2025-02-12 |   |
| C3078 | 1081 | Erlanger Eye Care | On-call 2 | CL-493 | 2 | SMS | 283-555-0154 | 2022-04-13 |   | ACTIVE | 2022-04-13 |   |
| C3079 | 1081 | Erlanger Eye Care | Backup | CL-418 | 3 | VOICE | 513-555-0185 | 2025-03-01 |   | ACTIVE | 2025-10-31 |   |
| C3082 | 1085 | Newport Cardiology | On-call 1 | CL-814 | 1 | VOICE | 812-555-0105 | 2025-01-03 |   | ACTIVE | 2025-01-03 | home after 9 |
| C3083 | 1085 | Newport Cardiology | On-call 2 | CL-536 | 2 | SMS | 937-555-0130 | 2022-09-09 |   | ACTIVE | 2026-01-30 | no calls before 6 |
| C3088 | 1085 | Newport Cardiology | Backup | CL-372 | 3 | VOICE | 765-555-0161 | 2025-04-23 |   | ACTIVE | 2025-04-23 |   |
| C3089 | 1094 | Erlanger Internal Medicine | On-call 1 | CL-969 | 1 | PAGER | 283-555-0161 | 2025-06-09 |   | ACTIVE | 2026-04-06 |   |
| C3092 | 1094 | Erlanger Internal Medicine | On-call 2 | CL-883 | 2 | VOICE | 513-555-0161 | 2022-09-06 |   | ACTIVE | 2022-09-06 | home after 9 |
| C3094 | 1101 | Wyoming ENT | On-call 1 | CL-642 | 1 | PAGER | (513) 555-0188 | 2024-03-02 |   | ACTIVE | 2024-03-02 |   |
| C3095 | 1101 | Wyoming ENT | On-call 2 | CL-896 | 2 | SMS | 317-555-0186 | 2023-11-27 |   | ACTIVE | 2024-05-25 |   |
| C3100 | 1105 | Reading Podiatry | On-call 1 | CL-953 | 1 | SMS | (937) 555-0118 | 2022-08-21 |   | ACTIVE | 2025-12-14 | home after 9 |
| C3102 | 1105 | Reading Podiatry | On-call 2 | CL-576 | 2 | VOICE | 283-555-0145 | 2023-05-26 |   | ACTIVE | 2025-03-15 | call twice |
| C3103 | 1105 | Reading Podiatry | Backup | CL-296 | 3 | VOICE | 859-555-0186 | 2022-07-31 |   | ACTIVE | 2022-07-31 |   |
| C3107 | 1113 | Delhi Veterinary Emergency | On-call 1 | CL-813 | 1 | SMS | 513-555-0102 | 2022-03-18 |   | ACTIVE | 2022-03-18 |   |
| C3112 | 1113 | Delhi Veterinary Emergency | On-call 2 | CL-363 | 2 | VOICE | 513-555-0175 | 2024-09-27 |   | ACTIVE | 2025-09-03 |   |
| C3117 | 1120 | Hamilton Home Hospice | On-call 1 | CL-249 | 1 | VOICE | 812-555-0109 | 2025-01-25 |   | ACTIVE | 2025-01-25 |   |
| C3118 | 1120 | Hamilton Home Hospice | On-call 2 | CL-258 | 2 | PAGER | 812-555-0180 | 2024-06-10 |   | INACTIVE | 2025-06-21 |   |
| C3119 | 1120 | Hamilton Home Hospice | Backup | CL-201 | 3 | SMS | 812-555-0119 | 2026-03-20 |   | ACTIVE | 2026-04-09 | call twice |
| C3124 | 1129 | Erlanger Oncology | On-call 1 | CL-287 | 1 | SMS | 812.555.0111 | 2022-04-04 |   | ACTIVE | 2022-04-04 |   |
| C3125 | 1129 | Erlanger Oncology | On-call 2 | CL-873 | 2 | VOICE | 606-555-0191 | 2025-08-07 |   | ACTIVE | 2025-08-07 |   |
| C3129 | 1137 | Batavia Pain Management | On-call 1 | CL-327 | 1 | VOICE | 283-555-0130 | 2024-08-11 |   | ACTIVE | 2024-12-09 |   |
| C3133 | 1137 | Batavia Pain Management | On-call 2 | CL-875 | 2 | VOICE | 812-555-0128 | 2023-05-18 |   | ACTIVE | 2024-10-03 |   |
| C3138 | 1140 | Delhi ENT | On-call 1 | CL-151 | 1 | VOICE | 859.555.0156 | 2023-11-27 |   | ACTIVE | 2024-09-24 | text first, then call |
| C3143 | 1140 | Delhi ENT | On-call 2 | CL-904 | 2 | SMS | 614-555-0174 | 2023-09-19 |   | ACTIVE | 2025-12-09 |   |
| C3144 | 1147 | Delhi Cardiology | On-call 1 | CL-713 | 1 | VOICE | 937-555-0120 | 2025-07-28 |   | ACTIVE | 2025-09-17 |   |
| C3147 | 1147 | Delhi Cardiology | On-call 2 | CL-759 | 2 | PAGER | 317-555-0192 | 2024-03-23 |   | ACTIVE | 2024-03-23 |   |
| C3148 | 1156 | Wyoming Behavioral Health | On-call 1 | CL-351 | 1 | SMS | 937-555-0166 | 2022-07-10 |   | ACTIVE | 2022-07-10 | home after 9 |
| C3149 | 1156 | Wyoming Behavioral Health | On-call 2 | CL-216 | 2 | SMS | 513-555-0169 | 2025-10-06 |   | ACTIVE | 2026-01-03 | call twice |
| C3150 | 1156 | Wyoming Behavioral Health | Backup | CL-330 | 3 | SMS | (283) 555-0176 | 2022-03-21 |   | ACTIVE | 2022-03-21 | no calls before 6 |
| C3155 | 1161 | Reading Home Hospice (MCVHS) | On-call 1 | CL-354 | 1 | VOICE | 859-555-0113 | 2023-06-25 |   | ACTIVE | 2023-06-25 |   |
| C3159 | 1161 | Reading Home Hospice (MCVHS) | On-call 2 | CL-187 | 2 | VOICE | 283-555-0192 | 2023-03-10 |   | ACTIVE | 2023-03-10 |   |
| C3160 | 1169 | Mason Surgical | On-call 1 | CL-870 | 1 | VOICE | 1-937-555-0110 | 2024-03-06 |   | INACTIVE | 2024-03-06 |   |
| C3165 | 1169 | Mason Surgical | On-call 2 | CL-350 | 2 | SMS | 606-555-0192 | 2025-03-22 |   | ACTIVE | 2025-05-28 |   |

… (286 more rows in the original file)

## pbx\_collect\_2026-04-17.txt

[Open the file](inputs/pbx_collect_2026-04-17.txt) · text, 8 KB

```
# pbx1 and pbx2 collect, Fri Apr 17 2026 14:40 EDT, Z. Cox. Passwords and keys taken out. extensions.conf is in its own file.

==================== pbx1 ====================

zcox@pbx1:~$ cat /etc/debian_version; ip link show eno1 | tail -1; ip -br addr
12.10
    link/ether 0c:c4:7a:58:45:ac brd ff:ff:ff:ff:ff:ff
lo               UNKNOWN        127.0.0.1/8 ::1/128
eno1             UP             10.40.30.11/24 10.40.30.10/24 2001:db8:5140:130:ec4:7aff:fe58:45ac/64 fe80::ec4:7aff:fe58:45ac/64

zcox@pbx1:~$ sudo nft list ruleset

zcox@pbx1:~$ cat /etc/keepalived/keepalived.conf
global_defs {
    router_id pbx1
    enable_script_security
    script_user root
}
vrrp_script chk_asterisk {
    script "/usr/local/sbin/chk-asterisk"
    interval 5
    fall 3
    rise 2
}
vrrp_instance PBX {
    state MASTER
    interface eno1
    virtual_router_id 30
    priority 150
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass (removed)
    }
    virtual_ipaddress {
        10.40.30.10/24 dev eno1
    }
    track_script {
        chk_asterisk
    }
    notify_master "/usr/local/sbin/pbx-role master"
    notify_backup "/usr/local/sbin/pbx-role standby"
    notify_fault  "/usr/local/sbin/pbx-role standby"
}

zcox@pbx1:~$ sudo ss -tulpn
Netid State  Local Address:Port    Process
udp   UNCONN 10.40.30.10:5060      users:(("asterisk",pid=1422))
udp   UNCONN 127.0.0.1:323         users:(("chronyd",pid=690))
tcp   LISTEN 0.0.0.0:5038          users:(("asterisk",pid=1422))
tcp   LISTEN 127.0.0.1:8088        users:(("asterisk",pid=1422))
tcp   LISTEN 0.0.0.0:443           users:(("nginx",pid=902))
tcp   LISTEN [::]:443              users:(("nginx",pid=902))
tcp   LISTEN 0.0.0.0:3306          users:(("mariadbd",pid=981))
tcp   LISTEN 0.0.0.0:22            users:(("sshd",pid=733))
tcp   LISTEN [::]:22               users:(("sshd",pid=733))
tcp   LISTEN 0.0.0.0:9100          users:(("node_exporter",pid=701))

zcox@pbx1:~$ cat /etc/cron.d/lpx
# copy dialplan, voicemail and prompts to the other box, only if this box holds the VIP
*/5 * * * * root ip -br addr show eno1 | grep -q 10.40.30.10/ && rsync -a -e "ssh -i /root/.ssh/pbxsync" /etc/asterisk/ /var/spool/asterisk/voicemail 10.40.30.12:/srv/sync/
# finished recordings go to the NAS
10 * * * * root ip -br addr show eno1 | grep -q 10.40.30.10/ && /usr/local/sbin/rec-move /var/spool/asterisk/monitor /mnt/nas1/recordings
0 5 * * 0 root apt-get -q update

zcox@pbx1:~$ grep -h '' /etc/mysql/mariadb.conf.d/60-repl.cnf; sudo mariadb -e 'show slave status\G' | egrep 'Master_Host|Running:|Behind'
[mariadb]
server_id=1
log_bin=mariadb-bin
bind-address=0.0.0.0
auto_increment_increment=2
auto_increment_offset=1
                   Master_Host: 10.40.30.12
              Slave_IO_Running: Yes
             Slave_SQL_Running: Yes
         Seconds_Behind_Master: 0

zcox@pbx1:~$ cat /etc/fstab | grep nas1; cat /etc/apt/apt.conf.d/01proxy; cat /etc/chrony/sources.d/lan.sources
10.40.30.30:/volume1/recordings /mnt/nas1/recordings nfs4 rw,hard,_netdev 0 0
Acquire::http::Proxy "http://10.40.30.40:3128";
server 10.40.30.1 iburst

zcox@pbx1:~$ cat /etc/asterisk/rtp.conf
[general]
rtpstart=10000
rtpend=14999
strictrtp=yes
icesupport=no

zcox@pbx1:~$ cat /etc/asterisk/manager.conf
[general]
enabled = yes
port = 5038
bindaddr = 0.0.0.0

[callscribe]
secret = (removed)
deny = 0.0.0.0/0.0.0.0
permit = 0.0.0.0/0.0.0.0
read = call,dialplan,agent,cdr
write = originate,call,agent

zcox@pbx1:~$ cat /etc/asterisk/pjsip.conf
[global]
type=global
endpoint_identifier_order=ip,username,anonymous
user_agent=LPX

[transport-lan]
type=transport
protocol=udp
bind=10.40.30.10:5060
local_net=10.40.0.0/16
external_media_address=203.0.113.10        ; set-extaddr rewrites these two
external_signaling_address=203.0.113.10

;---- carrier, both SBCs
[orfv](!)
type=endpoint
transport=transport-lan
context=from-trunk
disallow=all
allow=ulaw
direct_media=no
rtp_symmetric=no
force_rport=yes
dtmf_mode=rfc4733
t38_udptl=no

[orfv-a](orfv)
aors=orfv-a
[orfv-a]
type=aor
contact=sip:192.0.2.10:5060
qualify_frequency=30
[orfv-a]
type=identify
endpoint=orfv-a
match=192.0.2.10

[orfv-b](orfv)
aors=orfv-b
[orfv-b]
type=aor
contact=sip:192.0.2.74:5060
qualify_frequency=30
[orfv-b]
type=identify
endpoint=orfv-b
match=192.0.2.74

;---- callers that match nothing above
[anonymous]
type=endpoint
transport=transport-lan
context=from-trunk
disallow=all
allow=ulaw,alaw
direct_media=no

;---- phones
[phone](!)
type=endpoint
transport=transport-lan
context=agents
disallow=all
allow=g722,ulaw
direct_media=no
rtp_symmetric=yes
force_rport=yes
rewrite_contact=yes
[phone-auth](!)
type=auth
auth_type=userpass
[phone-aor](!)
type=aor
max_contacts=1
remove_existing=yes
qualify_frequency=45
#include pjsip_phones.conf          ; 2001-2003 supervisors, 2101-2122 agents, 2151-2162 agents, 2204-2206 office, 2290 breakroom, 2901-2902 ata

zcox@pbx1:~$ cat /usr/local/sbin/set-extaddr
#!/bin/bash
# called from edge1 when the WAN changes
sed -i -E "s/^(external_(media|signaling)_address=)[0-9.]+/\1$1/" /etc/asterisk/pjsip.conf
asterisk -rx "module reload res_pjsip.so"

zcox@pbx1:~$ sudo find /mnt/nas1/recordings /var/spool/asterisk/monitor -newermt 2026-04-17 -name "*.wav" | wc -l
1183

==================== pbx2 ====================

zcox@pbx2:~$ cat /etc/debian_version; ip link show eno1 | tail -1; ip -br addr
12.10
    link/ether 0c:c4:7a:6e:16:89 brd ff:ff:ff:ff:ff:ff
lo               UNKNOWN        127.0.0.1/8 ::1/128
eno1             UP             10.40.30.12/24 2001:db8:5140:130:ec4:7aff:fe6e:1689/64 fe80::ec4:7aff:fe6e:1689/64

zcox@pbx2:~$ sudo nft list ruleset

zcox@pbx2:~$ cat /etc/keepalived/keepalived.conf
global_defs {
    router_id pbx2
    enable_script_security
    script_user root
}
vrrp_script chk_asterisk {
    script "/usr/local/sbin/chk-asterisk"
    interval 5
    fall 3
    rise 2
}
vrrp_instance PBX {
    state BACKUP
    interface eno1
    virtual_router_id 30
    priority 100
    advert_int 1
    authentication {
        auth_type PASS
        auth_pass (removed)
    }
    virtual_ipaddress {
        10.40.30.10/24 dev eno1
    }
    track_script {
        chk_asterisk
    }
    notify_master "/usr/local/sbin/pbx-role master"
    notify_backup "/usr/local/sbin/pbx-role standby"
    notify_fault  "/usr/local/sbin/pbx-role standby"
}

zcox@pbx2:~$ sudo ss -tulpn
Netid State  Local Address:Port    Process
udp   UNCONN 127.0.0.1:323         users:(("chronyd",pid=688))
tcp   LISTEN 0.0.0.0:443           users:(("nginx",pid=911))
tcp   LISTEN [::]:443              users:(("nginx",pid=911))
tcp   LISTEN 0.0.0.0:3306          users:(("mariadbd",pid=978))
tcp   LISTEN 0.0.0.0:22            users:(("sshd",pid=729))
tcp   LISTEN [::]:22               users:(("sshd",pid=729))
tcp   LISTEN 0.0.0.0:9100          users:(("node_exporter",pid=699))

zcox@pbx2:~$ cat /etc/cron.d/lpx
# copy dialplan, voicemail and prompts to the other box, only if this box holds the VIP
*/5 * * * * root ip -br addr show eno1 | grep -q 10.40.30.10/ && rsync -a -e "ssh -i /root/.ssh/pbxsync" /etc/asterisk/ /var/spool/asterisk/voicemail 10.40.30.11:/srv/sync/
# finished recordings go to the NAS
10 * * * * root ip -br addr show eno1 | grep -q 10.40.30.10/ && /usr/local/sbin/rec-move /var/spool/asterisk/monitor /mnt/nas1/recordings
0 5 * * 0 root apt-get -q update

zcox@pbx2:~$ grep -h '' /etc/mysql/mariadb.conf.d/60-repl.cnf; sudo mariadb -e 'show slave status\G' | egrep 'Master_Host|Running:|Behind'
[mariadb]
server_id=2
log_bin=mariadb-bin
bind-address=0.0.0.0
auto_increment_increment=2
auto_increment_offset=2
                   Master_Host: 10.40.30.11
              Slave_IO_Running: Yes
             Slave_SQL_Running: Yes
         Seconds_Behind_Master: 0
```

## sw-core1\_2026-04-17.txt

[Open the file](inputs/sw-core1_2026-04-17.txt) · text, 19 KB

```
sw-core1#terminal length 0
sw-core1#show clock
14:21:40.118 EDT Fri Apr 17 2026
sw-core1#show version | include Version|uptime|Model Number
Cisco IOS XE Software, Version 17.09.05
Cisco IOS Software [Cupertino], Catalyst L3 Switch Software (CAT9K_LITE_IOSXE), Version 17.9.5, RELEASE SOFTWARE (fc1)
sw-core1 uptime is 1 year, 8 weeks, 3 days, 5 hours, 2 minutes
Model Number                       : C9200L-48P-4G
sw-core1#show running-config
Building configuration...

Current configuration : 14022 bytes
!
! Last configuration change at 03:12:44 EST Tue Jan 13 2026 by admin
!
version 17.9
service timestamps debug datetime msec localtime
service timestamps log datetime msec localtime
no service password-encryption
!
hostname sw-core1
!
enable password 7 (removed)
!
no aaa new-model
clock timezone EST -5 0
clock summer-time EDT recurring
switch 1 provision c9200l-48p-4g
!
ip domain name losantivilleexchange.com
!
vtp mode transparent
!
username admin privilege 15 password 7 (removed)
username jbryant privilege 15 password 7 (removed)
!
spanning-tree mode rapid-pvst
spanning-tree extend system-id
!
vlan 10
 name VOICE
!
vlan 20
 name AGENTS
!
vlan 30
 name SERVERS
!
vlan 40
 name OFFICE
!
vlan 60
 name BUILDING
!
vlan 70
 name GUEST
!
vlan 99
 name MGMT
!
interface GigabitEthernet1/0/1
 description Agent position 1
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/2
 description Agent position 2
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/3
 description Agent position 3
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/4
 description Agent position 4
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/5
 description Agent position 5
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/6
 description Agent position 6
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/7
 description Agent position 7
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/8
 description Agent position 8
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/9
 description Agent position 9
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/10
 description Agent position 10
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/11
 description Agent position 11
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/12
 description Agent position 12
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/13
 description Agent position 13
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/14
 description Agent position 14
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/15
 description Agent position 15
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/16
 description Agent position 16
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/17
 description Agent position 17
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/18
 description Agent position 18
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/19
 description Agent position 19
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/20
 description Agent position 20
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/21
 description Agent position 21
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/22
 description Agent position 22
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/23
 description Training room
 switchport access vlan 20
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/24
 description Break room wall phone
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/25
 description Office 1
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/26
 description Office 2
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/27
 description Office 3
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/28
 description Office 4
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/29
 description Office 5
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/30
 description Office 6
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/31
 description Office 7
 switchport access vlan 40
 switchport mode access
 switchport voice vlan 10
 spanning-tree portfast
!
interface GigabitEthernet1/0/32
 description Label printer
 switchport access vlan 20
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/33
 description Copier
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/34
 description Time clock
 switchport access vlan 40
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/35
 description ATA1 fax and TAP modem
 switchport access vlan 10
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/36
 description UPS1
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/37
 description PBX1
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/38
 description PBX2
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/39
 description MSGDESK
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/40
 description PAGEGW
 switchport access vlan 30
 switchport mode access
!
interface GigabitEthernet1/0/41
 description NAS1
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/42
 description LOG1
 switchport access vlan 30
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/43
 description Fire panel IP comm
 switchport access vlan 60
 switchport mode access
!
interface GigabitEthernet1/0/44
 description Door controller
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/45
 description NVR1
 switchport access vlan 60
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/46
 description AP-1
 switchport trunk native vlan 99
 switchport trunk allowed vlan 40,70,99
 switchport mode trunk
!
interface GigabitEthernet1/0/47
 description JUMP1
 switchport access vlan 99
 switchport mode access
 spanning-tree portfast
!
interface GigabitEthernet1/0/48
 description edge1 eno3
 switchport mode trunk
!
interface GigabitEthernet1/1/1
!
interface GigabitEthernet1/1/2
!
interface GigabitEthernet1/1/3
!
interface GigabitEthernet1/1/4
!
interface Vlan1
 no ip address
 shutdown
!
interface Vlan99
 ip address 10.40.99.2 255.255.255.0
!
ip default-gateway 10.40.99.1
ip http server
ip http authentication local
ip http secure-server
ip ssh version 2
!
logging host 10.40.30.40
!
snmp-server community lpx-read RO
snmp-server community lpx-write RW
snmp-server location Gilbert Ave 2nd fl
!
line con 0
 stopbits 1
line vty 0 4
 password 7 (removed)
 login local
 transport input telnet ssh
line vty 5 15
 login local
 transport input telnet ssh
!
ntp server 10.40.99.1
!
end

sw-core1#show interfaces status
Port      Name               Status       Vlan       Duplex  Speed Type
Gi1/0/1   Agent position 1   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/2   Agent position 2   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/3   Agent position 3   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/4   Agent position 4   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/5   Agent position 5   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/6   Agent position 6   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/7   Agent position 7   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/8   Agent position 8   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/9   Agent position 9   connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/10  Agent position 10  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/11  Agent position 11  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/12  Agent position 12  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/13  Agent position 13  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/14  Agent position 14  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/15  Agent position 15  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/16  Agent position 16  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/17  Agent position 17  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/18  Agent position 18  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/19  Agent position 19  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/20  Agent position 20  connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/21  Agent position 21  notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/22  Agent position 22  notconnect   20           auto   auto 10/100/1000BaseTX
Gi1/0/23  Training room      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/24  Break room wall ph connected    10         a-full a-1000 10/100/1000BaseTX
Gi1/0/25  Office 1           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/26  Office 2           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/27  Office 3           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/28  Office 4           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/29  Office 5           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/30  Office 6           connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/31  Office 7           notconnect   40           auto   auto 10/100/1000BaseTX
Gi1/0/32  Label printer      connected    20         a-full a-1000 10/100/1000BaseTX
Gi1/0/33  Copier             connected    40         a-full a-1000 10/100/1000BaseTX
Gi1/0/34  Time clock         connected    40         a-full  a-100 10/100/1000BaseTX
Gi1/0/35  ATA1 fax and TAP m connected    10         a-full  a-100 10/100/1000BaseTX
Gi1/0/36  UPS1               connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/37  PBX1               connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/38  PBX2               connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/39  MSGDESK            connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/40  PAGEGW             connected    30         a-full  a-100 10/100/1000BaseTX
Gi1/0/41  NAS1               connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/42  LOG1               connected    30         a-full a-1000 10/100/1000BaseTX
Gi1/0/43  Fire panel IP comm connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/44  Door controller    connected    60         a-full  a-100 10/100/1000BaseTX
Gi1/0/45  NVR1               connected    60         a-full a-1000 10/100/1000BaseTX
Gi1/0/46  AP-1               connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/0/47  JUMP1              connected    99         a-full a-1000 10/100/1000BaseTX
Gi1/0/48  edge1 eno3         connected    trunk      a-full a-1000 10/100/1000BaseTX
Gi1/1/1                      notconnect   1            auto   auto Not Present
Gi1/1/2                      notconnect   1            auto   auto Not Present
Gi1/1/3                      notconnect   1            auto   auto Not Present
Gi1/1/4                      notconnect   1            auto   auto Not Present

sw-core1#show mac address-table dynamic
          Mac Address Table
-------------------------------------------

Vlan    Mac Address       Type        Ports
----    -----------       --------    -----
  10    000b.82c0.7eb4    DYNAMIC     Gi1/0/35
  10    805e.c003.070b    DYNAMIC     Gi1/0/7
  10    805e.c019.9720    DYNAMIC     Gi1/0/17
  10    805e.c020.9d4f    DYNAMIC     Gi1/0/12
  10    805e.c022.cb38    DYNAMIC     Gi1/0/13
  10    805e.c028.4e99    DYNAMIC     Gi1/0/30
  10    805e.c031.8f40    DYNAMIC     Gi1/0/16
  10    805e.c03c.e271    DYNAMIC     Gi1/0/10
  10    805e.c03e.90f1    DYNAMIC     Gi1/0/8
  10    805e.c05a.2411    DYNAMIC     Gi1/0/4
  10    805e.c05a.cd41    DYNAMIC     Gi1/0/24
  10    805e.c05e.345c    DYNAMIC     Gi1/0/5
  10    805e.c05e.9bce    DYNAMIC     Gi1/0/20
  10    805e.c074.b7b3    DYNAMIC     Gi1/0/29
  10    805e.c088.b666    DYNAMIC     Gi1/0/11
  10    805e.c08c.76b2    DYNAMIC     Gi1/0/15
  10    805e.c099.6234    DYNAMIC     Gi1/0/27
  10    805e.c0a8.56e2    DYNAMIC     Gi1/0/9
  10    805e.c0c3.38c3    DYNAMIC     Gi1/0/25
  10    805e.c0c8.ee20    DYNAMIC     Gi1/0/26
  10    805e.c0cd.a41a    DYNAMIC     Gi1/0/28
  10    805e.c0d3.c4b6    DYNAMIC     Gi1/0/6
  10    805e.c0d6.7f02    DYNAMIC     Gi1/0/3
  10    805e.c0d6.efcf    DYNAMIC     Gi1/0/1
  10    805e.c0e1.5e16    DYNAMIC     Gi1/0/19
  10    805e.c0e9.41d2    DYNAMIC     Gi1/0/2
  10    805e.c0f4.40ea    DYNAMIC     Gi1/0/14
  10    805e.c0f9.a6dc    DYNAMIC     Gi1/0/18
  10    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  20    0007.4d52.ed29    DYNAMIC     Gi1/0/32
  20    805e.c031.8f40    DYNAMIC     Gi1/0/16
  20    805e.c05a.2411    DYNAMIC     Gi1/0/4
  20    805e.c0a8.56e2    DYNAMIC     Gi1/0/9
  20    805e.c0f9.a6dc    DYNAMIC     Gi1/0/18
  20    8cec.4b08.257a    DYNAMIC     Gi1/0/2
  20    8cec.4b0a.c2f7    DYNAMIC     Gi1/0/19
  20    8cec.4b21.442b    DYNAMIC     Gi1/0/23
  20    8cec.4b24.f6c0    DYNAMIC     Gi1/0/7
  20    8cec.4b27.65df    DYNAMIC     Gi1/0/10
  20    8cec.4b3e.e186    DYNAMIC     Gi1/0/3
  20    8cec.4b40.87bb    DYNAMIC     Gi1/0/4
  20    8cec.4b48.efdd    DYNAMIC     Gi1/0/23
  20    8cec.4b56.c518    DYNAMIC     Gi1/0/17
  20    8cec.4b5b.b826    DYNAMIC     Gi1/0/12
  20    8cec.4b6d.4d56    DYNAMIC     Gi1/0/8
  20    8cec.4b7a.420f    DYNAMIC     Gi1/0/11
  20    8cec.4b89.2d2c    DYNAMIC     Gi1/0/15
  20    8cec.4b95.6368    DYNAMIC     Gi1/0/14
  20    8cec.4b98.c585    DYNAMIC     Gi1/0/23
  20    8cec.4baa.be00    DYNAMIC     Gi1/0/13
  20    8cec.4bbf.0583    DYNAMIC     Gi1/0/18
  20    8cec.4bc0.95a7    DYNAMIC     Gi1/0/23
  20    8cec.4bc4.b27c    DYNAMIC     Gi1/0/1
  20    8cec.4bce.9b1b    DYNAMIC     Gi1/0/9
  20    8cec.4bd8.27e1    DYNAMIC     Gi1/0/16
  20    8cec.4bdb.3206    DYNAMIC     Gi1/0/23
  20    8cec.4be1.cce1    DYNAMIC     Gi1/0/20
  20    8cec.4be9.9a8d    DYNAMIC     Gi1/0/5
  20    8cec.4beb.3642    DYNAMIC     Gi1/0/6
  20    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  30    0011.3201.7e77    DYNAMIC     Gi1/0/41
  30    00d0.c97c.c326    DYNAMIC     Gi1/0/40
  30    0cc4.7a58.45ac    DYNAMIC     Gi1/0/37
  30    0cc4.7a6e.1689    DYNAMIC     Gi1/0/38
  30    3c52.8235.ea4d    DYNAMIC     Gi1/0/39
  30    a036.9fc7.7637    DYNAMIC     Gi1/0/42
  30    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  40    0004.a337.d108    DYNAMIC     Gi1/0/34
  40    5838.7956.9be4    DYNAMIC     Gi1/0/33
  40    805e.c099.6234    DYNAMIC     Gi1/0/27
  40    8cec.4b0f.99ad    DYNAMIC     Gi1/0/25
  40    8cec.4b24.e3f7    DYNAMIC     Gi1/0/26
  40    8cec.4b73.a9cb    DYNAMIC     Gi1/0/46
  40    8cec.4b77.5f3b    DYNAMIC     Gi1/0/46
  40    8cec.4b7c.fea5    DYNAMIC     Gi1/0/46
  40    8cec.4b82.95bf    DYNAMIC     Gi1/0/30
  40    8cec.4bb3.cd70    DYNAMIC     Gi1/0/29
  40    8cec.4bcd.ddce    DYNAMIC     Gi1/0/28
  40    8cec.4be3.0841    DYNAMIC     Gi1/0/27
  40    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  60    0006.8ec5.c54d    DYNAMIC     Gi1/0/44
  60    0040.8475.c436    DYNAMIC     Gi1/0/43
  60    00c0.b752.c0f1    DYNAMIC     Gi1/0/36
  60    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  60    c056.e3f5.6b04    DYNAMIC     Gi1/0/45
  70    8c79.f516.f6fe    DYNAMIC     Gi1/0/46
  70    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
  70    f018.980d.4eb9    DYNAMIC     Gi1/0/46
  70    f018.987b.cfe6    DYNAMIC     Gi1/0/46
  70    f018.98b5.811a    DYNAMIC     Gi1/0/46
  70    f018.98fa.af32    DYNAMIC     Gi1/0/46
  99    7845.587f.a327    DYNAMIC     Gi1/0/46
  99    8cec.4bd0.7d70    DYNAMIC     Gi1/0/47
  99    a036.9fc9.8c8a    DYNAMIC     Gi1/0/48
Total Mac Addresses for this criterion: 94

sw-core1#show ip dhcp snooping
Switch DHCP snooping is disabled
Switch DHCP gleaning is disabled
DHCP snooping is configured on following VLANs:
none
sw-core1#show ip arp inspection vlan 10,20,30,40

Source Mac Validation      : Disabled
Destination Mac Validation : Disabled
IP Address Validation      : Disabled

 Vlan     Configuration    Operation   ACL Match          Static ACL
 ----     -------------    ---------   ---------          ----------
   10     Disabled         Inactive
   20     Disabled         Inactive
   30     Disabled         Inactive
   40     Disabled         Inactive
sw-core1#dir flash: | include free
1955876864 bytes total (1203765248 bytes free)
sw-core1#
```
