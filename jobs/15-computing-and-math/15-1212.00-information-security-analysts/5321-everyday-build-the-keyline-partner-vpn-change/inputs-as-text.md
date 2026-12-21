# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Keyline\_VPN\_parameter\_sheet.xlsx

[Open the file](inputs/Keyline_VPN_parameter_sheet.xlsx) · Excel workbook, 8 KB

**Sheet: VPN parameters**

| KEYLINE DOCUMENT SERVICES, LLC |   |   |   |
|---|---|---|---|
| Site-to-site VPN parameter sheet  \|  Form NS-07 rev 5 |   |   |   |
| Customer completes the shaded cells and returns the sheet. We build our side from the "Agreed" column and the Traffic tab. |   |   |   |
| A. Contacts and gateways |   |   |   |
| Item | Keyline | Customer |   |
| Company | Keyline Document Services, LLC, Johnson City, TN |   |   |
| Technical contact | Victoria Fontenot, Network Administrator |   |   |
| Phone | 423-555-0148 (cell 423-555-0171 for the cutover) |   |   |
| Gateway make / model / software | Palo Alto PA-1410 pair, PAN-OS 11.1 |   |   |
| Gateway public IP | 203.0.113.86 |   |   |
| Gateway behind NAT? | No |   |   |
| IKE identity type and value | IP address, 203.0.113.86 |   |   |
| B. Phase 1 (IKE) |   |   |   |
| Item | Keyline supports | Customer requires | Agreed |
| IKE version | IKEv2 only |   |   |
| Authentication | Pre-shared key |   |   |
| Encryption | AES-256-GCM, AES-256-CBC |   |   |
| Integrity | None with GCM; SHA-384 or SHA-256 with CBC |   |   |
| PRF | SHA-384, SHA-256 |   |   |
| DH group | 14, 19, 20 |   |   |
| Lifetime | Any (our default is 8 hours) |   |   |
| Dead peer detection | Yes, any interval |   |   |
| C. Phase 2 (IPsec) |   |   |   |
| Item | Keyline supports | Customer requires | Agreed |
| Protocol / mode | ESP, tunnel |   |   |
| Encryption | AES-256-GCM, AES-256-CBC |   |   |
| Authentication | None with GCM; SHA-256 with CBC |   |   |
| PFS group | 14, 19, 20 |   |   |
| Lifetime (time) | Any (our default is 1 hour) |   |   |
| Lifetime (data) | Not used by default |   |   |
| D. Encryption domains (addresses as seen inside the tunnel) |   |   |   |
| Item | Keyline | Customer |   |
| Network 1 | 192.168.214.0/26  Keying workstations (60 seats) |   |   |
| Network 2 | 192.168.214.77/32  Batch server KDSBATCH2 |   |   |
| Network 3 |   |   |   |
| Notes | These are after our own NAT. Please do not send us anything from another range. |   |   |
| E. Proxy IDs (one line per selector pair; we enter these exactly) |   |   |   |
| Proxy ID | Keyline (local) | Customer (remote) | Protocol |
| KDS-1 |   |   |   |
| KDS-2 |   |   |   |
| KDS-3 |   |   |   |
| KDS-4 |   |   |   |
| F. Pre-shared key and cutover |   |   |   |
| Item | Keyline | Customer |   |
| Key exchange | By phone only. Victoria will be on her cell. |   |   |
| Cutover | Thu 17 Dec 2026, 22:00-23:59 Eastern works for us |   |   |

**Sheet: Traffic**

| Traffic allowed through the tunnel |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Customer completes. Use the addresses as seen inside the tunnel. One line per source/destination pair. |   |   |   |   |   |   |
| # | Started by (Keyline / Customer) | Source IP | Destination IP | Protocol | Destination port(s) | Purpose |
| 1 |   |   |   |   |   |   |
| 2 |   |   |   |   |   |   |
| 3 |   |   |   |   |   |   |
| 4 |   |   |   |   |   |   |
| 5 |   |   |   |   |   |   |
| 6 |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |

## NET-STD-014\_Partner\_VPN\_Standard.docx

[Open the file](inputs/NET-STD-014_Partner_VPN_Standard.docx) · Word document, 39 KB

| Number      | Version | Effective  | Owner                        | Approved by       |
|-------------|---------|------------|------------------------------|-------------------|
| NET-STD-014 | 4.2     | 2026-07-01 | Keoni Lane, Network Security | Clyde Moore, CISO |

#### 1. Scope

Covers every IPsec tunnel between the edge firewalls (rke-edge, gso-edge) and an outside company. Remote access VPN is in NET-STD-011.

#### 2. Encryption

Use the preferred column whenever the partner can support it. The fallback needs a signed exception from the CISO before the change is submitted.

| Setting                        | Preferred                                    | Fallback (exception)         |
|--------------------------------|----------------------------------------------|------------------------------|
| IKE version                    | IKEv2                                        | IKEv2                        |
| Phase 1 encryption / integrity | AES-256-GCM / none                           | AES-256-CBC / SHA-256        |
| PRF                            | SHA-384                                      | SHA-256                      |
| Phase 1 DH group               | 20                                           | 14                           |
| Phase 1 lifetime               | 86,400 seconds                               | 86,400 seconds               |
| Phase 2 encryption / integrity | ESP AES-256-GCM / none                       | ESP AES-256-CBC / SHA-256    |
| Phase 2 PFS                    | Group 20                                     | Group 14                     |
| Phase 2 lifetime               | 3,600 seconds, no data limit                 | 3,600 seconds, no data limit |
| Dead peer detection            | 10 second interval, 2 second retry           | Same                         |
| Authentication                 | Pre-shared key, 40 random characters or more | Same                         |

IKEv1, 3DES, SHA-1 and DH groups 1, 2, 5 and 24 are not allowed. The shared IKE policies and IPsec proposals on the firewalls already match this table. Use them; do not create one per partner.

