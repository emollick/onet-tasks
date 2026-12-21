# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_ Tri-County - ticket 88213.eml

[Open the file](inputs/FW_%20Tri-County%20-%20ticket%2088213.eml) · email, 1 KB

```
From: Donna Goldberg <donna.goldberg@kedziedocgroup.com>
To: Deepa Welch <deepa.welch@kedziedocgroup.com>
Date: Thu, 06 Aug 2026 11:27:45 -0500
Subject: FW: Tri-County - ticket 88213

Deepa, this is the answer from Tri-County's software house on the old crypto. Please don't cut them off, it is 61,000 water bills a month and they have no other way to send. Donna

---------- Forwarded message ----------
From: UBA Utility Systems Support <support@uba-utility.example>
Date: Thu, Aug 6, 2026 at 10:58 AM
Subject: ticket 88213, Tri-County Water Billing Authority, unit 0417

Firmware 2.3 on this unit offers the following and nothing else:

  key exchange     diffie-hellman-group14-sha1, diffie-hellman-group1-sha1
  server host key  ssh-rsa, ssh-dss
  client key       ssh-rsa (RSA 2048)
  cipher           aes128-ctr, aes128-cbc, 3des-cbc
  MAC              hmac-sha1, hmac-md5

Firmware 4.1 adds current algorithms. The site visit for unit 0417 is booked for Saturday 14 November 2026 and cannot be moved up.

Until then nothing on the unit can be changed remotely. That includes the destination host name, the destination port (22) and the stored server key, which is
  ssh-rsa SHA256:fHVmeUUrHmyYV/Zqx0NCKRDPQ3Z6LSXiV28QqKeoghU
It connects from 198.51.100.77 only.

UBA Utility Systems Support
```

## RB-XFER-07\_rev19\_oncall\_runbook.docx

[Open the file](inputs/RB-XFER-07_rev19_oncall_runbook.docx) · Word document, 822 KB

#### File transfer pair (chi-xfer): on-call runbook

Owner: Ngozi Estrada. Revised 27 July 2026. On-call rota: Ngozi Estrada, Angela Brooks, Kathryn Fontenot.

##### 1. What it does

Partners drop statement, bill and notice files on chi-xfer. The router scans each file, records the lot in the tracking database, sends it to the plant's composition server over SFTP and archives a copy on the NFS share. When a lot is released a job ticket prints at Pershing dock 4, and the dock will not start a job without its ticket. Receipts go back to the partner's out/ folder. We also collect from two partners and send to two more; they are in the Partner Register with the rest.

chi-xfer01 and chi-xfer02 are a pair. The partner address 10.40.12.20 sits on whichever node is active. The active node copies partner folders to the other one all the time. Config under /etc/xfer is not copied. Change it on both.

##### 2. Getting on

