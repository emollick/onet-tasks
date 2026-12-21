# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## NET-DOC-044\_DMZ\_monitoring\_layout.pdf

[Open the file](inputs/NET-DOC-044_DMZ_monitoring_layout.pdf) · PDF, 4 KB

```
Beargrass Electronic Lien & Title, Inc.   NET-DOC-044 rev 5   2026-06-18
Page 1
DMZ monitoring layout
Owner: Hannah Papadakis, Security Monitoring. Covers the LienLink DMZ, 10.20.4.0/24, Louisville data center.
Internet
fw-edge1
core-sw1
Gi1/0/14
dmz-sw1
lb-01
10.20.4.5 / .10
app-21, app-22
titles, search
app-23
documents
sensor-dmz
Zeek, 6 workers
tap A (SPAN)
tap B (app VLAN)
Where things sit
Gi1/0/14 on core-sw1 is the only uplink to the DMZ switch. Everything in or out of the DMZ crosses it, and the SPAN
that feeds tap A copies both directions of that port. Address translation happens on fw-edge1, so tap A shows DMZ
servers by their 10.20.4.x addresses. lb-01 ends TLS on 10.20.4.5 and opens its own pooled connections to the app
servers from 10.20.4.10, port 8080. It adds X-Forwarded-For with the caller address. Database traffic uses a separate
port and is not monitored here.
What each export holds
File
Source
Clock
Scope
conn
Tap A, Zeek
UTC epoch
All TCP crossing Gi1/0/14, both directions
ssl_outbound
Tap A, Zeek
UTC epoch
TLS sessions opened by DMZ servers. Inbound TLS is
not exported.
http_appvlan
Tap B, Zeek
UTC epoch
Clear HTTP from lb-01 to the app servers. lb-01 health
probes are filtered out.
core-sw1 ifTable
NMS, SNMP v2c, every 5 min
Eastern
IF-MIB ifTable counters for Gi1/0/14
tapB pcap
Sensor rolling buffer
UTC epoch
One app server, full packets, last 40 min kept unless
saved
Local settings
Both taps feed one sensor host. Each connection is pinned to one of six Zeek workers by a hash of its addresses and
ports. The http log carries one added field, x_client_id, read from the request header. Columns we never use are
dropped at export. Outside addresses are replaced, prefix for prefix, with reserved ranges before any log leaves the
sensor. The same mapping is applied to every file, and prefix_owners.csv is keyed to the mapped addresses.
Export bundles are cut by Eastern calendar day, midnight to midnight, from the rotated logs.
```

## change\_calendar\_2026-08.xlsx

[Open the file](inputs/change_calendar_2026-08.xlsx) · Excel workbook, 6 KB

**Sheet: Aug 2026**

| Change calendar, August 2026. All times Eastern. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Ticket | Start | End | System | Summary | Owner | Status | Notes |
| OPS-017 | Nightly 02:00 | until done | app-21 | DR replication to Meridian Object Storage | J. Vega | Standing | Incremental Monday to Saturday, full copy on Sunday. |
| CHG-2277 | 2026-08-03 06:00 | 2026-08-03 06:30 | Office Wi-Fi | Replace controller certificate | J. Vega | Closed |   |
| CHG-2279 | 2026-08-04 21:00 | 2026-08-04 22:00 | db-02 | Index rebuild, title\_events | T. Lane | Closed | No API restart. |
| CHG-2280 | 2026-08-05 12:00 | 2026-08-05 12:20 | HR portal | Vendor patch | J. Vega | Closed |   |
| CHG-2283 | 2026-08-06 06:00 | 2026-08-06 06:15 | DNS | Lower TTL on lienlink record to 300 | J. Vega | Closed |   |
| CHG-2284 | 2026-08-07 05:30 | 2026-08-07 06:10 | app-21, app-22 | JVM patch, rolling | T. Lane | Closed | app-23 not in scope. |
| CHG-2286 | 2026-08-09 07:00 | 2026-08-09 09:00 | Print servers | Retire prn-03 | J. Vega | Closed |   |
| CHG-2288 | 2026-08-11 06:00 | 2026-08-11 06:20 | Mail relay | Rotate DKIM key | J. Vega | Closed |   |
| CHG-2291 | 2026-08-12 06:00 | 2026-08-12 06:10 | lb-01 | LienLink VIP: client idle timeout 60 s to 15 s | T. Lane | Closed | To free idle sessions. No restart needed. |
| CHG-2292 | 2026-08-12 19:00 | 2026-08-12 20:00 | Finance share | Extend volume | J. Vega | Closed |   |
| SEC-118 | 2026-08-13 21:00 | 2026-08-14 01:00 | LienLink API | External security test by Ironweed Assurance | E. Carter | Closed | Sources 198.51.100.20 and 198.51.100.21 only. Credential CL-9001. Hard stop 01:00. No customer data to be taken. |
| CHG-2295 | 2026-08-14 12:00 | 2026-08-14 12:30 | Badge system | Firmware | J. Vega | Closed |   |
| CHG-2297 | 2026-08-15 07:00 | 2026-08-15 08:30 | Backup host | Replace failed disk, shelf 2 | J. Vega | Closed |   |
| CHG-2299 | 2026-08-19 06:00 | 2026-08-19 06:30 | lb-01 | Renew wildcard certificate | T. Lane | Approved |   |
| CHG-2301 | 2026-08-22 22:00 | 2026-08-23 02:00 | core-sw1, core-sw2 | Switch software upgrade | J. Vega | Approved | Expect brief loss of link. |
| CHG-2304 | 2026-09-30 06:00 | 2026-09-30 08:00 | LienLink API | Retire v1 routes | T. Lane | Draft | Depends on dealer plug-in 4.0. |

