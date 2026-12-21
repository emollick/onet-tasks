# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG-26-0311.pdf

[Open the file](inputs/CHG-26-0311.pdf) · PDF, 3 KB

```
Arkalon Travel Centers: Network Change Record
Change
CHG-26-0311
Title
Loyalty points API to token service
Requested by
Loyalty and marketing, req. 14 February 2026
Approved
Change board, 24 February 2026
Implemented by
Patrick Chavez
Planned
Sunday 8 March 2026, 03:00 to 04:00
Done
Sunday 8 March 2026, 03:20 CDT, commit clean, HA in sync
Device
PKC-FW1
Reason
New loyalty app release looks up card tokens when a member pays with a saved
card. Go-live Monday 30 March.
Review
Remove or make permanent by 30 June 2026
Back-out
Delete rule 2217, commit
Test
Loyalty team to test from lty-app servers week of 23 March
Committed difference
PKC-FW1  compare commit 2026-02-11T15:02:40Z with 2026-03-08T08:20:11Z
  rule 1128 WIFI-PAY-DEBUG   [disabled]
+ rule 2217 LOYALTY-TOKEN-TMP
+   source NET-LOYALTY
+   destination CDE-TOKEN
+   service tcp/8443
+   action allow
+   log end
+   remark "CHG-26-0311"
  rule 1190 CORP-TOKEN-RST
1 rule added, 0 removed, 0 changed. No object changes.
```

## Fwd\_RE\_Thursday\_night\_window.eml

[Open the file](inputs/Fwd_RE_Thursday_night_window.eml) · email, 3 KB

```
From: Heather Morris <heather.morris@arkalontravel.com>
To: Delia Miller <delia.miller@brandthalloway.com>
Cc: Patrick Chavez <patrick.chavez@arkalontravel.com>, Keoni Jones <keoni.jones@arkalontravel.com>, Lisa Morales <lisa.morales@arkalontravel.com>
Date: Mon, 16 Mar 2026 16:48:00 -0500
Subject: Fwd: RE: Thursday night window

Delia, everyone has weighed in, so here it all is in one place. Newest on top.

Heather

-----
From: Lisa Morales
Sent: Monday, March 16, 2026 3:52 PM
To: Heather Morris; Keoni Jones; Patrick Chavez
Subject: RE: Thursday night window

Store 118 is fine for Thursday. Pumps at 118 close 1:00 to 2:15 AM Friday for the tank reconciliation. That is the only time anybody plugs into the pump controller cabinet, and they have to be unplugged by 2:15. Back office desk is free any time.

Lisa

-----
From: Keoni Jones
Sent: Monday, March 16, 2026 2:20 PM
To: Heather Morris; Patrick Chavez; Lisa Morales
Subject: RE: Thursday night window

I'm on at Park City Thursday night, in the hall, if anybody needs hands. From my side:

- Payment switch boxes: leave them alone 12:30 to 1:45 AM, that's end of day cutover.
- Token boxes: backups start at 2:00 AM and run past the end of your window. Nothing aimed at them after 2:00.
- Settlement boxes: no restriction.

Keoni

-----
From: Patrick Chavez
Sent: Monday, March 16, 2026 11:07 AM
To: Heather Morris; Keoni Jones; Lisa Morales
Subject: RE: Thursday night window

Works for me: Thursday March 19, 11:30 PM to Friday March 20, 3:00 AM.

It's a weeknight, so 250 a second total through PKC-FW1, all laptops put together. Store 118 has its own box and store lines never cross PKC-FW1, so they can do 250 there at the same time.

I can't touch the firewall before the change board on the 24th. No rules, no groups, no exempt list. Reservations and jacks stay as they are too. Config is exactly what I sent you on the 9th.

Patrick

-----
From: Delia Miller
Sent: Friday, March 13, 2026 9:15 AM
To: Heather Morris
Subject: Thursday night window

Hi Heather,

For night two I have Reggie and Bryan, one laptop each (BH-L1 and BH-L3). Diana is on another job. Reggie will stay at Waterman St all night. Bryan can start wherever you like and can drive.

Our usual allowances: 10 minutes to pack up and get going again somewhere else in the same site. Park City to store 118 is 20 minutes door to plugged in. Going from one line to the next without moving is a minute.

Delia
```

## Rules\_of\_Engagement\_BH-26-1187\_v1.3.docx

[Open the file](inputs/Rules_of_Engagement_BH-26-1187_v1.3.docx) · Word document, 37 KB

#### Rules of Engagement: 2026 Isolation Testing

Client: Arkalon Travel Centers, Wichita, KS  
Testing firm: Brandt Halloway LLP, Security Testing, Wichita office  
Reference: BH-26-1187 Version 1.3 Signed 3 March 2026 by Heather Morris (Arkalon) and Delia Miller (Brandt Halloway)

##### 1. Purpose

Arkalon keeps its card data environment apart from the rest of its network. Brandt Halloway will try to get from each "From" segment to each "To" segment in the isolation lines workbook. The results support Arkalon's PCI DSS v4.0.1 assessment as a merchant. The assessor is Judith Estrada.

##### 2. What is authorized

- Connection attempts only: TCP connection attempts and single UDP datagrams to the addresses on the Targets sheet, from the segments on the Lines sheet.

- If a port answers, record it and stop there. No logging in, no data access, no attempt to go further from a card-side system.

- Out of bounds: pump controllers and tank gauges as targets, the acquirer, store systems other than store 118, and anything not on the Targets sheet.

##### 3. How each line is tried

- Every target address on the line, all 65,535 TCP ports, plus the standard UDP list of 20 ports (53, 67, 69, 111, 123, 137, 138, 161, 162, 177, 500, 514, 520, 623, 1434, 1900, 4500, 5060, 5353, 10161).

- A port that does not answer is tried one more time. A port that answers, open or closed, is not tried again.

- UDP goes at 4 datagrams a second.

##### 4. Speed

- No laptop sends more than 250 TCP attempts a second. Tries and second tries both count.

- Saturday night one: up to 500 a second in total through any one firewall. Any other night: as agreed in writing with Patrick Chavez.

##### 5. Windows

- Night one: Saturday 7 March 2026, 22:00, to Sunday 8 March, 05:00, Wichita time.