SSH and the web console (https://10.40.200.21:8443, https://10.40.200.22:8443) from the desktop of a jump host:

| Jump host  | Address      | Use                                                                  |
|------------|--------------|----------------------------------------------------------------------|
| chi-jump01 | 10.40.201.10 | normal                                                               |
| chi-jump02 | 10.40.201.11 | normal                                                               |
| egv-jump01 | 10.60.201.10 | when Chicago jump hosts are down, and in the November recovery drill |

SSH uses the key on your directory record. sudo takes your directory password when it asks for one.

##### 3. Watching it

Prometheus (10.40.210.15) has watched both nodes since 24 July 2026. Alerts come to the on-call phone and by mail through the local mail relay. The old SNMP poller at 10.40.210.20 no longer alerts anyone. It is switched off when its licence runs out in September.

##### 4. What on-call does

These have to work at any hour without calling Infrastructure.

###### 4.1 See what is happening

> sudo systemctl status xfer-router (also xfer-ui, vsftpd)  
> sudo less /var/log/xfer/router.log (or tail -f)  
> sudo journalctl -u xfer-router --since today  
> sudo tail -100 /var/log/vsftpd.log

###### 4.2 Restart

> sudo systemctl restart xfer-router (also xfer-ui, vsftpd)

###### 4.3 Put a lot back on the queue

List what was archived, then requeue all of it or one file:

> sudo /opt/xfer/bin/repush.sh -l P-1003 20260714  
> sudo /opt/xfer/bin/repush.sh P-1003 20260714 \[FILE\]

If the lot has not moved in five minutes the files in the requeue folder still belong to root. Give them to the router:

> sudo chown xferd:xferd /var/spool/xfer/requeue/\<file\>

###### 4.4 Correct a partner profile

Usually the plant queue or the ticket setting. Do it on both nodes, then restart the router on the active one.

> sudo vim /etc/xfer/partners.d/P-1003.conf

###### 4.5 Fail over

On the active node. The other node takes the partner address within a few seconds. Start it again when the fault is cleared.

> sudo systemctl stop keepalived  
> sudo systemctl start keepalived

Last used 14 June 2026 for patching. Either node may be active for weeks.

###### 4.6 Send work to Elk Grove Village

When Pershing cannot take work, set PLANT=EGV in the router config on both nodes and restart the router. Set it back to PSH afterwards. Last used the night of 19 June 2026.

> sudo vim /etc/xfer/router.conf

##### 5. What on-call does not do

New partners, partner keys, packages, firewall, operating system. Those go to Infrastructure (Wayne Walker, Delia Fowler).

##### 6. Calendar

| When                                   | What                                          |
|----------------------------------------|-----------------------------------------------|
| Daily 16:00 to 23:00                   | Sends to Midland Presort and Cicero Archive   |
| Daily 01:05                            | Archive move                                  |
| First business day of the month, 05:45 | Collect from Halsted                          |
| 1 Jan, 1 Apr, 1 Jul, 1 Oct, 05:30      | Collect from Midwest Teachers                 |
| April and October                      | Prairie Township tax bills                    |
| Nightly from 22:00                     | Backup (Bareos), both nodes; full on Saturday |
| First week of November                 | Recovery drill, worked from Elk Grove         |

##### 7. Revisions

| Rev | Date        | Change                               |
|-----|-------------|--------------------------------------|
| 17  | 2 Mar 2026  | Alert mailbox changed                |
| 18  | 15 Jun 2026 | 4.5 reworded after the June patching |
| 19  | 27 Jul 2026 | Section 3, move to Prometheus        |

## RE\_ perimeter in front of chi-xfer.eml

[Open the file](inputs/RE_%20perimeter%20in%20front%20of%20chi-xfer.eml) · email, 1 KB

```
From: Delia Fowler <delia.fowler@kedziedocgroup.com>
To: Deepa Welch <deepa.welch@kedziedocgroup.com>
Date: Wed, 05 Aug 2026 15:42:18 -0500
Subject: RE: perimeter in front of chi-xfer

Deepa,

What the perimeter pair does for chi-xfer today:

NAT-118   203.0.113.20 -> 10.40.12.20 (the VIP only, never .21 or .22)
  rule 41   any source              tcp/22
  rule 42   any source              tcp/21
  rule 43   192.0.2.64/28           tcp/1024-65535     Sangamon data connections, opened 2021
Destination NAT only. Source addresses arrive on the host untouched.

Outbound from 10.40.12.21 and .22 leaves as 203.0.113.20, any destination, any port. Yes, I know.

I can't change any of it. Both firewalls are being swapped and the rule base is frozen from 7 August until the new pair is signed off, 8 September at the earliest. No new public address, no new NAT, no new port before then. Same freeze covers the DMZ switches.

The management side (10.40.200.0/24) has no filter of its own. Anything routed inside can reach it.

Delia

-----Original Message-----
From: Deepa Welch
Sent: Wednesday, August 5, 2026 2:10 PM
Subject: perimeter in front of chi-xfer

Can you give me the exact rules in front of the transfer pair? And can they be tightened this month?
```

## SEC-STD-014\_v4.2.pdf

[Open the file](inputs/SEC-STD-014_v4.2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SEC-STD-014 v4.2   Internal
Page 1
SEC-STD-014 Server Access and Function Standard
Kedzie Document Group. Version 4.2, effective 1 May 2026. Approved by Christine Meyer, Chief Information
Security Officer.
1. Scope
1.1 Applies to every server Kedzie runs. Tier 1 means a server that takes connections from the internet.
Clauses marked [T1] apply to Tier 1 only. The file transfer pair is Tier 1.
2. Function
2.1 A server runs only what its documented function needs. Anything else is removed, or is disabled in a way
that another unit or a package update cannot undo.
2.2 Compilers, debuggers, scanners and packet capture tools are not installed on Tier 1 servers. [T1]
2.3 A service listens only on the interface, and to the sources, that need it. A service used only on the host
listens only on the host.
2.4 The members of a failover pair provide the same functions under the same restrictions. A failover must
not widen access or lose a function.
3. Network access
3.1 Host firewall on, both directions refused by default, IPv4 and IPv6. Each permitted path names source,
destination, protocol and port, and carries a comment with the reason.
3.2 Staff reach a Tier 1 server only on its management interface and only from a jump host. [T1]
3.3 Counterparties are accepted only from the addresses in the Partner Register, including its change log.
[T1]
3.4 A port range is opened only where the protocol cannot work without one, for the counterparty that needs
it, and is no wider than 200 ports.
4. Counterparty accounts
4.1 A counterparty can transfer files in its own directory and nothing else. No shell, no forwarding, no view of
any other counterparty or of the host.
4.2 A counterparty cannot add to or change its own login credentials. Only registered keys are installed.
4.3 SFTP logins are by key. FTPS is permitted where a contract names it, with encryption compulsory on
login and data.
4.4 Access for a terminated counterparty ends within one business day. Files are kept for 90 days.
5. Staff and service accounts
5.1 Staff use their own directory account. Root does not log in over the network. One exception: an automatic
job between two servers may connect as root if its key is limited to that one job and to the address of the
peer.
5.2 Each server keeps one local break-glass account, for the console only.

--- page 2 of 2 ---
SEC-STD-014 v4.2   Internal
Page 2
5.3 Standing sudo rights are given to groups and need the user's password. Service accounts hold sudo
rights only while a running job uses them.
5.4 Outside Infrastructure, sudo is limited to the named tasks in an approved runbook. No right granted for a
task may be usable, alone or with another right the same person holds, to run other commands as root.
6. Cryptography
6.1 SSH on Tier 1 uses algorithms from the table below. [T1]
Use
Allowed
Key exchange
curve25519-sha256 (and @libssh.org), ecdh-sha2-nistp256/384/521,
diffie-hellman-group14-sha256, group16-sha512, group18-sha512, group-exchange-sha256
(2048 bits or more)
Host and user keys
ssh-ed25519, ecdsa-sha2-nistp256, rsa-sha2-256, rsa-sha2-512; RSA keys 2048 bits or
more
Cipher
chacha20-poly1305, aes128/256-gcm, aes128/192/256-ctr
MAC
hmac-sha2-256, hmac-sha2-512, and the -etm forms
6.2 Where a counterparty cannot meet 6.1, weaker algorithms may be offered to that counterparty for a
limited time under an exception (section 7). They must not be offered to any other counterparty or to staff.
Single DES, 3DES, MD5, DSA, CBC ciphers and 1024-bit groups are never allowed.
7. Exceptions
7.1 Granted by the CISO, in writing, for one system and one counterparty or purpose, for no more than 90
days. An exception request states the reason, what limits the exposure and the date it ends.
8. Making the change
8.1 Syntax of every configuration file is checked on the host before it is loaded.
8.2 In a pair, the standby node is changed and tested first. The active node is changed only after the tests
pass.
8.3 Any change to SSH or to the host firewall restores the former state by itself if the operator does not
confirm within ten minutes.
8.4 The former configuration is saved on the host and can be restored with one command.
```

## flows\_chi-xfer\_20260708-20260806.csv

[Open the file](inputs/flows_chi-xfer_20260708-20260806.csv) · CSV table, 235 KB

| # export: flowsum 2.2 ; hosts chi-xfer01 chi-xfer02 ; 2026-07-08 00:00 to 2026-08-06 24:00 CDT ; tcp and udp | by day ; src is the side that opened the connection ; tx/rx as seen by the host ; IPv4 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| day | host | iface | proto | src | dst | dst\_port | first | last | conns | bytes\_tx | bytes\_rx |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.120.67 | 10.40.12.20 | 22 | 00:55:29 | 06:48:08 | 2 | 4400 | 3200 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 10.40.12.21 | 185.125.188.58 | 443 | 01:01:14 | 02:56:49 | 5 | 9000 | 40000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.200.168 | 10.40.12.20 | 22 | 01:19:58 | 22:13:30 | 5 | 11000 | 8000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.146.84 | 10.40.12.20 | 22 | 02:17:44 | 04:58:00 | 18 | 39600 | 28800 |
| 2026-07-08 | chi-xfer01 | ens192 | udp | 10.40.12.22 | 224.0.0.251 | 5353 | 02:23:15 | 17:53:28 | 6 | 900 | 900 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.67.133 | 10.40.12.20 | 22 | 02:51:13 | 02:51:13 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.77 | 10.40.12.20 | 22 | 02:57:48 | 13:13:19 | 2 | 112408 | 135195997 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.210.230 | 10.40.12.20 | 21 | 03:06:28 | 08:52:27 | 40 | 88000 | 64000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.102.173 | 10.40.12.20 | 22 | 03:10:42 | 12:28:14 | 5 | 11000 | 8000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.188.207 | 10.40.12.20 | 22 | 03:16:32 | 18:46:59 | 40 | 88000 | 64000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.174.194 | 10.40.12.20 | 22 | 03:18:32 | 03:18:32 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.5.20 | 636 | 03:58:29 | 12:03:28 | 88 | 60000 | 200000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.117.94 | 10.40.12.20 | 22 | 03:58:36 | 06:57:58 | 18 | 39600 | 28800 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.30.50 | 5432 | 04:17:20 | 09:26:56 | 67 | 3783653 | 1599786 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.5.40 | 25 | 04:25:54 | 05:14:16 | 2 | 44540 | 5000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.10.248 | 10.40.12.20 | 22 | 04:30:08 | 10:12:15 | 40 | 88000 | 64000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.128.111 | 10.40.12.20 | 22 | 04:38:53 | 04:38:53 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.247.188 | 10.40.12.20 | 21 | 05:14:06 | 05:14:06 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens224 | udp | 10.40.200.21 | 10.40.5.10 | 123 | 05:16:56 | 22:18:06 | 86 | 9000 | 9000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.22 | 10.40.12.20 | 22 | 05:29:32 | 20:29:00 | 2 | 98098 | 41128535 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.17 | 10.40.12.20 | 22 | 06:14:19 | 16:02:19 | 3 | 161831 | 249656410 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.201.11 | 10.40.200.21 | 8443 | 06:26:25 | 10:47:00 | 22 | 1781463 | 213034 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.11 | 10.40.12.20 | 22 | 06:30:54 | 21:09:12 | 4 | 141250 | 183646731 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 22016 | 07:16:22 | 07:16:22 | 1 | 8393 | 1397188 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.23.196 | 10.40.12.20 | 21 | 07:30:36 | 15:04:34 | 5 | 11000 | 8000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 34945 | 07:39:59 | 07:39:59 | 1 | 7421 | 20445284 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 56629 | 07:44:40 | 07:44:40 | 1 | 2291 | 14479629 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.112 | 10.40.12.20 | 22 | 07:47:01 | 21:35:52 | 8 | 405492 | 88889885 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.108.77 | 10.40.12.20 | 22 | 08:03:05 | 08:03:05 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.122 | 10.40.12.20 | 22 | 08:31:31 | 15:01:54 | 2 | 106513 | 96883002 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 58313 | 09:17:44 | 09:17:44 | 1 | 8002 | 38930477 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 203.0.113.66 | 10.40.12.20 | 22 | 09:49:21 | 13:26:21 | 3 | 115281 | 118170901 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.30.71 | 9100 | 09:53:10 | 16:42:30 | 58 | 70765 | 1782 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.20.9.12 | 10.40.200.21 | 22 | 10:04:00 | 10:04:00 | 1 | 90000 | 30000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 21 | 10:33:53 | 19:54:30 | 2 | 41892 | 22635 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.168.202 | 10.40.12.20 | 22 | 10:40:00 | 10:40:00 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 7693 | 10:55:41 | 10:55:41 | 1 | 5604 | 5139913 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 21 | 11:19:39 | 13:42:06 | 3 | 39153 | 13808 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.40 | 10.40.12.20 | 22 | 11:23:31 | 17:20:08 | 2 | 52386 | 53106811 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.244.197 | 10.40.12.20 | 21 | 11:54:46 | 16:58:47 | 18 | 39600 | 28800 |
| 2026-07-08 | chi-xfer01 | ens224 | udp | 10.40.210.20 | 10.40.200.21 | 161 | 12:13:56 | 17:17:35 | 579 | 900000 | 500000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.90.41 | 10.40.12.20 | 22 | 12:20:03 | 20:38:30 | 5 | 11000 | 8000 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.30.90 | 443 | 13:08:43 | 22:59:43 | 6 | 20000 | 1970648 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.113 | 10.40.12.20 | 22 | 13:12:29 | 13:19:50 | 9 | 500158 | 294835646 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.19.187.4 | 10.40.12.20 | 22 | 13:19:24 | 13:19:24 | 1 | 2200 | 1600 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 17416 | 13:21:35 | 13:21:35 | 1 | 8438 | 19214520 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.34 | 10.40.12.20 | 22 | 13:28:06 | 20:47:27 | 4 | 57022 | 9245828 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.50.10 | 3128 | 13:29:45 | 23:56:00 | 289 | 2576189 | 12366935 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.90.75 | 10.40.12.20 | 22 | 13:30:10 | 21:47:42 | 2 | 4400 | 3200 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.40.200.21 | 10.40.210.30 | 6514 | 13:44:05 | 13:44:05 | 1 | 25908683 | 40000 |
| 2026-07-08 | chi-xfer01 | ens224 | tcp | 10.20.8.41 | 10.40.200.21 | 8443 | 13:56:58 | 17:20:36 | 18 | 3307936 | 200000 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.68 | 10.40.12.20 | 54952 | 14:19:27 | 14:19:27 | 1 | 6002 | 12458176 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.10 | 10.40.12.20 | 22 | 14:27:54 | 14:27:54 | 1 | 14793 | 72332191 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 6425 | 14:32:07 | 14:32:07 | 1 | 8641 | 30926413 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.18.45.252 | 10.40.12.20 | 21 | 14:39:52 | 19:32:22 | 18 | 39600 | 28800 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 46177 | 14:41:02 | 14:41:02 | 1 | 5386 | 19066736 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 192.0.2.71 | 10.40.12.20 | 22215 | 14:42:06 | 14:42:06 | 1 | 3189 | 11849781 |
| 2026-07-08 | chi-xfer01 | ens192 | tcp | 198.51.100.121 | 10.40.12.20 | 22 | 14:50:27 | 15:48:33 | 2 | 81078 | 56303029 |

… (2,427 more rows in the original file)

## hostsnap\_chi-xfer01\_20260807.txt

[Open the file](inputs/hostsnap_chi-xfer01_20260807.txt) · text, 41 KB

```
hostsnap 3.4.1   host=chi-xfer01   collected=2026-08-07 08:12:07 -0500   by=wwalker (root)   ref=CHG-26-1187
read-only collection. shadow hashes, private keys and passwords are not collected.

========================================================================================
== [01] SYSTEM
========================================================================================

# hostnamectl
 Static hostname: chi-xfer01
  Virtualization: vmware
Operating System: Ubuntu 22.04.5 LTS
          Kernel: Linux 5.15.0-151-generic
    Architecture: x86-64

# uptime
 08:12:07 up 53 days,  4:41,  1 user,  load average: 0.42, 0.37, 0.31

# ssh -V; sudo -V | head -1; nft --version; rsync --version | head -1
OpenSSH_8.9p1 Ubuntu-3ubuntu0.13, OpenSSL 3.0.2 15 Mar 2022
Sudo version 1.9.9
nftables v1.0.2 (Lester Gooch)
rsync  version 3.2.7  protocol version 31

========================================================================================
== [02] NETWORK
========================================================================================

# ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
ens192           UP             10.40.12.21/24 10.40.12.20/32 fe80::250:56ff:fe9c:1a21/64
ens224           UP             10.40.200.21/24 fe80::250:56ff:fe9c:3b71/64

# ip route
default via 10.40.12.1 dev ens192 proto static
10.20.0.0/16 via 10.40.200.1 dev ens224 proto static
10.40.0.0/16 via 10.40.200.1 dev ens224 proto static
10.60.0.0/16 via 10.40.200.1 dev ens224 proto static
10.40.12.0/24 dev ens192 proto kernel scope link src 10.40.12.21
10.40.200.0/24 dev ens224 proto kernel scope link src 10.40.200.21

# sysctl -a 2>/dev/null | egrep 'ip_forward|nonlocal|accept_redirects|send_redirects|rp_filter|disable_ipv6|syncookies'
net.ipv4.conf.all.accept_redirects = 1
net.ipv4.conf.all.rp_filter = 2
net.ipv4.conf.all.send_redirects = 1
net.ipv4.ip_forward = 0
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.tcp_syncookies = 1
net.ipv6.conf.all.accept_redirects = 1
net.ipv6.conf.all.disable_ipv6 = 0

# nft list ruleset
(empty)

# ufw status
Status: inactive

# ss -H -tulpn
udp  UNCONN 0      0    127.0.0.1:323            0.0.0.0:*    users:(("chronyd",pid=1102,fd=4))
udp  UNCONN 0      0    127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=801,fd=4))
udp  UNCONN 0      0    0.0.0.0:69               0.0.0.0:*    users:(("in.tftpd",pid=1377,fd=4))
udp  UNCONN 0      0    0.0.0.0:111              0.0.0.0:*    users:(("rpcbind",pid=789,fd=4))
udp  UNCONN 0      0    0.0.0.0:161              0.0.0.0:*    users:(("snmpd",pid=1290,fd=4))
udp  UNCONN 0      0    0.0.0.0:631              0.0.0.0:*    users:(("cups-browsed",pid=1466,fd=4))
udp  UNCONN 0      0    0.0.0.0:5353             0.0.0.0:*    users:(("avahi-daemon",pid=842,fd=4))
tcp  LISTEN 0      128  0.0.0.0:22               0.0.0.0:*    users:(("sshd",pid=1311,fd=4))
tcp  LISTEN 0      128  *:21                     *:*          users:(("vsftpd",pid=1298,fd=4))
tcp  LISTEN 0      128  0.0.0.0:25               0.0.0.0:*    users:(("master",pid=1702,fd=4))
tcp  LISTEN 0      128  127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=801,fd=4))
tcp  LISTEN 0      128  *:80                     *:*          users:(("apache2",pid=1512,fd=4))
tcp  LISTEN 0      128  0.0.0.0:111              0.0.0.0:*    users:(("rpcbind",pid=789,fd=4))
tcp  LISTEN 0      128  0.0.0.0:631              0.0.0.0:*    users:(("cupsd",pid=1461,fd=4))
tcp  LISTEN 0      128  127.0.0.1:7070           0.0.0.0:*    users:(("router",pid=2215,fd=4))
tcp  LISTEN 0      128  0.0.0.0:8443             0.0.0.0:*    users:(("xfer-ui",pid=2240,fd=4))
tcp  LISTEN 0      128  *:9100                   *:*          users:(("prometheus-node",pid=1260,fd=4))
tcp  LISTEN 0      128  0.0.0.0:9102             0.0.0.0:*    users:(("bareos-fd",pid=1333,fd=4))
tcp  LISTEN 0      128  [::]:22                  [::]:*       users:(("sshd",pid=1311,fd=4))
tcp  LISTEN 0      128  [::]:25                  [::]:*       users:(("master",pid=1702,fd=4))
tcp  LISTEN 0      128  [::]:111                 [::]:*       users:(("rpcbind",pid=789,fd=4))
tcp  LISTEN 0      128  [::]:631                 [::]:*       users:(("cupsd",pid=1461,fd=4))

========================================================================================
== [03] UNITS
========================================================================================