## conn.20260803-20260816.log.gz

[Open the file](inputs/conn.20260803-20260816.log.gz) · GZ file, 1.4 MB

GZ file (1,452 KB).

## core-sw1\_Gi1-0-14\_ifTable\_5min.csv

[Open the file](inputs/core-sw1_Gi1-0-14_ifTable_5min.csv) · CSV table, 458 KB

| polled\_at\_local | device | ifIndex | ifName | ifAlias | ifSpeed | ifInOctets | ifInUcastPkts | ifOutOctets | ifOutUcastPkts | ifInErrors | ifOutErrors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-08-03 00:00:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2884584405 | 911851641 | 1624353952 | 604138213 | 0 | 0 |
| 2026-08-03 00:05:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2884724417 | 911851918 | 1624409533 | 604138463 | 0 | 0 |
| 2026-08-03 00:10:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2884840011 | 911852149 | 1624450912 | 604138668 | 0 | 0 |
| 2026-08-03 00:15:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2884963027 | 911852414 | 1624495379 | 604138886 | 0 | 0 |
| 2026-08-03 00:20:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2885084858 | 911852664 | 1624537238 | 604139119 | 0 | 0 |
| 2026-08-03 00:25:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2885211758 | 911852934 | 1624588745 | 604139356 | 0 | 0 |
| 2026-08-03 00:30:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887216545 | 911854434 | 1624681906 | 604140192 | 0 | 0 |
| 2026-08-03 00:35:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887325706 | 911854679 | 1624724921 | 604140386 | 0 | 0 |
| 2026-08-03 00:40:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887474089 | 911854940 | 1624775589 | 604140627 | 0 | 0 |
| 2026-08-03 00:45:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887588810 | 911855184 | 1624817695 | 604140853 | 0 | 0 |
| 2026-08-03 00:50:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887712572 | 911855459 | 1624874585 | 604141099 | 0 | 0 |
| 2026-08-03 00:55:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2887872359 | 911855751 | 1624930669 | 604141354 | 0 | 0 |
| 2026-08-03 01:00:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2888391701 | 911856257 | 1624993252 | 604141707 | 0 | 0 |
| 2026-08-03 01:05:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2890087704 | 911857563 | 1625094047 | 604142459 | 0 | 0 |
| 2026-08-03 01:10:04 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2890199786 | 911857804 | 1625135497 | 604142675 | 0 | 0 |
| 2026-08-03 01:15:10 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892329451 | 911859384 | 1625231625 | 604143567 | 0 | 0 |
| 2026-08-03 01:20:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892443627 | 911859632 | 1625275927 | 604143788 | 0 | 0 |
| 2026-08-03 01:25:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892558782 | 911859885 | 1625324250 | 604144014 | 0 | 0 |
| 2026-08-03 01:30:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892717690 | 911860165 | 1625384474 | 604144249 | 0 | 0 |
| 2026-08-03 01:35:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892840199 | 911860420 | 1625436904 | 604144463 | 0 | 0 |
| 2026-08-03 01:40:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2892956741 | 911860673 | 1625479539 | 604144672 | 0 | 0 |
| 2026-08-03 01:45:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2893079099 | 911860911 | 1625530299 | 604144903 | 0 | 0 |
| 2026-08-03 01:50:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2893200054 | 911861155 | 1625574274 | 604145123 | 0 | 0 |
| 2026-08-03 01:55:04 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2893314177 | 911861398 | 1625615462 | 604145323 | 0 | 0 |
| 2026-08-03 02:00:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 2896597217 | 911863708 | 1625708732 | 604146211 | 0 | 0 |
| 2026-08-03 02:05:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 324470329 | 921486974 | 1850377074 | 607354188 | 0 | 0 |
| 2026-08-03 02:10:10 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1510612532 | 927927298 | 2000750976 | 609501155 | 0 | 0 |
| 2026-08-03 02:15:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1510727972 | 927927537 | 2000794278 | 609501379 | 0 | 0 |
| 2026-08-03 02:20:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1510842683 | 927927798 | 2000853115 | 609501613 | 0 | 0 |
| 2026-08-03 02:25:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1510956299 | 927928043 | 2000898027 | 609501823 | 0 | 0 |
| 2026-08-03 02:30:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511071252 | 927928270 | 2000940456 | 609502052 | 0 | 0 |
| 2026-08-03 02:35:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511182735 | 927928521 | 2000992417 | 609502272 | 0 | 0 |
| 2026-08-03 02:40:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511293219 | 927928760 | 2001036958 | 609502487 | 0 | 0 |
| 2026-08-03 02:45:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511410788 | 927928999 | 2001096786 | 609502716 | 0 | 0 |
| 2026-08-03 02:50:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511526839 | 927929233 | 2001138001 | 609502935 | 0 | 0 |
| 2026-08-03 02:55:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511636276 | 927929483 | 2001178213 | 609503160 | 0 | 0 |
| 2026-08-03 03:00:10 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511750960 | 927929740 | 2001223980 | 609503386 | 0 | 0 |
| 2026-08-03 03:05:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1511882457 | 927929987 | 2001270381 | 609503606 | 0 | 0 |
| 2026-08-03 03:10:04 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512017762 | 927930243 | 2001323273 | 609503841 | 0 | 0 |
| 2026-08-03 03:15:10 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512130503 | 927930497 | 2001364551 | 609504063 | 0 | 0 |
| 2026-08-03 03:20:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512244914 | 927930737 | 2001404353 | 609504256 | 0 | 0 |
| 2026-08-03 03:25:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512356831 | 927930964 | 2001448034 | 609504463 | 0 | 0 |
| 2026-08-03 03:30:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512468841 | 927931210 | 2001489260 | 609504676 | 0 | 0 |
| 2026-08-03 03:35:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512592352 | 927931444 | 2001535988 | 609504882 | 0 | 0 |
| 2026-08-03 03:40:03 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512742593 | 927931711 | 2001589937 | 609505128 | 0 | 0 |
| 2026-08-03 03:45:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512851031 | 927931962 | 2001632357 | 609505350 | 0 | 0 |
| 2026-08-03 03:50:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1512971930 | 927932217 | 2001679461 | 609505580 | 0 | 0 |
| 2026-08-03 03:55:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513082370 | 927932452 | 2001720377 | 609505789 | 0 | 0 |
| 2026-08-03 04:00:04 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513207260 | 927932713 | 2001768598 | 609505999 | 0 | 0 |
| 2026-08-03 04:05:08 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513323928 | 927932939 | 2001814954 | 609506211 | 0 | 0 |
| 2026-08-03 04:10:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513434775 | 927933186 | 2001858801 | 609506408 | 0 | 0 |
| 2026-08-03 04:15:09 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513551712 | 927933442 | 2001899402 | 609506610 | 0 | 0 |
| 2026-08-03 04:20:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513663581 | 927933687 | 2001941125 | 609506807 | 0 | 0 |
| 2026-08-03 04:25:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513814562 | 927933966 | 2001984172 | 609507017 | 0 | 0 |
| 2026-08-03 04:30:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1513926177 | 927934216 | 2002030457 | 609507245 | 0 | 0 |
| 2026-08-03 04:35:02 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1514038024 | 927934458 | 2002075948 | 609507451 | 0 | 0 |
| 2026-08-03 04:40:05 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1514933419 | 927935233 | 2002141573 | 609507943 | 0 | 0 |
| 2026-08-03 04:45:07 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1515046901 | 927935475 | 2002184263 | 609508155 | 0 | 0 |
| 2026-08-03 04:50:06 | core-sw1 | 10114 | Gi1/0/14 | DMZ-WEB uplink | 1000000000 | 1515170208 | 927935740 | 2002234652 | 609508381 | 0 | 0 |