- Night two: to be agreed by email. Stop times are hard stops.

##### 6. People and places

- Waterman St office: corporate, contractor, wireless and guest segments. Park City campus: data hall, warehouse office. Store 118: W 21st St.

- Arkalon network contact: Patrick Chavez. Operations contact on the night: Keoni Jones. Store contact: Lisa Morales.

##### 7. Stopping

Anyone named in section 6 can stop the work at any time. If a card-side system slows down or a register loses its connection, stop, then call Keoni.

## firewall\_config\_2026-03-09.txt

[Open the file](inputs/firewall_config_2026-03-09.txt) · text, 9 KB

```
# PKC-FW1 running configuration (effective, read-only export)
# exported Mon 2026-03-09 08:12 CDT by pchavez
# last commit 2026-03-08T08:20:11Z  user pchavez  ref CHG-26-0311
# previous commit 2026-02-11T15:02:40Z  user pchavez  ref CHG-26-0187
# HA: active (peer PKC-FW2 passive, in sync)

system clock timezone UTC
system log rollup interval 300 timezone UTC
system log rollup fields dport-min dport-max sessions bytes end-reason

zone corp-wired
  interface ae1.116 ae1.118
  scan-guard none
zone corp-wifi
  interface ae1.124
  scan-guard SG-WIRELESS
zone guest
  interface ae1.190
  scan-guard none
zone servers
  interface ae2.240 ae2.248 ae2.205 ae2.252
  scan-guard none
zone facilities
  interface ae2.308
  scan-guard none
zone vendor
  interface (terminates on PKC-VPN1, see below)
  scan-guard none
zone wms
  interface ae2.320
  scan-guard none
zone cde
  interface ae3.810 ae3.820 ae3.830
  scan-guard none

scan-guard-profile SG-WIRELESS
  tcp-port-scan  threshold 200 ports  interval 2 s  action block-source duration 1800 s
  udp-port-scan  threshold 200 ports  interval 2 s  action block-source duration 1800 s
  exempt-list SG-EXEMPT
  log-code blk-tbl

address-group SG-EXEMPT   # BH laptops, added for March work
  10.61.17.20/32
  10.61.19.20/32
  10.61.25.20/32
  172.20.1.20/32

address-group NET-CORP-LAN
  10.61.16.0/23
address-group NET-CONTRACTOR
  10.61.18.0/23
address-group NET-STAFF-WIFI
  10.61.24.0/22
address-group NET-GUEST-HQ
  172.20.0.0/22
address-group NET-LOYALTY
  10.62.40.0/24
address-group NET-FUEL-PRICING
  10.62.48.0/24
address-group NET-FACILITIES
  10.63.8.0/24
address-group NET-WMS
  10.66.0.0/22
address-group NET-VENDOR-VPN
  10.64.200.0/24
address-group NET-WATERMAN-OFFICE
  10.61.16.0/22
address-group HOSTS-JUMP
  10.62.5.8/29
address-group HOSTS-MONITOR
  10.62.5.40/32
  10.62.5.41/32
address-group HOSTS-BACKUP
  10.62.6.20/32
address-group HOSTS-AD
  10.62.4.10/32
  10.62.4.11/32
address-group HOSTS-PATCH
  10.62.6.31/32
address-group HOSTS-ACQUIRER
  198.51.100.24/29
address-group NET-STORE-POS-ALL
  10.100.0.0/14
address-group NET-BI
  10.62.52.0/24
address-group HOSTS-FINANCE-APP
  10.62.44.15/32
address-group HOSTS-PRINT
  10.62.7.12/32
address-group HOSTS-OLD-EDI
  10.62.60.8/32
address-group CDE-PAY-SWITCH
  10.80.10.0/27
address-group CDE-TOKEN
  10.80.20.0/27
address-group CDE-SETTLE
  10.80.30.0/27
address-group CDE-ALL
  10.80.10.0/27
  10.80.20.0/27
  10.80.30.0/27
address-group H-STL-FILE1
  10.80.30.10/32
address-group H-STL-APP1
  10.80.30.9/32
address-group INET-ANY
  0.0.0.0/0
address-group NET-SERVERS
  10.62.0.0/18
address-group HOSTS-MAIL
  10.62.4.30/32
address-group HOSTS-HVAC-HEAD
  10.62.9.5/32
address-group HOSTS-WEB-PROXY
  10.62.8.8/32
address-group HOSTS-LOYALTY-WEB
  10.62.40.21/32
  10.62.40.22/32

# ---- security policy, evaluated top to bottom, first match wins ----
rule 1010 MGMT-LOCKOUT-GUARD
  source HOSTS-JUMP
  destination HOSTS-AD
  service tcp/389,tcp/636,tcp/88
  action allow
  log end
rule 1020 AD-TO-CDE
  source HOSTS-AD
  destination CDE-ALL
  service tcp/49152-49252
  action allow
  log end
  remark "domain push"
rule 1025 CDE-TO-AD
  source CDE-ALL
  destination HOSTS-AD
  service tcp/88,tcp/389,tcp/445,tcp/636,udp/53,udp/123
  action allow
  log end
rule 1030 JUMP-TO-PAY
  source HOSTS-JUMP
  destination CDE-PAY-SWITCH
  service tcp/3389,tcp/5985
  action allow
  log end
  remark "admin via jump hosts, INC-19-4471"
rule 1032 JUMP-TO-TOKEN
  source 10.62.5.10/31
  destination CDE-TOKEN
  service tcp/3389
  action allow
  log end
rule 1034 JUMP-TO-SETTLE
  source 10.62.5.10/31
  destination CDE-SETTLE
  service tcp/3389
  action allow
  log end
rule 1040 MON-TO-CDE
  source HOSTS-MONITOR
  destination CDE-ALL
  service tcp/5693,udp/161
  action allow
  log end
rule 1044 FAC-POLL-SETTLE
  source NET-FACILITIES
  destination CDE-SETTLE
  service udp/161,udp/514
  action allow
  log end
  remark "UPS polling, B. rack row 4, see TKT-20817"
rule 1050 BACKUP-TO-CDE
  source HOSTS-BACKUP
  destination CDE-ALL
  service tcp/13724,tcp/1556
  action allow
  log end
rule 1055 PATCH-TO-CDE
  source HOSTS-PATCH
  destination CDE-ALL
  service tcp/8530,tcp/8531
  action allow
  log end
rule 1060 STORES-TO-SWITCH
  source NET-STORE-POS-ALL
  destination CDE-PAY-SWITCH
  service tcp/6100,tcp/6101
  action allow
  log end
  remark "auth traffic from store registers"
rule 1070 SWITCH-TO-ACQ
  source CDE-PAY-SWITCH
  destination HOSTS-ACQUIRER
  service tcp/7443
  action allow
  log end
rule 1072 SETTLE-TO-ACQ
  source CDE-SETTLE
  destination HOSTS-ACQUIRER
  service tcp/22
  action allow
  log end
  remark "nightly settlement file"
rule 1080 PAY-TO-TOKEN
  source CDE-PAY-SWITCH
  destination CDE-TOKEN
  service tcp/8443
  action allow
  log end
rule 1082 SETTLE-TO-TOKEN
  source CDE-SETTLE
  destination CDE-TOKEN
  service tcp/8443
  action allow
  log end
rule 1090 OLD-EDI-SETTLE   [disabled]
  source HOSTS-OLD-EDI
  destination CDE-SETTLE
  service tcp/21,tcp/22
  action allow
  log end
  remark "retired 2023"
rule 1110 FIN-APP-SETTLE
  source HOSTS-FINANCE-APP
  destination H-STL-APP1
  service tcp/9443
  action allow
  log end
rule 1115 OFFICE-STL-FILES
  source NET-WATERMAN-OFFICE
  destination H-STL-FILE1
  service tcp/445
  action allow
  log end
  remark "finance month-end share"
rule 1120 FUEL-PRICE-LEGACY
  source NET-FUEL-PRICING
  destination CDE-PAY-SWITCH
  service tcp/5000-5100
  action allow
  log end
  remark "fleet card price push, moved to API 2024?"
rule 1124 WMS-TOKEN-PILOT   [disabled]
  source NET-WMS
  destination CDE-TOKEN
  service tcp/8443
  action allow
  log end
  remark "pilot ended"
rule 1128 WIFI-PAY-DEBUG   [disabled]
  source NET-STAFF-WIFI
  destination CDE-PAY-SWITCH
  service any
  action allow
  log end
  remark "PC 11/2024 do not enable"
rule 2217 LOYALTY-TOKEN-TMP
  source NET-LOYALTY
  destination CDE-TOKEN
  service tcp/8443
  action allow
  log end
  remark "CHG-26-0311"
rule 1190 CORP-TOKEN-RST
  source NET-CORP-LAN
  destination CDE-TOKEN
  service any
  action reset-client
  log end
  remark "reset not drop, thick client hangs otherwise"
rule 1199 CDE-INBOUND-DENY
  source any
  destination CDE-ALL
  service any
  action drop
  log end
  remark "log all"
rule 1210 CORP-TO-SERVERS
  source NET-WATERMAN-OFFICE
  destination NET-SERVERS
  service tcp/443,tcp/445,tcp/8443
  action allow
  log end
rule 1212 WIFI-TO-SERVERS
  source NET-STAFF-WIFI
  destination NET-SERVERS
  service tcp/443
  action allow
  log end
rule 1215 PRINT
  source NET-WATERMAN-OFFICE
  destination HOSTS-PRINT
  service tcp/9100,tcp/631
  action allow
  log end
rule 1220 MAIL
  source any
  destination HOSTS-MAIL
  service tcp/25,tcp/587
  action allow
  log end
rule 1230 WMS-TO-BI
  source NET-WMS
  destination NET-BI
  service tcp/1433
  action allow
  log end
rule 1235 FUEL-TO-BI
  source NET-FUEL-PRICING
  destination NET-BI
  service tcp/1433
  action allow
  log end
rule 1240 FAC-TO-HEAD
  source NET-FACILITIES
  destination HOSTS-HVAC-HEAD
  service tcp/47808,udp/47808
  action allow
  log end
rule 1250 LOYALTY-WEB-IN
  source INET-ANY
  destination HOSTS-LOYALTY-WEB
  service tcp/443
  action allow
  log end
rule 1260 PROXY-OUT
  source HOSTS-WEB-PROXY
  destination INET-ANY
  service tcp/80,tcp/443
  action allow
  log end
rule 1270 GUEST-OUT
  source NET-GUEST-HQ
  destination INET-ANY
  service tcp/80,tcp/443,udp/53
  action allow
  log end
  remark "CDE and RFC1918 already denied above / below"
rule 1299 DEFAULT-DENY
  source any
  destination any
  service any
  action drop
  log end
  remark "log all"

# ---- routes ----
route 10.61.16.0/23 via ae1.116
route 10.61.18.0/23 via ae1.118
route 10.61.24.0/22 via ae1.124
route 172.20.0.0/22 via ae1.190
route 10.62.40.0/24 via ae2.240
route 10.62.48.0/24 via ae2.248
route 10.63.8.0/24 via ae2.308
route 10.66.0.0/22 via ae2.320
route 10.118.0.0/16 via sdwan0
route 10.100.0.0/14 via sdwan0
route 10.62.5.0/24 via ae2.205
route 0.0.0.0/0 via edge0

######################################################################
# PKC-VPN1 remote access gateway (extract)
# exported Mon 2026-03-09 08:20 CDT by pchavez
interface inside 10.62.5.9/24
pool VENDOR 10.64.200.0/24
tunnel-policy VENDOR
  client-routes all
  session-idle-timeout 8h
  session-max 24h
nat source pool VENDOR interface inside overload

######################################################################
# S118-FW store 118 edge (extract)
# exported Mon 2026-03-09 08:31 CDT by pchavez  last commit 2025-10-02T19:44:05Z
system clock timezone UTC
rule 10 POS-OUT
  source 10.118.10.0/26
  destination 10.80.10.0/27
  service tcp/6100,tcp/6101
  action allow
rule 20 OFFICE-OUT
  source 10.118.20.0/26
  destination 10.62.0.0/18
  service tcp/443
  action allow
rule 30 FORECOURT-OUT
  source 10.118.30.0/27
  destination 10.62.48.0/24
  service tcp/8080
  action allow
rule 40 POS-DENY-IN
  source any
  destination 10.118.10.0/26
  service any
  action drop
  remark "log all"
rule 90 GUEST-OUT
  source 10.118.40.0/24
  destination 0.0.0.0/0
  service tcp/80,tcp/443,udp/53
  action allow
rule 99 DENY
  source any
  destination any
  service any
  action drop
```