The pre-shared key never goes in a ticket, a script, a form or an email. Scripts carry the placeholder \<PSK\>. The engineer in the change window generates the key and reads it to the partner by phone.

#### 3. Addressing

- Each partner gets one /28 from the partner NAT register. Take the lowest block marked Free. Held blocks stay held until the date in the notes.

- Our hosts are translated one to one into the block, starting at the first usable address, in the order the hosts first appear in the connectivity request. Leave out hosts on withdrawn lines.

- Partners never see a real internal address. Anything sent to a partner shows NAT addresses only.

- Partner networks must not overlap any range in the register. If they do, the partner translates on their side.

- The encryption domain is our whole /28 to each partner network, one crypto ACL line per partner network. The firewall rules do the narrowing down.

- Each partner network gets its own static route to the ISP gateway on outside. Without it the RFC 1918 summary routes win and traffic goes to the core.

#### 4. Firewall rules

The edge pairs run "no sysopt connection permit-vpn", so decrypted partner traffic is checked by the outside ACL like any other inbound traffic.

- One rule per approved flow, in the ACL of the interface where the connection starts. No rule for the return direction.

- Named source, destination and port. No "any", no "permit ip", no whole NAT block.

- Interface ACLs use the real address of our host. Crypto ACLs use the NAT address.

- Every partner rule ends in "log". Start the partner's group of rules with a remark: tag and change number.

- New rules go at the end of the PARTNER VPN section, above the next section remark. Never below a deny.

- Add the peer to PARTNER-PEERS or IKE will not reach the firewall.

- Data inside the tunnel still uses an encrypted protocol (TLS or SSH). Monitoring ping is the one exception.

- Every tunnel carries a ping from SRV-NMS01 to one partner host.

#### 5. Names

TAG is the short partner name used in the register and in every object name.

| Item                            | Pattern                                                                                             | Example            |
|---------------------------------|-----------------------------------------------------------------------------------------------------|--------------------|
| Partner host or network         | P-TAG-name                                                                                          | P-PAYROLL-BATCH    |
| All partner networks            | PG-TAG                                                                                              | PG-PAYROLL         |
| Our NAT block                   | N-TAG-BLOCK                                                                                         | N-PAYROLL-BLOCK    |
| Our host after NAT              | N-TAG-host                                                                                          | N-PAYROLL-B2B-SFTP |
| Our host, real address          | SRV-host (reuse if it exists)                                                                       | SRV-B2B-SFTP       |
| Port group, if a rule needs one | SVC-TAG-name                                                                                        | SVC-PAYROLL-WEB    |
| Crypto ACL                      | VPN-TAG                                                                                             | VPN-PAYROLL        |
| Group policy                    | GP-TAG                                                                                              | GP-PAYROLL         |
| Crypto map entry                | OUTSIDE_MAP, next ten above the highest number in use on that edge. Retired numbers are not reused. | OUTSIDE_MAP 50     |

#### 6. Change script

One plain text file that the on-call engineer can paste into the active unit, one section at a time, in order. Nothing should need editing except the key. Comment lines start with "!". Sections in this order:

1.  Header: change number, firewall, partner, peer, author, date, and the NAT assignments.

2.  Pre-checks: active unit, failover state, saved copy of the running config, and that the names and numbers about to be used are free.

3.  Configuration.

4.  Verification: IKE and IPsec state, plus a check for each flow.

5.  Backout: removes everything the change added, nothing else, in an order the firewall will accept.

Turn logging to the terminal on if it helps, and turn it off again. Save the config at the end of verification, once every check has passed. Backout is only pasted if something fails.

#### 7. Revision history

| Version | Date       | By         | Change                                                               |
|---------|------------|------------|----------------------------------------------------------------------|
| 4.2     | 2026-07-01 | K. Lane    | DH group 20 is now preferred, was 19. Fallback needs CISO sign-off.  |
| 4.1     | 2025-02-11 | J. Kealoha | Hold period for released NAT blocks set to 12 months.                |
| 4.0     | 2023-04-18 | J. Kealoha | IKEv1 removed. Edge rules moved from VPN filters to the outside ACL. |

## RITM0091847\_connectivity\_request.pdf

[Open the file](inputs/RITM0091847_connectivity_request.pdf) · PDF, 4 KB

```
RITM0091847   Partner connectivity request
Requested by
Helen Snyder, Billing Operations
Opened
2026-11-24 09:12
Partner
Keyline Document Services, LLC (tag KEYLINE)
State
Approved, waiting on build
Type
New site-to-site VPN, Roanoke edge (rke-edge-fw01)
Change
CHG0049377
Needed by
2027-01-04, first live keying shift
Contract
VND-2026-0418, 3 years
Data
Bills of lading, consignee names and addresses, freight charges. Class:
Confidential
Approvals
T. Estrada (IBM i) 12/02; J. Olson (Imaging) 12/03; K. Lane
(Network Security) 12/07
Business need. Keyline takes over second- and third-shift bill entry. Their clerks look at the scanned bill of lading in our image viewer and key the bill on the IBM i. Overflow bills go to them
as a batch of images overnight, and the keyed file comes back by 05:00.
Flows
Line
Started by
Source
Destination
Protocol / port
Used for
Status
1
Keyline
Keying workstations,
192.168.214.0/26
Image viewer, SRV-IMGVIEW,
10.12.20.40 (inside)
TCP 443
View scanned bills in the browser
Approved
2
Keyline
Keying workstations,
192.168.214.0/26
IBM i, SRV-IBMI-PROD, 10.12.8.10
(inside)
TCP 992, 9470,
9475, 9476
5250 sessions over TLS plus the
TLS host servers Access Client
Solutions needs
Approved
3
Tinker Creek
Image export server,
SRV-IMGEXP01, 10.12.20.52
(inside)
Batch server KDSBATCH2,
192.168.214.77
TCP 10022
SFTP push of overnight image
batches. Keyline runs SFTP on
10022
Approved
4
Keyline
Batch server KDSBATCH2,
192.168.214.77
Image share, SRV-IMGFS02,
10.12.20.58 (inside)
TCP 445
Drop keyed files on the share
Withdrawn
12/03, replaced
by line 5
5
Keyline
Batch server KDSBATCH2,
192.168.214.77
File transfer gateway, SRV-B2B-SFTP,
10.12.60.15 (b2b)
TCP 22
SFTP return of keyed bill files
Approved
6
Tinker Creek
Monitoring poller, SRV-NMS01,
10.12.4.21 (inside)
Batch server KDSBATCH2,
192.168.214.77
ICMP echo
Tunnel monitoring
Approved
Work notes
When
Who
Note
2026-12-07 16:20
Keoni Lane
Approved. Added line 6 for monitoring. Keyline networks look clear of ours.
2026-12-03 10:41
Jorge Olson
Approved for the viewer and the export server. I do not want an outside company on the image share, so line 4 is out. Helen and I agreed
they return files through the transfer gateway, see line 5.
2026-12-02 14:05
Tuan Estrada
Approved. Keyline profiles are limited to the bill entry menu. Client connections are set to the standard ports, so the port mapper on 449 is
not needed. Nothing on 23.
2026-11-24 09:12
Helen Snyder
60 clerks to start, weekdays 15:00 to 07:00.
```

