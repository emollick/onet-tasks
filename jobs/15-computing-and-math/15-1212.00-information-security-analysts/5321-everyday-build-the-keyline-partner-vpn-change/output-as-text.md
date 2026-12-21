# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0049377\_rke-edge-fw01\_KEYLINE.txt

[Open the file](output/CHG0049377_rke-edge-fw01_KEYLINE.txt) · text, 19 KB

```
! =====================================================================
! 1. HEADER
! =====================================================================
! Change     : CHG0049377   (request RITM0091847)
! Firewall   : rke-edge-fw01, ASA 9.20(3)4, paste into the ACTIVE unit
! Window     : Thu 2026-12-17, 22:00 to 23:59 ET
! Partner    : Keyline Document Services, LLC   Tag: KEYLINE
! Peer       : 203.0.113.86 (Palo Alto PA-1410 pair)
! Our peer   : 198.51.100.10
! Author     : ____________________
! Date       : 2026-12-11
! Built from : running config of 2026-12-09, NET-STD-014 v4.2
! On call    : Kwame Hunter, 540-555-0126
! Keyline    : Victoria Fontenot, cell 423-555-0171 for the cutover
!
! Crypto     : IKEv2, AES-256-GCM, PRF SHA-384, DH 20, 86400 s
!              ESP AES-256-GCM, PFS 20, 3600 s, no data limit
!              Shared IKE policy 10 and proposal ESP-AES256-GCM.
! Map entry  : OUTSIDE_MAP 80
!
! NAT block  : 172.31.240.208/28
!   172.31.240.209   SRV-IMGVIEW     10.12.20.40   inside
!   172.31.240.210   SRV-IBMI-PROD   10.12.8.10    inside
!   172.31.240.211   SRV-IMGEXP01    10.12.20.52   inside
!   172.31.240.212   SRV-B2B-SFTP    10.12.60.15   b2b
!   172.31.240.213   SRV-NMS01       10.12.4.21    inside
!
! Keyline    : 192.168.214.0/26     keying workstations
!              192.168.214.77/32    batch server KDSBATCH2
!
! Flows (line numbers are from the request; line 4 was withdrawn)
!   1  workstations  to  SRV-IMGVIEW     TCP 443
!   2  workstations  to  SRV-IBMI-PROD   TCP 992, 9470, 9475, 9476
!   3  SRV-IMGEXP01  to  KDSBATCH2       TCP 10022
!   5  KDSBATCH2     to  SRV-B2B-SFTP    TCP 22
!   6  SRV-NMS01     to  KDSBATCH2       ICMP echo
!
! HOW TO RUN IT
!   Paste one numbered block at a time (2.1, 2.2, 3.1 ...) in order.
!   Read the output against the EXPECT lines before the next block.
!   Only block 3.3 needs editing: it takes the key.
!   Section 5 is the backout. Paste it only if something fails.
!
! =====================================================================
! 2. PRE-CHECKS          Nothing in section 2 changes the running config.
!                        If any EXPECT does not match, stop here and
!                        call Keoni Lane.
! =====================================================================
!
! ---- 2.1 Right box, right unit ----------------------------------------
! EXPECT: This host is Active, Other host is Standby Ready.
! If this host is Standby, log in to the active unit instead.
!
terminal pager 0
show clock
show hostname
show failover state
!
! ---- 2.2 Save a copy of the running config ----------------------------
! EXPECT: the file is listed with a size above zero.
! It stays on the firewall until the change is closed. Do not copy it
! off the box, it holds the partner keys.
!
copy /noconfirm running-config disk0:/CHG0049377_pre.cfg
dir disk0:/CHG0049377_pre.cfg
!
! ---- 2.3 Names and addresses are free ---------------------------------
! EXPECT: no output at all from these eight commands.
!
show running-config | include KEYLINE
show running-config | include SRV-IMGVIEW
show running-config | include SRV-IMGEXP01
show running-config | include 10.12.20.40
show running-config | include 10.12.20.52
show running-config | include 203.0.113.86
show running-config | include 172.31.240.2
show running-config | include 192.168.214
!
! ---- 2.4 Map number 80 is next ----------------------------------------
! EXPECT: six lines, entries 10, 20, 40, 50, 60 and 70. No 80.
!
show running-config crypto map | include match address
!
! ---- 2.5 The shared pieces we reuse are there -------------------------
! EXPECT: SRV-IBMI-PROD 10.12.8.10, SRV-B2B-SFTP 10.12.60.15,
!         SRV-NMS01 10.12.4.21
!
show running-config object in-line | include SRV-IBMI-PROD
show running-config object in-line | include SRV-B2B-SFTP
show running-config object in-line | include SRV-NMS01
!
! EXPECT: policy 10 = aes-gcm-256, integrity null, group 20, prf sha384,
!         lifetime 86400. Proposal ESP-AES256-GCM = aes-gcm-256, null.
!
show running-config crypto ikev2
show running-config crypto ipsec
!
! ---- 2.6 Rule positions -----------------------------------------------
! The new rules go in by line number, so these two must match exactly.
! EXPECT: outside_access_in line 16 remark === CLEANUP - keep last ===
! EXPECT: inside_access_in line 19 remark === GENERAL EGRESS ===
!
show access-list outside_access_in | include line 16 remark
show access-list inside_access_in | include line 19 remark
!
! ---- 2.7 Tunnels that are up now --------------------------------------
! Write this list down. Block 4.6 compares against it.
! Configured peers: 203.0.113.12, 203.0.113.41, 192.0.2.77,
!                   203.0.113.150, 192.0.2.133, 203.0.113.201
!
show vpn-sessiondb l2l | include Connection
!
! =====================================================================
! 3. CONFIGURATION
!    The map entry goes in before the routes and rules, so nothing for
!    Keyline can leave unencrypted. The peer is let in last.
!    If a line returns ERROR, stop and go to section 5.
!    "WARNING: The crypto map entry is incomplete" in 3.4 is normal
!    until that block finishes.
! =====================================================================
!
! ---- 3.1 Objects and groups -------------------------------------------
!
configure terminal
object network SRV-IMGVIEW
 host 10.12.20.40
 description Scanned bill image viewer
object network SRV-IMGEXP01
 host 10.12.20.52
 description Image export server
object network P-KEYLINE-WKS
 subnet 192.168.214.0 255.255.255.192
 description Keyline Document Services
object network P-KEYLINE-BATCH
 host 192.168.214.77
 description Keyline Document Services
object network N-KEYLINE-BLOCK
 subnet 172.31.240.208 255.255.255.240
 description NAT block for Keyline Document Services
object network N-KEYLINE-IMGVIEW
 host 172.31.240.209
object network N-KEYLINE-IBMI-PROD
 host 172.31.240.210
object network N-KEYLINE-IMGEXP01
 host 172.31.240.211
object network N-KEYLINE-B2B-SFTP
 host 172.31.240.212
object network N-KEYLINE-NMS01
 host 172.31.240.213
object-group network PG-KEYLINE
 description Keyline Document Services - all networks in tunnel
 network-object object P-KEYLINE-WKS
 network-object object P-KEYLINE-BATCH
object-group service SVC-KEYLINE-IBMI tcp
 description 5250 over TLS and the TLS host servers
 port-object eq 992
 port-object eq 9470
 port-object eq 9475
 port-object eq 9476
 exit
!
! ---- 3.2 Crypto ACL and group policy ----------------------------------
!
access-list VPN-KEYLINE extended permit ip object N-KEYLINE-BLOCK object P-KEYLINE-WKS
access-list VPN-KEYLINE extended permit ip object N-KEYLINE-BLOCK object P-KEYLINE-BATCH
group-policy GP-KEYLINE internal
group-policy GP-KEYLINE attributes
 vpn-idle-timeout none
 vpn-session-timeout none
 vpn-tunnel-protocol ikev2
 exit
!
! ---- 3.3 Tunnel group and key     *** EDIT BEFORE PASTING *** ---------
! Replace <PSK> on BOTH lines with the same new key. If you paste it as
! it is, the firewall accepts the text <PSK> as the key.
! Key: 40 or more random characters, letters and digits only. A
! question mark or a space breaks the paste.
! Read it to Victoria by phone on 423-555-0171. Never put it in a
! ticket, email, chat or saved file, including a saved copy of this one.
!
tunnel-group 203.0.113.86 type ipsec-l2l
tunnel-group 203.0.113.86 general-attributes
 default-group-policy GP-KEYLINE
tunnel-group 203.0.113.86 ipsec-attributes
 isakmp keepalive threshold 10 retry 2
 ikev2 remote-authentication pre-shared-key <PSK>
 ikev2 local-authentication pre-shared-key <PSK>
 exit
!
! ---- 3.4 Crypto map entry 80 ------------------------------------------
!
crypto map OUTSIDE_MAP 80 match address VPN-KEYLINE
crypto map OUTSIDE_MAP 80 set pfs group20
crypto map OUTSIDE_MAP 80 set peer 203.0.113.86
crypto map OUTSIDE_MAP 80 set ikev2 ipsec-proposal ESP-AES256-GCM
crypto map OUTSIDE_MAP 80 set security-association lifetime seconds 3600
crypto map OUTSIDE_MAP 80 set security-association lifetime kilobytes unlimited
!
! ---- 3.5 NAT ----------------------------------------------------------
!
nat (inside,outside) source static SRV-IMGVIEW N-KEYLINE-IMGVIEW destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
nat (inside,outside) source static SRV-IBMI-PROD N-KEYLINE-IBMI-PROD destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
nat (inside,outside) source static SRV-IMGEXP01 N-KEYLINE-IMGEXP01 destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
nat (b2b,outside) source static SRV-B2B-SFTP N-KEYLINE-B2B-SFTP destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
nat (inside,outside) source static SRV-NMS01 N-KEYLINE-NMS01 destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
!
! ---- 3.6 Routes -------------------------------------------------------
!
route outside 192.168.214.0 255.255.255.192 198.51.100.1 1
route outside 192.168.214.77 255.255.255.255 198.51.100.1 1
!
! ---- 3.7 Firewall rules -----------------------------------------------
! b2b_access_in needs nothing: Keyline starts the SFTP session.
!
access-list outside_access_in line 16 remark KEYLINE CHG0049377
access-list outside_access_in line 17 extended permit tcp object P-KEYLINE-WKS object SRV-IMGVIEW eq https log
access-list outside_access_in line 18 extended permit tcp object P-KEYLINE-WKS object SRV-IBMI-PROD object-group SVC-KEYLINE-IBMI log
access-list outside_access_in line 19 extended permit tcp object P-KEYLINE-BATCH object SRV-B2B-SFTP eq ssh log
access-list inside_access_in line 19 remark KEYLINE CHG0049377
access-list inside_access_in line 20 extended permit tcp object SRV-IMGEXP01 object P-KEYLINE-BATCH eq 10022 log
access-list inside_access_in line 21 extended permit icmp object SRV-NMS01 object P-KEYLINE-BATCH echo log
!
! ---- 3.8 Let the peer in ----------------------------------------------
!
object-group network PARTNER-PEERS
 network-object host 203.0.113.86
 exit
end
!
! ---- 3.9 Read it back -------------------------------------------------
! EXPECT: outside rules on lines 16 to 19, CLEANUP remark now line 20.
! EXPECT: inside rules on lines 19 to 21, GENERAL EGRESS now line 22.
!
show access-list outside_access_in | include KEYLINE
show access-list outside_access_in | include line 20 remark
show access-list inside_access_in | include KEYLINE
show access-list inside_access_in | include line 22 remark
!
! EXPECT: six map lines for entry 80, five NAT lines, two routes.
!
show running-config crypto map | include OUTSIDE_MAP 80
show running-config nat | include KEYLINE
show running-config route | include 192.168.214
!
! =====================================================================
! 4. VERIFICATION
!    Have Victoria on the phone with the key loaded and her side
!    committed. She needs one PC that reaches us from 192.168.214.0/26,
!    and a login on KDSBATCH2.
!    If a check fails and cannot be fixed inside the window, go to
!    section 5.
! =====================================================================
!
! ---- 4.1 Bring the tunnel up ------------------------------------------
! This trace starts the tunnel. It can end in "Action: drop" because the
! tunnel is not up yet. That is fine. Wait five seconds, then go to 4.2.
!
packet-tracer input inside icmp 10.12.4.21 8 0 192.168.214.77
!
! ---- 4.2 IKE and IPsec state, and flow 6 rule path --------------------
! EXPECT: translated to 172.31.240.213, VPN encrypt, Action: allow.
!
packet-tracer input inside icmp 10.12.4.21 8 0 192.168.214.77
!
! EXPECT, for 198.51.100.10 to 203.0.113.86: READY, AES-GCM 256,
!         DH Grp:20, PSK both ways.
!
show crypto ikev2 sa detail
!
! EXPECT: local 172.31.240.208/255.255.255.240, remote
!         192.168.214.77/255.255.255.255, esp-aes-gcm-256, PFS Group 20.
! The 192.168.214.0/26 pair appears in block 4.4, once a Keyline
! workstation sends traffic.
!
show crypto ipsec sa peer 203.0.113.86
!
! If there is no IKE SA: key typed differently on the two ends, or a
! Phase 1 mismatch. IKE SA but no IPsec SA: proxy IDs or PFS. Look at:
!   show logging | include 203.0.113.86
!
! ---- 4.3 Our flows, live ----------------------------------------------
! Flow 6. On SRV-NMS01, run:   ping 192.168.214.77
! EXPECT: replies.
!
! Flow 3. The trace, then a live TCP test sent as SRV-IMGEXP01.
! EXPECT: trace translated to 172.31.240.211, Action: allow.
! EXPECT: TCP ping succeeds (!!!!!).
!
packet-tracer input inside tcp 10.12.20.52 50000 192.168.214.77 10022
ping tcp inside 192.168.214.77 10022 source 10.12.20.52 0
!
! ---- 4.4 Keyline flows, live ------------------------------------------
! Ask Victoria to open these. EXPECT: every one connects.
!   Flow 1, from a workstation PC : 172.31.240.209 port 443
!   Flow 2, from a workstation PC : 172.31.240.210 ports 992, 9470,
!                                   9475 and 9476
!   Flow 5, from KDSBATCH2        : 172.31.240.212 port 22
! In PowerShell:  Test-NetConnection 172.31.240.209 -Port 443
!
! Once she is done, paste this.
! EXPECT: both pairs listed (192.168.214.0/26 and 192.168.214.77/32),
!         encaps and decaps above zero on each.
! EXPECT: six rule lines, hitcnt above zero on all six. Check this now,
!         because the traces in 4.5 can add to the counts.
!
show crypto ipsec sa peer 203.0.113.86
show access-list outside_access_in | include 192.168.214
!
! ---- 4.5 Keyline flows, rule path -------------------------------------
! Run with both pairs up. EXPECT on each: untranslated to the real host
! shown, matched in outside_access_in, Action: allow.
!
! Flow 1, to inside 10.12.20.40
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.209 443 decrypted
!
! Flow 2, to inside 10.12.8.10, four ports
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.210 992 decrypted
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.210 9470 decrypted
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.210 9475 decrypted
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.210 9476 decrypted
!
! Flow 5, to b2b 10.12.60.15
packet-tracer input outside tcp 192.168.214.77 50000 172.31.240.212 22 decrypted
!
! Must be refused: port 445 was withdrawn (line 4), port 23 was never
! allowed. EXPECT on both: Action: drop
packet-tracer input outside tcp 192.168.214.77 50000 172.31.240.212 445 decrypted
packet-tracer input outside tcp 192.168.214.10 50000 172.31.240.210 23 decrypted
!
! ---- 4.6 Other tunnels and standby ------------------------------------
! EXPECT: the list from block 2.7, plus 203.0.113.86.
!
show vpn-sessiondb l2l | include Connection
!
! EXPECT: This host Active, Other host Standby Ready.
!
show failover state
!
! ---- 4.7 Save ---------------------------------------------------------
! Paste only when every check above has passed.
!
write memory
terminal pager 24
!
! ---- END OF CHANGE. STOP HERE IF EVERYTHING PASSED. -------------------
!
!
! =====================================================================
! 5. BACKOUT             Paste only if something failed.
!    Works from any point in section 3. If a piece was never added, its
!    "no" line returns an error, which is fine.
!    Rules come off first and the map entry stays until the routes and
!    NAT are gone, so nothing leaves unencrypted on the way out.
!    SRV-IBMI-PROD, SRV-B2B-SFTP and SRV-NMS01 were here before. They
!    stay.
! =====================================================================
!
! ---- 5.1 Close the rules and the peer ---------------------------------
!
configure terminal
no access-list outside_access_in extended permit tcp object P-KEYLINE-WKS object SRV-IMGVIEW eq https log
no access-list outside_access_in extended permit tcp object P-KEYLINE-WKS object SRV-IBMI-PROD object-group SVC-KEYLINE-IBMI log
no access-list outside_access_in extended permit tcp object P-KEYLINE-BATCH object SRV-B2B-SFTP eq ssh log
no access-list outside_access_in remark KEYLINE CHG0049377
no access-list inside_access_in extended permit tcp object SRV-IMGEXP01 object P-KEYLINE-BATCH eq 10022 log
no access-list inside_access_in extended permit icmp object SRV-NMS01 object P-KEYLINE-BATCH echo log
no access-list inside_access_in remark KEYLINE CHG0049377
object-group network PARTNER-PEERS
 no network-object host 203.0.113.86
 exit
!
! ---- 5.2 Drop open Keyline sessions, then routes and NAT --------------
!
clear conn address 192.168.214.0 netmask 255.255.255.192
clear conn address 192.168.214.77
no route outside 192.168.214.0 255.255.255.192 198.51.100.1 1
no route outside 192.168.214.77 255.255.255.255 198.51.100.1 1
no nat (inside,outside) source static SRV-IMGVIEW N-KEYLINE-IMGVIEW destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
no nat (inside,outside) source static SRV-IBMI-PROD N-KEYLINE-IBMI-PROD destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
no nat (inside,outside) source static SRV-IMGEXP01 N-KEYLINE-IMGEXP01 destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
no nat (b2b,outside) source static SRV-B2B-SFTP N-KEYLINE-B2B-SFTP destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
no nat (inside,outside) source static SRV-NMS01 N-KEYLINE-NMS01 destination static PG-KEYLINE PG-KEYLINE no-proxy-arp
!
! ---- 5.3 Crypto map entry 80 and its SAs ------------------------------
! Every line must carry the number 80.
!
no crypto map OUTSIDE_MAP 80 match address VPN-KEYLINE
no crypto map OUTSIDE_MAP 80 set pfs group20
no crypto map OUTSIDE_MAP 80 set peer 203.0.113.86
no crypto map OUTSIDE_MAP 80 set ikev2 ipsec-proposal ESP-AES256-GCM
no crypto map OUTSIDE_MAP 80 set security-association lifetime seconds 3600
no crypto map OUTSIDE_MAP 80 set security-association lifetime kilobytes unlimited
clear crypto ipsec sa peer 203.0.113.86
clear crypto ikev2 sa 203.0.113.86
!
! ---- 5.4 Tunnel group, group policy, crypto ACL -----------------------
! Paste the two "clear configure" lines whole. Without the name on the
! end they would remove every partner.
!
clear configure tunnel-group 203.0.113.86
clear configure group-policy GP-KEYLINE
no access-list VPN-KEYLINE extended permit ip object N-KEYLINE-BLOCK object P-KEYLINE-WKS
no access-list VPN-KEYLINE extended permit ip object N-KEYLINE-BLOCK object P-KEYLINE-BATCH
!
! ---- 5.5 Groups, then objects -----------------------------------------
!
no object-group network PG-KEYLINE
no object-group service SVC-KEYLINE-IBMI tcp
no object network N-KEYLINE-BLOCK
no object network N-KEYLINE-IMGVIEW
no object network N-KEYLINE-IBMI-PROD
no object network N-KEYLINE-IMGEXP01
no object network N-KEYLINE-B2B-SFTP
no object network N-KEYLINE-NMS01
no object network P-KEYLINE-WKS
no object network P-KEYLINE-BATCH
no object network SRV-IMGVIEW
no object network SRV-IMGEXP01
end
!
! ---- 5.6 Check it is clean --------------------------------------------
! EXPECT: no output from the first six commands.
!
show running-config | include KEYLINE
show running-config | include SRV-IMGVIEW
show running-config | include SRV-IMGEXP01
show running-config | include 203.0.113.86
show running-config | include 172.31.240.2
show running-config | include 192.168.214
!
! EXPECT: six entries, 10, 20, 40, 50, 60 and 70.
! EXPECT: line 16 is CLEANUP, line 19 is GENERAL EGRESS, as in 2.6.
! EXPECT: the tunnel list from block 2.7.
!
show running-config crypto map | include match address
show access-list outside_access_in | include line 16 remark
show access-list inside_access_in | include line 19 remark
show vpn-sessiondb l2l | include Connection
!
! ---- 5.7 Save the backed-out config -----------------------------------
! Paste once 5.6 is clean. Tell Victoria to disable her side, and tell
! Keoni Lane.
!
write memory
terminal pager 24
!
! ==================== END OF CHG0049377 ==============================
```