… (3,971 more rows in the original file)

## fw-edge1\_DMZ-OUT\_rules.txt

[Open the file](inputs/fw-edge1_DMZ-OUT_rules.txt) · text, 2 KB

```
! fw-edge1  running-config extract: DMZ-OUT and referenced objects
! pulled by jvega 2026-08-17 08:51 EDT
object-group network DMZ-APP
 network-object host 10.20.4.21
 network-object host 10.20.4.22
 network-object host 10.20.4.23
object-group network STATE-GW
 description state title and lien gateways
 network-object host 192.0.2.14
 network-object host 192.0.2.15
 network-object host 192.0.2.33
 network-object host 192.0.2.52
 network-object host 192.0.2.71
 network-object host 192.0.2.90
object-group network DR-STORE
 description Meridian Object Storage, DR copy
 network-object 203.0.113.64 255.255.255.192
object-group network MONITORING
 description Gannet Observability collectors
 network-object 198.51.100.128 255.255.255.224
object-group network CERT-STATUS
 network-object host 192.0.2.140
object-group network MAIL-RELAY
 network-object host 198.51.100.201
!
access-list DMZ-OUT line 1 extended permit tcp object-group DMZ-APP object-group STATE-GW eq 443 (hitcnt=48211)
access-list DMZ-OUT line 2 extended permit tcp host 10.20.4.21 object-group DR-STORE eq 443 (hitcnt=9120)
access-list DMZ-OUT line 3 extended permit tcp object-group DMZ-APP object-group MONITORING eq 443 (hitcnt=402)
access-list DMZ-OUT line 4 extended permit tcp object-group DMZ-APP object-group CERT-STATUS eq 80 (hitcnt=11876)
access-list DMZ-OUT line 5 extended permit tcp host 10.20.4.22 object-group MAIL-RELAY eq 587 (hitcnt=7315)
access-list DMZ-OUT line 6 remark CHG-2254 image viewer trial, remove by 31-Jul
access-list DMZ-OUT line 7 extended permit tcp host 10.20.4.23 any eq 443 (hitcnt=6)
access-list DMZ-OUT line 8 extended deny ip any any log (hitcnt=0)
```