# systemctl list-unit-files --type=service,socket,path,timer,mount --state=enabled,disabled,enabled-runtime | (local selection)
UNIT FILE                              STATE       ACTIVE
apache2.service                        enabled     active
apparmor.service                       enabled     active
apport.service                         enabled     active
avahi-daemon.service                   enabled     active
avahi-daemon.socket                    enabled     active
bareos-fd.service                      enabled     active
chrony.service                         enabled     active
clamav-daemon.service                  enabled     active
clamav-daemon.socket                   enabled     active
clamav-freshclam.service               enabled     active
cloud-init.service                     enabled     active (exited)
cordon-agent.service                   enabled     active
cron.service                           enabled     active
cups-browsed.service                   enabled     active
cups.path                              enabled     active
cups.service                           enabled     active
cups.socket                            enabled     active
getty@tty1.service                     enabled     active
iscsid.socket                          enabled     active
keepalived.service                     enabled     active
lsyncd.service                         disabled    active
lxd-agent.service                      enabled     inactive
ModemManager.service                   enabled     active
multipathd.service                     enabled     active
multipathd.socket                      enabled     active
nftables.service                       disabled    inactive
open-vm-tools.service                  enabled     active
packagekit.service                     static      inactive
postfix.service                        enabled     active (exited)
prometheus-node-exporter.service       enabled     active
rpcbind.service                        enabled     active
rpcbind.socket                         enabled     active
rsyslog.service                        enabled     active
snapd.service                          enabled     active
snapd.socket                           enabled     active
snmpd.service                          enabled     active
srv-archive.mount                      generated   active
ssh.service                            enabled     active
sssd.service                           enabled     active
systemd-resolved.service               enabled     active
tftpd-hpa.service                      enabled     active
udisks2.service                        enabled     active
ufw.service                            enabled     active (exited)
unattended-upgrades.service            enabled     active
vsftpd.service                         enabled     active
whoopsie.service                       enabled     active
xfer-router.service                    enabled     active
xfer-ui.service                        enabled     active
apport-autoreport.timer                enabled     active
apt-daily.timer                        enabled     active
apt-daily-upgrade.timer                enabled     active
logrotate.timer                        enabled     active
motd-news.timer                        enabled     active
mtrs-quarterly.timer                   enabled     active
nightly-archive.timer                  enabled     active
snapd.snap-repair.timer                enabled     active

# systemctl list-timers --all
NEXT                        LAST                        UNIT                         ACTIVATES
Sat 2026-08-08 00:00:00 CDT Fri 2026-08-07 00:00:02 CDT logrotate.timer              logrotate.service
Sat 2026-08-08 01:05:00 CDT Fri 2026-08-07 01:05:00 CDT nightly-archive.timer        nightly-archive.service
Sat 2026-08-08 06:11:40 CDT Fri 2026-08-07 06:31:09 CDT apt-daily-upgrade.timer      apt-daily-upgrade.service
Thu 2026-10-01 05:30:00 CDT Wed 2026-07-01 05:30:00 CDT mtrs-quarterly.timer         mtrs-quarterly.service

--- FILE /etc/systemd/system/xfer-router.service
--- -rw-r--r-- root root 2024-02-06 16:40
[Unit]
Description=Kedzie transfer router
After=network-online.target sssd.service srv-archive.mount clamav-daemon.service
Wants=network-online.target

[Service]
Type=simple
User=xferd
Group=xferd
UMask=0027
EnvironmentFile=/etc/xfer/router.conf
# perms first, partners kept losing write after restores - INC-20418
ExecStartPre=+/opt/xfer/bin/fixperms.sh
ExecStart=/opt/xfer/bin/router --conf /etc/xfer/router.conf --partners /etc/xfer/partners.d
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
--- EOF

--- FILE /etc/systemd/system/xfer-ui.service
--- -rw-r--r-- root root 2023-09-19 11:05
[Unit]
Description=Kedzie transfer router web console
After=xfer-router.service sssd.service

[Service]
User=xferd
Group=xferd
ExecStart=/opt/xfer/bin/xfer-ui --conf /etc/xfer/ui.yml
Restart=on-failure

[Install]
WantedBy=multi-user.target
--- EOF

--- FILE /etc/systemd/system/mtrs-quarterly.timer
--- -rw-r--r-- root root 2022-12-12 09:14
[Unit]
Description=Quarterly member statement pull, P-1038

[Timer]
OnCalendar=*-01,04,07,10-01 05:30:00
Persistent=true

[Install]
WantedBy=timers.target
--- EOF

--- FILE /etc/systemd/system/mtrs-quarterly.service
--- -rw-r--r-- root root 2022-12-12 09:14
[Unit]
Description=Quarterly member statement pull, P-1038

[Service]
Type=oneshot
User=xferd
Group=xferd
# exits quietly when this node does not hold 10.40.12.20
ExecStart=/opt/xfer/bin/outbound-pull.sh P-1038
--- EOF

--- FILE /etc/systemd/system/nightly-archive.service
--- -rw-r--r-- root root 2022-12-12 09:20
[Unit]
Description=Move yesterday's lots to /srv/archive
RequiresMountsFor=/srv/archive

[Service]
Type=oneshot
User=xferd
Group=xferd
ExecStart=/opt/xfer/bin/nightly-archive.sh
--- EOF

--- FILE /etc/cron.d/xfer-housekeeping
--- -rw-r--r-- root root 2022-12-12 09:31
SHELL=/bin/bash
PATH=/usr/sbin:/usr/bin:/sbin:/bin
# drop picked-up files from out/ after 14 days
15 3 * * *   root   /opt/xfer/bin/purge.sh >> /var/log/xfer/purge.log 2>&1
--- EOF

========================================================================================
== [04] PACKAGES
========================================================================================

# apt-mark showmanual   (base image packages left out)
apache2
avahi-daemon
bareos-filedaemon
build-essential
chrony
clamav-daemon
clamav-freshclam
cordon-agent
cups
cups-browsed
curl
gdb
keepalived
lftp
lsyncd
netcat-openbsd
nfs-common
nftables
nmap
openssh-server
postfix
postgresql-client-14
prometheus-node-exporter
python3-pip
rsync
snmpd
sssd-ldap
sssd-tools
tcpdump
telnet
tftpd-hpa
vim
vsftpd

# apt-cache rdepends --installed rpcbind cups-daemon netcat-openbsd
rpcbind
Reverse Depends:
  nfs-common
cups-daemon
Reverse Depends:
  cups
  cups-browsed
netcat-openbsd
Reverse Depends:
  ubuntu-standard

========================================================================================
== [05] ACCOUNTS
========================================================================================

# getent passwd | awk -F: '$3==0 || $3>=900'   (local files only, directory users are not enumerated)
root:x:0:0:root:/root:/bin/bash
xferd:x:990:990:Transfer router:/var/lib/xferd:/usr/sbin/nologin
ubuntu:x:1000:1000:Ubuntu:/home/ubuntu:/bin/bash
bgadmin:x:1001:1001:Break-glass, vault item KDG-0093:/home/bgadmin:/bin/bash
mftsupport:x:1005:1005:Router vendor remote support:/home/mftsupport:/bin/bash
fprairie:x:2003:2003:First Prairie Bank & Trust:/srv/xfer/fprairie:/bin/bash
dpvcu:x:2007:2007:Des Plaines Valley Credit Union:/srv/xfer/dpvcu:/bin/bash
lakefront:x:2011:2011:Lakefront Mutual Insurance:/srv/xfer/lakefront:/bin/bash
sangamon:x:2014:2014:Sangamon Health Plan:/srv/xfer/sangamon:/bin/bash
illiana:x:2019:2019:Illiana Gas Distribution:/srv/xfer/illiana:/bin/bash
rockriver:x:2022:2022:Rock River Electric Cooperative:/srv/xfer/rockriver:/bin/bash
tricounty:x:2026:2026:Tri-County Water Billing Authority:/srv/xfer/tricounty:/bin/bash
wabash:x:2029:2029:Wabash Auto Finance:/srv/xfer/wabash:/bin/bash
foxvalley:x:2031:2031:Fox Valley Medical Group:/srv/xfer/foxvalley:/bin/bash
prairietwp:x:2034:2034:Prairie Township Collector:/srv/xfer/prairietwp:/bin/bash
lincolntrail:x:2044:2044:Lincoln Trail Bank:/srv/xfer/lincolntrail:/bin/bash
svdental:x:2052:2052:Skokie Valley Dental Benefits:/srv/xfer/svdental:/bin/bash
tollway:x:2055:2055:Gateway Tollway Authority:/srv/xfer/tollway:/bin/bash
greatrivers:x:2058:2058:Great Rivers Student Loan:/srv/xfer/greatrivers:/bin/bash

# getent group | egrep 'xfer|sudo|adm|systemd-journal|linux-admins|lpadmin'
adm:x:4:syslog,ubuntu
sudo:x:27:ubuntu,mftsupport
systemd-journal:x:101:
lpadmin:x:114:ubuntu
xferd:x:990:
xferpart:x:2500:fprairie,dpvcu,lakefront,sangamon,illiana,rockriver,tricounty,wabash,foxvalley,prairietwp,lincolntrail,svdental,tollway,greatrivers
linux-admins:*:61001:wwalker,dfowler
xferops:*:61020:nestrada,abrooks,kfontenot

# id xferd fprairie nestrada
uid=990(xferd) gid=990(xferd) groups=990(xferd)
uid=2003(fprairie) gid=2003(fprairie) groups=2003(fprairie),2500(xferpart)
uid=58114(nestrada) gid=58000(domain-users) groups=58000(domain-users),61020(xferops)

# passwd -S -a | egrep -v ' L '
bgadmin P 01/08/2026 0 99999 7 -1
mftsupport P 05/17/2022 0 99999 7 -1
sangamon P 09/22/2025 0 99999 7 -1
svdental P 02/11/2024 0 99999 7 -1
ubuntu P 08/30/2022 0 99999 7 -1

# lastlog | egrep -v 'Never'   (local accounts)
bgadmin          tty1                      Thu Jan  8 14:20:11 -0600 2026
mftsupport       pts/2    10.20.9.14       Tue Nov  7 10:02:55 -0600 2023
ubuntu           pts/0    10.40.201.10     Tue Aug 30 09:17:21 -0500 2022
svdental         pts/3    203.0.113.210    Wed Jul 15 00:52:38 -0500 2026

--- FILE /etc/shells
--- -rw-r--r-- root root 2022-08-30 09:01
# /etc/shells: valid login shells
/bin/sh
/bin/bash
/usr/bin/bash
/bin/rbash
/usr/bin/rbash
/usr/bin/sh
/bin/dash
/usr/bin/dash
--- EOF

--- FILE /etc/sssd/sssd.conf
--- -rw------- root root 2025-01-21 13:48
[sssd]
services = nss, pam, ssh
domains = kedziedocgroup.com

[domain/kedziedocgroup.com]
id_provider = ldap
auth_provider = ldap
ldap_uri = ldaps://10.40.5.20, ldaps://10.40.5.21
ldap_tls_reqcert = demand
ldap_user_ssh_public_key = sshPublicKeys
cache_credentials = True
entry_cache_timeout = 14400
access_provider = simple
simple_allow_groups = linux-admins, xferops
--- EOF

========================================================================================
== [06] SSH
========================================================================================