## Keyline\_VPN\_parameter\_sheet.xlsx

[Open the file](output/Keyline_VPN_parameter_sheet.xlsx) · Excel workbook, 9 KB

**Sheet: VPN parameters**

| KEYLINE DOCUMENT SERVICES, LLC |   |   |   |
|---|---|---|---|
| Site-to-site VPN parameter sheet  \|  Form NS-07 rev 5 |   |   |   |
| Customer completes the shaded cells and returns the sheet. We build our side from the "Agreed" column and the Traffic tab. |   |   |   |
| A. Contacts and gateways |   |   |   |
| Item | Keyline | Customer |   |
| Company | Keyline Document Services, LLC, Johnson City, TN | Tinker Creek Motor Freight, Inc., Roanoke, VA |   |
| Technical contact | Victoria Fontenot, Network Administrator | Kwame Hunter, Network Security |   |
| Phone | 423-555-0148 (cell 423-555-0171 for the cutover) | 540-555-0126 |   |
| Gateway make / model / software | Palo Alto PA-1410 pair, PAN-OS 11.1 | Cisco Secure Firewall 3120 pair, ASA 9.20 |   |
| Gateway public IP | 203.0.113.86 | 198.51.100.10 |   |
| Gateway behind NAT? | No | No |   |
| IKE identity type and value | IP address, 203.0.113.86 | IP address, 198.51.100.10 |   |
| B. Phase 1 (IKE) |   |   |   |
| Item | Keyline supports | Customer requires | Agreed |
| IKE version | IKEv2 only | IKEv2 | IKEv2 |
| Authentication | Pre-shared key | Pre-shared key, 40 or more random characters | Pre-shared key, 40 or more random characters |
| Encryption | AES-256-GCM, AES-256-CBC | AES-256-GCM | AES-256-GCM |
| Integrity | None with GCM; SHA-384 or SHA-256 with CBC | None (GCM) | None (GCM) |
| PRF | SHA-384, SHA-256 | SHA-384 | SHA-384 |
| DH group | 14, 19, 20 | Group 20 | Group 20 |
| Lifetime | Any (our default is 8 hours) | 86,400 seconds (24 hours) | 86,400 seconds (24 hours) |
| Dead peer detection | Yes, any interval | Yes, 10 second interval, 2 second retry | Yes, 10 second interval, 2 second retry |
| C. Phase 2 (IPsec) |   |   |   |
| Item | Keyline supports | Customer requires | Agreed |
| Protocol / mode | ESP, tunnel | ESP, tunnel | ESP, tunnel |
| Encryption | AES-256-GCM, AES-256-CBC | AES-256-GCM | AES-256-GCM |
| Authentication | None with GCM; SHA-256 with CBC | None (GCM) | None (GCM) |
| PFS group | 14, 19, 20 | Group 20 | Group 20 |
| Lifetime (time) | Any (our default is 1 hour) | 3,600 seconds (1 hour) | 3,600 seconds (1 hour) |
| Lifetime (data) | Not used by default | Not used (no data limit) | Not used (no data limit) |
| D. Encryption domains (addresses as seen inside the tunnel) |   |   |   |
| Item | Keyline | Customer |   |
| Network 1 | 192.168.214.0/26  Keying workstations (60 seats) | 172.31.240.208/28  All our hosts, after our NAT |   |
| Network 2 | 192.168.214.77/32  Batch server KDSBATCH2 | None |   |
| Network 3 |   | None |   |
| Notes | These are after our own NAT. Please do not send us anything from another range. | Our hosts are translated one to one into this /28. Please use the whole /28 in the proxy IDs. The individual addresses are on the Traffic tab. |   |
| E. Proxy IDs (one line per selector pair; we enter these exactly) |   |   |   |
| Proxy ID | Keyline (local) | Customer (remote) | Protocol |
| KDS-1 | 192.168.214.0/26 | 172.31.240.208/28 | Any |
| KDS-2 | 192.168.214.77/32 | 172.31.240.208/28 | Any |
| KDS-3 | Not used | Not used | Not used |
| KDS-4 | Not used | Not used | Not used |
| F. Pre-shared key and cutover |   |   |   |
| Item | Keyline | Customer |   |
| Key exchange | By phone only. Victoria will be on her cell. | By phone only. Kwame generates the key and reads it to Victoria on her cell, 423-555-0171. |   |
| Cutover | Thu 17 Dec 2026, 22:00-23:59 Eastern works for us | Thu 17 Dec 2026, 22:00-23:59 Eastern. For testing, please have one workstation and a login on KDSBATCH2 ready. |   |