## http\_appvlan.20260803-20260816.log.gz

[Open the file](inputs/http_appvlan.20260803-20260816.log.gz) · GZ file, 1.7 MB

GZ file (1,717 KB).

## lienlink\_routes.yaml

[Open the file](inputs/lienlink_routes.yaml) · YAML, 1 KB

```
# LienLink API route summary, production
# maintained by T. Lane, platform     rev 2026-07-22
host: lienlink.beargrasselt.com
auth: client key in X-Client-Id plus signed token (token is stripped at lb-01)
pools:
  titles: [app-21, app-22]
  documents: [app-23]
v2:
  used_by: lenders
  record_check: lienholder of record must match client
  routes:
    - GET  /v2/titles/search?vin8=
    - GET  /v2/titles/{titleNo}
    - GET  /v2/documents/{docId}
    - POST /v2/liens/release
v1:
  used_by: dealer networks, until CHG-2304
  record_check: none, client key only
  routes:
    - GET  /v1/titles/search?vin8=
    - GET  /v1/titles/{titleNo}?view=full
    - GET  /v1/documents/{docId}
    - GET  /v1/export/batch/{yyyy-mm-dd}      # back office only, nightly lien file
dealer_flow: scan VIN, search, open title, open document if needed
titleNo: 8 digits, one sequence across all states and lenders
```

## partner\_register\_2026-07-31.xlsx