## partner\_nat\_register.xlsx

[Open the file](inputs/partner_nat_register.xlsx) · Excel workbook, 10 KB

**Sheet: NAT blocks**

| Partner NAT register - 172.31.240.0/22 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Owner: Network Security. One /28 per partner. Statuses: In use / Held / Reserved / Free. |   |   |   |   |   |   |   |   |   |   |
| Block | Status | Partner tag | Partner | Edge | Crypto map seq | Peer IP | Change | Assigned | By | Notes |
| 172.31.240.0/28 | Reserved |   |   |   |   |   |   |   |   | Infrastructure, not for partners |
| 172.31.240.16/28 | In use | FUELCARD | Shenandoah Fuel Card Services | rke-edge | 10 | 203.0.113.12 | CHG0031108 | 2021-08-17 | JKealoha | DH14/CBC exception SEC-EX-0112, their firewall is old. Replace by 2027-06 |
| 172.31.240.32/28 | In use | LOCKBOX | Commonwealth Lockbox &amp; Remittance | rke-edge | 20 | 203.0.113.41 | CHG0036542 | 2022-11-08 | JKealoha |   |
| 172.31.240.48/28 | Held | NORWOOD | Norwood Claims Adjusters | rke-edge | 30 | 203.0.113.58 | CHG0038120 | 2023-05-09 | JKealoha | Tunnel removed 2026-03-02 (CHG0047015). Hold to 2027-03-02 |
| 172.31.240.64/28 | In use | DRAYEX | Piedmont Drayage Exchange | rke-edge | 40 | 192.0.2.77 | CHG0039917 | 2023-10-03 | JKealoha |   |
| 172.31.240.80/28 | In use | CHASSIS | Old Dominion Chassis Pool | gso-edge | 10 | 192.0.2.18 | CHG0040233 | 2023-11-14 | JKealoha |   |
| 172.31.240.96/28 | In use | PAYROLL | Ridgeview Payroll Partners | rke-edge | 50 | 203.0.113.150 | CHG0042260 | 2024-05-21 | JKealoha |   |
| 172.31.240.112/28 | In use | BROKER1 | Lakefront Customs Brokerage | gso-edge | 20 | 192.0.2.91 | CHG0042719 | 2024-07-23 | JKealoha |   |
| 172.31.240.128/28 | In use | RETREAD | Tri-Cities Tire &amp; Retread | rke-edge | 60 | 192.0.2.133 | CHG0044075 | 2024-10-15 | JKealoha | DH14/CBC exception SEC-EX-0127, their firewall is old. Replace by 2027-06 |
| 172.31.240.144/28 | Held | CLAIMSTPA | Summit Risk TPA | gso-edge | 30 | 192.0.2.104 | CHG0045108 | 2025-01-21 | JKealoha | Vendor changed. Removed 2026-08-18 (CHG0048466). Hold to 2027-08-18 |
| 172.31.240.160/28 | In use | WEIGH | Interstate Weigh Data Exchange | gso-edge | 40 | 192.0.2.160 | CHG0045990 | 2025-05-13 | KHunter |   |
| 172.31.240.176/28 | In use | TELEM | Halcyon Fleet Telematics | rke-edge | 70 | 203.0.113.201 | CHG0046831 | 2025-09-30 | KHunter |   |
| 172.31.240.192/28 | In use | UNIFORM | Star City Uniform &amp; Linen | gso-edge | 50 | 192.0.2.177 | CHG0047302 | 2026-04-07 | KHunter | Timeclock feed only |
| 172.31.240.208/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.240.224/28 | In use | CARRIER2 | Great Plains Interline Freight | gso-edge | 60 | 203.0.113.222 | CHG0047731 | 2026-05-19 | KHunter | Asked for a /27, uses this block and the next one |
| 172.31.240.240/28 | In use | CARRIER2 | Great Plains Interline Freight | gso-edge | 60 | 203.0.113.222 | CHG0047731 | 2026-05-19 | KHunter | Second half of the /27 |
| 172.31.241.0/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.16/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.32/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.48/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.64/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.80/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.96/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.112/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.128/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.144/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.160/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.176/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.192/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.208/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.224/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.241.240/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.0/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.16/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.32/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.48/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.64/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.80/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.96/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.112/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.128/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.144/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.160/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.176/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.192/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.208/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.224/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.242.240/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.0/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.16/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.32/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.48/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.64/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.80/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.96/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.112/28 | Free |   |   |   |   |   |   |   |   |   |
| 172.31.243.128/28 | Free |   |   |   |   |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Ranges in use**