**Sheet: Traffic**

| Traffic allowed through the tunnel |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Customer completes. Use the addresses as seen inside the tunnel. One line per source/destination pair. |   |   |   |   |   |   |
| # | Started by (Keyline / Customer) | Source IP | Destination IP | Protocol | Destination port(s) | Purpose |
| 1 | Keyline | 192.168.214.0/26 | 172.31.240.209 | TCP | 443 | View scanned bills in the browser (HTTPS) |
| 2 | Keyline | 192.168.214.0/26 | 172.31.240.210 | TCP | 992, 9470, 9475, 9476 | 5250 sessions over TLS and the TLS host servers Access Client Solutions needs |
| 3 | Customer | 172.31.240.211 | 192.168.214.77 | TCP | 10022 | SFTP push of overnight image batches to KDSBATCH2 |
| 4 | Keyline | 192.168.214.77 | 172.31.240.212 | TCP | 22 | SFTP return of keyed bill files |
| 5 | Customer | 172.31.240.213 | 192.168.214.77 | ICMP | Echo request (type 8) | Tunnel monitoring ping to KDSBATCH2 |
| 6 |   |   |   |   |   |   |
| 7 |   |   |   |   |   |   |
| 8 |   |   |   |   |   |   |
| 9 |   |   |   |   |   |   |
| 10 |   |   |   |   |   |   |