[Open the file](inputs/partner_register_2026-07-31.xlsx) · Excel workbook, 9 KB

**Sheet: LienLink partners**

| LienLink API partner register |   |   | Owner: L. Alvarado, Partner Integrations |   |   | Last reviewed 2026-07-31 |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Client ID | Partner | Type | API version | Client software | Registered source addresses | Avg requests per weekday, July 2026 | Rate limit (req/min) | Permitted use | Key issued | Remarks |
| CL-0103 | Cardinal Valley Employees CU | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.0.178, 198.19.0.202, 198.19.1.10 | 226 | 300 | Own liens only | 2024-06-07 |   |
| CL-0128 | Salt River Community Credit Union | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.1.163 | 212 | 300 | Own liens only | 2022-10-24 | Portfolio audit pull: every title in their book, ascending title number, second Monday of each month, starts after 01:00 Eastern. |
| CL-0139 | Pennyrile Savings Bank | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.10.155 | 135 | 300 | Own liens only | 2022-05-09 |   |
| CL-0151 | Harrods Run Auto Finance | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.10.38, 198.19.11.136 | 199 | 300 | Own liens only | 2025-03-27 |   |
| CL-0166 | First Trust of Nelson County | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.11.181 | 156 | 300 | Own liens only | 2025-11-01 |   |
| CL-0174 | Green River Farm Credit | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.12.12, 198.19.12.125 | 164 | 300 | Own liens only | 2022-09-14 | Two offices. |
| CL-0188 | Ohio Falls Teachers CU | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.12.129, 198.19.12.214 | 157 | 300 | Own liens only | 2022-08-27 |   |
| CL-0197 | Knobs Regional Bank | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.12.71 | 225 | 300 | Own liens only | 2022-01-22 |   |
| CL-0205 | Rolling Fork Acceptance Corp. | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.13.135 | 199 | 300 | Own liens only | 2024-12-10 |   |
| CL-0219 | Limestone Branch Bank of Corydon | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.13.139, 198.19.13.62 | 106 | 300 | Own liens only | 2022-01-21 |   |
| CL-0231 | Jackson Purchase Lending | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.14.159, 198.19.14.168 | 203 | 300 | Own liens only | 2022-06-13 | Asked for higher rate limit 14 July. Declined. |
| CL-0246 | Clark Landing Credit Union | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.15.179 | 97 | 300 | Own liens only | 2024-02-19 |   |
| CL-0258 | Fern Creek Motor Credit | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.15.85, 198.19.2.182 | 170 | 300 | Own liens only | 2022-04-15 | Will stay on the current SDK until October. |
| CL-0263 | Barren Plains Bank | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.3.128 | 170 | 300 | Own liens only | 2023-02-10 |   |
| CL-0277 | Transit Workers FCU of Louisville | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.3.134 | 143 | 300 | Own liens only | 2025-06-22 | Core conversion in September. Integration contact on leave until 24 Aug. |
| CL-0290 | Tradewater Finance | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.3.194, 198.19.3.23, 198.19.4.1 | 230 | 300 | Own liens only | 2023-09-07 |   |
| CL-0304 | Bluegrass Parkway Bank | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.4.103 | 205 | 300 | Own liens only | 2023-12-28 |   |
| CL-0318 | Harrison Ridge Savings | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.4.218 | 102 | 300 | Own liens only | 2025-08-22 |   |
| CL-0325 | Rough River Leasing | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.4.78, 198.19.5.202 | 103 | 300 | Own liens only | 2025-10-25 |   |
| CL-0342 | Anchorage Title Funding | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.6.111 | 195 | 300 | Own liens only | 2024-08-17 |   |
| CL-0356 | St. Matthews Consumer Loan | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.6.172, 198.19.6.239 | 183 | 300 | Own liens only | 2025-03-10 |   |
| CL-0371 | Nolin Valley Bank | Lender | v2 | LienLink-SDK 4.1.6 | 198.19.7.113, 198.19.7.127 | 199 | 300 | Own liens only | 2023-05-06 |   |
| CL-0402 | Preston Corridor Auto Group | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 235 | 120 | Titles on vehicles in the dealer's own pending deals | 2023-05-07 |   |
| CL-0417 | Tri-Bridge Dealer Connect | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 371 | 120 | Titles on vehicles in the dealer's own pending deals | 2023-10-21 | About 60 member lots, each signs on with the shared group key. |
| CL-0438 | Shively Motor Mile Assoc. | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 124 | 120 | Titles on vehicles in the dealer's own pending deals | 2022-04-09 |   |
| CL-0455 | Hoosier Crossing Dealers | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 214 | 120 | Titles on vehicles in the dealer's own pending deals | 2024-09-22 |   |
| CL-0481 | Lincoln Trail Used Car Exchange | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 154 | 120 | Titles on vehicles in the dealer's own pending deals | 2021-04-14 |   |
| CL-0509 | Derby Plaza Motors | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 91 | 120 | Titles on vehicles in the dealer's own pending deals | 2025-06-16 |   |
| CL-0533 | Southern Indiana Auto Auction | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 275 | 120 | Titles on vehicles in the dealer's own pending deals | 2021-05-07 | Auction days Tuesday and Thursday. |
| CL-0560 | Westport Road Imports | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 72 | 120 | Titles on vehicles in the dealer's own pending deals | 2023-01-23 |   |
| CL-0602 | Commonwealth Independent Dealers | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 341 | 120 | Titles on vehicles in the dealer's own pending deals | 2021-05-02 | Group key shared across member stores. |
| CL-0647 | Bullitt County Trucks | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 114 | 120 | Titles on vehicles in the dealer's own pending deals | 2025-02-08 |   |
| CL-0689 | Elkhorn Powersports | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 61 | 120 | Titles on vehicles in the dealer's own pending deals | 2022-06-12 | Seasonal. |
| CL-0733 | Kentuckiana Dealer Network | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 393 | 120 | Titles on vehicles in the dealer's own pending deals | 2023-07-23 | Group key shared across member stores. Store list last updated in 2024. |
| CL-0758 | Outer Loop Auto Sales | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 103 | 120 | Titles on vehicles in the dealer's own pending deals | 2023-12-24 |   |
| CL-0790 | Cumberland Gap Dealers Co-op | Dealer network | v1 | TitleDesk plug-in 3.8.1 | Not pinned (store broadband and phones) | 143 | 120 | Titles on vehicles in the dealer's own pending deals | 2021-08-26 |   |
| CL-9001 | Test credential (no live partner) | Internal | v1, v2 | n/a | See change calendar | 0 | 600 | Security testing under an approved ticket | 2026-08-10 | Row added 10 Aug. Issued to Ironweed Assurance for SEC-118. Expire after test. |

