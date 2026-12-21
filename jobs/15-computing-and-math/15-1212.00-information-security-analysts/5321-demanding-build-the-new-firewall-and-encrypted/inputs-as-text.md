# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BVHP\_exhibit\_C\_transmissions.pdf

[Open the file](inputs/BVHP_exhibit_C_transmissions.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
BV-2024-0197   Exhibit C   07/01/2026
Page 1
Brazos Valley Health Plan
Master Services Agreement BV-2024-0197 with Cedar Crest Statement Services, Inc.
Exhibit C: Security of Electronic Transmissions. Amended July 1, 2026.
C-1. Scope.
This Exhibit applies to every transmission of Plan Data between the Plan and Vendor, and to each
Service Endpoint. “Service Endpoint” means a listening network service, identified by its address and
port, to which the Plan's systems connect.
C-2. Permitted cryptography.
Each Service Endpoint shall offer and accept only algorithms approved for use under FIPS 140-3. For
SSH this means:
Function
Permitted
Key exchange
Elliptic-curve Diffie-Hellman on NIST P-256, P-384 or P-521; finite-field
Diffie-Hellman, groups 14, 16 and 18 or group exchange of 2048 bits or more, each
with SHA-2
Server and user signatures
RSA of 2048 bits or more with SHA-2; ECDSA on NIST P-256, P-384 or P-521
Encryption
AES-128, AES-192 or AES-256 in GCM or CTR mode
Integrity
HMAC with SHA-256 or SHA-512, or the integrity built into GCM
Curve25519 key exchange, Ed25519 signatures and ChaCha20-Poly1305 are not permitted for Plan
Data under this Agreement, whatever their status elsewhere.
C-3. Whole endpoint.
Section C-2 is measured by what the Service Endpoint will offer or accept from any party, and not only
by what the Plan's own sessions negotiate. An endpoint that accepts an algorithm outside C-2 for the
benefit of another Vendor customer does not comply.
C-4. Network access.
Vendor shall limit network access to the Service Endpoint to the Plan's published source addresses,
currently 203.0.113.10 and 203.0.113.11.
C-5. Changes.
Vendor shall give the Plan ten (10) business days' written notice of a change of address, port or server
key, and shall state the new server key fingerprint in the notice. The Plan accepts no changes from
December 18, 2026 through January 3, 2027.
C-6. Evidence.
The Plan may scan the Service Endpoint at any time from its own addresses. A finding under C-2 or
C-3 shall be corrected within five (5) business days. Failure to correct is a material breach.

--- page 2 of 2 ---
BV-2024-0197   Exhibit C   07/01/2026
Page 2
C-7. Incident notice.
Vendor shall notify the Plan's Privacy Office within twenty-four (24) hours after Vendor confirms that
Plan Data was disclosed to a person not authorized to receive it.
For the Plan
For Vendor
Signed 06/24/2026, Vice President, Operations
Signed 06/26/2026, Olivia Ortiz, Director of IT
```

## IT-021\_transmission\_security\_standard.pdf

[Open the file](inputs/IT-021_transmission_security_standard.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
IT-021 v4.2   Internal
Page 1
Cedar Crest Statement Services, Inc.
Transmission Security Standard
IT-021, version 4.2. Effective March 2, 2026. Owner: Charles Palmer, Compliance. Approved by Olivia Ortiz, Director of
IT.
1. What this covers
Every path that carries client data between Cedar Crest and anyone else, and between our own
network zones: the client exchange DMZ, the server network, the production floor and the Irving plant.
2. Data classes
Class
Examples
Restricted
Social Security numbers, health information, card numbers, bank account and routing
numbers, loan details
Confidential
Names and addresses with a balance, usage or amount due; court and collection notices
Internal
Postal paperwork, machine data, schedules
A file takes the class of the most sensitive field in it, whatever the register or the client calls it.
3. Protection in transit
3.1 Client data crossing any network we do not control is encrypted on the wire. Restricted data never
leaves unencrypted, and that includes when a link, tunnel or device has failed.
3.2 TLS: version 1.2 or later, for everything on the connection including the files themselves.
3.3 SSH and SFTP: no SHA-1 in key exchange, signatures or integrity checks. No CBC, 3DES or RC4
ciphers. RSA keys of 2048 bits or more. Clients log in with keys, not passwords. Curve25519, Ed25519
and ChaCha20-Poly1305 are acceptable.
3.4 IPsec: IKEv2 only. AES-256. SHA-256 or stronger, or an authenticated cipher. Diffie-Hellman group
19, 20 or 21 for both phases.
3.5 FTP, Telnet and VNC are not used across an outside network.
4. Exceptions
4.1 A client that cannot meet section 3 may have an exception signed by the Director of IT before the
connection is used. It names the client, the reason, the settings allowed and the end date.
4.2 An exception lasts no more than 90 calendar days from the day the connection goes live. It may be
renewed once, for up to 90 more.
4.3 An exception goes no further below section 3 than that client needs, and must not lower what any
other client's connection will accept.
4.4 Restricted data may travel under an exception only if the file itself is encrypted to a Cedar Crest key
before it leaves the client.

--- page 2 of 2 ---
IT-021 v4.2   Internal
Page 2
5. Boundaries between zones
5.1 Nothing crosses between zones, in or out, unless a rule names the source, the destination and the
service. Traffic leaving the server network or the floor is held to the same rule as traffic coming in.
5.2 The only service open to any source is the public web portal.
5.3 Servers in the exchange DMZ do not open connections into the server network or the floor, apart
from named services they cannot work without.
5.4 Each rule carries a comment saying who or what it is for. Refused traffic is logged to log01.
5.5 Gateways are administered over SSH from jump01 only.
6. Reporting
Traffic nobody can account for is reported to the Director of IT the day it is noticed. Evidence is kept: do
not shut down or rebuild the machine first.
Change record
Version
Date
Change
4.0
05/06/2024
Zones rewritten after office internet moved to its own firewall
4.1
02/18/2025
SHA-1 removed from 3.3
4.2
03/02/2026
4.4 added; exception period cut from 180 to 90 days
```

## asa\_connections\_2026-11-09\_to\_2026-12-02.csv

[Open the file](inputs/asa_connections_2026-11-09_to_2026-12-02.csv) · CSV table, 336 KB

| date | action | src\_zone | src\_ip | dst\_zone | dst\_ip\_real | proto | dst\_port | connections | bytes\_src\_to\_dst | bytes\_dst\_to\_src | first\_seen | last\_seen |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-09 | Built | dmz | 172.20.10.11 | inside | 10.40.10.8 | udp | 514 | 1400 | 3374278 | 0 | 00:00:02 | 23:19:02 |
| 2026-11-09 | Built | dmz | 172.20.10.30 | inside | 10.40.10.8 | udp | 514 | 1400 | 3034105 | 0 | 00:00:02 | 23:19:02 |
| 2026-11-09 | Built | dmz | 172.20.10.11 | inside | 10.40.10.6 | udp | 53 | 393 | 24941 | 47990 | 00:00:04 | 21:46:44 |
| 2026-11-09 | Built | dmz | 172.20.10.30 | inside | 10.40.10.6 | udp | 53 | 355 | 45917 | 72097 | 00:00:04 | 19:40:04 |
| 2026-11-09 | Built | dmz | 172.20.10.11 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:00:09 | 23:36:41 |
| 2026-11-09 | Built | dmz | 172.20.10.30 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:00:09 | 23:36:41 |
| 2026-11-09 | Built | outside | 10.188.4.21 | inside | 10.40.20.15 | icmp | echo | 1439 | 92096 | 92096 | 00:00:12 | 23:58:12 |
| 2026-11-09 | Built | inside | 10.40.10.9 | dmz | 172.20.10.11 | udp | 161 | 287 | 25830 | 51660 | 00:00:30 | 23:50:30 |
| 2026-11-09 | Built | inside | 10.40.10.9 | dmz | 172.20.10.30 | udp | 161 | 287 | 25830 | 51660 | 00:00:30 | 23:50:30 |
| 2026-11-09 | Built | outside | 10.70.0.15 | inside | 10.40.10.6 | udp | 53 | 130 | 9100 | 16900 | 00:01:00 | 21:31:00 |
| 2026-11-09 | Built | dmz | 172.20.10.30 | inside | 10.40.30.50 | tcp | 1433 | 142 | 7524359 | 12809596 | 00:01:00 | 23:31:00 |
| 2026-11-09 | Built | floor | 10.60.0.21 | inside | 10.40.30.25 | tcp | 445 | 24 | 216000 | 10348968 | 00:01:05 | 23:34:19 |
| 2026-11-09 | Built | floor | 10.60.0.22 | inside | 10.40.30.25 | tcp | 445 | 31 | 279000 | 18425811 | 00:01:08 | 23:18:54 |
| 2026-11-09 | Built | floor | 10.60.0.21 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:21 | 22:16:21 |
| 2026-11-09 | Built | floor | 10.60.0.22 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:22 | 22:16:22 |
| 2026-11-09 | Built | floor | 10.60.0.23 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:23 | 22:16:23 |
| 2026-11-09 | Built | floor | 10.60.0.24 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:24 | 22:16:24 |
| 2026-11-09 | Built | floor | 10.60.0.31 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:31 | 22:16:31 |
| 2026-11-09 | Built | floor | 10.60.0.32 | inside | 10.40.10.6 | udp | 53 | 90 | 6300 | 11700 | 00:01:32 | 22:16:32 |
| 2026-11-09 | Built | floor | 10.60.0.21 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:21 | 23:38:53 |
| 2026-11-09 | Built | floor | 10.60.0.22 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:22 | 23:38:54 |
| 2026-11-09 | Built | floor | 10.60.0.23 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:23 | 23:38:55 |
| 2026-11-09 | Built | floor | 10.60.0.24 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:24 | 23:38:56 |
| 2026-11-09 | Built | floor | 10.60.0.31 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:31 | 23:39:03 |
| 2026-11-09 | Built | floor | 10.60.0.32 | inside | 10.40.10.5 | udp | 123 | 84 | 4032 | 4032 | 00:02:32 | 23:39:04 |
| 2026-11-09 | Built | floor | 10.60.0.23 | inside | 10.40.30.25 | tcp | 445 | 25 | 225000 | 11691550 | 00:03:05 | 23:29:06 |
| 2026-11-09 | Built | dmz | 172.20.10.11 | inside | 10.40.20.15 | tcp | 445 | 22 | 125088744 | 210650 | 00:05:00 | 15:50:00 |
| 2026-11-09 | Built | inside | 10.40.30.20 | floor | 10.60.0.23 | tcp | 9100 | 31 | 1143733685 | 279000 | 00:10:11 | 23:42:26 |
| 2026-11-09 | Denied | outside | 192.0.2.248 | dmz | 172.20.10.30 | tcp | 6379 | 5 | 0 | 0 | 00:10:34 | 21:32:31 |
| 2026-11-09 | Built | outside | 198.51.100.238 | dmz | 172.20.10.11 | tcp | 22 | 9 | 540 | 369 | 00:10:37 | 23:01:39 |
| 2026-11-09 | Built | inside | 10.40.30.20 | floor | 10.60.0.21 | tcp | 5001 | 21 | 377716605 | 189000 | 00:14:38 | 23:22:57 |
| 2026-11-09 | Built | inside | 10.40.30.20 | floor | 10.60.0.22 | tcp | 5001 | 33 | 642588276 | 297000 | 00:15:16 | 22:10:16 |
| 2026-11-09 | Built | outside | 192.0.2.244 | dmz | 172.20.10.11 | tcp | 22 | 8 | 480 | 328 | 00:19:57 | 19:27:38 |
| 2026-11-09 | Denied | outside | 198.51.100.239 | dmz | 172.20.10.30 | tcp | 143 | 3 | 0 | 0 | 00:28:57 | 11:11:01 |
| 2026-11-09 | Built | outside | 203.0.113.150 | dmz | 172.20.10.11 | tcp | 22 | 1 | 56451203 | 19368 | 00:30:23 | 00:30:23 |
| 2026-11-09 | Denied | outside | 198.51.100.239 | dmz | 172.20.10.11 | tcp | 5900 | 4 | 0 | 0 | 00:33:40 | 11:09:25 |
| 2026-11-09 | Built | floor | 10.60.0.24 | inside | 10.40.30.25 | tcp | 445 | 36 | 324000 | 29110572 | 00:33:56 | 23:39:02 |
| 2026-11-09 | Denied | outside | 198.51.100.246 | dmz | 172.20.10.11 | tcp | 8080 | 1 | 0 | 0 | 00:38:47 | 00:38:47 |
| 2026-11-09 | Denied | outside | 198.51.100.254 | dmz | 172.20.10.11 | tcp | 5900 | 5 | 0 | 0 | 00:39:36 | 15:08:17 |
| 2026-11-09 | Built | floor | 10.60.0.31 | inside | 10.40.30.50 | tcp | 1433 | 29 | 448804 | 87000 | 00:45:35 | 23:16:59 |
| 2026-11-09 | Denied | outside | 198.51.100.232 | dmz | 172.20.10.30 | tcp | 5900 | 6 | 0 | 0 | 00:48:01 | 17:22:35 |
| 2026-11-09 | Built | inside | 10.40.30.20 | floor | 10.60.0.24 | tcp | 9100 | 49 | 804906242 | 441000 | 00:49:00 | 23:36:46 |
| 2026-11-09 | Built | floor | 10.60.0.31 | inside | 10.40.30.25 | tcp | 445 | 35 | 315000 | 16762235 | 00:50:37 | 23:39:01 |
| 2026-11-09 | Built | outside | 203.0.113.151 | dmz | 172.20.10.11 | tcp | 22 | 1 | 17826979 | 9904 | 00:55:39 | 00:55:39 |
| 2026-11-09 | Denied | outside | 198.51.100.252 | dmz | 172.20.10.40 | tcp | 23 | 6 | 0 | 0 | 01:00:49 | 21:43:10 |
| 2026-11-09 | Built | outside | 198.51.100.248 | dmz | 172.20.10.11 | tcp | 22 | 5 | 300 | 205 | 01:03:43 | 18:50:32 |
| 2026-11-09 | Built | inside | 10.40.10.30 | dmz | 172.20.10.30 | tcp | 9102 | 1 | 24445 | 744302237 | 01:05:00 | 01:05:00 |
| 2026-11-09 | Built | inside | 10.40.10.30 | dmz | 172.20.10.11 | tcp | 9102 | 1 | 13608 | 688594497 | 01:05:09 | 01:05:09 |
| 2026-11-09 | Built | floor | 10.60.0.32 | inside | 10.40.30.25 | tcp | 445 | 34 | 306000 | 15798134 | 01:06:08 | 23:09:50 |
| 2026-11-09 | Denied | outside | 198.51.100.248 | dmz | 172.20.10.30 | tcp | 3306 | 3 | 0 | 0 | 01:10:44 | 18:48:08 |
| 2026-11-09 | Built | outside | 10.188.4.21 | inside | 10.40.20.15 | tcp | 1364 | 2 | 285250904 | 18000 | 01:17:11 | 05:45:43 |
| 2026-11-09 | Built | outside | 192.0.2.231 | dmz | 172.20.10.11 | tcp | 22 | 1 | 60 | 41 | 01:20:23 | 01:20:23 |
| 2026-11-09 | Denied | outside | 198.51.100.249 | dmz | 172.20.10.11 | tcp | 143 | 4 | 0 | 0 | 01:21:13 | 20:36:21 |
| 2026-11-09 | Built | outside | 192.0.2.246 | dmz | 172.20.10.11 | tcp | 22 | 4 | 240 | 164 | 01:24:09 | 21:04:36 |
| 2026-11-09 | Built | outside | 203.0.113.118 | dmz | 172.20.10.11 | tcp | 22 | 1 | 15214611 | 14797 | 01:30:13 | 01:30:13 |
| 2026-11-09 | Built | floor | 10.60.0.32 | inside | 10.40.30.50 | tcp | 1433 | 23 | 1822336 | 69000 | 01:39:56 | 23:42:04 |
| 2026-11-09 | Denied | outside | 198.51.100.235 | dmz | 172.20.10.30 | tcp | 25565 | 2 | 0 | 0 | 01:48:58 | 08:27:15 |
| 2026-11-09 | Built | outside | 192.0.2.242 | dmz | 172.20.10.11 | tcp | 22 | 3 | 180 | 123 | 01:53:48 | 10:00:09 |
| 2026-11-09 | Built | outside | 203.0.113.118 | dmz | 172.20.10.11 | tcp | 22 | 1 | 73167117 | 5861 | 01:55:47 | 01:55:47 |

… (3,586 more rows in the original file)

## asa\_running-config.txt

[Open the file](inputs/asa_running-config.txt) · text, 12 KB

```
ccs-asa1# show running-config
: Saved

: 
: Serial Number: FCH1934J0QX
: Hardware:   ASA5515, 8192 MB RAM, CPU Clarkdale 3059 MHz, 1 CPU (4 cores)
:
ASA Version 9.8(4)46
!
hostname ccs-asa1
domain-name cedarcreststatement.com
enable password ***** pbkdf2
names
no mac-address auto
!
interface GigabitEthernet0/0
 description Elm Fork Communications circuit EFC-DAL-20417
 nameif outside
 security-level 0
 ip address 198.51.100.18 255.255.255.240 
!
interface GigabitEthernet0/1
 description client exchange DMZ
 nameif dmz
 security-level 50
 ip address 172.20.10.1 255.255.255.0 
!
interface GigabitEthernet0/2
 description server and office core
 nameif inside
 security-level 100
 ip address 10.40.0.1 255.255.0.0 
!
interface GigabitEthernet0/3
 description production floor, inserters and printers
 nameif floor
 security-level 60
 ip address 10.60.0.1 255.255.255.0 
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
interface Management0/0
 management-only
 nameif management
 security-level 100
 ip address 10.40.250.4 255.255.255.0 
!
boot system disk0:/asa984-46-smp-k8.bin
ftp mode passive
clock timezone CST -6
clock summer-time CDT recurring
dns domain-lookup inside
dns server-group DefaultDNS
 name-server 10.40.10.6 
 domain-name cedarcreststatement.com
same-security-traffic permit intra-interface
object network mft01
 host 172.20.10.11
object network portal01
 host 172.20.10.30
object network mailrelay
 host 172.20.10.40
object network inserter1
 host 10.60.0.31
object network inserter2
 host 10.60.0.32
object network intake01
 host 10.40.20.15
object network CCS-AT-TCB
 host 192.168.244.10
 description address Trinity Commerce gave us, their 10.40 overlaps ours
object network TCB-NET
 subnet 10.188.4.0 255.255.255.0
object network CCS-INSIDE
 subnet 10.40.0.0 255.255.0.0
object network IRVING-NET
 subnet 10.70.0.0 255.255.255.0
object-group network BVHP-SRC
 network-object host 203.0.113.10
 network-object host 203.0.113.11
object-group network NPAY-SRC
 network-object 203.0.113.48 255.255.255.248
object-group network CRES-SRC
 network-object host 203.0.113.150
 network-object host 203.0.113.151
object-group network OFFICE-PCS
 description office internet moved to ccs-fw-office in 2024, not used here
 network-object 10.40.100.0 255.255.255.0
 network-object 10.40.101.0 255.255.255.0
object-group network CCS-NTP-DNS
 network-object host 10.40.10.5
 network-object host 10.40.10.6
access-list OUTSIDE_IN remark --- client SFTP to mft01 ---
access-list OUTSIDE_IN extended permit tcp object-group BVHP-SRC host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.24 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.37 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.164 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp object-group NPAY-SRC host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN remark TEMP 03/2021 open SSH while we onboard clients, remove after - JR
access-list OUTSIDE_IN extended permit tcp any host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.70 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.168 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.84 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.97 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.103 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.171 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.110 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.118 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.126 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.131 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.175 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.179 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp object-group CRES-SRC host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.158 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.166 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.183 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.172 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.189 host 172.20.10.11 eq ssh 
access-list OUTSIDE_IN remark --- client FTP ---
access-list OUTSIDE_IN extended permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp-data 
access-list OUTSIDE_IN extended permit tcp host 198.51.100.186 host 172.20.10.11 eq ftp 
access-list OUTSIDE_IN remark --- proof approval portal ---
access-list OUTSIDE_IN extended permit tcp any host 172.20.10.30 eq https 
access-list OUTSIDE_IN extended permit tcp any host 172.20.10.30 eq www 
access-list OUTSIDE_IN remark --- mail relay (moved to hosted mail 2023) ---
access-list OUTSIDE_IN extended permit tcp any host 172.20.10.40 eq smtp 
access-list OUTSIDE_IN extended permit tcp any host 172.20.10.40 eq https 
access-list OUTSIDE_IN remark --- Ridgeway remote support, inserters 1 and 2 ---
access-list OUTSIDE_IN extended permit tcp host 203.0.113.180 host 10.60.0.31 eq 5900 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.180 host 10.60.0.32 eq 5900 
access-list OUTSIDE_IN extended permit tcp host 203.0.113.180 host 10.60.0.31 eq telnet 
access-list OUTSIDE_IN remark backup vendor, tape restore help Aug 2022
access-list OUTSIDE_IN extended permit tcp host 198.51.100.197 host 10.40.10.30 eq 3389 
access-list OUTSIDE_IN extended permit icmp any any echo-reply 
access-list OUTSIDE_IN extended permit icmp any any unreachable 
access-list OUTSIDE_IN extended permit icmp any any time-exceeded 
access-list OUTSIDE_IN extended permit icmp any host 172.20.10.11 echo 
access-list OUTSIDE_IN extended deny ip any any log informational interval 300 
access-list DMZ_IN remark --- mft01 to inside ---
access-list DMZ_IN extended permit tcp host 172.20.10.11 host 10.40.20.15 eq 445 
access-list DMZ_IN extended permit tcp host 172.20.10.11 host 10.40.20.15 eq netbios-ssn 
access-list DMZ_IN extended permit tcp host 172.20.10.11 any eq ssh 
access-list DMZ_IN extended permit tcp host 172.20.10.11 host 10.40.10.40 eq https 
access-list DMZ_IN remark --- portal --- TEMP wide open, proof images not loading, WB 11/2022
access-list DMZ_IN extended permit ip host 172.20.10.30 any 
access-list DMZ_IN extended permit tcp host 172.20.10.30 host 10.40.30.50 eq 1433 
access-list DMZ_IN extended permit tcp host 172.20.10.30 host 10.40.10.6 eq ldap 
access-list DMZ_IN remark --- common services ---
access-list DMZ_IN extended permit udp 172.20.10.0 255.255.255.0 object-group CCS-NTP-DNS eq domain 
access-list DMZ_IN extended permit udp 172.20.10.0 255.255.255.0 object-group CCS-NTP-DNS eq ntp 
access-list DMZ_IN extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.8 eq syslog 
access-list DMZ_IN extended permit tcp 172.20.10.0 255.255.255.0 host 10.40.10.8 eq 6514 
access-list DMZ_IN remark --- mail relay ---
access-list DMZ_IN extended permit tcp host 172.20.10.40 host 10.40.10.25 eq smtp 
access-list DMZ_IN extended permit tcp host 172.20.10.40 any eq smtp 
access-list DMZ_IN extended deny ip any any log informational interval 300 
access-list FLOOR_IN remark --- production floor ---
access-list FLOOR_IN extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.30.25 eq 445 
access-list FLOOR_IN extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.30.50 eq 1433 
access-list FLOOR_IN extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.20.50 eq 1521 
access-list FLOOR_IN extended permit udp 10.60.0.0 255.255.255.0 object-group CCS-NTP-DNS eq domain 
access-list FLOOR_IN extended permit udp 10.60.0.0 255.255.255.0 object-group CCS-NTP-DNS eq ntp 
access-list FLOOR_IN extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.8 eq syslog 
access-list FLOOR_IN remark printer firmware updates
access-list FLOOR_IN extended permit tcp 10.60.0.0 255.255.255.0 any eq www 
access-list FLOOR_IN extended permit tcp 10.60.0.0 255.255.255.0 any eq https 
access-list FLOOR_IN extended deny ip any any log informational interval 300 
access-list TCB_CRYPTO extended permit ip host 192.168.244.10 10.188.4.0 255.255.255.0 
access-list IRVING_CRYPTO extended permit ip 10.40.0.0 255.255.0.0 10.70.0.0 255.255.255.0 
pager lines 24
logging enable
logging timestamp
logging buffer-size 65536
logging buffered warnings
logging trap informational
logging host inside 10.40.10.8
mtu outside 1500
mtu dmz 1500
mtu inside 1500
mtu floor 1500
mtu management 1500
no failover
icmp unreachable rate-limit 1 burst-size 1
no asdm history enable
arp timeout 14400
no arp permit-nonconnected
nat (inside,outside) source static intake01 CCS-AT-TCB destination static TCB-NET TCB-NET no-proxy-arp route-lookup
nat (inside,outside) source static CCS-INSIDE CCS-INSIDE destination static IRVING-NET IRVING-NET no-proxy-arp route-lookup
!
object network mft01
 nat (dmz,outside) static 198.51.100.21
object network portal01
 nat (dmz,outside) static 198.51.100.22
object network mailrelay
 nat (dmz,outside) static 198.51.100.23
object network inserter1
 nat (floor,outside) static 198.51.100.24
object network inserter2
 nat (floor,outside) static 198.51.100.25
!
nat (inside,outside) after-auto source dynamic any interface
nat (floor,outside) after-auto source dynamic any interface
access-group OUTSIDE_IN in interface outside
access-group DMZ_IN in interface dmz
access-group FLOOR_IN in interface floor
route outside 0.0.0.0 0.0.0.0 198.51.100.17 1
timeout xlate 3:00:00
timeout pat-xlate 0:00:30
timeout conn 1:00:00 half-closed 0:10:00 udp 0:02:00 sctp 0:02:00 icmp 0:00:02
timeout floating-conn 0:00:00
timeout conn-holddown 0:00:15
user-identity default-domain LOCAL
aaa authentication ssh console LOCAL 
aaa authentication login-history
snmp-server host inside 10.40.10.9 community ***** version 2c
no snmp-server contact
crypto ipsec ikev1 transform-set TCB-SET esp-3des esp-sha-hmac 
crypto ipsec ikev1 transform-set IRV-SET esp-aes-256 esp-sha-hmac 
crypto ipsec security-association pmtu-aging infinite
crypto map OUTSIDE_MAP 10 match address TCB_CRYPTO
crypto map OUTSIDE_MAP 10 set peer 203.0.113.225 
crypto map OUTSIDE_MAP 10 set ikev1 transform-set TCB-SET
crypto map OUTSIDE_MAP 10 set security-association lifetime seconds 28800
crypto map OUTSIDE_MAP 20 match address IRVING_CRYPTO
crypto map OUTSIDE_MAP 20 set peer 198.51.100.210 
crypto map OUTSIDE_MAP 20 set ikev1 transform-set IRV-SET
crypto map OUTSIDE_MAP interface outside
crypto ikev1 enable outside
crypto ikev1 policy 10
 authentication pre-share
 encryption aes-256
 hash sha
 group 5
 lifetime 86400
crypto ikev1 policy 20
 authentication pre-share
 encryption 3des
 hash sha
 group 2
 lifetime 86400
telnet timeout 5
ssh stricthostkeycheck
ssh 10.40.5.10 255.255.255.255 inside
ssh timeout 15
ssh version 2
ssh key-exchange group dh-group14-sha1
console timeout 0
threat-detection basic-threat
threat-detection statistics access-list
ntp server 10.40.10.5 source inside
username wbegay password ***** pbkdf2 privilege 15
username jross password ***** pbkdf2 privilege 15
tunnel-group 203.0.113.225 type ipsec-l2l
tunnel-group 203.0.113.225 ipsec-attributes
 ikev1 pre-shared-key *****
tunnel-group 198.51.100.210 type ipsec-l2l
tunnel-group 198.51.100.210 ipsec-attributes
 ikev1 pre-shared-key *****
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
!
service-policy global_policy global
prompt hostname context 
no call-home reporting anonymous
Cryptochecksum:7c1e0a94d2b65f3881e0c4a9d37f6b52
: end
ccs-asa1# 
```

## asa\_show\_access-list.txt

[Open the file](inputs/asa_show_access-list.txt) · text, 10 KB

```
ccs-asa1# show clock
00:04:12.881 CST Thu Dec 3 2026
ccs-asa1# show version | include up|Software Version|Hardware
Cisco Adaptive Security Appliance Software Version 9.8(4)46
ccs-asa1 up 24 days 0 hours
Hardware:   ASA5515, 8192 MB RAM, CPU Clarkdale 3059 MHz, 1 CPU (4 cores)
ccs-asa1# show access-list
access-list cached ACL log flows: total 214, denied 214 (deny-flow-max 4096)
            alert-interval 300
access-list OUTSIDE_IN; 42 elements; name hash: 0x89c654c4
access-list OUTSIDE_IN line 1 remark --- client SFTP to mft01 ---
access-list OUTSIDE_IN line 2 extended permit tcp object-group BVHP-SRC host 172.20.10.11 eq ssh (hitcnt=48) 0xbe1d7be2 
  access-list OUTSIDE_IN line 2 extended permit tcp host 203.0.113.10 host 172.20.10.11 eq ssh (hitcnt=24) 0xba2a6d16 
  access-list OUTSIDE_IN line 2 extended permit tcp host 203.0.113.11 host 172.20.10.11 eq ssh (hitcnt=24) 0x43d174d8 
access-list OUTSIDE_IN line 3 extended permit tcp host 203.0.113.24 host 172.20.10.11 eq ssh (hitcnt=24) 0x632eddf2 
access-list OUTSIDE_IN line 4 extended permit tcp host 203.0.113.37 host 172.20.10.11 eq ssh (hitcnt=4) 0xed8df0b5 
access-list OUTSIDE_IN line 5 extended permit tcp host 198.51.100.164 host 172.20.10.11 eq ssh (hitcnt=0) 0x9a803168 
access-list OUTSIDE_IN line 6 extended permit tcp object-group NPAY-SRC host 172.20.10.11 eq ssh (hitcnt=153) 0x4615c7b0 
  access-list OUTSIDE_IN line 6 extended permit tcp 203.0.113.48 255.255.255.248 host 172.20.10.11 eq ssh (hitcnt=153) 0x3b1cc590 
access-list OUTSIDE_IN line 7 remark TEMP 03/2021 open SSH while we onboard clients, remove after - JR
access-list OUTSIDE_IN line 8 extended permit tcp any host 172.20.10.11 eq ssh (hitcnt=805) 0x19f0f4c2 
access-list OUTSIDE_IN line 9 extended permit tcp host 203.0.113.70 host 172.20.10.11 eq ssh (hitcnt=0) 0x82110cbf 
access-list OUTSIDE_IN line 10 extended permit tcp host 198.51.100.168 host 172.20.10.11 eq ssh (hitcnt=0) 0x3d51273c 
access-list OUTSIDE_IN line 11 extended permit tcp host 203.0.113.84 host 172.20.10.11 eq ssh (hitcnt=0) 0x3c037531 
access-list OUTSIDE_IN line 12 extended permit tcp host 203.0.113.97 host 172.20.10.11 eq ssh (hitcnt=0) 0x2466cd03 
access-list OUTSIDE_IN line 13 extended permit tcp host 203.0.113.103 host 172.20.10.11 eq ssh (hitcnt=0) 0xee708a90 
access-list OUTSIDE_IN line 14 extended permit tcp host 198.51.100.171 host 172.20.10.11 eq ssh (hitcnt=0) 0xf1549653 
access-list OUTSIDE_IN line 15 extended permit tcp host 203.0.113.110 host 172.20.10.11 eq ssh (hitcnt=0) 0x5cd3b771 
access-list OUTSIDE_IN line 16 extended permit tcp host 203.0.113.118 host 172.20.10.11 eq ssh (hitcnt=0) 0xd465448c 
access-list OUTSIDE_IN line 17 extended permit tcp host 203.0.113.126 host 172.20.10.11 eq ssh (hitcnt=0) 0x22fe3ce0 
access-list OUTSIDE_IN line 18 extended permit tcp host 203.0.113.131 host 172.20.10.11 eq ssh (hitcnt=0) 0x2fe2cb89 
access-list OUTSIDE_IN line 19 extended permit tcp host 198.51.100.175 host 172.20.10.11 eq ssh (hitcnt=0) 0x10c1ce08 
access-list OUTSIDE_IN line 20 extended permit tcp host 198.51.100.179 host 172.20.10.11 eq ssh (hitcnt=0) 0x672d7303 
access-list OUTSIDE_IN line 21 extended permit tcp object-group CRES-SRC host 172.20.10.11 eq ssh (hitcnt=0) 0x9d204eaf 
  access-list OUTSIDE_IN line 21 extended permit tcp host 203.0.113.150 host 172.20.10.11 eq ssh (hitcnt=0) 0xc53a516c 
  access-list OUTSIDE_IN line 21 extended permit tcp host 203.0.113.151 host 172.20.10.11 eq ssh (hitcnt=0) 0xe233b9c2 
access-list OUTSIDE_IN line 22 extended permit tcp host 203.0.113.158 host 172.20.10.11 eq ssh (hitcnt=0) 0x99a01d60 
access-list OUTSIDE_IN line 23 extended permit tcp host 203.0.113.166 host 172.20.10.11 eq ssh (hitcnt=0) 0x65e64f13 
access-list OUTSIDE_IN line 24 extended permit tcp host 198.51.100.183 host 172.20.10.11 eq ssh (hitcnt=0) 0x0e8b214f 
access-list OUTSIDE_IN line 25 extended permit tcp host 203.0.113.172 host 172.20.10.11 eq ssh (hitcnt=0) 0xfc18f12a 
access-list OUTSIDE_IN line 26 extended permit tcp host 203.0.113.189 host 172.20.10.11 eq ssh (hitcnt=0) 0xfa0b5165 
access-list OUTSIDE_IN line 27 remark --- client FTP ---
access-list OUTSIDE_IN line 28 extended permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp (hitcnt=17) 0x8bdfc7be 
access-list OUTSIDE_IN line 29 extended permit tcp host 203.0.113.61 host 172.20.10.11 eq ftp-data (hitcnt=0) 0x7ab3e30a 
access-list OUTSIDE_IN line 30 extended permit tcp host 198.51.100.186 host 172.20.10.11 eq ftp (hitcnt=0) 0x4ac315b3 
access-list OUTSIDE_IN line 31 remark --- proof approval portal ---
access-list OUTSIDE_IN line 32 extended permit tcp any host 172.20.10.30 eq https (hitcnt=11464) 0xe1da11aa 
access-list OUTSIDE_IN line 33 extended permit tcp any host 172.20.10.30 eq www (hitcnt=137) 0x7d1cde47 
access-list OUTSIDE_IN line 34 remark --- mail relay (moved to hosted mail 2023) ---
access-list OUTSIDE_IN line 35 extended permit tcp any host 172.20.10.40 eq smtp (hitcnt=0) 0xc24cc9b9 
access-list OUTSIDE_IN line 36 extended permit tcp any host 172.20.10.40 eq https (hitcnt=0) 0x5cd9adc5 
access-list OUTSIDE_IN line 37 remark --- Ridgeway remote support, inserters 1 and 2 ---
access-list OUTSIDE_IN line 38 extended permit tcp host 203.0.113.180 host 10.60.0.31 eq 5900 (hitcnt=43) 0xd6d127b3 
access-list OUTSIDE_IN line 39 extended permit tcp host 203.0.113.180 host 10.60.0.32 eq 5900 (hitcnt=2) 0x6e570c7d 
access-list OUTSIDE_IN line 40 extended permit tcp host 203.0.113.180 host 10.60.0.31 eq telnet (hitcnt=0) 0x90c50787 
access-list OUTSIDE_IN line 41 remark backup vendor, tape restore help Aug 2022
access-list OUTSIDE_IN line 42 extended permit tcp host 198.51.100.197 host 10.40.10.30 eq 3389 (hitcnt=0) 0x39f093e4 
access-list OUTSIDE_IN line 43 extended permit icmp any any echo-reply (hitcnt=0) 0x394a1b8b 
access-list OUTSIDE_IN line 44 extended permit icmp any any unreachable (hitcnt=3127) 0xed501060 
access-list OUTSIDE_IN line 45 extended permit icmp any any time-exceeded (hitcnt=48) 0x63c45ef7 
access-list OUTSIDE_IN line 46 extended permit icmp any host 172.20.10.11 echo (hitcnt=611) 0x58b47dee 
access-list OUTSIDE_IN line 47 extended deny ip any any log informational interval 300 (hitcnt=4190) 0x6297e229 
access-list DMZ_IN; 16 elements; name hash: 0x69f3fbd9
access-list DMZ_IN line 1 remark --- mft01 to inside ---
access-list DMZ_IN line 2 extended permit tcp host 172.20.10.11 host 10.40.20.15 eq 445 (hitcnt=511) 0xda09888b 
access-list DMZ_IN line 3 extended permit tcp host 172.20.10.11 host 10.40.20.15 eq netbios-ssn (hitcnt=0) 0x813995e5 
access-list DMZ_IN line 4 extended permit tcp host 172.20.10.11 any eq ssh (hitcnt=0) 0xd313a82f 
access-list DMZ_IN line 5 extended permit tcp host 172.20.10.11 host 10.40.10.40 eq https (hitcnt=24) 0xeb136080 
access-list DMZ_IN line 6 remark --- portal --- TEMP wide open, proof images not loading, WB 11/2022
access-list DMZ_IN line 7 extended permit ip host 172.20.10.30 any (hitcnt=43687) 0x52d1dcda 
access-list DMZ_IN line 8 extended permit tcp host 172.20.10.30 host 10.40.30.50 eq 1433 (hitcnt=0) 0x7c2c0824 
access-list DMZ_IN line 9 extended permit tcp host 172.20.10.30 host 10.40.10.6 eq ldap (hitcnt=0) 0x92fc3ab5 
access-list DMZ_IN line 10 remark --- common services ---
access-list DMZ_IN line 11 extended permit udp 172.20.10.0 255.255.255.0 object-group CCS-NTP-DNS eq domain (hitcnt=9410) 0xe7cff254 
  access-list DMZ_IN line 11 extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.5 eq domain (hitcnt=0) 0x15851e59 
  access-list DMZ_IN line 11 extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.6 eq domain (hitcnt=9410) 0x85752ac6 
access-list DMZ_IN line 12 extended permit udp 172.20.10.0 255.255.255.0 object-group CCS-NTP-DNS eq ntp (hitcnt=2772) 0x25ffcbe7 
  access-list DMZ_IN line 12 extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.5 eq ntp (hitcnt=2772) 0x6022411d 
  access-list DMZ_IN line 12 extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.6 eq ntp (hitcnt=0) 0xd203f859 
access-list DMZ_IN line 13 extended permit udp 172.20.10.0 255.255.255.0 host 10.40.10.8 eq syslog (hitcnt=33600) 0x78e84411 
access-list DMZ_IN line 14 extended permit tcp 172.20.10.0 255.255.255.0 host 10.40.10.8 eq 6514 (hitcnt=9) 0x60a649e4 
access-list DMZ_IN line 15 remark --- mail relay ---
access-list DMZ_IN line 16 extended permit tcp host 172.20.10.40 host 10.40.10.25 eq smtp (hitcnt=0) 0x899fa5c1 
access-list DMZ_IN line 17 extended permit tcp host 172.20.10.40 any eq smtp (hitcnt=0) 0x9235c91f 
access-list DMZ_IN line 18 extended deny ip any any log informational interval 300 (hitcnt=9) 0x517c9e16 
access-list FLOOR_IN; 11 elements; name hash: 0xd3fb4cef
access-list FLOOR_IN line 1 remark --- production floor ---
access-list FLOOR_IN line 2 extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.30.25 eq 445 (hitcnt=3005) 0x1592a10b 
access-list FLOOR_IN line 3 extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.30.50 eq 1433 (hitcnt=818) 0x729c8591 
access-list FLOOR_IN line 4 extended permit tcp 10.60.0.0 255.255.255.0 host 10.40.20.50 eq 1521 (hitcnt=0) 0xe38c1906 
access-list FLOOR_IN line 5 extended permit udp 10.60.0.0 255.255.255.0 object-group CCS-NTP-DNS eq domain (hitcnt=14310) 0xe18fe922 
  access-list FLOOR_IN line 5 extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.5 eq domain (hitcnt=0) 0x5766f47b 
  access-list FLOOR_IN line 5 extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.6 eq domain (hitcnt=14310) 0x8207eae1 
access-list FLOOR_IN line 6 extended permit udp 10.60.0.0 255.255.255.0 object-group CCS-NTP-DNS eq ntp (hitcnt=13356) 0xc5ac0388 
  access-list FLOOR_IN line 6 extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.5 eq ntp (hitcnt=13356) 0xaf2057f9 
  access-list FLOOR_IN line 6 extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.6 eq ntp (hitcnt=0) 0xe03d2a6e 
access-list FLOOR_IN line 7 extended permit udp 10.60.0.0 255.255.255.0 host 10.40.10.8 eq syslog (hitcnt=0) 0x1f83a4d4 
access-list FLOOR_IN line 8 remark printer firmware updates
access-list FLOOR_IN line 9 extended permit tcp 10.60.0.0 255.255.255.0 any eq www (hitcnt=0) 0x246a73f1 
access-list FLOOR_IN line 10 extended permit tcp 10.60.0.0 255.255.255.0 any eq https (hitcnt=364) 0x348b92b4 
access-list FLOOR_IN line 11 extended deny ip any any log informational interval 300 (hitcnt=0) 0x12f8e045 
access-list TCB_CRYPTO; 1 elements; name hash: 0x1d6b4f96
access-list TCB_CRYPTO line 1 extended permit ip host 192.168.244.10 10.188.4.0 255.255.255.0 (hitcnt=41) 0x29bd20c5 
access-list IRVING_CRYPTO; 1 elements; name hash: 0xe338e17c
access-list IRVING_CRYPTO line 1 extended permit ip 10.40.0.0 255.255.0.0 10.70.0.0 255.255.255.0 (hitcnt=1288) 0xc987f43b 
ccs-asa1# 
```

## client\_exchange\_register.xlsx

[Open the file](inputs/client_exchange_register.xlsx) · Excel workbook, 13 KB

**Sheet: Clients**

| Clients that send us files |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Kept by Client Services. Addresses and software are what the client told us in the March 2026 survey. |   |   |   |   |   |   |   |   |   |   |
| Notice = business days the client needs before we change the address they connect to. Last edited 12/02/2026 IC. |   |   |   |   |   |   |   |   |   |   |
| ID | Client | Login | What they send | Data class | Source address on file | Software (client's answer) | File schedule | Files PGP-encrypted? | Notice, business days | Client's no-change dates |
| C-101 | Brazos Valley Health Plan | bvhp | Explanation of benefits, premium notices | Restricted | 203.0.113.10, 203.0.113.11 | Enterprise file transfer on Linux, FIPS mode | Daily, 02:00-04:00 | No | 10 | Dec 18 - Jan 3, 2027 |
| C-104 | Pecan Grove Federal Credit Union | pgfcu | Share and loan statements | Restricted | 203.0.113.24 | Java batch scheduler, SSH-2, AES-128 | Daily, 22:30 | No | 5 |   |
| C-107 | Town of Sunnybrook Water Utilities | sunnybrook | Water bills | Confidential | 203.0.113.37 | OpenSSH on Linux | Mondays, 06:00 | No | 5 |   |
| C-109 | Caprock Electric Cooperative | caprock | Electric bills, disconnect notices | Confidential | 203.0.113.61 | FTP client (Windows). Moving to FTPS with this cutover | Business days, 18:15 | No | 5 |   |
| C-112 | Northgate Pay, LLC | npay | Cardholder letters, adverse action notices | Restricted | 203.0.113.48/29 | In-house service written in Go | Hourly, business days | No | 3 |   |
| C-115 | Lakewood Community Credit Union | lwccu | Member statements | Restricted | 203.0.113.70 | OpenSSH, RHEL 8 | Daily, 23:15 | No | 5 |   |
| C-118 | Harwood Casualty Insurance | harwood | Policy renewal packets | Confidential | 203.0.113.84 | MOVEit Automation | Quarterly; next file Jan 5, 2027 | No | 10 |   |
| C-121 | Bluebonnet Savings Bank | bluebonnet | 1099-INT forms | Restricted | 203.0.113.97 | Not answered | Once a year; next file Jan 6, 2027 | Yes | 10 |   |
| C-123 | Mustang Receivables Management | mustang | Collection letters | Confidential | 203.0.113.103 | WinSCP script, Windows Server | Business days, 17:30 | No | 5 |   |
| C-126 | DFW Orthopedic Partners | dfwortho | Patient balance statements | Restricted | 203.0.113.110 | Python script | Business days, 19:00 | No | 5 |   |
| C-128 | Tarrant Valley Dental Plan | tvdp | Explanation of benefits | Restricted | 203.0.113.118 | OpenSSH, Ubuntu | Daily, 01:30 | No | 15 |   |
| C-130 | Red Oak Municipal Utility District | romud | Water and sewer bills | Confidential | 203.0.113.126 | OpenSSH, old Ubuntu box, replacing 2027 | Wednesdays, 05:30 | No | 3 |   |
| C-131 | Rowlett Creek Community Management | rowlettcm | HOA assessment coupons | Confidential | 203.0.113.131 | Windows built-in sftp | 1st of the month | No | 5 |   |
| C-134 | Crestline Mortgage Servicing | crestline | Mortgage statements, escrow analyses | Restricted | 203.0.113.150, 203.0.113.151 | GlobalSCAPE EFT | Daily, 00:30 | Yes | 15 |   |
| C-137 | Trinity Bend Municipal Court | tbcourt | Court notices | Confidential | 203.0.113.158 | psftp in a batch file | Business days, 16:00 | No | 5 |   |
| C-139 | Silver Creek Gas Utilities | silvercreek | Gas bills | Confidential | 203.0.113.166 | OpenSSH, CentOS 7 | Tuesdays, 04:00 | No | 10 |   |
| C-142 | Permian Basin Teachers Credit Union | permtcu | Member statements | Restricted | 203.0.113.172 | Java job, JSch | Daily, 21:45 | No | 20 |   |

**Sheet: Other connections**

| Banks, plants, vendors and places we send to |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| "Notice" works the same way as on the Clients sheet. Where we connect out, the other side has to allow our new source address. |   |   |   |   |   |   |   |   |   |
| ID | Other side | What it is for | Who connects to whom | Method | Address | Data class | Notice, business days | No-change dates | Notes |
| X-01 | Trinity Commerce Bank | Card and deposit statements | Both ways | Site-to-site VPN; SFTP from us, Connect:Direct from them | Peer 203.0.113.225 | Restricted | 10 | Dec 14, 2026 - Jan 8, 2027 | See the bank's VPN form. Cardholder data. |
| X-02 | Irving plant (ours) | Overflow printing, disaster recovery | Both ways | Site-to-site VPN | Peer 198.51.100.210; 10.70.0.0/24 | Restricted | 0 |   | Walter runs the FortiGate at that end |
| X-03 | Cross Timbers Gas | Gas bill files | We pull from them | SFTP, port 10022 | 203.0.113.120 | Confidential | 10 |   | They allow our source address only |
| X-04 | Concho Title | Proofs and returned-mail reports | We push to them | SFTP, port 22 | 192.0.2.150 | Confidential | 5 |   | They allow our source address only |
| X-05 | USPS PostalOne! | Mailing documentation and postage statements | We connect out from 10.40.20.40 | HTTPS | 192.0.2.200 | Internal | 0 |   | No allow list at their end |
| X-06 | Ridgeway Inserting Systems | Remote support for inserters 1 and 2 | They connect in | VNC | 203.0.113.180 | Internal | 0 |   | See their service bulletin, RB-26-14, in the replies |
| X-07 | Proof approval portal | Clients approve proofs online | Anyone with a login | HTTPS | portal01 | Confidential | 0 |   | DNS change only, portal.cedarcreststatement.com |

**Sheet: Former clients**

| Former clients, kept seven years for audit |   |   |   |
|---|---|---|---|
| ID | Client | Source address on file | Status |
| F-031 | Arroyo Heating Oil | 198.51.100.164 | Contract ended 06/30/2022 |
| F-036 | Lamar County Credit Union | 198.51.100.168 | Merged into Permian Basin Teachers CU, 2023 |
| F-038 | Ridgelea Pediatrics | 198.51.100.171 | Contract ended 12/31/2023 |
| F-040 | Kaufman Rural Water Supply | 198.51.100.175 | Contract ended 03/31/2024 |
| F-041 | Osage Plains Insurance | 198.51.100.179 | Contract ended 08/31/2024 |
| F-044 | Duck Creek Apartments Management | 198.51.100.183 | Contract ended 01/31/2025 |
| F-046 | Grapevine Springs Dental | 198.51.100.186 | Contract ended 05/31/2025 |
| F-049 | Ellis Auto Finance | 203.0.113.189 | Contract ended 10/31/2026. Final data return signed 11/06/2026 |

**Sheet: Our hosts**

| Servers and floor machines |   |   |   |
|---|---|---|---|
| Address | Name | Role | Owner |
| 10.40.5.10 | jump01 | Admin jump host. The only place admins connect from | Walter Begay |
| 10.40.10.5 | ntp01 | Time | Walter Begay |
| 10.40.10.6 | dc01 | Directory, internal DNS | Walter Begay |
| 10.40.10.8 | log01 | Log collector | Jamal Ross |
| 10.40.10.9 | mon01 | Monitoring, SNMP | Walter Begay |
| 10.40.10.25 | (retired) | Old Exchange server | - |
| 10.40.10.30 | backup01 | Backups. Connects to the agent on each server, tcp 9102 | Walter Begay |
| 10.40.10.40 | mirror01 | Internal patch mirror, HTTPS | Walter Begay |
| 10.40.20.15 | intake01 | Job intake. Collects client files, also runs SFTP pulls and pushes and the bank transfers | Walter Begay |
| 10.40.20.40 | postal01 | Presort and postal submission | Mail room |
| 10.40.20.50 | (retired) | Old Oracle piece tracking, off since 2024 | - |
| 10.40.30.20 | comp01 | Composition engine, sends print streams to the presses | Composition |
| 10.40.30.25 | compfs | Composition file share: job files, inserter control files, proof PDFs | Composition |
| 10.40.30.50 | trackdb | Job and piece tracking, SQL Server | Walter Begay |
| 10.40.30.77 | comp-ws7 | Composition workstation 7, day shift | Composition |
| 10.60.0.5 | rgw-conn | Ridgeway support connector, installed 11/18/2026 | Production |
| 10.60.0.21 | prs-1 | Continuous-form press 1 | Production |
| 10.60.0.22 | prs-2 | Continuous-form press 2 | Production |
| 10.60.0.23 | prs-3 | Cut-sheet printer 3 | Production |
| 10.60.0.24 | prs-4 | Cut-sheet printer 4 | Production |
| 10.60.0.31 | ins-1 | Inserter 1 | Production |
| 10.60.0.32 | ins-2 | Inserter 2 | Production |
| 10.70.0.15 | irv-job01 | Irving job controller | Walter Begay |
| 10.70.0.40 | irv-prs-1 | Irving press 1 | Production |
| 10.70.0.41 | irv-prs-2 | Irving press 2 | Production |
| 172.20.10.11 | mft01 | Old file transfer server, retires with the ASA | Walter Begay |
| 172.20.10.21 | mft02 | New file transfer server | Walter Begay |
| 172.20.10.30 | portal01 | Proof approval portal | Client Services |
| 172.20.10.40 | (retired) | Old mail relay, off since 2023 | - |

**Sheet: Change calendar**

| Change calendar, December 2026 and January 2027 |   |
|---|---|
| Item | Rule |
| Change nights | Tuesdays and Thursdays, 8:00 to 11:00 PM |
| First night for the new gateway | Tuesday, December 8, 2026 |
| No changes | December 31, 2026 (month-end production) |
| Company closed | December 24, December 25 and January 1 |
| Client notices | All go out Monday, December 7, 2026 |
| Counting notice | In our business days, starting the day after the notice goes out. The move can go in on the night of the last notice day or any change night after it |
| Old and new side by side | The ASA and mft01 stay up next to the new gateway and mft02. Each client moves on its own night. The old side can stay up only as long as the Elm Fork circuit does |

## client\_replies.pdf

[Open the file](inputs/client_replies.pdf) · PDF, 12 KB

```
--- page 1 of 6 ---
Transfer move 2026
Page 1
Folder print: Client Services / Transfer move 2026
20 messages, oldest first. Printed 12/03/2026 8:47 AM by Isabella Crabtree
From
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Sent
Fri 11/06/2026 10:14 AM
To
Client transfer contacts (bcc)
Subject
We are changing the address you send files to
Good morning,
In December and January we are moving file transfers to a new server on a new internet circuit. The
address you connect to will change. If we connect to you, the address we come from will change.
You will get a formal notice with your new address and the night of your move. Before then, please
reply with anything we should plan around: how much notice you need, dates you can't change things,
limits on your firewall, or software that is hard to change.
Thank you,
Isabella Crabtree
Client Services Manager
From
Transfer Desk <files@redoakmud.example>
Sent
Fri 11/06/2026 11:02 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Three business days is plenty. I know our transfer box is ancient, it gets replaced next year. The key on
it is the one you had us make in 2023.
From
IT Service Desk <servicedesk@lakewoodccu.example>
Sent
Mon 11/09/2026 9:20 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Five business days for the firewall change, please. Nothing has changed on our side. We connect from
203.0.113.70 as always.

--- page 2 of 6 ---
Transfer move 2026
Page 2
From
Andrew Nichols, Northgate Pay <anichols@northgatepay.example>
Sent
Mon 11/09/2026 2:47 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Address changes are easy for us, three business days.
One thing to know. Our sender is built to speak exactly one key exchange, curve25519-sha256, and
one cipher, chacha20-poly1305. That was a deliberate choice by our security team. If you need us to
support anything else it goes to our change board, and that takes 15 business days from the request
with no guarantee of a yes.
Andrew
From
John Sanchez, Pecan Grove FCU <jsanchez@pecangrovefcu.example>
Sent
Tue 11/10/2026 8:31 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
We need five business days.
The transfer runs inside our core vendor's batch scheduler and we can't touch the software until the
core upgrade in April. What I can do myself is change the address, the login and the key. The key
screen lets me generate RSA or ECDSA (256, 384 or 521) and I can send you the public half the same
day you ask.
John

--- page 3 of 6 ---
Transfer move 2026
Page 3
From
Aaron Luna, Town of Sunnybrook <aluna@sunnybrook-tx.example>
Sent
Tue 11/10/2026 4:05 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Hi Isabella,
Five business days is fine. Some background, because ours is the odd one. The billing server is Red
Hat 6 and the billing vendor doesn't support anything newer. The replacement is in this year's budget
and goes live the week of April 19, 2027. Until then I can't upgrade SSH on it, and there is no other
machine I can send from.
The county runs our firewall. They let us out on port 22 and nothing else, and they need a fixed
address. Other ports have been refused before.
You asked what's in the file: account, name, address, usage and amount due. For the customers on
bank draft it also has the routing and account number, because the stub prints the last four and your
program does the trimming.
GnuPG is on the server. We have never used it but I tested it last week and it works. If you want the file
encrypted, send me a public key and I'll need about two days to add it to the script.
Aaron
From
Systems <systems@caprockelectric.example>
Sent
Wed 11/11/2026 10:12 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
We are ready to leave plain FTP. Our new client does explicit FTPS on port 21, passive mode, TLS 1.2.
It won't do active mode.
Our firewall group opens outbound ports by number. They will open 21 plus a block of no more than 50
ports for the data connections, all to one address. We need the exact port numbers in your notice, and
five business days.
From
Brazos Valley Health Plan, Vendor Security <vendorsecurity@brazosvalleyhp.example>
Sent
Thu 11/12/2026 1:15 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Exhibit C as amended in July applies to the new server. Ten business days' written notice, with the
server key fingerprint. No changes December 18 through January 3. We will scan the new endpoint
from our two addresses in the first week after the move.

--- page 4 of 6 ---
Transfer move 2026
Page 4
From
Harwood Casualty, Data Operations <dataops@harwoodcasualty.example>
Sent
Fri 11/13/2026 3:38 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
We send quarterly. Last file was October 5 and the next is January 5. We replaced our transfer
software in late October, after that file went out, so the first time it talks to you will be the January run. It
is MOVEit Automation. I don't have a list of what it supports. Ten business days' notice, please.
From
Bluebonnet Savings, Tax Reporting <taxreporting@bluebonnetsavings.example>
Sent
Mon 11/16/2026 9:05 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
We only send once a year, the 1099-INT file. This season's goes on January 6 and you mail by
February 1. Our IT group says we have a new server since last January, at the same address. They
need ten business days. Could we send a test file beforehand? We have nobody on that system most
of the year.
From
Crestline Mortgage Servicing, EFT Admin <eftadmin@crestlineservicing.example>
Sent
Tue 11/17/2026 11:26 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Our change process is 15 business days from your written notice. We connect from .150 and .151 in
turn, so both need to be allowed.
From
Ridgeway Inserting Systems, Field Service <fieldservice@ridgewayinserting.example>
Sent
Wed 11/18/2026 2:50 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RB-26-14: Remote support connector
Service bulletin RB-26-14. Ridgeway is ending direct VNC support sessions. Your support connector
(10.60.0.5) was installed today and checks in with us over TLS at 203.0.113.181, port 443. It only ever
connects outward and nothing needs to be opened toward your floor. Our technicians will use VNC until
you tell us the connector is carrying your traffic, then stop. Sessions for both inserters run through the
connector.

--- page 5 of 6 ---
Transfer move 2026
Page 5
From
David Wang, Trinity Commerce Bank <dwang@trinitycommercebank.example>
Sent
Thu 11/19/2026 10:33 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
VPN form, request 26-3381
Isabella, our form is attached for your network people (request 26-3381). Please have them read
sections 4, 5 and 6 closely. Our freeze starts December 14 and I have no way around it for third parties.
When you have your new peer address, put it on the form and send it back.
David
From
Cross Timbers Gas, Integration <integration@crosstimbersgas.example>
Sent
Fri 11/20/2026 4:44 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
You connect to us, so what we need is the one address you'll be coming from. Ten business days to
get it through. Please don't send a range.
From
Accounts and Records, Concho Title <records@conchotitle.example>
Sent
Mon 11/23/2026 8:58 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Same here, we allow you by address. Five business days.
From
Permian Basin Teachers CU, Vendor Management <vendormgmt@pbtcu.example>
Sent
Mon 11/23/2026 1:20 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Any vendor address change goes through our vendor committee. Please allow 20 business days from
written notice.
From
Tarrant Valley Dental Plan, IT <it@tarrantvalleydental.example>
Sent
Tue 11/24/2026 9:41 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
15 business days. Nothing else to report. Ubuntu server, up to date.

--- page 6 of 6 ---
Transfer move 2026
Page 6
From
DFW Orthopedic Partners, IT <it@dfworthopartners.example>
Sent
Mon 11/30/2026 10:17 AM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
Five business days for us. Separately, we are changing internet providers. From Monday, December
21 our files will come from 203.0.113.142 and not 203.0.113.110.
From
Ellis Auto Finance, Operations <ops@ellisautofinance.example>
Sent
Tue 12/01/2026 3:12 PM
To
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Subject
RE: We are changing the address you send files to
We are no longer a customer as of October 31 so I don't think this applies. There may be an old job still
running on our side. I've asked for it to be switched off.
From
Isabella Crabtree <icrabtree@cedarcreststatement.com>
Sent
Wed 12/02/2026 5:06 PM
To
Jamal Ross <jross@cedarcreststatement.com>
Subject
Replies so far
Jamal, these are all the replies that said anything useful. Mustang, Trinity Bend, Silver Creek and
Rowlett Creek wrote back that the notice on the register is right and they have nothing to add.
I have the notice letter ready. I just need the address, the date and whatever each client has to change.
Isabella
```

## elm\_fork\_disconnect\_88-41207.pdf

[Open the file](inputs/elm_fork_disconnect_88-41207.pdf) · PDF, 3 KB

```
Elm Fork Communications   Order 88-41207
Page 1
Elm Fork Communications
Business Services, 2200 Canton Crossing, Dallas, TX
November 23, 2026
Cedar Crest Statement Services, Inc.
Attention: Olivia Ortiz, Director of IT
Disconnect order 88-41207. Circuit EFC-DAL-20417. Address block 198.51.100.16/28
Dear Ms. Ortiz:
This confirms your order to disconnect the circuit above. Service ends at 11:59 PM Central on
Thursday, December 31, 2026. The address block returns to our pool at the same time and cannot be
held, moved to another carrier or reissued to you later.
If you need more time, the circuit can continue month to month on these terms:
Item
Term
Charge
$2,350 for each calendar month, billed in full. Part months are not prorated
How to order
Email from an authorized contact to orders@elmforkcomm.com, quoting the disconnect
order number
Deadline
5:00 PM Central, Friday, December 11, 2026. After that the port is assigned to another
customer and the disconnect cannot be withdrawn
Months available
January and February 2027. State in the same email how many you want. A month
ordered is billed whether or not you use it
Addresses and speed
No change
Your authorized contacts on file are Olivia Ortiz and Walter Begay.
Sincerely,
Order Management
Elm Fork Communications
```

## gw2\_and\_mft02\_build\_sheet.docx

[Open the file](inputs/gw2_and_mft02_build_sheet.docx) · Word document, 137 KB

Walter Begay, updated December 3, 2026. Both machines are racked, patched and reachable from jump01. Neither carries client traffic yet.

Addresses: outside addresses in this folder are masked to documentation ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24), our usual practice for anything saved to the project share. The masking is the same in every file. Use them as they are. My load script swaps the real ones back in.

(picture)

#### ccs-gw2, the new gateway

| **Item**          | **Setting**                                                                                                          |
|-------------------|----------------------------------------------------------------------------------------------------------------------|
| System            | Debian 12. nftables 1.0.6, strongSwan 5.9.8 (swanctl). One gateway, no failover pair                                 |
| wan0              | 192.0.2.66/28. Router is 192.0.2.65. Blackland Fiber, live since December 1                                          |
| dmz0              | 172.20.10.2/24                                                                                                       |
| lan0              | 10.40.0.2/16                                                                                                         |
| floor0            | 10.60.0.2/24                                                                                                         |
| Forwarding        | On. Nothing is filtered until the rules file is loaded                                                               |
| IPsec             | Policy-based. No tunnel interfaces, so packets from a tunnel come in on wan0 after they are decrypted                |
| Rules file        | /etc/nftables.conf. I load it with nft -f over SSH from jump01, and it loads at boot                                 |
| VPN file          | /etc/swanctl/conf.d/ccs.conf                                                                                         |
| Needs from inside | DNS from dc01, time from ntp01, patches from mirror01 (443), logs to log01 over TLS (6514). mon01 polls it by SNMPv3 |

#### Outside addresses

| **Address**                   | **Use**                                                                              |
|-------------------------------|--------------------------------------------------------------------------------------|
| 192.0.2.66                    | Gateway itself, and VPN peer                                                         |
| 192.0.2.68                    | transfer.cedarcreststatement.com (SFTP and FTPS)                                     |
| 192.0.2.70                    | portal.cedarcreststatement.com                                                       |
| 192.0.2.69, 192.0.2.71 to .78 | Free. The router sends the whole block to gw2, which answers for every address in it |

#### mft02, the new file transfer server

| **Item**          | **Setting**                                                                                                                                                                   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| System            | Debian 12. OpenSSH 9.2p1, ProFTPD 1.3.8                                                                                                                                       |
| Addresses         | 172.20.10.21 is the main one. 172.20.10.22, .23 and .24 are also up on the same card and not used by anything yet                                                             |
| Default route     | 172.20.10.2 (gw2). It went through the ASA until December 3                                                                                                                   |
| Admin SSH         | Its own service on 172.20.10.21 port 8022, finished. Leave it alone                                                                                                           |
| SFTP service      | Not configured. Nothing is listening on port 22. If it needs more than one service I can add systemd units, just give me the files                                            |
| Server keys made  | /etc/ssh/keys/ssh_host_rsa_key (RSA 3072), /etc/ssh/keys/ssh_host_ecdsa_key (P-256), /etc/ssh/keys/ssh_host_ed25519_key. All new. The mft01 keys stay with mft01              |
| Client accounts   | Same logins as mft01, all in group sftpclients. Home is /srv/mft/\<login\>, owned by root, with in and out folders. Public keys copied to /etc/ssh/client_keys/\<login\>      |
| intake01 account  | Login intake, ECDSA key, in group sftpclients. Home is /srv/mft. It may read and clear every client's folders. It connects to 172.20.10.21 port 22 and runs a current OpenSSH |
| FTPS              | See proftpd.conf.draft. Finish it with the rules                                                                                                                              |
| Needs from inside | DNS, time, patches from mirror01, logs to log01 over TLS. Backed up by backup01 and polled by mon01 like the old one                                                          |

#### What changes inside

- intake01 collects from mft02 over SFTP every five minutes. mft02 never connects to intake01. The old push to the intake share (SMB) goes away with mft01.

- portal01 looks people up over LDAPS (636) since November 30. Plain LDAP is off.

- mft02, portal01 and gw2 send logs to log01 over TLS. UDP syslog goes away with mft01.

- portal01 will use gw2 as its route once the portal address moves. Its own web server handles TLS and sends port 80 to 443.

- On move nights I change the routes on intake01 and the core switch so traffic for that client, bank or plant leaves through gw2.

- When the last connection has moved, the ASA and mft01 are switched off.

#### Irving

The FortiGate at Irving (198.51.100.210) does IKEv2, AES-256-GCM and groups 19 to 21. I will set it to match whatever the VPN file says. Its inside network is 10.70.0.0/24.

## mft01\_sshd\_2026-11-23\_to\_2026-12-02.log

[Open the file](inputs/mft01_sshd_2026-11-23_to_2026-12-02.log) · log, 1.1 MB

```
Nov 23 00:13:49 mft01 sshd[18243]: debug1: Forked child 18243.
Nov 23 00:13:49 mft01 sshd[18243]: Connection from 198.51.100.252 port 60093 on 172.20.10.11 port 22
Nov 23 00:13:49 mft01 sshd[18243]: Bad protocol version identification '\003' from 198.51.100.252 port 60093
Nov 23 00:30:49 mft01 sshd[18257]: debug1: Forked child 18257.
Nov 23 00:30:49 mft01 sshd[18257]: Connection from 203.0.113.150 port 62172 on 172.20.10.11 port 22
Nov 23 00:30:49 mft01 sshd[18257]: debug1: Client protocol version 2.0; client software version 1.82_sshlib GlobalSCAPE
Nov 23 00:30:49 mft01 sshd[18257]: debug1: no match: 1.82_sshlib GlobalSCAPE
Nov 23 00:30:49 mft01 sshd[18257]: debug1: Local version string SSH-2.0-OpenSSH_7.4
Nov 23 00:30:49 mft01 sshd[18257]: debug1: Enabling compatibility mode for protocol 2.0
Nov 23 00:30:49 mft01 sshd[18257]: debug1: SSH2_MSG_KEXINIT sent [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: SSH2_MSG_KEXINIT received [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: local server KEXINIT proposal [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: KEX algorithms: curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha1,diffie-hellman-group14-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: host key algorithms: ssh-rsa,rsa-sha2-512,rsa-sha2-256,ecdsa-sha2-nistp256,ssh-ed25519 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: ciphers ctos: chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com,aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: ciphers stoc: chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com,aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: MACs ctos: umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: MACs stoc: umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: compression ctos: none,zlib@openssh.com [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: compression stoc: none,zlib@openssh.com [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: languages ctos:  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: languages stoc:  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: first_kex_follows 0  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: reserved 0  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: peer client KEXINIT proposal [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: KEX algorithms: diffie-hellman-group14-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: host key algorithms: rsa-sha2-512,rsa-sha2-256,ssh-rsa [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: ciphers ctos: aes256-ctr,aes192-ctr,aes128-ctr,aes256-cbc,aes128-cbc,3des-cbc [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: ciphers stoc: aes256-ctr,aes192-ctr,aes128-ctr,aes256-cbc,aes128-cbc,3des-cbc [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: MACs ctos: hmac-sha2-512,hmac-sha2-256,hmac-sha1,hmac-md5 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: MACs stoc: hmac-sha2-512,hmac-sha2-256,hmac-sha1,hmac-md5 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: compression ctos: none,zlib@openssh.com [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: compression stoc: none,zlib@openssh.com [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: languages ctos:  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: languages stoc:  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: first_kex_follows 0  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug2: reserved 0  [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: kex: algorithm: diffie-hellman-group14-sha256 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: kex: host key algorithm: rsa-sha2-512 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: kex: client->server cipher: aes256-ctr MAC: hmac-sha2-512 compression: none [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: kex: server->client cipher: aes256-ctr MAC: hmac-sha2-512 compression: none [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: SSH2_MSG_NEWKEYS received [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: userauth-request for user crestline service ssh-connection method none [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: attempt 0 failures 0 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: userauth-request for user crestline service ssh-connection method publickey [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: debug1: attempt 1 failures 0 [preauth]
Nov 23 00:30:49 mft01 sshd[18257]: Accepted publickey for crestline from 203.0.113.150 port 62172 ssh2: RSA SHA256:+wZbjUtIzub+oF8wj2Xi2mUWzsjs6+zFJim/pohMToY
Nov 23 00:30:49 mft01 sshd[18257]: pam_unix(sshd:session): session opened for user crestline by (uid=0)
Nov 23 00:30:49 mft01 sshd[18257]: Starting session: subsystem 'sftp' for crestline from 203.0.113.150 port 62172 id 0
Nov 23 00:31:00 mft01 sshd[18257]: Received disconnect from 203.0.113.150 port 62172:11: disconnected by user
Nov 23 00:31:00 mft01 sshd[18257]: Disconnected from 203.0.113.150 port 62172
Nov 23 00:31:00 mft01 sshd[18257]: pam_unix(sshd:session): session closed for user crestline
Nov 23 00:55:39 mft01 sshd[18281]: debug1: Forked child 18281.
Nov 23 00:55:39 mft01 sshd[18281]: Connection from 203.0.113.151 port 56475 on 172.20.10.11 port 22
Nov 23 00:55:39 mft01 sshd[18281]: debug1: Client protocol version 2.0; client software version 1.82_sshlib GlobalSCAPE
Nov 23 00:55:39 mft01 sshd[18281]: debug1: no match: 1.82_sshlib GlobalSCAPE
Nov 23 00:55:39 mft01 sshd[18281]: debug1: Local version string SSH-2.0-OpenSSH_7.4
Nov 23 00:55:39 mft01 sshd[18281]: debug1: Enabling compatibility mode for protocol 2.0
Nov 23 00:55:39 mft01 sshd[18281]: debug1: SSH2_MSG_KEXINIT sent [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: SSH2_MSG_KEXINIT received [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: local server KEXINIT proposal [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: KEX algorithms: curve25519-sha256,curve25519-sha256@libssh.org,ecdh-sha2-nistp256,ecdh-sha2-nistp384,ecdh-sha2-nistp521,diffie-hellman-group-exchange-sha256,diffie-hellman-group16-sha512,diffie-hellman-group18-sha512,diffie-hellman-group-exchange-sha1,diffie-hellman-group14-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: host key algorithms: ssh-rsa,rsa-sha2-512,rsa-sha2-256,ecdsa-sha2-nistp256,ssh-ed25519 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: ciphers ctos: chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com,aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: ciphers stoc: chacha20-poly1305@openssh.com,aes128-ctr,aes192-ctr,aes256-ctr,aes128-gcm@openssh.com,aes256-gcm@openssh.com,aes128-cbc,aes192-cbc,aes256-cbc,blowfish-cbc,cast128-cbc,3des-cbc [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: MACs ctos: umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: MACs stoc: umac-64-etm@openssh.com,umac-128-etm@openssh.com,hmac-sha2-256-etm@openssh.com,hmac-sha2-512-etm@openssh.com,hmac-sha1-etm@openssh.com,umac-64@openssh.com,umac-128@openssh.com,hmac-sha2-256,hmac-sha2-512,hmac-sha1 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: compression ctos: none,zlib@openssh.com [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: compression stoc: none,zlib@openssh.com [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: languages ctos:  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: languages stoc:  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: first_kex_follows 0  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: reserved 0  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: peer client KEXINIT proposal [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: KEX algorithms: diffie-hellman-group14-sha256,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: host key algorithms: rsa-sha2-512,rsa-sha2-256,ssh-rsa [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: ciphers ctos: aes256-ctr,aes192-ctr,aes128-ctr,aes256-cbc,aes128-cbc,3des-cbc [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: ciphers stoc: aes256-ctr,aes192-ctr,aes128-ctr,aes256-cbc,aes128-cbc,3des-cbc [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: MACs ctos: hmac-sha2-512,hmac-sha2-256,hmac-sha1,hmac-md5 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: MACs stoc: hmac-sha2-512,hmac-sha2-256,hmac-sha1,hmac-md5 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: compression ctos: none,zlib@openssh.com [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: compression stoc: none,zlib@openssh.com [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: languages ctos:  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: languages stoc:  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: first_kex_follows 0  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug2: reserved 0  [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: kex: algorithm: diffie-hellman-group14-sha256 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: kex: host key algorithm: rsa-sha2-512 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: kex: client->server cipher: aes256-ctr MAC: hmac-sha2-512 compression: none [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: kex: server->client cipher: aes256-ctr MAC: hmac-sha2-512 compression: none [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: SSH2_MSG_NEWKEYS received [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: userauth-request for user crestline service ssh-connection method none [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: attempt 0 failures 0 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: userauth-request for user crestline service ssh-connection method publickey [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: debug1: attempt 1 failures 0 [preauth]
Nov 23 00:55:39 mft01 sshd[18281]: Accepted publickey for crestline from 203.0.113.151 port 56475 ssh2: RSA SHA256:+wZbjUtIzub+oF8wj2Xi2mUWzsjs6+zFJim/pohMToY
Nov 23 00:55:39 mft01 sshd[18281]: pam_unix(sshd:session): session opened for user crestline by (uid=0)
Nov 23 00:55:39 mft01 sshd[18281]: Starting session: subsystem 'sftp' for crestline from 203.0.113.151 port 56475 id 0
Nov 23 00:57:37 mft01 sshd[18322]: debug1: Forked child 18322.
Nov 23 00:57:37 mft01 sshd[18322]: Connection from 192.0.2.223 port 42648 on 172.20.10.11 port 22
Nov 23 00:57:38 mft01 sshd[18322]: Bad protocol version identification '\003' from 192.0.2.223 port 42648
Nov 23 00:59:44 mft01 sshd[18281]: Received disconnect from 203.0.113.151 port 56475:11: disconnected by user
Nov 23 00:59:44 mft01 sshd[18281]: Disconnected from 203.0.113.151 port 56475
Nov 23 00:59:44 mft01 sshd[18281]: pam_unix(sshd:session): session closed for user crestline
Nov 23 01:30:48 mft01 sshd[18327]: debug1: Forked child 18327.

… (the rest is in the original file)
```

## proftpd.conf.draft

[Open the file](inputs/proftpd.conf.draft) · DRAFT file, 2 KB

```
# /etc/proftpd/proftpd.conf on mft02
# DRAFT, W. Begay 11/25/2026. Copied from the mft01 config and renamed. Not loaded yet.
# One client uses this service: Caprock (login caprock).

ServerName                      "transfer.cedarcreststatement.com"
ServerType                      standalone
DefaultServer                   on
UseIPv6                         off
DefaultAddress                  172.20.10.21
SocketBindTight                 on
Port                            21
MasqueradeAddress               198.51.100.21

User                            proftpd
Group                           nogroup
Umask                           027 027
MaxInstances                    30
TimeoutIdle                     600
TimeoutNoTransfer               600
TimeoutStalled                  300

DefaultRoot                     /srv/mft/%u
RequireValidShell               off
UseReverseDNS                   off
AllowOverwrite                  on
AuthOrder                       mod_auth_unix.c

<Limit LOGIN>
  AllowUser                     caprock
  DenyAll
</Limit>

LoadModule                      mod_tls.c
<IfModule mod_tls.c>
  TLSEngine                     on
  TLSLog                        /var/log/proftpd/tls.log
  TLSProtocol                   TLSv1 TLSv1.1 TLSv1.2
  TLSRequired                   ctrl
  TLSRSACertificateFile         /etc/ssl/ccs/transfer.crt
  TLSRSACertificateKeyFile      /etc/ssl/ccs/transfer.key
  TLSCertificateChainFile       /etc/ssl/ccs/transfer-chain.crt
  TLSVerifyClient               off
  TLSOptions                    NoSessionReuseRequired
</IfModule>

SystemLog                       /var/log/proftpd/proftpd.log
TransferLog                     /var/log/proftpd/xferlog
```

## trinity\_commerce\_vpn\_form\_26-3381.xlsx

[Open the file](inputs/trinity_commerce_vpn_form_26-3381.xlsx) · Excel workbook, 7 KB

**Sheet: VPN form**

|   | Trinity Commerce Bank |   |   |
|---|---|---|---|
|   | Third-party site-to-site VPN form   NS-114 rev 9 |   |   |
|   | Request 26-3381   Cedar Crest Statement Services   Prepared by David Wang, Network Security, 11/19/2026 |   |   |
|   | 1. Gateways |   |   |
|   | Item | Bank | Third party |
| 1 | Peer address | 203.0.113.225 | New address: to be supplied (currently 198.51.100.18) |
| 2 | Device | Palo Alto Networks, PAN-OS 11.1 | To be supplied |
| 3 | IKE identity | IPv4 address, 203.0.113.225 | IPv4 address, same as peer address |
| 4 | Authentication | Pre-shared key, 40 characters. Read out by phone, never in email | Same |
|   | 2. Phase 1 (IKE) |   |   |
|   | Item | Bank | Third party |
| 1 | Version | IKEv2 only. IKEv1 tunnels are turned off as each third party moves | Must match |
| 2 | Encryption | AES-256-GCM, 16-octet ICV | Must match |
| 3 | PRF | SHA-384 | Must match |
| 4 | Diffie-Hellman group | 20 | Must match |
| 5 | Lifetime | 28,800 seconds | Must match |
| 6 | Dead peer detection | 30 seconds | 30 seconds or less |
|   | 3. Phase 2 (ESP) |   |   |
|   | Item | Bank | Third party |
| 1 | Encryption | AES-256-GCM, 16-octet ICV | Must match |
| 2 | Perfect forward secrecy | Group 20 | Must match |
| 3 | Lifetime | 3,600 seconds. No volume limit | Must match |
| 4 | Selectors | One child SA for each host pair in section 4 | Must match. No subnets |
|   | 4. Protected hosts and services |   |   |
|   | Bank host | Service | Third-party host |
| 1 | 10.188.4.20 (SFTP server) | Third party connects to TCP 22 | 192.168.244.10/32 |
| 2 | 10.188.4.21 (Connect:Direct node) | Bank connects to TCP 1364 | 192.168.244.10/32 |
| 3 | 10.188.4.21 (tunnel monitor) | Bank pings every 60 seconds. 15 minutes without a reply opens an incident | 192.168.244.10/32 |
|   | 5. Addressing |   |   |
|   | Item | Bank | Third party |
| 1 | Third-party hosts as seen by the bank | 192.168.244.10, assigned by the bank in 2019. Keep it. 10.40.0.0/16 is in use inside the bank and is dropped at our edge |   |
|   | 6. Scheduling |   |   |
|   | Item | Bank | Third party |
| 1 | Notice | 10 business days before a peer address change |   |
| 2 | Change freeze | December 14, 2026 through January 8, 2027. No exceptions for third-party connections |   |
| 3 | Cutover | Bank engineer on the line 8:00 to 10:00 PM Central. Old tunnel removed the same night |   |