| Private ranges already in use - check partner networks against this |   |   |
|---|---|---|
| Range | Used by | Type |
| 10.12.0.0/16 | Roanoke data center and HQ | Internal |
| 10.13.0.0/16 | Greensboro DR | Internal |
| 10.20.0.0/14 | Terminals, 118 sites | Internal |
| 10.40.0.0/16 | Terminal yard wireless and scales | Internal |
| 172.16.0.0/16 | Shop and maintenance network | Internal |
| 172.31.240.0/22 | Partner NAT blocks | Internal |
| 192.168.0.0/18 | Old terminal LANs, being renumbered | Internal |
| 10.212.40.0/28 | FUELCARD | Partner |
| 172.20.118.14/32 | LOCKBOX | Partner |
| 172.20.118.32/29 | LOCKBOX | Partner |
| 10.231.7.20/31 | DRAYEX | Partner |
| 192.168.77.25/32 | PAYROLL | Partner |
| 172.27.30.0/27 | RETREAD | Partner |
| 10.244.16.0/29 | TELEM | Partner |
| 10.244.17.10/32 | TELEM | Partner |
| 10.201.3.16/28 | CHASSIS | Partner |
| 172.22.40.8/29 | BROKER1 | Partner |
| 10.226.0.64/27 | WEIGH | Partner |
| 192.168.140.12/32 | UNIFORM | Partner |
| 172.18.64.0/23 | CARRIER2 | Partner |

## rke-edge-fw01\_running-config\_2026-12-09.txt

[Open the file](inputs/rke-edge-fw01_running-config_2026-12-09.txt) · text, 24 KB