## prefix\_owners.csv

[Open the file](inputs/prefix_owners.csv) · CSV table, 1 KB

| prefix | owner | kind |
|---|---|---|
| 192.0.2.0/25 | State title and lien gateways | government |
| 192.0.2.128/25 | Keystone Certificate Services | certificate status |
| 198.18.0.0/18 | Ohio Valley Cable | residential broadband |
| 198.18.64.0/18 | Commonwealth Fiber | residential broadband |
| 198.18.128.0/19 | Bluegrass Wireless | mobile carrier NAT |
| 198.18.160.0/19 | Falls Cities Telephone | residential DSL |
| 198.19.0.0/20 | Ohio Valley Cable | business static |
| 198.19.128.0/17 | Various | unclassified |
| 198.51.100.0/26 | Ironweed Assurance LLC | security testing firm |
| 198.51.100.64/26 | Larkfield Hosting | rented virtual servers |
| 198.51.100.128/26 | Gannet Observability | monitoring service |
| 198.51.100.192/26 | Pike &amp; Main Mail | mail relay service |
| 203.0.113.0/25 | Meridian Object Storage | cloud storage |
| 203.0.113.128/25 | Larkfield Hosting | rented virtual servers |

## ssl\_outbound.20260803-20260816.log.gz

[Open the file](inputs/ssl_outbound.20260803-20260816.log.gz) · GZ file, 85 KB

GZ file (85 KB).

## tapB\_app22\_20260814T1220Z\_40min.pcap

[Open the file](inputs/tapB_app22_20260814T1220Z_40min.pcap) · PCAP file, 299 KB

PCAP file (299 KB).

## tapB\_app22\_20260814T2055Z\_40min.pcap

[Open the file](inputs/tapB_app22_20260814T2055Z_40min.pcap) · PCAP file, 292 KB

PCAP file (292 KB).