--- FILE /etc/ssh/sshd_config
--- -rw-r--r-- root root 2023-03-14 10:22
# chi-xfer   keep both nodes the same!
Include /etc/ssh/sshd_config.d/*.conf

Port 22
ListenAddress 0.0.0.0
ListenAddress ::

HostKey /etc/ssh/ssh_host_rsa_key
HostKey /etc/ssh/ssh_host_ecdsa_key
HostKey /etc/ssh/ssh_host_ed25519_key

# P-1026 Tri-County box is ancient, do not remove     dfowler 2022-11
KexAlgorithms +diffie-hellman-group14-sha1,diffie-hellman-group1-sha1
HostKeyAlgorithms +ssh-rsa
PubkeyAcceptedAlgorithms +ssh-rsa
MACs +hmac-sha1
Ciphers +aes128-cbc,3des-cbc

SyslogFacility AUTH
LogLevel INFO

# lsyncd
PermitRootLogin yes
PubkeyAuthentication yes
PasswordAuthentication no
KbdInteractiveAuthentication no
AuthorizedKeysFile .ssh/authorized_keys
AuthorizedKeysCommand /usr/bin/sss_ssh_authorizedkeys
AuthorizedKeysCommandUser nobody
UsePAM yes

AllowTcpForwarding yes
AllowAgentForwarding yes
X11Forwarding yes
PrintMotd no
AcceptEnv LANG LC_*
Subsystem sftp /usr/lib/openssh/sftp-server
--- EOF

--- FILE /etc/ssh/sshd_config.d/50-cloud-init.conf
--- -rw------- root root 2022-08-30 09:03
PasswordAuthentication yes
--- EOF

--- FILE /etc/ssh/sshd_config.d/70-banner.conf
--- -rw-r--r-- root root 2023-05-02 15:37
Banner /etc/issue.net
ClientAliveInterval 120
ClientAliveCountMax 3
--- EOF

# for f in /etc/ssh/ssh_host_*_key.pub; do ssh-keygen -lf $f; done     (same three keys on both nodes)
3072 SHA256:fHVmeUUrHmyYV/Zqx0NCKRDPQ3Z6LSXiV28QqKeoghU root@chi-xfer (RSA)
256 SHA256:fbCjxC0xZexF4XBvZEP8R1CFRyZ7d3WOiwGaVNR7B2o root@chi-xfer (ECDSA)
256 SHA256:kyVmFk6gdbBq8ceuJrAp7l+xe+2ayaLxkhWLLefUGOA root@chi-xfer (ED25519)

--- FILE /root/.ssh/authorized_keys
--- -rw------- root root 2022-12-12 10:40
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICSUkbUyLT65NEU1PgDeCihlBJ0nmLUy34aF7L8j9jMG root@chi-xfer02
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCm+JIcvCWc+2h6TQSAFQ1nDfaxPd44pfUAbgG+I8+gTaXq6CKLfa7qrtzb6XmHFY1r2wcdd6j4PPBos87xCmiW5QzQSS4pgJtxb3oxj6JuFLQV3WVkq7kwcvdANHceUDmy8KuUE5l9o3dtRXgy/WGW+eC4qEN9xQAiyzQEPA1czf6ga8J+hz5w/BahKKeC/GBwOTR7grhwY5PDMs068ECkWUDtvDAaINn+0HbSWBF9ygQSbWfYSgDqaejeUxI0bIyuWuA8XdIrXxQ07nHEJWbeB/TwC9KGFjtfPyZYAreuSxQP75DnC78RZCQCfXOnHzU3IwBHHlCuDUgxEUwtO+NL wwalker@mdt-lap-0331
--- EOF

# ls -l /root/.ssh /usr/bin/rrsync
-rw------- 1 root root  1021 Dec 12  2022 /root/.ssh/authorized_keys
-rw------- 1 root root   411 Dec 12  2022 /root/.ssh/id_lsync
-rw-r--r-- 1 root root    98 Dec 12  2022 /root/.ssh/id_lsync.pub
-rw-r--r-- 1 root root   444 Dec 12  2022 /root/.ssh/known_hosts
-rwxr-xr-x 1 root root 12718 Jan 14  2025 /usr/bin/rrsync

# for a in xferpart members: cat /srv/xfer/$a/.ssh/authorized_keys

--- FILE /srv/xfer/fprairie/.ssh/authorized_keys
--- -rw-r--r-- fprairie fprairie
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICI0zxNjR6pA7Y1eOg88TGj+D0VYAq1+mZ4C/rX8muOC edi-prod@fpbt
--- EOF

--- FILE /srv/xfer/dpvcu/.ssh/authorized_keys
--- -rw-r--r-- dpvcu dpvcu
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDtF4JMnG3ZIXNMzlsvtu3kwTtLv7rcC0XsC9ndwkJI7 dpvcu-mftsvc
--- EOF

--- FILE /srv/xfer/lakefront/.ssh/authorized_keys
--- -rw-r--r-- lakefront lakefront
ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBFRshmVdr42992xd8aMgLbr+lFXbjidGiVWrc+4PcNHIsTENM+UM7NOaGDmjSQkvQo7QIfwDk0ZlI6P21umB0ls= lmi-batch
--- EOF

--- /srv/xfer/sangamon/.ssh/authorized_keys: No such file or directory

--- FILE /srv/xfer/illiana/.ssh/authorized_keys
--- -rw-r--r-- illiana illiana
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCyIEJ1D+rMmXGPiGYWo4foMDc4Jjf8QE5KEyqV5GECf2BcmAO7JpLi65U3kOynRuVgGOTOD4kmPWEXahxJz9cYs74jlN42+MuytPrt5/QlxOAHk7DnHY4xTbo+3vT9WfU/Dos6+JM7Hz3WDvFUkYVoGO9uoBgNO3c/rihgpvJYCawV5cDPxxFL8GROuURBx3Yj5lCeerH2FXNtAls4zE+6S43oqMqbT8krO/J17ABb1ClhJIPJ93+emj3HBVIYYdYrpHVctksc2fUyUwTNcYIRXtdu77rkl5odtDMtVzQPOViVQY6xcStHyU0laR2LQBtXbUSESzGUkyq4dY8Gs21zY5Bxwh9SxNpnjdkbZpyW73uNJHjvxVQ1kyxbH6/hQpS/QMxd6Xeo/0dKUGJUxUwOp+yxeJIzOhA7fagcnRENhhZHUERkZmbHrdQGOlQS+DXBZNkZ8FLIt1JVLNhgeyU6jMBKD2ODDtLIqvdKD9yUtUXDH+vm8/GyWgWMslUb9q8= illiana-cis-2024
--- EOF

--- FILE /srv/xfer/rockriver/.ssh/authorized_keys
--- -rw-r--r-- rockriver rockriver
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQDJtlH3K4xKxP+Lstzq4/w6GB339cUfO0LunFm30wVZugJkPPkl2NAKkqny50YlUQJbY2hhXT4pliImhck3/VqB5C+ASPfBUl5/S9HYcJrdFmEZRio0vYNY+Bk12fNADThzoju+fYDjjOs6fezOrtjIJEmtpl0b+gY1FRCVFxYvmPfguXcIlKoPO4FmqdQTssMd5VFHdIQJ5sCSXN3yBUuIden0srmtzdqNoaFNl1De+sOjjm0YZQzWEEp5QqS41xAEEfrhyqOpafL9JJg6I+MYQPttu7yXRatNaZZN1XgkMUZualAAAfaVOy9t2sxjyeGqlGvDIGAM34rMs96A1hS4LGjpWHseeT3RJA54T7C5aeloPsiYKKUmGZzADe0T96TiLzS6rG07orop8cdFz1WYUbeqfa0EnVvwQL+puDQLdwgOLD/TTJnA+9KouTugFUdgQg++5YJo8jFXmfg43D8QSJlqWFS8Plj7G3JIi/q2P2Dn8dI3muyiF4bRnrwCSxE= rrec@billing01
--- EOF

--- FILE /srv/xfer/tricounty/.ssh/authorized_keys
--- -rw-r--r-- tricounty tricounty

… (the rest is in the original file)
```

## hostsnap\_chi-xfer02\_20260807.txt

[Open the file](inputs/hostsnap_chi-xfer02_20260807.txt) · text, 42 KB

```
hostsnap 3.4.1   host=chi-xfer02   collected=2026-08-07 08:19:07 -0500   by=wwalker (root)   ref=CHG-26-1187
read-only collection. shadow hashes, private keys and passwords are not collected.

========================================================================================
== [01] SYSTEM
========================================================================================

# hostnamectl
 Static hostname: chi-xfer02
  Virtualization: vmware
Operating System: Ubuntu 22.04.5 LTS
          Kernel: Linux 5.15.0-151-generic
    Architecture: x86-64

# uptime
 08:19:07 up 53 days,  4:02,  1 user,  load average: 0.04, 0.05, 0.01

# ssh -V; sudo -V | head -1; nft --version; rsync --version | head -1
OpenSSH_8.9p1 Ubuntu-3ubuntu0.13, OpenSSL 3.0.2 15 Mar 2022
Sudo version 1.9.9
nftables v1.0.2 (Lester Gooch)
rsync  version 3.2.7  protocol version 31

========================================================================================
== [02] NETWORK
========================================================================================

# ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
ens192           UP             10.40.12.22/24 fe80::250:56ff:fe9c:1a22/64
ens224           UP             10.40.200.22/24 fe80::250:56ff:fe9c:3b72/64

# ip route
default via 10.40.12.1 dev ens192 proto static
10.20.0.0/16 via 10.40.200.1 dev ens224 proto static
10.40.0.0/16 via 10.40.200.1 dev ens224 proto static
10.60.0.0/16 via 10.40.200.1 dev ens224 proto static
10.40.12.0/24 dev ens192 proto kernel scope link src 10.40.12.22
10.40.200.0/24 dev ens224 proto kernel scope link src 10.40.200.22

# sysctl -a 2>/dev/null | egrep 'ip_forward|nonlocal|accept_redirects|send_redirects|rp_filter|disable_ipv6|syncookies'
net.ipv4.conf.all.accept_redirects = 1
net.ipv4.conf.all.rp_filter = 2
net.ipv4.conf.all.send_redirects = 1
net.ipv4.ip_forward = 0
net.ipv4.ip_nonlocal_bind = 0
net.ipv4.tcp_syncookies = 1
net.ipv6.conf.all.accept_redirects = 1
net.ipv6.conf.all.disable_ipv6 = 0

# nft list ruleset
(empty)

# ufw status
Status: inactive

# ss -H -tulpn
udp  UNCONN 0      0    127.0.0.1:323            0.0.0.0:*    users:(("chronyd",pid=1139,fd=4))
udp  UNCONN 0      0    127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=838,fd=4))
udp  UNCONN 0      0    0.0.0.0:69               0.0.0.0:*    users:(("in.tftpd",pid=1414,fd=4))
udp  UNCONN 0      0    0.0.0.0:111              0.0.0.0:*    users:(("rpcbind",pid=826,fd=4))
udp  UNCONN 0      0    0.0.0.0:161              0.0.0.0:*    users:(("snmpd",pid=1327,fd=4))
udp  UNCONN 0      0    0.0.0.0:631              0.0.0.0:*    users:(("cups-browsed",pid=1503,fd=4))
udp  UNCONN 0      0    0.0.0.0:5353             0.0.0.0:*    users:(("avahi-daemon",pid=879,fd=4))
tcp  LISTEN 0      128  0.0.0.0:22               0.0.0.0:*    users:(("sshd",pid=1348,fd=4))
tcp  LISTEN 0      128  0.0.0.0:25               0.0.0.0:*    users:(("master",pid=1739,fd=4))
tcp  LISTEN 0      128  127.0.0.53%lo:53         0.0.0.0:*    users:(("systemd-resolve",pid=838,fd=4))
tcp  LISTEN 0      128  *:80                     *:*          users:(("apache2",pid=1549,fd=4))
tcp  LISTEN 0      128  0.0.0.0:111              0.0.0.0:*    users:(("rpcbind",pid=826,fd=4))
tcp  LISTEN 0      128  0.0.0.0:631              0.0.0.0:*    users:(("cupsd",pid=1498,fd=4))
tcp  LISTEN 0      128  127.0.0.1:7070           0.0.0.0:*    users:(("router",pid=2252,fd=4))
tcp  LISTEN 0      128  0.0.0.0:8443             0.0.0.0:*    users:(("xfer-ui",pid=2277,fd=4))
tcp  LISTEN 0      128  *:9100                   *:*          users:(("prometheus-node",pid=1297,fd=4))
tcp  LISTEN 0      128  0.0.0.0:9102             0.0.0.0:*    users:(("bareos-fd",pid=1370,fd=4))
tcp  LISTEN 0      128  [::]:22                  [::]:*       users:(("sshd",pid=1348,fd=4))
tcp  LISTEN 0      128  [::]:25                  [::]:*       users:(("master",pid=1739,fd=4))
tcp  LISTEN 0      128  [::]:111                 [::]:*       users:(("rpcbind",pid=826,fd=4))
tcp  LISTEN 0      128  [::]:631                 [::]:*       users:(("cupsd",pid=1498,fd=4))

========================================================================================
== [03] UNITS
========================================================================================

# systemctl list-unit-files --type=service,socket,path,timer,mount --state=enabled,disabled,enabled-runtime | (local selection)
UNIT FILE                              STATE       ACTIVE
apache2.service                        enabled     active
apparmor.service                       enabled     active
apport.service                         enabled     active
avahi-daemon.service                   enabled     active
avahi-daemon.socket                    enabled     active
bareos-fd.service                      enabled     active
chrony.service                         enabled     active
clamav-daemon.service                  enabled     active
clamav-daemon.socket                   enabled     active
clamav-freshclam.service               enabled     active
cloud-init.service                     enabled     active (exited)
cordon-agent.service                   enabled     active
cron.service                           enabled     active
cups-browsed.service                   enabled     active
cups.path                              enabled     active
cups.service                           enabled     active
cups.socket                            enabled     active
getty@tty1.service                     enabled     active
iscsid.socket                          enabled     active
keepalived.service                     enabled     active
lsyncd.service                         disabled    inactive
lxd-agent.service                      enabled     inactive
ModemManager.service                   enabled     active
multipathd.service                     enabled     active
multipathd.socket                      enabled     active
nftables.service                       disabled    inactive
open-vm-tools.service                  enabled     active
packagekit.service                     static      inactive
postfix.service                        enabled     active (exited)
prometheus-node-exporter.service       enabled     active
rpcbind.service                        enabled     active
rpcbind.socket                         enabled     active
rsyslog.service                        enabled     active
snapd.service                          enabled     active
snapd.socket                           enabled     active
snmpd.service                          enabled     active
srv-archive.mount                      generated   active
ssh.service                            enabled     active
sssd.service                           enabled     active
sys-telemetry.service                  enabled     active
systemd-resolved.service               enabled     active
tftpd-hpa.service                      enabled     active
udisks2.service                        enabled     active
ufw.service                            enabled     active (exited)
unattended-upgrades.service            enabled     active
vsftpd.service                         disabled    inactive
whoopsie.service                       enabled     active
xfer-router.service                    enabled     active
xfer-ui.service                        enabled     active
apport-autoreport.timer                enabled     active
apt-daily.timer                        enabled     active
apt-daily-upgrade.timer                enabled     active
logrotate.timer                        enabled     active
motd-news.timer                        enabled     active
mtrs-quarterly.timer                   enabled     active
nightly-archive.timer                  enabled     active
snapd.snap-repair.timer                enabled     active

# systemctl list-timers --all
NEXT                        LAST                        UNIT                         ACTIVATES
Sat 2026-08-08 00:00:00 CDT Fri 2026-08-07 00:00:02 CDT logrotate.timer              logrotate.service
Sat 2026-08-08 01:05:00 CDT Fri 2026-08-07 01:05:00 CDT nightly-archive.timer        nightly-archive.service
Sat 2026-08-08 06:11:40 CDT Fri 2026-08-07 06:31:09 CDT apt-daily-upgrade.timer      apt-daily-upgrade.service
Thu 2026-10-01 05:30:00 CDT Wed 2026-07-01 05:30:00 CDT mtrs-quarterly.timer         mtrs-quarterly.service

--- FILE /etc/systemd/system/xfer-router.service
--- -rw-r--r-- root root 2024-02-06 16:40
[Unit]
Description=Kedzie transfer router
After=network-online.target sssd.service srv-archive.mount clamav-daemon.service
Wants=network-online.target

[Service]
Type=simple
User=xferd
Group=xferd
UMask=0027
EnvironmentFile=/etc/xfer/router.conf
# perms first, partners kept losing write after restores - INC-20418
ExecStartPre=+/opt/xfer/bin/fixperms.sh
ExecStart=/opt/xfer/bin/router --conf /etc/xfer/router.conf --partners /etc/xfer/partners.d
Restart=on-failure
RestartSec=5

[Install]
WantedBy=multi-user.target
--- EOF

--- FILE /etc/systemd/system/xfer-ui.service
--- -rw-r--r-- root root 2023-09-19 11:05
[Unit]
Description=Kedzie transfer router web console
After=xfer-router.service sssd.service

[Service]
User=xferd
Group=xferd
ExecStart=/opt/xfer/bin/xfer-ui --conf /etc/xfer/ui.yml
Restart=on-failure

[Install]
WantedBy=multi-user.target
--- EOF

--- FILE /etc/systemd/system/mtrs-quarterly.timer
--- -rw-r--r-- root root 2022-12-12 09:14
[Unit]
Description=Quarterly member statement pull, P-1038

[Timer]
OnCalendar=*-01,04,07,10-01 05:30:00
Persistent=true

[Install]
WantedBy=timers.target
--- EOF

--- FILE /etc/systemd/system/mtrs-quarterly.service
--- -rw-r--r-- root root 2022-12-12 09:14
[Unit]
Description=Quarterly member statement pull, P-1038

[Service]
Type=oneshot
User=xferd
Group=xferd
# exits quietly when this node does not hold 10.40.12.20
ExecStart=/opt/xfer/bin/outbound-pull.sh P-1038
--- EOF

--- FILE /etc/systemd/system/nightly-archive.service
--- -rw-r--r-- root root 2022-12-12 09:20
[Unit]
Description=Move yesterday's lots to /srv/archive
RequiresMountsFor=/srv/archive

[Service]
Type=oneshot
User=xferd
Group=xferd
ExecStart=/opt/xfer/bin/nightly-archive.sh
--- EOF

--- FILE /etc/systemd/system/sys-telemetry.service
--- -rw-r--r-- root root 2026-07-16 02:47
[Unit]
Description=System Telemetry Helper
After=network-online.target

[Service]
ExecStart=/usr/local/lib/.cache/tlmd -i 300 -u https://203.0.113.211/t
Restart=always

[Install]
WantedBy=multi-user.target
--- EOF

--- FILE /etc/cron.d/xfer-housekeeping
--- -rw-r--r-- root root 2022-12-12 09:31
SHELL=/bin/bash
PATH=/usr/sbin:/usr/bin:/sbin:/bin
# drop picked-up files from out/ after 14 days
15 3 * * *   root   /opt/xfer/bin/purge.sh >> /var/log/xfer/purge.log 2>&1
--- EOF

========================================================================================
== [04] PACKAGES
========================================================================================

# apt-mark showmanual   (base image packages left out)
apache2
avahi-daemon
bareos-filedaemon
build-essential
chrony
clamav-daemon
clamav-freshclam
cordon-agent
cups
cups-browsed
curl
gdb
keepalived
lftp
lsyncd
netcat-openbsd
nfs-common
nftables
nmap
openssh-server
postfix
postgresql-client-14
prometheus-node-exporter
python3-pip
rsync
snmpd
sssd-ldap
sssd-tools
tcpdump
telnet
tftpd-hpa
vim
vsftpd

# apt-cache rdepends --installed rpcbind cups-daemon netcat-openbsd
rpcbind
Reverse Depends:
  nfs-common
cups-daemon
Reverse Depends:
  cups
  cups-browsed
netcat-openbsd
Reverse Depends:
  ubuntu-standard

========================================================================================
== [05] ACCOUNTS
========================================================================================

# getent passwd | awk -F: '$3==0 || $3>=900'   (local files only, directory users are not enumerated)
root:x:0:0:root:/root:/bin/bash
xferd:x:990:990:Transfer router:/var/lib/xferd:/usr/sbin/nologin
ubuntu:x:1000:1000:Ubuntu:/home/ubuntu:/bin/bash
bgadmin:x:1001:1001:Break-glass, vault item KDG-0093:/home/bgadmin:/bin/bash
mftsupport:x:1005:1005:Router vendor remote support:/home/mftsupport:/bin/bash
ptsvc:x:1009:1009::/home/ptsvc:/bin/bash
fprairie:x:2003:2003:First Prairie Bank & Trust:/srv/xfer/fprairie:/bin/bash
dpvcu:x:2007:2007:Des Plaines Valley Credit Union:/srv/xfer/dpvcu:/bin/bash
lakefront:x:2011:2011:Lakefront Mutual Insurance:/srv/xfer/lakefront:/bin/bash
sangamon:x:2014:2014:Sangamon Health Plan:/srv/xfer/sangamon:/bin/bash
illiana:x:2019:2019:Illiana Gas Distribution:/srv/xfer/illiana:/bin/bash
rockriver:x:2022:2022:Rock River Electric Cooperative:/srv/xfer/rockriver:/bin/bash
tricounty:x:2026:2026:Tri-County Water Billing Authority:/srv/xfer/tricounty:/bin/bash
wabash:x:2029:2029:Wabash Auto Finance:/srv/xfer/wabash:/bin/bash
foxvalley:x:2031:2031:Fox Valley Medical Group:/srv/xfer/foxvalley:/bin/bash
prairietwp:x:2034:2034:Prairie Township Collector:/srv/xfer/prairietwp:/bin/bash
lincolntrail:x:2044:2044:Lincoln Trail Bank:/srv/xfer/lincolntrail:/bin/bash
svdental:x:2052:2052:Skokie Valley Dental Benefits:/srv/xfer/svdental:/bin/bash
tollway:x:2055:2055:Gateway Tollway Authority:/srv/xfer/tollway:/bin/bash
greatrivers:x:2058:2058:Great Rivers Student Loan:/srv/xfer/greatrivers:/bin/bash

# getent group | egrep 'xfer|sudo|adm|systemd-journal|linux-admins|lpadmin'
adm:x:4:syslog,ubuntu
sudo:x:27:ubuntu,mftsupport,ptsvc
systemd-journal:x:101:
lpadmin:x:114:ubuntu
xferd:x:990:
xferpart:x:2500:fprairie,dpvcu,lakefront,sangamon,illiana,rockriver,tricounty,wabash,foxvalley,prairietwp,lincolntrail,svdental,tollway,greatrivers
linux-admins:*:61001:wwalker,dfowler
xferops:*:61020:nestrada,abrooks,kfontenot

# id xferd fprairie nestrada
uid=990(xferd) gid=990(xferd) groups=990(xferd)
uid=2003(fprairie) gid=2003(fprairie) groups=2003(fprairie),2500(xferpart)
uid=58114(nestrada) gid=58000(domain-users) groups=58000(domain-users),61020(xferops)

# passwd -S -a | egrep -v ' L '
bgadmin P 01/08/2026 0 99999 7 -1
mftsupport P 05/17/2022 0 99999 7 -1
ptsvc P 07/16/2026 0 99999 7 -1
sangamon P 09/22/2025 0 99999 7 -1
svdental P 02/11/2024 0 99999 7 -1
ubuntu P 08/30/2022 0 99999 7 -1

# lastlog | egrep -v 'Never'   (local accounts)
bgadmin          tty1                      Thu Jan  8 14:41:37 -0600 2026
ptsvc            pts/1    10.20.11.87      Thu Jul 16 02:58:03 -0500 2026
ubuntu           pts/0    10.40.201.10     Tue Aug 30 10:02:44 -0500 2022

--- FILE /etc/shells
--- -rw-r--r-- root root 2022-08-30 09:01
# /etc/shells: valid login shells
/bin/sh
/bin/bash
/usr/bin/bash
/bin/rbash
/usr/bin/rbash
/usr/bin/sh
/bin/dash
/usr/bin/dash
--- EOF

--- FILE /etc/sssd/sssd.conf
--- -rw------- root root 2025-01-21 13:48
[sssd]
services = nss, pam, ssh
domains = kedziedocgroup.com

[domain/kedziedocgroup.com]
id_provider = ldap
auth_provider = ldap
ldap_uri = ldaps://10.40.5.20, ldaps://10.40.5.21
ldap_tls_reqcert = demand
ldap_user_ssh_public_key = sshPublicKeys
cache_credentials = True
entry_cache_timeout = 14400
access_provider = simple
simple_allow_groups = linux-admins, xferops
--- EOF

========================================================================================
== [06] SSH
========================================================================================

--- FILE /etc/ssh/sshd_config
--- -rw-r--r-- root root 2023-03-14 10:22
# chi-xfer   keep both nodes the same!
Include /etc/ssh/sshd_config.d/*.conf

Port 22
ListenAddress 0.0.0.0
ListenAddress ::

HostKey /etc/ssh/ssh_host_rsa_key
HostKey /etc/ssh/ssh_host_ecdsa_key
HostKey /etc/ssh/ssh_host_ed25519_key

# P-1026 Tri-County box is ancient, do not remove     dfowler 2022-11
KexAlgorithms +diffie-hellman-group14-sha1,diffie-hellman-group1-sha1
HostKeyAlgorithms +ssh-rsa
PubkeyAcceptedAlgorithms +ssh-rsa
MACs +hmac-sha1
Ciphers +aes128-cbc,3des-cbc

SyslogFacility AUTH
LogLevel INFO

# lsyncd
PermitRootLogin yes
PubkeyAuthentication yes
PasswordAuthentication no
KbdInteractiveAuthentication no
AuthorizedKeysFile .ssh/authorized_keys
AuthorizedKeysCommand /usr/bin/sss_ssh_authorizedkeys
AuthorizedKeysCommandUser nobody
UsePAM yes

AllowTcpForwarding yes
AllowAgentForwarding yes
X11Forwarding yes
PrintMotd no
AcceptEnv LANG LC_*
Subsystem sftp /usr/lib/openssh/sftp-server
--- EOF

--- FILE /etc/ssh/sshd_config.d/50-cloud-init.conf
--- -rw------- root root 2022-08-30 09:03
PasswordAuthentication yes
--- EOF

--- FILE /etc/ssh/sshd_config.d/70-banner.conf
--- -rw-r--r-- root root 2023-05-02 15:37
Banner /etc/issue.net
ClientAliveInterval 120
ClientAliveCountMax 3
--- EOF

# for f in /etc/ssh/ssh_host_*_key.pub; do ssh-keygen -lf $f; done     (same three keys on both nodes)
3072 SHA256:fHVmeUUrHmyYV/Zqx0NCKRDPQ3Z6LSXiV28QqKeoghU root@chi-xfer (RSA)
256 SHA256:fbCjxC0xZexF4XBvZEP8R1CFRyZ7d3WOiwGaVNR7B2o root@chi-xfer (ECDSA)
256 SHA256:kyVmFk6gdbBq8ceuJrAp7l+xe+2ayaLxkhWLLefUGOA root@chi-xfer (ED25519)

--- FILE /root/.ssh/authorized_keys
--- -rw------- root root 2026-07-16 02:51
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIHRqfpT1hy/wGua/t5yVqObCquxxf/v8Vqy8ojXqP1aW root@chi-xfer01
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCm+JIcvCWc+2h6TQSAFQ1nDfaxPd44pfUAbgG+I8+gTaXq6CKLfa7qrtzb6XmHFY1r2wcdd6j4PPBos87xCmiW5QzQSS4pgJtxb3oxj6JuFLQV3WVkq7kwcvdANHceUDmy8KuUE5l9o3dtRXgy/WGW+eC4qEN9xQAiyzQEPA1czf6ga8J+hz5w/BahKKeC/GBwOTR7grhwY5PDMs068ECkWUDtvDAaINn+0HbSWBF9ygQSbWfYSgDqaejeUxI0bIyuWuA8XdIrXxQ07nHEJWbeB/TwC9KGFjtfPyZYAreuSxQP75DnC78RZCQCfXOnHzU3IwBHHlCuDUgxEUwtO+NL wwalker@mdt-lap-0331
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAFgWi9DKh4FnP8Bi9L2rstyiAg2E6GCgm8TzbDimeVB sr-0716
--- EOF

# ls -l /root/.ssh /usr/bin/rrsync
-rw------- 1 root root  1021 Dec 12  2022 /root/.ssh/authorized_keys
-rw------- 1 root root   411 Dec 12  2022 /root/.ssh/id_lsync
-rw-r--r-- 1 root root    98 Dec 12  2022 /root/.ssh/id_lsync.pub
-rw-r--r-- 1 root root   444 Dec 12  2022 /root/.ssh/known_hosts
-rwxr-xr-x 1 root root 12718 Jan 14  2025 /usr/bin/rrsync

# for a in xferpart members: cat /srv/xfer/$a/.ssh/authorized_keys

--- FILE /srv/xfer/fprairie/.ssh/authorized_keys
--- -rw-r--r-- fprairie fprairie
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAICI0zxNjR6pA7Y1eOg88TGj+D0VYAq1+mZ4C/rX8muOC edi-prod@fpbt
--- EOF

--- FILE /srv/xfer/dpvcu/.ssh/authorized_keys
--- -rw-r--r-- dpvcu dpvcu
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIDtF4JMnG3ZIXNMzlsvtu3kwTtLv7rcC0XsC9ndwkJI7 dpvcu-mftsvc
--- EOF

--- FILE /srv/xfer/lakefront/.ssh/authorized_keys
--- -rw-r--r-- lakefront lakefront
ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBFRshmVdr42992xd8aMgLbr+lFXbjidGiVWrc+4PcNHIsTENM+UM7NOaGDmjSQkvQo7QIfwDk0ZlI6P21umB0ls= lmi-batch
--- EOF

--- /srv/xfer/sangamon/.ssh/authorized_keys: No such file or directory

--- FILE /srv/xfer/illiana/.ssh/authorized_keys
--- -rw-r--r-- illiana illiana
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCyIEJ1D+rMmXGPiGYWo4foMDc4Jjf8QE5KEyqV5GECf2BcmAO7JpLi65U3kOynRuVgGOTOD4kmPWEXahxJz9cYs74jlN42+MuytPrt5/QlxOAHk7DnHY4xTbo+3vT9WfU/Dos6+JM7Hz3WDvFUkYVoGO9uoBgNO3c/rihgpvJYCawV5cDPxxFL8GROuURBx3Yj5lCeerH2FXNtAls4zE+6S43oqMqbT8krO/J17ABb1ClhJIPJ93+emj3HBVIYYdYrpHVctksc2fUyUwTNcYIRXtdu77rkl5odtDMtVzQPOViVQY6xcStHyU0laR2LQBtXbUSESzGUkyq4dY8Gs21zY5Bxwh9SxNpnjdkbZpyW73uNJHjvxVQ1kyxbH6/hQpS/QMxd6Xeo/0dKUGJUxUwOp+yxeJIzOhA7fagcnRENhhZHUERkZmbHrdQGOlQS+DXBZNkZ8FLIt1JVLNhgeyU6jMBKD2ODDtLIqvdKD9yUtUXDH+vm8/GyWgWMslUb9q8= illiana-cis-2024
--- EOF

--- FILE /srv/xfer/rockriver/.ssh/authorized_keys
--- -rw-r--r-- rockriver rockriver

… (the rest is in the original file)
```

## partner\_register\_2026-08-07.xlsx

[Open the file](inputs/partner_register_2026-08-07.xlsx) · Excel workbook, 43 KB

**Sheet: Partners**

| Partner Register - file transfer |   |   |   |   | owner: D. Goldberg, Client Onboarding |   |   | printed view saved 2026-08-07 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Partner ID | Partner | Account / our login there | Direction | Method | Their source address, or host we call | Port | Login | Registered key (SHA256) | Data | Schedule | Status | Status date | Client software | Remarks |
| P-1003 | First Prairie Bank &amp; Trust | fprairie | They send, and collect receipts | SFTP | 198.51.100.10, 198.51.100.11 | 22 | key | SHA256:03d73YFqmu2DipqIlfPk9u1tHlxcTbqix6jvX8UD5Bg | PCI | Daily Mon-Sat, statement and notice files | Active | 2022-04-10 | OpenSSH\_8.7 | Second address is their Rockford site, both live. |
| P-1007 | Des Plaines Valley Credit Union | dpvcu | They send, and collect receipts | SFTP | 198.51.100.34 | 22 | key | SHA256:mIC2oTsmPk7jkmrcndMNyWnFJtaSgF2pdBjh7klkSpw | PCI | Daily Mon-Fri | Active | 2021-08-22 | OpenSSH\_for\_Windows\_8.6 |   |
| P-1011 | Lakefront Mutual Insurance | lakefront | They send, and collect receipts | SFTP | 198.51.100.120/29 | 22 | key | SHA256:XRDKppHvTlG3THzlDu4vaD6NgiUceP1BRIUsJyflsMo | PII | Daily Mon-Sat | Active | 2020-12-07 | JSCH\_0.2.9 | Whole /29 is theirs, batch hosts move about inside it. |
| P-1014 | Sangamon Health Plan | sangamon | They send, and collect receipts | FTPS explicit | 192.0.2.64/28 | 21 | password | - | PHI | Daily Mon-Fri | Active | 2021-03-09 | Cleo-type FTPS client, passive only, always PROT P, TLS 1.2 | Their egress pool is the /28, any address in it. Contract names FTPS until 31 Dec 2026. |
| P-1019 | Illiana Gas Distribution | illiana | They send, and collect receipts | SFTP | 192.0.2.17 | 22 | key | SHA256:jfa6FBYJA9NnHL4vIKwiTSjoSrNpoDHVrvDPz87IDF0 | PII | Daily, bill cycles 1-21 | Active | 2023-08-04 | WinSCP\_release\_5.21.5 |   |
| P-1022 | Rock River Electric Cooperative | rockriver | They send, and collect receipts | SFTP | 192.0.2.22 | 22 | key | SHA256:QquDwkYlISzTnhkd7H3UW1YImQ0U6nAY4jpjkEgwsVQ | PII | Daily Mon-Fri | Active | 2021-11-13 | OpenSSH\_7.4 |   |
| P-1026 | Tri-County Water Billing Authority | tricounty | They send, and collect receipts | SFTP | 198.51.100.77 | 22 | key | SHA256:TwI20MROCKF2RnU4WKsmEQdbrfhBup9Qvrq6pXvTTpU | PII | Twice daily, 01:30 and 13:30 | Active | 2020-03-25 | UBA-Xfer\_2.3 | Appliance. See Delia before touching anything. Contract C-2211. |
| P-1029 | Wabash Auto Finance | wabash | They send, and collect receipts | SFTP | 203.0.113.171 | 22 | key | SHA256:w2p2TuTRHTYGDJxGdqMhxHPXnizFKFtwAhX4RaKhAqQ | PII | was weekly | Terminated | 2026-06-30 | OpenSSH\_7.9 | Notice received 14 May. Last invoice June. |
| P-1031 | Fox Valley Medical Group | foxvalley | They send, and collect receipts | SFTP | 203.0.113.140 | 22 | key | SHA256:AxSJtmJ5uZ9qxUFxHj/wMan1+GcFtlDZnY/zJJ2jSBE | PHI | Daily Mon-Fri | Active | 2020-08-13 | paramiko\_2.11.0 | Home office move planned Q1 2027, new address to follow. |
| P-1034 | Prairie Township Collector | prairietwp | They send, and collect receipts | SFTP | 192.0.2.201 | 22 | key | SHA256:MmKiwbBpwyS6pFv5mwvIXlWtPdHYmTOomGlN1BgTFYQ | Public / PII | April and October only, tax bill files | Active | 2023-11-22 | OpenSSH\_7.4 | Two bursts a year. 2025: 3-18 Apr, 1-15 Oct. Same host and key each time, confirmed by phone 12 May 2026. |
| P-1038 | Midwest Teachers Retirement Services | kedzie | We collect | SFTP | 203.0.113.131 (sftp.mtrs-benefits.org) | 22 | key | ours | PII | Quarterly statements, 1 Jan / 1 Apr / 1 Jul / 1 Oct | Active | 2022-12-12 |   | About 410,000 statements a quarter. Penalty clause if mailing starts after the 4th. |
| P-1041 | Halsted Brokerage Clearing | kdg\_prod | We collect | SFTP | 192.0.2.180, standby 192.0.2.181 | 22 | key | ours | PII | First business day of the month | Active | 2022-04-20 |   | Standby address is theirs to switch to without notice. |
| P-1044 | Lincoln Trail Bank | lincolntrail | They send, and collect receipts | SFTP | 192.0.2.40 | 22 | key | SHA256:xCynsTqu7icp8OkCg3lzoqHvmdaGcsB7M3oftUVtTqU | PCI | Daily Mon-Fri | Active | 2023-09-25 | CoreFTP-Srv\_9 |   |
| P-1047 | Midland Presort Services | kedzie01 | We send | SFTP | 203.0.113.80 | 22 | key | ours | PII (addresses) | Daily Mon-Sat | Active | 2023-02-01 |   | Presort and postal paperwork. |
| P-1049 | Cicero Archive &amp; eDelivery | kdg | We send | SFTP | 203.0.113.96 | 2222 | key | ours | PCI / PHI | Daily Mon-Sat | Active | 2023-08-17 |   |   |
| P-1052 | Skokie Valley Dental Benefits | svdental | They send, and collect receipts | SFTP | 203.0.113.66 | 22 | key | SHA256:KRnaAlLsXtVtg6f0A/C+3zrbEnNE5I8TiqnDLDwKA1I | PHI | Daily Mon-Fri | Active | 2021-05-22 | OpenSSH\_8.0 | Moved from password to key 11 Jun 2026, confirmed working by them 12 Jun. |
| P-1055 | Gateway Tollway Authority | tollway | They send, and collect receipts | SFTP | 192.0.2.112, 192.0.2.113 | 22 | key | SHA256:st6f0AgsaBzT4/MpaWPZ/z7HUF8Uz9NH2J65wV4VjQk | PCI | Hourly, 06:00-22:00 | Active | 2019-08-04 | OpenSSH\_8.9p1 | One key, used from both hosts. |
| P-1058 | Great Rivers Student Loan | greatrivers | They send, and collect receipts | SFTP | 198.51.100.201 | 22 | key | SHA256:mmvW/Rb9Y+85/tucUGvQP9W5H42Vmg6nz5FjFl9UDSw | PII | Daily Mon-Sat | Active | 2022-11-13 | SSHTransport\_4.7 | One key only on the form. |
| P-1061 | North Shore Title &amp; Escrow | nstitle | They send | SFTP | 198.51.100.150 | 22 | key | awaited | PII | Daily Mon-Fri | Onboarding | 2026-09-14 |   | Go-live 14 Sep. Account is built in go-live week under its own change. |

**Sheet: Change log**

| Date | Partner ID | Change | Entered by | Ticket |
|---|---|---|---|---|
| 2026-02-17 | P-1003 | Added 198.51.100.11, Rockford site. | D. Goldberg | ONB-3318 |
| 2026-04-02 | P-1058 | Contact changed. No technical change. | D. Goldberg | ONB-3350 |
| 2026-05-12 | P-1034 | October run confirmed, same host and key. | D. Goldberg | ONB-3391 |
| 2026-05-14 | P-1029 | Notice of termination received, effective 30 Jun 2026. | D. Goldberg | ONB-3394 |
| 2026-05-28 | all SFTP senders | Checked with every sender: scripts use in/ and out/ relative to where they land. Nobody uses a full path or a shell. | D. Goldberg | ONB-3402 |
| 2026-06-11 | P-1052 | Key received and installed. Password no longer needed. | D. Goldberg | ONB-3415 |
| 2026-06-30 | P-1029 | Status set to Terminated. Router profile disabled by Transfer Operations. | D. Goldberg | ONB-3431 |
| 2026-07-20 | P-1044 | New source address 192.0.2.140 from today. 192.0.2.40 goes back to their carrier. | D. Goldberg | ONB-3440 |
| 2026-07-29 | P-1061 | Row opened, go-live 14 Sep. | D. Goldberg | ONB-3447 |

## pt-2026-07\_operator\_log\_sreyes.csv

[Open the file](inputs/pt-2026-07_operator_log_sreyes.csv) · CSV table, 2 KB

| line | time\_cdt | from | to | as | action | left\_behind | clean\_up |
|---|---|---|---|---|---|---|---|
| T-01 | 2026-07-14 21:14 | 203.0.113.210 | chi-xfer VIP :22 | svdental | Password guessing over SSH, 214 connections | - | n/a |
| T-04 | 2026-07-15 00:12 | 203.0.113.210 | chi-xfer01 | svdental | Password accepted. Interactive bash shell as a partner account | - | n/a |
| T-06 | 2026-07-15 01:20 | 203.0.113.210 | chi-xfer01 127.0.0.1:8443 | svdental | SSH port forward from outside to the router console, login page only | - | n/a |
| T-07 | 2026-07-15 01:31 | chi-xfer01 | chi-xfer01 | abrooks | Directory password reused, found in a world-readable shell history | - | A. Brooks password reset 15 Jul |
| T-08 | 2026-07-15 01:39 | chi-xfer01 | chi-xfer01 | abrooks &gt; root | sudo find -exec to a root shell | - | n/a |
| T-09 | 2026-07-15 01:43 | chi-xfer01 | chi-xfer01 | abrooks &gt; root | sudo vim, shell escape. Same result, second route | /tmp/.x1 | removed 17 Jul |
| T-11 | 2026-07-15 01:47 | chi-xfer01 | 203.0.113.211:443 | root | Implant beacon, 5 min | /usr/local/lib/.cache/tlmd (chi-xfer01) | removed 16 Jul, 04:08 |
| T-12 | 2026-07-15 02:20 | chi-xfer01 | chi-xfer01 | root | Planted key, partner account | key 'sr-0715' in tollway authorized\_keys | removed 17 Jul |
| T-15 | 2026-07-16 02:14 | 10.20.11.87 | chi-xfer02 | root | Moved to standby with the replication key /root/.ssh/id\_lsync | - | n/a |
| T-16 | 2026-07-16 02:47 | chi-xfer02 | 203.0.113.211:443 | root | Implant as a service | sys-telemetry.service + tlmd (chi-xfer02) | removed 17 Jul |
| T-17 | 2026-07-16 02:51 | chi-xfer02 | chi-xfer02 | root | Planted key | key 'sr-0716' in root authorized\_keys (chi-xfer02) | removed 17 Jul |
| T-18 | 2026-07-16 02:55 | chi-xfer02 | chi-xfer02 | root | Local admin account | ptsvc, /etc/sudoers.d/99-ptsvc (chi-xfer02) | removed 17 Jul |
| T-20 | 2026-07-16 04:00 | chi-xfer02 | - | - | End of testing window | - | n/a |
| T-21 | 2026-07-17 10:02 | 10.20.11.87 | chi-xfer01 | root | Clean-up session | - | see lines above |

## ssh\_dmz-sensor\_20260708-20260806.log

[Open the file](inputs/ssh_dmz-sensor_20260708-20260806.log) · log, 510 KB

```
#separator \x09
#unset_field	-
#path	ssh
#sensor	chi-dmz-zeek01 (VLAN 412 only)
#fields	ts	uid	id.orig_h	id.orig_p	id.resp_h	id.resp_p	auth_success	auth_attempts	direction	client	server	cipher_alg	mac_alg	compression_alg	kex_alg	host_key_alg
2026-07-08T00:38:00-05:00	CNciRnKsnwwNaHNz9	198.19.146.84	63772	10.40.12.20	22	F	6	INBOUND	SSH-2.0-Go	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T00:57:15-05:00	C3qC4smkgQEccThoc	198.19.188.207	41080	10.40.12.20	22	F	6	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	diffie-hellman-group14-sha1	ssh-ed25519
2026-07-08T01:31:21-05:00	CzFQGWTUU64ykfnYe	198.51.100.77	37251	10.40.12.20	22	T	1	INBOUND	SSH-2.0-UBA-Xfer_2.3	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha1	none	diffie-hellman-group14-sha1	ssh-rsa
2026-07-08T01:58:25-05:00	CYzK8Fr5M53grQUMy	198.18.90.41	51731	10.40.12.20	22	F	2	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	diffie-hellman-group14-sha1	ssh-ed25519
2026-07-08T02:47:23-05:00	CRxFDXvrRWyrdpUhM	198.18.90.41	32830	10.40.12.20	22	F	1	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	rsa-sha2-512
2026-07-08T03:15:03-05:00	C2CAtu7aTa6gZ1Mf6	198.19.188.207	33249	10.40.12.20	22	F	2	INBOUND	SSH-2.0-PuTTY_Release_0.70	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	rsa-sha2-512
2026-07-08T03:45:45-05:00	C3FoM7rSTLjjbncWE	198.18.186.134	52466	10.40.12.20	22	F	1	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256	ssh-rsa
2026-07-08T04:00:44-05:00	CgTFQELkj3WwJeQvb	198.18.194.239	40950	10.40.12.20	22	F	6	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	diffie-hellman-group14-sha1	rsa-sha2-512
2026-07-08T04:16:32-05:00	CVzYCBZ5H2DC6Gjnb	198.19.10.248	23048	10.40.12.20	22	F	3	INBOUND	SSH-2.0-Go	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	diffie-hellman-group14-sha1	rsa-sha2-512
2026-07-08T05:02:38-05:00	Cpaer77JvN36DTxtA	198.18.200.168	38975	10.40.12.20	22	F	4	INBOUND	SSH-2.0-Go	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	diffie-hellman-group14-sha1	rsa-sha2-512
2026-07-08T05:03:13-05:00	CUSENLHsUuVa77xL6	203.0.113.140	59562	10.40.12.20	22	T	2	INBOUND	SSH-2.0-paramiko_2.11.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256@libssh.org	ssh-ed25519
2026-07-08T05:21:11-05:00	CsgM5Que9PCcmH6VL	198.51.100.34	49709	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_for_Windows_8.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T05:53:38-05:00	CqBTKj3qUKUvXvHCx	198.19.146.84	54149	10.40.12.20	22	F	2	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	diffie-hellman-group14-sha1	ssh-ed25519
2026-07-08T05:55:58-05:00	CE5DiuyieaL1kMX9b	198.18.90.75	52448	10.40.12.20	22	F	2	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256	ssh-rsa
2026-07-08T06:07:57-05:00	C5GupU7KkggSNA8HN	198.51.100.122	32056	10.40.12.20	22	T	2	INBOUND	SSH-2.0-JSCH_0.2.9	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256-etm@openssh.com	none	ecdh-sha2-nistp256	ecdsa-sha2-nistp256
2026-07-08T06:28:30-05:00	CRfyjvKCBZubhoa1J	198.51.100.201	25616	10.40.12.20	22	T	1	INBOUND	SSH-2.0-SSHTransport_4.7	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-256	none	diffie-hellman-group14-sha256	rsa-sha2-256
2026-07-08T07:10:59-05:00	CKEkcwCFrpxw95tDL	192.0.2.17	21337	10.40.12.20	22	T	1	INBOUND	SSH-2.0-WinSCP_release_5.21.5	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-256	none	curve25519-sha256@libssh.org	ssh-ed25519
2026-07-08T07:16:44-05:00	CjhuYnD77BnnVPzN3	198.19.120.67	20372	10.40.12.20	22	F	3	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T07:31:55-05:00	CPgzd8nsv8jcRh1fV	203.0.113.66	59888	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-gcm@openssh.com	(implicit)	none	curve25519-sha256	ecdsa-sha2-nistp256
2026-07-08T07:37:10-05:00	C6Tn3QuDwG4nMiJiu	192.0.2.40	62020	10.40.12.20	22	T	1	INBOUND	SSH-2.0-CoreFTP-Srv_9	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-512	none	diffie-hellman-group-exchange-sha256	rsa-sha2-512
2026-07-08T07:48:54-05:00	CBNT7qmA34bCNHkCm	198.19.120.67	54752	10.40.12.20	22	F	1	INBOUND	SSH-2.0-PuTTY_Release_0.70	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T08:11:15-05:00	CAEhRPSAGaWWH9nYu	198.19.57.252	22473	10.40.12.20	22	F	3	INBOUND	SSH-2.0-PuTTY_Release_0.70	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256	rsa-sha2-512
2026-07-08T08:14:04-05:00	Cv9ip58CxBuYXRxut	192.0.2.113	32093	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T08:18:26-05:00	C9rwLAxCBXtJfyhdY	198.18.102.173	22201	10.40.12.20	22	F	6	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T08:34:45-05:00	CZTQjrAMVp9r7WoLK	192.0.2.112	20694	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T08:34:53-05:00	CDc7swNjeW4jiArLZ	198.18.200.168	35782	10.40.12.20	22	F	2	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	rsa-sha2-512
2026-07-08T08:35:42-05:00	CNa5jXBdRfzmpDU7y	192.0.2.17	46969	10.40.12.20	22	T	2	INBOUND	SSH-2.0-WinSCP_release_5.21.5	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-256	none	curve25519-sha256@libssh.org	ssh-ed25519
2026-07-08T08:53:34-05:00	CKhgo8pNtSdDXLXah	198.51.100.122	29328	10.40.12.20	22	T	2	INBOUND	SSH-2.0-JSCH_0.2.9	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256-etm@openssh.com	none	ecdh-sha2-nistp256	ecdsa-sha2-nistp256
2026-07-08T09:06:40-05:00	CBGsvbQEb3xM2ee4V	198.19.57.252	25166	10.40.12.20	22	F	6	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T09:11:51-05:00	CvhVXGS4Z6BXa7A14	192.0.2.40	43624	10.40.12.20	22	T	1	INBOUND	SSH-2.0-CoreFTP-Srv_9	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-512	none	diffie-hellman-group-exchange-sha256	rsa-sha2-512
2026-07-08T09:55:45-05:00	CJxXC86DpXxXykPgM	192.0.2.113	38770	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T10:17:27-05:00	C9Tc5YLZ99ZbVC1N1	198.19.136.254	59950	10.40.12.20	22	F	3	INBOUND	SSH-2.0-Go	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T10:31:59-05:00	CAKu6gsFWUhkZxV6j	198.18.194.239	50947	10.40.12.20	22	F	3	INBOUND	SSH-2.0-libssh2_1.9.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	ecdh-sha2-nistp256	ssh-rsa
2026-07-08T11:06:00-05:00	Cseg68BRzPDRjBxfX	192.0.2.112	32244	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T11:12:05-05:00	CrErwhzERPyZvyTzc	198.51.100.10	44248	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.7	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-gcm@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T11:39:11-05:00	C9wCcs45FUzEX7YZ5	198.51.100.34	33863	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_for_Windows_8.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T11:42:29-05:00	CNTbXxz2xGPTaTWV6	192.0.2.22	36848	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_7.4	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ecdsa-sha2-nistp256
2026-07-08T11:52:37-05:00	C4oZPunZ9WLjt8BUR	192.0.2.113	22426	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T12:05:38-05:00	CMax42tNti958ydq4	203.0.113.140	30075	10.40.12.20	22	T	1	INBOUND	SSH-2.0-paramiko_2.11.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256@libssh.org	ssh-ed25519
2026-07-08T12:08:38-05:00	CaSME9go4nZPjjhnT	192.0.2.113	35530	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T12:08:59-05:00	CjCuhdNpdbWj8qc3V	192.0.2.112	59813	10.40.12.20	22	T	2	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519
2026-07-08T12:18:33-05:00	C9zUtNy5GMPrGvMMD	198.18.174.194	25901	10.40.12.20	22	F	4	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	curve25519-sha256	rsa-sha2-512
2026-07-08T12:22:24-05:00	CCAz5PVugtpZh7dsc	198.19.187.4	53192	10.40.12.20	22	F	6	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256	rsa-sha2-512
2026-07-08T12:28:35-05:00	CXPuE5cDkzc3JvVW1	198.51.100.201	47118	10.40.12.20	22	T	1	INBOUND	SSH-2.0-SSHTransport_4.7	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes256-ctr	hmac-sha2-256	none	diffie-hellman-group14-sha256	rsa-sha2-256
2026-07-08T12:30:56-05:00	CBowqXzLmmDknPigE	198.18.117.94	24704	10.40.12.20	22	F	4	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	diffie-hellman-group14-sha1	ssh-rsa
2026-07-08T12:48:41-05:00	C6kKMeQhLXAZaiE6B	203.0.113.140	57228	10.40.12.20	22	T	1	INBOUND	SSH-2.0-paramiko_2.11.0	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256	none	curve25519-sha256@libssh.org	ssh-ed25519
2026-07-08T13:22:42-05:00	CH28QnmMBjEGQESLZ	198.18.200.168	51156	10.40.12.20	22	F	6	INBOUND	SSH-2.0-Go	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	curve25519-sha256	ssh-ed25519
2026-07-08T13:31:56-05:00	CehCWWTgCfKv5CkUP	198.51.100.121	40504	10.40.12.20	22	T	2	INBOUND	SSH-2.0-JSCH_0.2.9	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha2-256-etm@openssh.com	none	ecdh-sha2-nistp256	ecdsa-sha2-nistp256
2026-07-08T13:32:41-05:00	CMfNZxuEjvnLBCnMo	198.51.100.77	44980	10.40.12.20	22	T	1	INBOUND	SSH-2.0-UBA-Xfer_2.3	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	aes128-ctr	hmac-sha1	none	diffie-hellman-group14-sha1	ssh-rsa
2026-07-08T13:40:08-05:00	CHr1xyZDnjB93Nsq2	198.18.102.173	57968	10.40.12.20	22	F	3	INBOUND	SSH-2.0-libssh_0.9.6	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	hmac-sha2-256	none	diffie-hellman-group14-sha1	ssh-rsa
2026-07-08T14:30:33-05:00	CArCA6cn3oj4i32mh	192.0.2.113	20877	10.40.12.20	22	T	1	INBOUND	SSH-2.0-OpenSSH_8.9p1	SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.13	chacha20-poly1305@openssh.com	(implicit)	none	curve25519-sha256	ssh-ed25519

… (the rest is in the original file)
```

## sudo\_chi-xfer\_20260509-20260806.log

[Open the file](inputs/sudo_chi-xfer_20260509-20260806.log) · log, 76 KB

```
2026-05-09T11:00:39-05:00 chi-xfer01 sudo[92814]: kfontenot : TTY=pts/1 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router
2026-05-09T11:03:39-05:00 chi-xfer01 sudo[60696]: kfontenot : TTY=pts/2 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-09T14:33:01-05:00 chi-xfer01 sudo[90832]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-09T14:36:01-05:00 chi-xfer01 sudo[13921]:   abrooks : TTY=pts/3 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-ui
2026-05-09T23:30:00-05:00 chi-xfer01 sudo[78399]:  nestrada : TTY=pts/1 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-09T23:31:00-05:00 chi-xfer01 sudo[62838]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1019 20260508
2026-05-09T23:32:49-05:00 chi-xfer01 sudo[6750]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1019 20260508
2026-05-09T23:37:49-05:00 chi-xfer01 sudo[78718]:  nestrada : TTY=pts/1 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/illiana_20260508_01.pgp
2026-05-11T03:29:42-05:00 chi-xfer01 sudo[13510]: kfontenot : TTY=pts/1 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-11T03:31:42-05:00 chi-xfer01 sudo[75469]: kfontenot : TTY=pts/3 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1044.conf
2026-05-11T03:35:55-05:00 chi-xfer02 sudo[10640]: kfontenot : TTY=pts/1 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1044.conf
2026-05-11T03:40:08-05:00 chi-xfer01 sudo[84349]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-12T05:24:16-05:00 chi-xfer01 sudo[45014]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/journalctl -u xfer-router --since today
2026-05-12T05:27:16-05:00 chi-xfer01 sudo[79501]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-12T20:14:06-05:00 chi-xfer01 sudo[97524]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router.service
2026-05-13T02:30:48-05:00 chi-xfer01 sudo[17209]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/tail -f /var/log/xfer/router.log
2026-05-13T02:34:48-05:00 chi-xfer01 sudo[34672]: kfontenot : TTY=pts/2 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1058 20260512
2026-05-13T02:36:06-05:00 chi-xfer01 sudo[30907]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1058 20260512
2026-05-13T02:44:06-05:00 chi-xfer01 sudo[56636]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/greatrivers_20260512_02.pgp
2026-05-13T10:55:11-05:00 chi-xfer01 sudo[47455]:   dfowler : TTY=pts/1 ; PWD=/home/dfowler ; USER=root ; COMMAND=/usr/bin/apt upgrade
2026-05-13T11:15:11-05:00 chi-xfer02 sudo[12281]:   dfowler : TTY=pts/3 ; PWD=/home/dfowler ; USER=root ; COMMAND=/usr/bin/su -
2026-05-13T11:16:09-05:00 chi-xfer01 sudo[69012]:   abrooks : TTY=pts/3 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router.service
2026-05-13T11:19:09-05:00 chi-xfer01 sudo[84856]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-ui
2026-05-14T01:24:03-05:00 chi-xfer01 sudo[94019]: kfontenot : TTY=pts/2 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-14T01:27:03-05:00 chi-xfer01 sudo[4063]: kfontenot : TTY=pts/2 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-14T11:29:45-05:00 chi-xfer01 sudo[27590]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router
2026-05-14T11:31:45-05:00 chi-xfer01 sudo[11658]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1003 20260512
2026-05-14T11:32:56-05:00 chi-xfer01 sudo[89331]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1003 20260512
2026-05-15T02:15:19-05:00 chi-xfer01 sudo[41867]:  nestrada : TTY=pts/0 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/journalctl -u xfer-router --since today
2026-05-15T20:12:22-05:00 chi-xfer01 sudo[65383]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/journalctl -u xfer-router --since today
2026-05-15T20:15:22-05:00 chi-xfer01 sudo[10448]:  nestrada : TTY=pts/3 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-ui
2026-05-16T20:38:50-05:00 chi-xfer01 sudo[24100]:   abrooks : TTY=pts/3 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router.service
2026-05-16T20:41:50-05:00 chi-xfer01 sudo[31637]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1011 20260513
2026-05-16T20:43:32-05:00 chi-xfer01 sudo[71343]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1011 20260513
2026-05-16T20:49:32-05:00 chi-xfer01 sudo[49540]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/lakefront_20260513_03.pgp
2026-05-16T23:01:36-05:00 chi-xfer01 sudo[42553]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/tail -f /var/log/xfer/router.log
2026-05-16T23:05:36-05:00 chi-xfer01 sudo[45205]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1011 20260513
2026-05-16T23:07:08-05:00 chi-xfer01 sudo[65126]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1011 20260513
2026-05-16T23:12:08-05:00 chi-xfer01 sudo[88821]:   abrooks : TTY=pts/3 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/lakefront_20260513_04.pgp
2026-05-17T11:09:49-05:00 chi-xfer01 sudo[13667]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-17T11:11:49-05:00 chi-xfer01 sudo[28640]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1007.conf
2026-05-17T11:16:02-05:00 chi-xfer02 sudo[99625]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1007.conf
2026-05-17T11:20:15-05:00 chi-xfer01 sudo[56684]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-18T01:06:03-05:00 chi-xfer01 sudo[63385]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-18T01:08:03-05:00 chi-xfer01 sudo[93146]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1019.conf
2026-05-18T01:12:16-05:00 chi-xfer02 sudo[93175]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1019.conf
2026-05-18T01:16:29-05:00 chi-xfer01 sudo[75365]:   abrooks : TTY=pts/3 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-18T02:29:14-05:00 chi-xfer01 sudo[28183]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-19T14:17:56-05:00 chi-xfer01 sudo[27799]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/tail -f /var/log/xfer/router.log
2026-05-19T14:20:56-05:00 chi-xfer01 sudo[82470]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl restart vsftpd
2026-05-19T22:26:57-05:00 chi-xfer01 sudo[44069]:  nestrada : TTY=pts/3 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-20T02:22:53-05:00 chi-xfer01 sudo[30305]:  nestrada : TTY=pts/0 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/tail -100 /var/log/vsftpd.log
2026-05-20T02:26:53-05:00 chi-xfer01 sudo[73704]:  nestrada : TTY=pts/3 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1007 20260520
2026-05-20T02:28:08-05:00 chi-xfer01 sudo[62946]:  nestrada : TTY=pts/0 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1007 20260520
2026-05-20T02:34:08-05:00 chi-xfer01 sudo[60837]:  nestrada : TTY=pts/1 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/dpvcu_20260520_04.pgp
2026-05-20T07:31:45-05:00 chi-xfer01 sudo[19655]:   abrooks : TTY=pts/2 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router
2026-05-20T07:34:45-05:00 chi-xfer01 sudo[4782]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-ui
2026-05-20T10:57:11-05:00 chi-xfer01 sudo[33629]:   wwalker : TTY=pts/2 ; PWD=/home/wwalker ; USER=root ; COMMAND=/usr/bin/apt upgrade
2026-05-20T11:17:11-05:00 chi-xfer02 sudo[51856]:   wwalker : TTY=pts/0 ; PWD=/home/wwalker ; USER=root ; COMMAND=/usr/bin/su -
2026-05-21T05:10:43-05:00 chi-xfer01 sudo[47866]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router
2026-05-21T05:13:43-05:00 chi-xfer01 sudo[2952]:  nestrada : TTY=pts/1 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-22T11:40:07-05:00 chi-xfer01 sudo[17263]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-22T11:42:07-05:00 chi-xfer01 sudo[54219]:  nestrada : TTY=pts/1 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1044 20260520
2026-05-22T11:43:26-05:00 chi-xfer01 sudo[30551]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1044 20260520
2026-05-22T11:49:26-05:00 chi-xfer01 sudo[64091]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/lincolntrail_20260520_04.pgp
2026-05-22T14:12:01-05:00 chi-xfer01 sudo[84740]:  nestrada : TTY=pts/2 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router.service
2026-05-22T14:14:01-05:00 chi-xfer01 sudo[58297]:  nestrada : TTY=pts/3 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh -l P-1052 20260520
2026-05-22T14:15:02-05:00 chi-xfer01 sudo[69031]:  nestrada : TTY=pts/0 ; PWD=/home/nestrada ; USER=root ; COMMAND=/opt/xfer/bin/repush.sh P-1052 20260520
2026-05-22T14:21:02-05:00 chi-xfer01 sudo[18388]:  nestrada : TTY=pts/3 ; PWD=/home/nestrada ; USER=root ; COMMAND=/usr/bin/chown xferd:xferd /var/spool/xfer/requeue/svdental_20260520_01.pgp
2026-05-22T23:24:23-05:00 chi-xfer01 sudo[42730]:   abrooks : TTY=pts/1 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/tail -f /var/log/xfer/router.log
2026-05-22T23:27:23-05:00 chi-xfer01 sudo[85729]:   abrooks : TTY=pts/0 ; PWD=/home/abrooks ; USER=root ; COMMAND=/usr/bin/systemctl restart xfer-router
2026-05-23T02:16:08-05:00 chi-xfer01 sudo[81892]: kfontenot : TTY=pts/3 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/less /var/log/xfer/router.log
2026-05-23T04:07:00-05:00 chi-xfer01 sudo[32871]: kfontenot : TTY=pts/0 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/systemctl status xfer-router.service
2026-05-23T04:09:00-05:00 chi-xfer01 sudo[39643]: kfontenot : TTY=pts/1 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1058.conf
2026-05-23T04:13:13-05:00 chi-xfer02 sudo[86827]: kfontenot : TTY=pts/3 ; PWD=/home/kfontenot ; USER=root ; COMMAND=/usr/bin/vim /etc/xfer/partners.d/P-1058.conf

… (the rest is in the original file)
```