```
: Saved
:
: Serial Number: JMX2719X0QH
: Hardware:   FPR-3120, 110592 MB RAM, CPU AMD EPYC 7272 2900 MHz, 1 CPU (24 cores)
: Written by rancid at 02:14:07.311 EST Wed Dec 9 2026
:
ASA Version 9.20(3)4
!
hostname rke-edge-fw01
domain-name tinkercreekmf.com
enable password ***** pbkdf2
service-module 0 keepalive-timeout 4
service-module 0 keepalive-counter 6
names
no mac-address auto
ip local pool RAVPN-POOL-A 10.12.192.10-10.12.199.250 mask 255.255.248.0
!
interface Ethernet1/1
 description OUTSIDE uplink to rke-isp-sw01 (pri)
 nameif outside
 security-level 0
 ip address 198.51.100.10 255.255.255.224 standby 198.51.100.11
!
interface Ethernet1/2
 description B2B DMZ - partner file transfer
 nameif b2b
 security-level 50
 ip address 10.12.60.1 255.255.255.0 standby 10.12.60.2
!
interface Ethernet1/3
 description PUBLIC DMZ - web and mail relay
 nameif dmz
 security-level 40
 ip address 10.12.50.1 255.255.255.0 standby 10.12.50.2
!
interface Ethernet1/4
 description INSIDE to rke-core-01/02 (Po14)
 nameif inside
 security-level 100
 ip address 10.12.0.4 255.255.255.248 standby 10.12.0.5
!
interface Ethernet1/5
 shutdown
 no nameif
 no security-level
 no ip address
!
interface Ethernet1/6
 shutdown
 no nameif
 no security-level
 no ip address
!
interface Ethernet1/7
 description FAILOVER LINK - do not touch
!
interface Ethernet1/8
 description STATE LINK
!
interface Management1/1
 management-only
 nameif mgmt
 security-level 100
 ip address 10.12.2.14 255.255.255.0 standby 10.12.2.15
!
boot system disk0:/cisco-asa-fp3k.9.20.3.4.SPA
ftp mode passive
clock timezone EST -5
clock summer-time EDT recurring
dns domain-lookup inside
dns server-group DefaultDNS
 name-server 10.12.4.10 inside
 name-server 10.12.4.11 inside
 domain-name tinkercreekmf.com
same-security-traffic permit intra-interface
object network SRV-IBMI-PROD
 host 10.12.8.10
 description TCPROD IBM i freight billing
object network SRV-NMS01
 host 10.12.4.21
 description Network monitoring poller
object network SRV-EDI01
 host 10.12.20.31
 description EDI translator
object network SRV-FUEL01
 host 10.12.20.36
 description Fuel card reconciliation
object network SRV-PAYROLL01
 host 10.12.16.22
 description Driver payroll interface
object network SRV-TELEM01
 host 10.12.24.14
 description Telematics collector
object network SRV-TIREWEB
 host 10.12.20.44
 description Shop tire inventory portal
object network SRV-B2B-SFTP
 host 10.12.60.15
 description B2B managed file transfer gateway (GoAnywhere)
object network SRV-B2B-AS2
 host 10.12.60.20
 description B2B AS2 listener
object network SRV-WWW-VIP
 host 10.12.50.20
 description Public site and shipment tracking VIP
object network SRV-MAILGW1
 host 10.12.50.31
 description Inbound mail relay
object network SRV-MAILGW2
 host 10.12.50.32
 description Inbound mail relay
object network SRV-DNS1
 host 10.12.4.10
object network SRV-DNS2
 host 10.12.4.11
object network SRV-PROXY-VIP
 host 10.12.4.80
 description Outbound web proxy
object network NET-RAVPN
 subnet 10.12.192.0 255.255.248.0
 description Remote access VPN pool
object network PUB-WWW
 host 198.51.100.14
object network PUB-B2B
 host 198.51.100.15
object network PUB-MAIL1
 host 198.51.100.16
object network PUB-MAIL2
 host 198.51.100.17
object network P-FUELCARD-APP
 subnet 10.212.40.0 255.255.255.240
 description Shenandoah Fuel Card Services
object network N-FUELCARD-BLOCK
 subnet 172.31.240.16 255.255.255.240
 description NAT block for Shenandoah Fuel Card Services
object network N-FUELCARD-FUEL01
 host 172.31.240.17
object network N-FUELCARD-NMS01
 host 172.31.240.18
object network P-LOCKBOX-SFTP
 host 172.20.118.14
 description Commonwealth Lockbox & Remittance
object network P-LOCKBOX-IMG
 subnet 172.20.118.32 255.255.255.248
 description Commonwealth Lockbox & Remittance
object network N-LOCKBOX-BLOCK
 subnet 172.31.240.32 255.255.255.240
 description NAT block for Commonwealth Lockbox & Remittance
object network N-LOCKBOX-B2B-SFTP
 host 172.31.240.33
object network N-LOCKBOX-IBMI-PROD
 host 172.31.240.34
object network N-LOCKBOX-NMS01
 host 172.31.240.35
object network P-DRAYEX-EDI
 subnet 10.231.7.20 255.255.255.254
 description Piedmont Drayage Exchange
object network N-DRAYEX-BLOCK
 subnet 172.31.240.64 255.255.255.240
 description NAT block for Piedmont Drayage Exchange
object network N-DRAYEX-EDI01
 host 172.31.240.65
object network N-DRAYEX-NMS01
 host 172.31.240.66
object network P-PAYROLL-BATCH
 host 192.168.77.25
 description Ridgeview Payroll Partners
object network N-PAYROLL-BLOCK
 subnet 172.31.240.96 255.255.255.240
 description NAT block for Ridgeview Payroll Partners
object network N-PAYROLL-PAYROLL01
 host 172.31.240.97
object network N-PAYROLL-B2B-SFTP
 host 172.31.240.98
object network N-PAYROLL-NMS01
 host 172.31.240.99
object network P-RETREAD-SHOP
 subnet 172.27.30.0 255.255.255.224
 description Tri-Cities Tire & Retread
object network N-RETREAD-BLOCK
 subnet 172.31.240.128 255.255.255.240
 description NAT block for Tri-Cities Tire & Retread
object network N-RETREAD-TIREWEB
 host 172.31.240.129
object network N-RETREAD-NMS01
 host 172.31.240.130
object network P-TELEM-API
 subnet 10.244.16.0 255.255.255.248
 description Halcyon Fleet Telematics
object network P-TELEM-MQ
 host 10.244.17.10
 description Halcyon Fleet Telematics
object network N-TELEM-BLOCK
 subnet 172.31.240.176 255.255.255.240
 description NAT block for Halcyon Fleet Telematics
object network N-TELEM-TELEM01
 host 172.31.240.177
object network N-TELEM-NMS01
 host 172.31.240.178
object-group network RFC1918
 network-object 10.0.0.0 255.0.0.0
 network-object 172.16.0.0 255.240.0.0
 network-object 192.168.0.0 255.255.0.0
object-group network GRP-MAILGW
 network-object object SRV-MAILGW1
 network-object object SRV-MAILGW2
object-group network GRP-DNS
 network-object object SRV-DNS1
 network-object object SRV-DNS2
object-group network PARTNER-PEERS
 description IKE peers allowed to reach the outside interface
 network-object host 203.0.113.12
 network-object host 203.0.113.41
 network-object host 192.0.2.77
 network-object host 203.0.113.150
 network-object host 192.0.2.133
 network-object host 203.0.113.201
object-group network PG-FUELCARD
 description Shenandoah Fuel Card Services - all networks in tunnel
 network-object object P-FUELCARD-APP
object-group network PG-LOCKBOX
 description Commonwealth Lockbox & Remittance - all networks in tunnel
 network-object object P-LOCKBOX-SFTP
 network-object object P-LOCKBOX-IMG
object-group network PG-DRAYEX
 description Piedmont Drayage Exchange - all networks in tunnel
 network-object object P-DRAYEX-EDI
object-group network PG-PAYROLL
 description Ridgeview Payroll Partners - all networks in tunnel
 network-object object P-PAYROLL-BATCH
object-group network PG-RETREAD
 description Tri-Cities Tire & Retread - all networks in tunnel
 network-object object P-RETREAD-SHOP
object-group network PG-TELEM
 description Halcyon Fleet Telematics - all networks in tunnel
 network-object object P-TELEM-API
 network-object object P-TELEM-MQ
object-group service SVC-WEB tcp
 port-object eq www
 port-object eq https
access-list outside_access_in remark === PUBLIC SERVICES ===
access-list outside_access_in extended permit tcp any object SRV-WWW-VIP object-group SVC-WEB
access-list outside_access_in extended permit tcp any object-group GRP-MAILGW eq smtp
access-list outside_access_in extended permit tcp any object SRV-B2B-AS2 eq https log
access-list outside_access_in remark === PARTNER VPN ===
access-list outside_access_in remark LOCKBOX CHG0036542
access-list outside_access_in extended permit tcp object P-LOCKBOX-SFTP object SRV-B2B-SFTP eq ssh log
access-list outside_access_in remark DRAYEX CHG0039917
access-list outside_access_in extended permit tcp object P-DRAYEX-EDI object SRV-EDI01 eq https log
access-list outside_access_in remark PAYROLL CHG0042260
access-list outside_access_in extended permit tcp object P-PAYROLL-BATCH object SRV-B2B-SFTP eq ssh log
access-list outside_access_in remark RETREAD CHG0044075
access-list outside_access_in extended permit tcp object P-RETREAD-SHOP object SRV-TIREWEB eq https log
access-list outside_access_in remark TELEM CHG0046831
access-list outside_access_in extended permit tcp object P-TELEM-MQ object SRV-TELEM01 eq 8883 log
access-list outside_access_in remark === CLEANUP - keep last ===
access-list outside_access_in extended deny ip any any log
access-list inside_access_in remark === PARTNER VPN ===
access-list inside_access_in remark FUELCARD CHG0031108
access-list inside_access_in extended permit tcp object SRV-FUEL01 object P-FUELCARD-APP eq https log
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-FUELCARD-APP echo log
access-list inside_access_in remark LOCKBOX CHG0036542
access-list inside_access_in extended permit tcp object SRV-IBMI-PROD object P-LOCKBOX-IMG eq https log
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-LOCKBOX-SFTP echo log
access-list inside_access_in remark DRAYEX CHG0039917
access-list inside_access_in extended permit tcp object SRV-EDI01 object P-DRAYEX-EDI eq https log
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-DRAYEX-EDI echo log
access-list inside_access_in remark PAYROLL CHG0042260
access-list inside_access_in extended permit tcp object SRV-PAYROLL01 object P-PAYROLL-BATCH eq 8443 log
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-PAYROLL-BATCH echo log
access-list inside_access_in remark RETREAD CHG0044075
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-RETREAD-SHOP echo log
access-list inside_access_in remark TELEM CHG0046831
access-list inside_access_in extended permit tcp object SRV-TELEM01 object P-TELEM-API eq https log
access-list inside_access_in extended permit icmp object SRV-NMS01 object P-TELEM-MQ echo log
access-list inside_access_in remark === GENERAL EGRESS ===
access-list inside_access_in extended deny ip any object-group RFC1918 log
access-list inside_access_in extended permit tcp object SRV-PROXY-VIP any object-group SVC-WEB
access-list inside_access_in extended permit udp object-group GRP-DNS any eq domain
access-list inside_access_in extended permit tcp object-group GRP-DNS any eq domain
access-list inside_access_in extended permit udp host 10.12.4.12 any eq ntp
access-list inside_access_in remark === CLEANUP - keep last ===
access-list inside_access_in extended deny ip any any log
access-list b2b_access_in remark === PARTNER VPN ===
access-list b2b_access_in remark LOCKBOX CHG0036542
access-list b2b_access_in extended permit tcp object SRV-B2B-SFTP object P-LOCKBOX-SFTP eq ssh log
access-list b2b_access_in remark === GENERAL EGRESS ===
access-list b2b_access_in extended permit tcp object SRV-B2B-AS2 any eq https log
access-list b2b_access_in extended permit udp 10.12.60.0 255.255.255.0 object-group GRP-DNS eq domain
access-list b2b_access_in remark === CLEANUP - keep last ===
access-list b2b_access_in extended deny ip any any log
access-list dmz_access_in extended permit udp object-group GRP-MAILGW object-group GRP-DNS eq domain
access-list dmz_access_in extended permit tcp object-group GRP-MAILGW any eq smtp
access-list dmz_access_in extended permit tcp object SRV-WWW-VIP object SRV-IBMI-PROD eq 9443 log
access-list dmz_access_in extended deny ip any any log
access-list outside_cp_in remark IKE/ESP only from known partner peers
access-list outside_cp_in extended permit udp object-group PARTNER-PEERS any eq isakmp
access-list outside_cp_in extended permit udp object-group PARTNER-PEERS any eq 4500
access-list outside_cp_in extended permit esp object-group PARTNER-PEERS any
access-list outside_cp_in remark AnyConnect
access-list outside_cp_in extended permit tcp any any eq https
access-list outside_cp_in extended permit udp any any eq 443
access-list outside_cp_in extended permit icmp any any unreachable
access-list outside_cp_in extended deny ip any any log
access-list RAVPN-SPLIT standard permit 10.0.0.0 255.0.0.0
access-list VPN-FUELCARD extended permit ip object N-FUELCARD-BLOCK object P-FUELCARD-APP
access-list VPN-LOCKBOX extended permit ip object N-LOCKBOX-BLOCK object P-LOCKBOX-SFTP
access-list VPN-LOCKBOX extended permit ip object N-LOCKBOX-BLOCK object P-LOCKBOX-IMG
access-list VPN-DRAYEX extended permit ip object N-DRAYEX-BLOCK object P-DRAYEX-EDI
access-list VPN-PAYROLL extended permit ip object N-PAYROLL-BLOCK object P-PAYROLL-BATCH
access-list VPN-RETREAD extended permit ip object N-RETREAD-BLOCK object P-RETREAD-SHOP
access-list VPN-TELEM extended permit ip object N-TELEM-BLOCK object P-TELEM-API
access-list VPN-TELEM extended permit ip object N-TELEM-BLOCK object P-TELEM-MQ
pager lines 24
logging enable
logging timestamp
logging buffer-size 1048576
logging buffered informational
logging trap informational
logging asdm informational
logging host inside 10.12.4.60 6/6514 secure
mtu outside 1500
mtu b2b 1500
mtu dmz 1500
mtu inside 1500
mtu mgmt 1500
failover
failover lan unit primary
failover lan interface FOLINK Ethernet1/7
failover link FOSTATE Ethernet1/8
failover interface ip FOLINK 169.254.12.1 255.255.255.252 standby 169.254.12.2
failover interface ip FOSTATE 169.254.12.5 255.255.255.252 standby 169.254.12.6
failover key *****
ip verify reverse-path interface outside
icmp unreachable rate-limit 1 burst-size 1
icmp permit any unreachable outside
icmp deny any outside
asdm image disk0:/asdm-7203.bin
no asdm history enable
arp timeout 14400
nat (inside,outside) source static any any destination static NET-RAVPN NET-RAVPN no-proxy-arp route-lookup
nat (inside,outside) source static SRV-FUEL01 N-FUELCARD-FUEL01 destination static PG-FUELCARD PG-FUELCARD no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-FUELCARD-NMS01 destination static PG-FUELCARD PG-FUELCARD no-proxy-arp
nat (b2b,outside) source static SRV-B2B-SFTP N-LOCKBOX-B2B-SFTP destination static PG-LOCKBOX PG-LOCKBOX no-proxy-arp
nat (inside,outside) source static SRV-IBMI-PROD N-LOCKBOX-IBMI-PROD destination static PG-LOCKBOX PG-LOCKBOX no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-LOCKBOX-NMS01 destination static PG-LOCKBOX PG-LOCKBOX no-proxy-arp
nat (inside,outside) source static SRV-EDI01 N-DRAYEX-EDI01 destination static PG-DRAYEX PG-DRAYEX no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-DRAYEX-NMS01 destination static PG-DRAYEX PG-DRAYEX no-proxy-arp
nat (inside,outside) source static SRV-PAYROLL01 N-PAYROLL-PAYROLL01 destination static PG-PAYROLL PG-PAYROLL no-proxy-arp
nat (b2b,outside) source static SRV-B2B-SFTP N-PAYROLL-B2B-SFTP destination static PG-PAYROLL PG-PAYROLL no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-PAYROLL-NMS01 destination static PG-PAYROLL PG-PAYROLL no-proxy-arp
nat (inside,outside) source static SRV-TIREWEB N-RETREAD-TIREWEB destination static PG-RETREAD PG-RETREAD no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-RETREAD-NMS01 destination static PG-RETREAD PG-RETREAD no-proxy-arp
nat (inside,outside) source static SRV-TELEM01 N-TELEM-TELEM01 destination static PG-TELEM PG-TELEM no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-TELEM-NMS01 destination static PG-TELEM PG-TELEM no-proxy-arp
!
object network SRV-B2B-AS2
 nat (b2b,outside) static PUB-B2B
object network SRV-WWW-VIP
 nat (dmz,outside) static PUB-WWW
object network SRV-MAILGW1
 nat (dmz,outside) static PUB-MAIL1
object network SRV-MAILGW2
 nat (dmz,outside) static PUB-MAIL2
!
nat (inside,outside) after-auto source dynamic any interface
nat (b2b,outside) after-auto source dynamic any interface
access-group outside_access_in in interface outside
access-group outside_cp_in in interface outside control-plane
access-group b2b_access_in in interface b2b
access-group dmz_access_in in interface dmz
access-group inside_access_in in interface inside
route outside 0.0.0.0 0.0.0.0 198.51.100.1 1
route outside 10.212.40.0 255.255.255.240 198.51.100.1 1
route outside 172.20.118.14 255.255.255.255 198.51.100.1 1
route outside 172.20.118.32 255.255.255.248 198.51.100.1 1
route outside 10.231.7.20 255.255.255.254 198.51.100.1 1
route outside 192.168.77.25 255.255.255.255 198.51.100.1 1
route outside 172.27.30.0 255.255.255.224 198.51.100.1 1
route outside 10.244.16.0 255.255.255.248 198.51.100.1 1
route outside 10.244.17.10 255.255.255.255 198.51.100.1 1
route inside 10.0.0.0 255.0.0.0 10.12.0.1 1
route inside 172.16.0.0 255.240.0.0 10.12.0.1 1
route inside 192.168.0.0 255.255.0.0 10.12.0.1 1
route mgmt 10.12.4.0 255.255.255.0 10.12.2.1 1
timeout xlate 3:00:00
timeout pat-xlate 0:00:30
timeout conn 1:00:00 half-closed 0:10:00 udp 0:02:00 sctp 0:02:00 icmp 0:00:02
timeout floating-conn 0:00:30
timeout conn-holddown 0:00:15
aaa-server ISE protocol tacacs+
aaa-server ISE (mgmt) host 10.12.4.51
 key *****
aaa-server ISE (mgmt) host 10.12.4.52
 key *****
aaa-server RAVPN-RADIUS protocol radius
aaa-server RAVPN-RADIUS (inside) host 10.12.4.55
 key *****
user-identity default-domain LOCAL
aaa authentication ssh console ISE LOCAL
aaa authentication http console ISE LOCAL
aaa authentication enable console ISE LOCAL
aaa accounting command ISE
http server enable
http 10.12.2.0 255.255.255.0 mgmt
snmp-server group NMS-RO v3 priv
snmp-server user nmspoll NMS-RO v3 encrypted auth sha256 ***** priv aes 256 *****
snmp-server host mgmt 10.12.4.21 version 3 nmspoll
snmp-server location Roanoke DC Row C Rack 07
sysopt connection tcpmss 1350
no sysopt connection permit-vpn
crypto ipsec ikev2 ipsec-proposal ESP-AES256-GCM
 protocol esp encryption aes-gcm-256
 protocol esp integrity null
crypto ipsec ikev2 ipsec-proposal ESP-AES256-SHA256
 protocol esp encryption aes-256
 protocol esp integrity sha-256
crypto ipsec security-association pmtu-aging infinite
crypto map OUTSIDE_MAP 10 match address VPN-FUELCARD
crypto map OUTSIDE_MAP 10 set pfs group14
crypto map OUTSIDE_MAP 10 set peer 203.0.113.12
crypto map OUTSIDE_MAP 10 set ikev2 ipsec-proposal ESP-AES256-SHA256
crypto map OUTSIDE_MAP 10 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 10 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP 20 match address VPN-LOCKBOX
crypto map OUTSIDE_MAP 20 set pfs group20
crypto map OUTSIDE_MAP 20 set peer 203.0.113.41
crypto map OUTSIDE_MAP 20 set ikev2 ipsec-proposal ESP-AES256-GCM
crypto map OUTSIDE_MAP 20 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 20 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP 40 match address VPN-DRAYEX
crypto map OUTSIDE_MAP 40 set pfs group20
crypto map OUTSIDE_MAP 40 set peer 192.0.2.77
crypto map OUTSIDE_MAP 40 set ikev2 ipsec-proposal ESP-AES256-GCM
crypto map OUTSIDE_MAP 40 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 40 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP 50 match address VPN-PAYROLL
crypto map OUTSIDE_MAP 50 set pfs group20
crypto map OUTSIDE_MAP 50 set peer 203.0.113.150
crypto map OUTSIDE_MAP 50 set ikev2 ipsec-proposal ESP-AES256-GCM
crypto map OUTSIDE_MAP 50 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 50 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP 60 match address VPN-RETREAD
crypto map OUTSIDE_MAP 60 set pfs group14
crypto map OUTSIDE_MAP 60 set peer 192.0.2.133
crypto map OUTSIDE_MAP 60 set ikev2 ipsec-proposal ESP-AES256-SHA256
crypto map OUTSIDE_MAP 60 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 60 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP 70 match address VPN-TELEM
crypto map OUTSIDE_MAP 70 set pfs group20
crypto map OUTSIDE_MAP 70 set peer 203.0.113.201
crypto map OUTSIDE_MAP 70 set ikev2 ipsec-proposal ESP-AES256-GCM
crypto map OUTSIDE_MAP 70 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 70 set security-association lifetime kilobytes unlimited
crypto map OUTSIDE_MAP interface outside
crypto ca trustpoint TP-REMOTE-2026
 enrollment terminal
 fqdn remote.tinkercreekmf.com
 subject-name CN=remote.tinkercreekmf.com,O=Tinker Creek Motor Freight Inc,L=Roanoke,ST=Virginia,C=US
 keypair KP-REMOTE-2026
 crl configure
crypto ca trustpool policy
crypto isakmp identity address
crypto ikev2 policy 10
 encryption aes-gcm-256
 integrity null
 group 20
 prf sha384
 lifetime seconds 86400
crypto ikev2 policy 20
 encryption aes-256
 integrity sha256
 group 14
 prf sha256
 lifetime seconds 86400
crypto ikev2 enable outside
telnet timeout 5
ssh stricthostkeycheck
ssh 10.12.2.0 255.255.255.0 mgmt
ssh timeout 15
ssh version 2
ssh key-exchange group dh-group14-sha256
console timeout 15
threat-detection basic-threat
threat-detection statistics access-list
ntp server 10.12.4.12 source inside prefer
ssl server-version tlsv1.2 dtlsv1.2
ssl cipher tlsv1.2 custom "ECDHE-RSA-AES256-GCM-SHA384:ECDHE-RSA-AES128-GCM-SHA256"
ssl trust-point TP-REMOTE-2026 outside
webvpn
 enable outside
 http-headers
  hsts-server
   enable
   max-age 31536000
 anyconnect image disk0:/cisco-secure-client-win-5.1.6.103-webdeploy-k9.pkg 1
 anyconnect enable
 tunnel-group-list disable
 cache
  disable
 error-recovery disable
group-policy GP-RAVPN internal
group-policy GP-RAVPN attributes
 dns-server value 10.12.4.10 10.12.4.11
 vpn-idle-timeout 60
 vpn-tunnel-protocol ssl-client
 split-tunnel-policy tunnelspecified
 split-tunnel-network-list value RAVPN-SPLIT
 default-domain value tinkercreekmf.com
group-policy GP-FUELCARD internal
group-policy GP-FUELCARD attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
group-policy GP-LOCKBOX internal
group-policy GP-LOCKBOX attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
group-policy GP-DRAYEX internal
group-policy GP-DRAYEX attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
group-policy GP-PAYROLL internal
group-policy GP-PAYROLL attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
group-policy GP-RETREAD internal
group-policy GP-RETREAD attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
group-policy GP-TELEM internal
group-policy GP-TELEM attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
dynamic-access-policy-record DfltAccessPolicy
username brkglass password ***** pbkdf2 privilege 15
tunnel-group TG-RAVPN type remote-access
tunnel-group TG-RAVPN general-attributes
 address-pool RAVPN-POOL-A
 authentication-server-group RAVPN-RADIUS
 default-group-policy GP-RAVPN
tunnel-group TG-RAVPN webvpn-attributes
 group-url https://remote.tinkercreekmf.com/ enable
tunnel-group 203.0.113.12 type ipsec-l2l
tunnel-group 203.0.113.12 general-attributes
 default-group-policy GP-FUELCARD
tunnel-group 203.0.113.12 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
tunnel-group 203.0.113.41 type ipsec-l2l
tunnel-group 203.0.113.41 general-attributes
 default-group-policy GP-LOCKBOX
tunnel-group 203.0.113.41 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
tunnel-group 192.0.2.77 type ipsec-l2l
tunnel-group 192.0.2.77 general-attributes
 default-group-policy GP-DRAYEX
tunnel-group 192.0.2.77 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
tunnel-group 203.0.113.150 type ipsec-l2l
tunnel-group 203.0.113.150 general-attributes
 default-group-policy GP-PAYROLL
tunnel-group 203.0.113.150 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
tunnel-group 192.0.2.133 type ipsec-l2l
tunnel-group 192.0.2.133 general-attributes
 default-group-policy GP-RETREAD
tunnel-group 192.0.2.133 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
tunnel-group 203.0.113.201 type ipsec-l2l
tunnel-group 203.0.113.201 general-attributes
 default-group-policy GP-TELEM
tunnel-group 203.0.113.201 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key *****
 ikev2 local-authentication pre-shared-key *****
!
class-map inspection_default
 match default-inspection-traffic
!
policy-map type inspect dns preset_dns_map
 parameters
  message-length maximum client auto
  message-length maximum 512
policy-map global_policy
 class inspection_default
  inspect dns preset_dns_map
  inspect ftp
  inspect icmp
  inspect icmp error
  inspect esmtp
!
service-policy global_policy global
prompt hostname context priority state
no call-home reporting anonymous
Cryptochecksum:5b1e0c9f27a4d8836ce07f1192ab4d60
: end
```