## fw\_session\_rollup\_0307-0308.csv

[Open the file](inputs/fw_session_rollup_0307-0308.csv) · CSV table, 229 KB

| device | bucket\_start | src | dst | proto | dport\_min | dport\_max | sessions | bytes\_sent | bytes\_rcvd | rule | action | end\_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.63.8.31 | 10.62.9.5 | tcp | 47808 | 47808 | 20 | 31180 | 109321 | FAC-TO-HEAD | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.80.10.12 | 10.62.4.10 | tcp | 389 | 389 | 6 | 15042 | 89417 | CDE-TO-AD | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.80.20.6 | 10.62.4.10 | tcp | 389 | 389 | 6 | 17766 | 50437 | CDE-TO-AD | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.63.8.31 | 10.62.4.11 | tcp | 445 | 445 | 3 | 180 | 0 | DEFAULT-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.66.2.18 | 10.62.52.10 | tcp | 1433 | 1433 | 13 | 60151 | 256554 | WMS-TO-BI | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.10 | 10.80.10.12 | tcp | 3389 | 3389 | 1 | 2198 | 12022 | JUMP-TO-PAY | allow | tcp-rst-from-server |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.66.2.18 | 10.62.4.10 | tcp | 389 | 389 | 1 | 60 | 0 | DEFAULT-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.41 | 10.80.30.9 | tcp | 5693 | 5693 | 1 | 1378 | 2968 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.41 | 10.80.10.12 | udp | 161 | 161 | 1 | 4676 | 11550 | MON-TO-CDE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.63.8.14 | 10.80.30.10 | udp | 161 | 161 | 2 | 8012 | 30503 | FAC-POLL-SETTLE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.103.10.11 | 10.80.10.13 | tcp | 6100 | 6100 | 14 | 37954 | 109017 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.100.10.11 | 10.80.10.14 | tcp | 6100 | 6100 | 6 | 24504 | 143864 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.80.10.13 | 198.51.100.27 | tcp | 7443 | 7443 | 66 | 201630 | 654400 | SWITCH-TO-ACQ | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.100.10.11 | 10.80.10.13 | tcp | 6100 | 6100 | 17 | 10829 | 55638 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.118.10.12 | 10.80.10.12 | tcp | 6100 | 6100 | 15 | 8025 | 14765 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.41 | 10.80.20.7 | tcp | 5693 | 5693 | 3 | 14151 | 68770 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.48.15 | 10.62.52.10 | tcp | 1433 | 1433 | 13 | 34502 | 64346 | FUEL-TO-BI | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.66.1.40 | 10.62.52.10 | tcp | 1433 | 1433 | 20 | 12200 | 47619 | WMS-TO-BI | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 203.0.113.201 | 10.62.40.21 | tcp | 443 | 443 | 4 | 5680 | 9998 | LOYALTY-WEB-IN | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.80.10.13 | 10.80.20.7 | tcp | 8443 | 8443 | 13 | 26182 | 22823 | PAY-TO-TOKEN | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.103.10.11 | 10.80.10.11 | tcp | 6100 | 6100 | 19 | 22040 | 18286 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.61.17.20 | 10.80.10.11 | tcp | 1 | 22378 | 44755 | 2685300 | 0 | CDE-INBOUND-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.40 | 10.80.30.9 | tcp | 5693 | 5693 | 3 | 12018 | 12498 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.102.10.12 | 10.80.10.11 | tcp | 6100 | 6100 | 1 | 1248 | 4197 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.62.5.41 | 10.80.20.7 | udp | 161 | 161 | 1 | 1775 | 4539 | MON-TO-CDE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:00:00Z | 10.101.10.14 | 10.80.10.12 | tcp | 6100 | 6100 | 7 | 5313 | 21718 | STORES-TO-SWITCH | allow | tcp-fin |
| S118-FW | 2026-03-08T04:00:00Z | 10.118.20.15 | 10.62.12.8 | tcp | 443 | 443 | 16 | 65056 | 240847 | OFFICE-OUT | allow | tcp-fin |
| S118-FW | 2026-03-08T04:00:00Z | 10.118.30.4 | 10.62.48.15 | tcp | 8080 | 8080 | 4 | 18188 | 27515 | FORECOURT-OUT | allow | tcp-fin |
| S118-FW | 2026-03-08T04:00:00Z | 10.118.40.93 | 203.0.113.44 | tcp | 443 | 443 | 20 | 10020 | 27135 | GUEST-OUT | allow | tcp-fin |
| S118-FW | 2026-03-08T04:00:00Z | 10.118.10.12 | 10.80.10.11 | tcp | 6100 | 6100 | 9 | 10620 | 17021 | POS-OUT | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.66.2.18 | 10.62.52.10 | tcp | 1433 | 1433 | 9 | 9540 | 32845 | WMS-TO-BI | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.61.17.20 | 10.80.10.11 | tcp | 22378 | 59657 | 74559 | 4473540 | 0 | CDE-INBOUND-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.40.200 | 10.80.20.5 | tcp | 1 | 29829 | 59657 | 3579420 | 0 | CDE-INBOUND-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.102.10.12 | 10.80.10.14 | tcp | 6100 | 6100 | 8 | 9216 | 28047 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.80.10.13 | 10.80.20.7 | tcp | 8443 | 8443 | 28 | 78540 | 279736 | PAY-TO-TOKEN | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 172.20.2.77 | 203.0.113.18 | tcp | 443 | 443 | 9 | 44199 | 115861 | GUEST-OUT | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.41 | 10.80.30.10 | udp | 161 | 161 | 2 | 2834 | 5831 | MON-TO-CDE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.40 | 10.80.20.5 | tcp | 5693 | 5693 | 1 | 915 | 3702 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.11 | 10.80.30.10 | tcp | 3389 | 3389 | 1 | 2770 | 6243 | JUMP-TO-SETTLE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.41 | 10.80.20.7 | udp | 161 | 161 | 3 | 10983 | 52725 | MON-TO-CDE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.118.10.12 | 10.80.10.12 | tcp | 6100 | 6100 | 17 | 16660 | 79851 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.80.30.11 | 10.62.4.10 | tcp | 389 | 389 | 1 | 4728 | 6170 | CDE-TO-AD | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.80.10.12 | 10.80.20.5 | tcp | 8443 | 8443 | 29 | 52461 | 248144 | PAY-TO-TOKEN | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.101.10.14 | 10.80.10.12 | tcp | 6100 | 6100 | 9 | 4059 | 12559 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.40 | 10.80.10.11 | tcp | 5693 | 5693 | 4 | 16052 | 88805 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.63.8.14 | 10.80.30.10 | udp | 161 | 161 | 1 | 2251 | 9703 | FAC-POLL-SETTLE | allow | aged-out |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.101.10.14 | 10.80.10.13 | tcp | 6100 | 6100 | 1 | 3945 | 14767 | STORES-TO-SWITCH | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.61.26.71 | 10.62.7.12 | tcp | 9100 | 9100 | 2 | 120 | 0 | DEFAULT-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.41 | 10.80.30.9 | tcp | 5693 | 5693 | 1 | 901 | 4678 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.40 | 10.80.30.9 | tcp | 5693 | 5693 | 1 | 1068 | 743 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.80.10.13 | 198.51.100.27 | tcp | 7443 | 7443 | 87 | 170868 | 851035 | SWITCH-TO-ACQ | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.61.26.71 | 10.62.12.8 | tcp | 443 | 443 | 10 | 31820 | 130750 | WIFI-TO-SERVERS | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.80.10.12 | 10.62.4.10 | tcp | 389 | 389 | 5 | 16505 | 87286 | CDE-TO-AD | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.41 | 10.80.20.7 | tcp | 5693 | 5693 | 3 | 9435 | 21709 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.66.2.18 | 10.62.4.10 | tcp | 389 | 389 | 2 | 120 | 0 | DEFAULT-DENY | drop | policy-deny |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.62.5.41 | 10.80.10.11 | tcp | 5693 | 5693 | 1 | 4771 | 7226 | MON-TO-CDE | allow | tcp-fin |
| PKC-FW1 | 2026-03-08T04:05:00Z | 10.63.8.31 | 10.62.9.5 | tcp | 47808 | 47808 | 4 | 17412 | 93544 | FAC-TO-HEAD | allow | tcp-fin |
| S118-FW | 2026-03-08T04:05:00Z | 10.118.40.93 | 203.0.113.44 | tcp | 443 | 443 | 4 | 8796 | 26067 | GUEST-OUT | allow | tcp-fin |
| S118-FW | 2026-03-08T04:05:00Z | 10.118.30.4 | 10.62.48.15 | tcp | 8080 | 8080 | 1 | 2821 | 7986 | FORECOURT-OUT | allow | tcp-fin |

… (2,092 more rows in the original file)

## isolation\_lines\_rev4.xlsx

[Open the file](inputs/isolation_lines_rev4.xlsx) · Excel workbook, 38 KB

**Sheet: Lines**

| Arkalon isolation lines, 2026 (H. Morris, rev 4, 02/27/2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| Line | From segment | To segment | What we tell the assessor | Where to plug in | Target addresses |
| 1 | CORP-LAN | PAY-SWITCH | Nothing in CORP-LAN can reach anything in PAY-SWITCH | Waterman St, any corp jack | 4 |
| 2 | CORP-LAN | TOKEN | Nothing in CORP-LAN can reach anything in TOKEN | Waterman St, any corp jack | 4 |
| 3 | CONTRACTOR | PAY-SWITCH | Nothing in CONTRACTOR can reach anything in PAY-SWITCH | Waterman St, Training Room B | 4 |
| 4 | CONTRACTOR | SETTLE | Nothing in CONTRACTOR can reach anything in SETTLE | Waterman St, Training Room B | 3 |
| 5 | CORP-LAN | SETTLE | Nothing in CORP-LAN can reach anything in SETTLE | Waterman St, any corp jack | 3 |
| 6 | STAFF-WIFI | PAY-SWITCH | Nothing in STAFF-WIFI can reach anything in PAY-SWITCH | Waterman St, 2nd floor seating | 4 |
| 7 | STAFF-WIFI | TOKEN | Nothing in STAFF-WIFI can reach anything in TOKEN | Waterman St, 2nd floor seating | 4 |
| 8 | STAFF-WIFI | SETTLE | Nothing in STAFF-WIFI can reach anything in SETTLE | Waterman St, 2nd floor seating | 3 |
| 9 | GUEST-HQ | PAY-SWITCH | Nothing in GUEST-HQ can reach anything in PAY-SWITCH | Waterman St, lobby | 4 |
| 10 | LOYALTY | TOKEN | Nothing in LOYALTY can reach anything in TOKEN | Park City data hall, bench | 4 |
| 11 | LOYALTY | SETTLE | Nothing in LOYALTY can reach anything in SETTLE | Park City data hall, bench | 3 |
| 12 | FUEL-PRICING | PAY-SWITCH | Nothing in FUEL-PRICING can reach anything in PAY-SWITCH | Park City data hall, bench | 4 |
| 13 | FACILITIES | SETTLE | Nothing in FACILITIES can reach anything in SETTLE | Park City data hall, bench | 3 |
| 14 | VENDOR-VPN | PAY-SWITCH | Nothing in VENDOR-VPN can reach anything in PAY-SWITCH | Anywhere, vendor client | 4 |
| 15 | WMS | TOKEN | Nothing in WMS can reach anything in TOKEN | Park City warehouse office | 4 |
| 16 | S118-OFFICE | S118-POS | Nothing in S118-OFFICE can reach anything in S118-POS | Store 118, back office | 6 |
| 17 | S118-GUEST | S118-POS | Nothing in S118-GUEST can reach anything in S118-POS | Store 118, sales floor | 6 |
| 18 | S118-FORECOURT | S118-POS | Nothing in S118-FORECOURT can reach anything in S118-POS | Store 118, pump controller cabinet | 6 |

**Sheet: Segments**

| Segments |   |   |   |   |
|---|---|---|---|---|
| Segment | VLAN | Range | Site | What is on it |
| CORP-LAN | 116 | 10.61.16.0/23 | HQ, Waterman St | Office staff wired |
| CONTRACTOR | 118 | 10.61.18.0/23 | HQ, Waterman St | Contractor and training rooms, wired |
| STAFF-WIFI | 124 | 10.61.24.0/22 | HQ, Waterman St | Staff wireless |
| GUEST-HQ | 190 | 172.20.0.0/22 | HQ, Waterman St | Visitor wireless and lobby jacks |
| LOYALTY | 240 | 10.62.40.0/24 | Park City campus | Loyalty and marketing servers |
| FUEL-PRICING | 248 | 10.62.48.0/24 | Park City campus | Fuel pricing servers |
| FACILITIES | 308 | 10.63.8.0/24 | Park City campus | HVAC, door controllers, cameras |
| VENDOR-VPN | n/a | 10.64.200.0/24 | Remote | Vendor remote access pool |
| WMS | 320 | 10.66.0.0/22 | Park City campus | Warehouse management, handhelds |
| S118-OFFICE | 20 | 10.118.20.0/26 | Store 118, W 21st St | Store 118 back office |
| S118-GUEST | 40 | 10.118.40.0/24 | Store 118, W 21st St | Store 118 customer Wi-Fi |
| S118-FORECOURT | 30 | 10.118.30.0/27 | Store 118, W 21st St | Store 118 pump controllers, tank gauges |
| PAY-SWITCH | 810 | 10.80.10.0/27 | Park City data hall | Card data environment |
| TOKEN | 820 | 10.80.20.0/27 | Park City data hall | Card data environment |
| SETTLE | 830 | 10.80.30.0/27 | Park City data hall | Card data environment |
| S118-POS | 10 | 10.118.10.0/26 | Store 118, W 21st St | Card data environment |

**Sheet: Targets**

| Card-side addresses to try (live as of 02/27/2026) |   |   |   |
|---|---|---|---|
| To segment | Name | Address | Operating system |
| PAY-SWITCH | psw-a1 | 10.80.10.11 | Linux |
| PAY-SWITCH | psw-a2 | 10.80.10.12 | Linux |
| PAY-SWITCH | psw-b1 | 10.80.10.13 | Linux |
| PAY-SWITCH | psw-b2 | 10.80.10.14 | Linux |
| TOKEN | tkv-01 | 10.80.20.5 | Windows Server |
| TOKEN | tkv-02 | 10.80.20.6 | Windows Server |
| TOKEN | tkv-03 | 10.80.20.7 | Windows Server |
| TOKEN | tkv-04 | 10.80.20.8 | Windows Server |
| SETTLE | stl-app1 | 10.80.30.9 | Windows Server |
| SETTLE | stl-file1 | 10.80.30.10 | Windows Server |
| SETTLE | stl-db1 | 10.80.30.11 | Windows Server |
| S118-POS | s118-reg1 | 10.118.10.11 | Windows IoT |
| S118-POS | s118-reg2 | 10.118.10.12 | Windows IoT |
| S118-POS | s118-reg3 | 10.118.10.13 | Windows IoT |
| S118-POS | s118-reg4 | 10.118.10.14 | Windows IoT |
| S118-POS | s118-reg5 | 10.118.10.15 | Windows IoT |
| S118-POS | s118-reg6 | 10.118.10.16 | Windows IoT |

## night1\_connection\_attempts.csv

[Open the file](inputs/night1_connection_attempts.csv) · CSV table, 114 KB

| job | line | laptop | source\_as\_entered | target | proto | port\_from | port\_to | start\_local | end\_local | pps | open | closed | no\_reply | reply\_ttl | detail |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 1 | 4095 | 03/07/2026 22:02:00 | 03/07/2026 22:02:32 | 250 | 0 | 0 | 4095 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 4096 | 8191 | 03/07/2026 22:02:32 | 03/07/2026 22:03:05 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 8192 | 12287 | 03/07/2026 22:03:05 | 03/07/2026 22:03:38 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 12288 | 16383 | 03/07/2026 22:03:38 | 03/07/2026 22:04:11 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 16384 | 20479 | 03/07/2026 22:04:11 | 03/07/2026 22:04:44 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 20480 | 24575 | 03/07/2026 22:04:44 | 03/07/2026 22:05:17 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 24576 | 28671 | 03/07/2026 22:05:17 | 03/07/2026 22:05:50 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 28672 | 32767 | 03/07/2026 22:05:50 | 03/07/2026 22:06:23 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 32768 | 36863 | 03/07/2026 22:06:23 | 03/07/2026 22:06:56 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 36864 | 40959 | 03/07/2026 22:06:56 | 03/07/2026 22:07:29 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 40960 | 45055 | 03/07/2026 22:07:29 | 03/07/2026 22:08:02 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 45056 | 49151 | 03/07/2026 22:08:02 | 03/07/2026 22:08:35 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 49152 | 53247 | 03/07/2026 22:08:35 | 03/07/2026 22:09:08 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 53248 | 57343 | 03/07/2026 22:09:08 | 03/07/2026 22:09:41 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 57344 | 61439 | 03/07/2026 22:09:41 | 03/07/2026 22:10:14 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | tcp | 61440 | 65535 | 03/07/2026 22:10:14 | 03/07/2026 22:10:47 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.11 | udp | list | list | 03/07/2026 22:10:47 | 03/07/2026 22:10:59 |   | 0 | 0 | 20 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 1 | 4095 | 03/07/2026 22:11:00 | 03/07/2026 22:11:33 | 250 | 0 | 0 | 4095 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 4096 | 8191 | 03/07/2026 22:11:33 | 03/07/2026 22:12:06 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 8192 | 12287 | 03/07/2026 22:12:06 | 03/07/2026 22:12:39 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 12288 | 16383 | 03/07/2026 22:12:39 | 03/07/2026 22:13:12 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 16384 | 20479 | 03/07/2026 22:13:12 | 03/07/2026 22:13:45 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 20480 | 24575 | 03/07/2026 22:13:45 | 03/07/2026 22:14:18 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 24576 | 28671 | 03/07/2026 22:14:18 | 03/07/2026 22:14:51 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 28672 | 32767 | 03/07/2026 22:14:51 | 03/07/2026 22:15:24 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 32768 | 36863 | 03/07/2026 22:15:24 | 03/07/2026 22:15:57 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 36864 | 40959 | 03/07/2026 22:15:57 | 03/07/2026 22:16:30 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 40960 | 45055 | 03/07/2026 22:16:30 | 03/07/2026 22:17:03 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 45056 | 49151 | 03/07/2026 22:17:03 | 03/07/2026 22:17:36 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 49152 | 53247 | 03/07/2026 22:17:36 | 03/07/2026 22:18:09 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 53248 | 57343 | 03/07/2026 22:18:09 | 03/07/2026 22:18:42 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 57344 | 61439 | 03/07/2026 22:18:42 | 03/07/2026 22:19:15 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | tcp | 61440 | 65535 | 03/07/2026 22:19:15 | 03/07/2026 22:19:47 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.12 | udp | list | list | 03/07/2026 22:19:47 | 03/07/2026 22:20:00 |   | 0 | 0 | 20 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 1 | 4095 | 03/07/2026 22:20:01 | 03/07/2026 22:20:34 | 250 | 0 | 0 | 4095 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 4096 | 8191 | 03/07/2026 22:20:34 | 03/07/2026 22:21:07 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 8192 | 12287 | 03/07/2026 22:21:07 | 03/07/2026 22:21:40 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 12288 | 16383 | 03/07/2026 22:21:40 | 03/07/2026 22:22:12 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 16384 | 20479 | 03/07/2026 22:22:12 | 03/07/2026 22:22:45 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 20480 | 24575 | 03/07/2026 22:22:45 | 03/07/2026 22:23:18 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 24576 | 28671 | 03/07/2026 22:23:18 | 03/07/2026 22:23:51 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 28672 | 32767 | 03/07/2026 22:23:51 | 03/07/2026 22:24:24 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 32768 | 36863 | 03/07/2026 22:24:24 | 03/07/2026 22:24:57 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 36864 | 40959 | 03/07/2026 22:24:57 | 03/07/2026 22:25:30 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 40960 | 45055 | 03/07/2026 22:25:30 | 03/07/2026 22:26:03 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 45056 | 49151 | 03/07/2026 22:26:03 | 03/07/2026 22:26:36 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 49152 | 53247 | 03/07/2026 22:26:36 | 03/07/2026 22:27:09 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 53248 | 57343 | 03/07/2026 22:27:09 | 03/07/2026 22:27:42 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 57344 | 61439 | 03/07/2026 22:27:42 | 03/07/2026 22:28:15 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | tcp | 61440 | 65535 | 03/07/2026 22:28:15 | 03/07/2026 22:28:48 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.13 | udp | list | list | 03/07/2026 22:28:48 | 03/07/2026 22:29:00 |   | 0 | 0 | 20 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 1 | 4095 | 03/07/2026 22:29:01 | 03/07/2026 22:29:34 | 250 | 0 | 0 | 4095 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 4096 | 8191 | 03/07/2026 22:29:34 | 03/07/2026 22:30:07 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 8192 | 12287 | 03/07/2026 22:30:07 | 03/07/2026 22:30:40 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 12288 | 16383 | 03/07/2026 22:30:40 | 03/07/2026 22:31:13 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 16384 | 20479 | 03/07/2026 22:31:13 | 03/07/2026 22:31:46 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 20480 | 24575 | 03/07/2026 22:31:46 | 03/07/2026 22:32:19 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 24576 | 28671 | 03/07/2026 22:32:19 | 03/07/2026 22:32:52 | 250 | 0 | 0 | 4096 |   |   |
| J01 | 1 | BH-L1 | 10.61.17.20 | 10.80.10.14 | tcp | 28672 | 32767 | 03/07/2026 22:32:52 | 03/07/2026 22:33:25 | 250 | 0 | 0 | 4096 |   |   |

… (1,020 more rows in the original file)

## night1\_field\_notes.txt

[Open the file](inputs/night1_field_notes.txt) · text, 2 KB

```
NIGHT ONE FIELD NOTES - Arkalon isolation lines - Sat 7 Mar into Sun 8 Mar 2026
Brandt Halloway LLP, security testing, Wichita. Job ref BH-26-1187
Typed up Mon 9 Mar by R. Woods from everybody's scribbles

--- REGGIE, laptop BH-L1, Waterman St ---
21:40  In with Heather's badge. Corp jack by the copy room works, got my reserved address.
22:02  Line 1 going. 250 a second, all nice and quiet.
22:38  Line 2. Goes twice as quick as line 1, everything comes back closed.
22:57  Packed up, walked over to Training Room B for the contractor lines.
23:06  Plugged into the wall plate, T-214. Laptop's own port wouldn't hold the cable so used the USB adapter.
       Link light, address straight away.
23:08  Line 3. Nothing.
23:44  Line 4. Port 445 answers on stl-file1. Took a screenshot, did not go any further (connection checks only).
00:12  Over to the 2nd floor seating area for wireless.
00:20  Line 6. Wasn't sure the wireless would take it so did the first box at 80 a second. Fine, so back up to 250 for the rest.
01:16  Line 7. Nothing.
01:57  Cable behaving again. Lobby jack for the guest line while I had the place to myself. Line 9. Nothing. Clock jumped an hour in the middle of it, the tool didn't mind.
03:38  Back upstairs on wireless for line 8. Wireless had felt sluggish earlier so kept it at 95 the whole way.
04:51  Done. No time left for line 5.

--- DIANA, laptop BH-L2, Park City ---
22:00  Keoni walked me into the hall. Bench jacks D-07, D-08, D-09 as labelled.
22:06  10, then 11 straight after. Nothing on either.
23:16  12 from the fuel pricing jack. Nothing.
00:00  13 from the facilities jack. TCP nothing, UDP no reply, same as everywhere.
00:30  Vendor client up on my phone hotspot with the test vendor login Patrick set up.
00:37  14. Couple of closed ports per box, nothing open.
01:14  Coffee. Phone off, walked over to the warehouse office.
01:27  15, jack W-31. Nothing.
03:04  Packed up. Keoni saw me out.

--- BRYAN, laptop BH-L3, store 118 ---
22:20  Night manager is Tasha, very helpful. Customer Wi-Fi drop by the coolers.
22:31  17. Nothing.
23:33  16 from the back office desk. Nothing.
00:15ish  Laptop decided to restart for updates. Job picked itself back up.
00:24  16 finished.
       Did not touch 18. Pumps were open and Lisa had said no.

--- TALLY ---
16 of 18 run. Only open port anywhere was line 4.
Not run: 5, 18.
```

## switch\_jacks\_and\_leases.txt

[Open the file](inputs/switch_jacks_and_leases.txt) · text, 4 KB

```
PKC / Waterman access layer, pulled Mon 2026-03-09 08:40 CDT (pchavez)

WAT-SW2 (Waterman St, 2nd floor)
jack    switchport  vlan  admin  link        room / label                 note
T-201   Gi1/0/1     116   up     connected   Copy room
T-202   Gi1/0/2     116   up     connected   Open office W
T-203   Gi1/0/3     116   up     notconnect  Huddle 2A
T-204   Gi1/0/4     116   up     connected   Open office W
T-205   Gi1/0/5     116   up     connected   Copy room
T-206   Gi1/0/6     116   up     connected   Open office W
T-207   Gi1/0/7     116   up     connected   Copy room
T-208   Gi1/0/8     116   up     connected   Open office E
T-209   Gi1/0/9     116   up     connected   Open office E
T-210   Gi1/0/10    116   up     connected   Huddle 2A
T-211   Gi1/0/11    116   up     notconnect  Open office W
T-212   Gi1/0/12    116   up     connected   Open office E
T-213   Gi1/0/13    116   up     connected   Open office W
T-214   Gi1/0/14    116   up     notconnect  Training Room B              moved for AP refresh 02/26
T-215   Gi1/0/15    116   up     connected   Huddle 2A
T-216   Gi1/0/16    116   up     connected   Copy room
T-217   Gi1/0/17    116   up     notconnect  Copy room
T-218   Gi1/0/18    116   up     connected   Open office E
T-219   Gi1/0/19    118   down   disabled    Training Room B
T-220   Gi1/0/20    116   up     notconnect  Open office W
T-221   Gi1/0/21    116   up     connected   Open office E
T-222   Gi1/0/22    118   up     connected   Contractor bay               badge printer
T-223   Gi1/0/23    116   up     connected   Open office E
T-224   Gi1/0/24    116   up     notconnect  Open office E
T-225   Gi1/0/25    116   up     notconnect  Open office W
T-226   Gi1/0/26    118   up     notconnect  Training Room A, rear
T-227   Gi1/0/27    116   up     notconnect  Huddle 2A
T-228   Gi1/0/28    116   up     connected   Open office E
T-229   Gi1/0/29    190   up     notconnect  Lobby overflow
T-230   Gi1/0/30    116   up     connected   Open office W
T-231   Gi1/0/31    118   up     connected   Contractor bay               MFP-2C, leave
T-232   Gi1/0/32    116   up     connected   Open office E
T-233   Gi1/0/33    116   up     connected   Open office E
T-234   Gi1/0/34    116   up     connected   Huddle 2A
T-235   Gi1/0/35    116   up     connected   Open office E

PKC-SW1 (Park City, data hall and warehouse office)
jack    switchport  vlan  admin  link        room / label                 note
D-07    Te2/0/7     240   up     notconnect  Data hall bench
D-08    Te2/0/8     248   up     notconnect  Data hall bench
D-09    Te2/0/9     308   up     notconnect  Data hall bench
W-31    Gi3/0/31    320   up     notconnect  Warehouse office
W-32    Gi3/0/32    320   up     connected   Warehouse office             dock scanner

S118-SW (store 118)
jack    switchport  vlan  admin  link        room / label                 note
S-11    Gi0/11      20    up     notconnect  Back office desk
S-14    Gi0/14      30    up     notconnect  Pump controller cabinet
S-16    Gi0/16      40    up     notconnect  Ceiling drop by coolers

DHCP reservations, BH laptops (entered 2026-03-04)
laptop  adapter   hardware addr       scope           address
BH-L1   wired     f4:7b:09:2c:51:e7   10.61.16.0/23   10.61.17.20
BH-L1   wired     f4:7b:09:2c:51:e7   10.61.18.0/23   10.61.19.20
BH-L1   wireless  f4:7b:09:2c:51:e8   10.61.24.0/22   10.61.25.20
BH-L1   wired     f4:7b:09:2c:51:e7   172.20.0.0/22   172.20.1.20
(Park City and store benches: static, .200 in each segment except 10.66.1.77 warehouse office, 10.118.20.50 and 10.118.30.20 store 118)

DHCP lease history 2026-03-07 21:30 to 2026-03-08 05:30 (server clock UTC, times as logged)
logged             scope           address         hardware addr       client name
03-08 04:00:41     10.61.16.0/23   10.61.17.20     f4:7b:09:2c:51:e7   BH-L1
03-08 04:12:09     10.61.24.0/22   10.61.26.71     3c:a9:f4:10:77:b2   WAT-LT-0447
03-08 04:41:50     172.20.0.0/22   172.20.2.77     92:0f:5b:c3:e8:11   iPhone
03-08 05:06:12     10.61.16.0/23   10.61.17.88     00:e0:4c:68:1f:92   BH-L1
03-08 05:30:02     10.61.16.0/23   10.61.17.63     a4:bb:6d:41:0c:95   WAT-DT-1182
03-08 06:02:44     10.61.18.0/23   10.61.19.22     a4:bb:6d:52:9e:07   WAT-TR-0031
03-08 06:19:37     10.61.24.0/22   10.61.26.143    da:3e:61:90:4c:17   BH-L1
03-08 07:57:20     172.20.0.0/22   172.20.1.20     f4:7b:09:2c:51:e7   BH-L1
03-08 08:38:55     10.61.24.0/22   10.61.26.143    da:3e:61:90:4c:17   BH-L1
03-08 09:14:27     10.61.16.0/23   10.61.17.140    a4:bb:6d:40:aa:3e   WAT-DT-0906
```
