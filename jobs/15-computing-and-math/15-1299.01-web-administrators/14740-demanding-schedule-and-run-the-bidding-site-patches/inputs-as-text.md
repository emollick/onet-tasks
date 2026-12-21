# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## advisory\_digest\_2026-03-09.pdf

[Open the file](inputs/advisory_digest_2026-03-09.pdf) · PDF, 7 KB

```
--- page 1 of 3 ---
Alamo Ridge Data Centers: advisory digest, March 9, 2026
Page 1
Alamo Ridge Data Centers
Security advisory digest for hosted customers
Issued Monday, March 9, 2026, 9:00 a.m. Central. Customer: Salado Creek Auction Company. Covers
advisories matched to your registered software since February 16, 2026.
Scores are the base scores given by each supplier. "Published" is the day the supplier released the fix. CVE
numbers and full references are in the customer portal. The digest matches on product name only. It does not
inspect your systems.
Digest no.
Product
Score
Published
AR-26-031
PostgreSQL
8.8
Feb 26, 2026
AR-26-026
nginx
7.5
Feb 19, 2026
AR-26-034
Redis
6.5
Mar 2, 2026
AR-26-035
Linux kernel
7.8
Mar 3, 2026
AR-26-037
HAProxy
8.2
Mar 4, 2026
AR-26-039
OpenSSL
9.1
Mar 5, 2026
AR-26-040
Node.js
7.5
Mar 6, 2026
AR-26-041
BidFrame (Gavelworks)
9.8
Mar 6, 2026
AR-26-031   PostgreSQL
Base score
8.8
Published
Feb 26, 2026
Affected
PostgreSQL 13 to 17 before the February 26 releases (15.17 for the 15 branch)
Problem
A signed-in database user can run code as the database service account through a flaw in a
built-in text function.
Fix
Install 15.17. Minor release: no dump and restore. Skip 15.16, which can stop a standby server.
Workaround
None published.
AR-26-026   nginx
Base score
7.5
Published
Feb 19, 2026
Affected
nginx 1.3.10 to 1.29.4
Problem
A crafted response from a proxied server can make a worker read past the end of a buffer in the
charset filter and send the contents to a visitor.
Fix
Fixed upstream in 1.28.2 and 1.29.5. Linux distributions publish their own builds.
Workaround
Remove charset_map from the configuration.

--- page 2 of 3 ---
Alamo Ridge Data Centers: advisory digest, March 9, 2026
Page 2
AR-26-034   Redis
Base score
6.5
Published
Mar 2, 2026
Affected
Redis 6.2, 7.2 and 7.4 before the March 2 releases (7.2.13 for the 7.2 branch)
Problem
An authenticated client can crash the server with a crafted stream command.
Fix
Install 7.2.13.
Workaround
Restrict XAUTOCLAIM with an access list.
AR-26-035   Linux kernel
Base score
7.8
Published
Mar 3, 2026
Affected
Enterprise Linux 9 kernels before 5.14.0-611.34.1.el9_7
Problem
A local user can gain root through a use-after-free in packet scheduling.
Fix
Install 5.14.0-611.34.1.el9_7 or later.
Workaround
Block unprivileged user namespaces. Reduces exposure only.
AR-26-037   HAProxy
Base score
8.2
Published
Mar 4, 2026
Affected
HAProxy 2.6 to 3.2 with HTTP/2 enabled
Problem
A remote client can crash the process by sending malformed HTTP/2 header blocks.
Fix
Fixed upstream in 2.8.19, 3.0.16 and 3.2.12. Enterprise Linux 9: haproxy-2.8.14-1.el9_7.2.
Workaround
Remove h2 from alpn on public listeners.
AR-26-039   OpenSSL
Base score
9.1
Published
Mar 5, 2026
Affected
OpenSSL 3.0 to 3.5, all builds before the March 5 releases, in servers and in clients
Problem
A memory error while reading a peer's certificate or handshake extensions. Remote, before
authentication. Code execution is considered practical.
Fix
Enterprise Linux 9: openssl-libs-3.5.1-7.el9_7. Other branches: 3.0.20, 3.4.5, 3.5.6.
Workaround
None published.
AR-26-040   Node.js
Base score
7.5
Published
Mar 6, 2026
Affected
Node.js 20, 22 and 24 before the March 6 releases (22.22.1 for the 22 branch)
Problem
An oversized HTTP/2 settings frame can exhaust memory.
Fix
Install 22.22.1. The release also updates dependencies, including OpenSSL to 3.0.20.
Workaround
Disable HTTP/2 on the server.

--- page 3 of 3 ---
Alamo Ridge Data Centers: advisory digest, March 9, 2026
Page 3
AR-26-041   BidFrame (Gavelworks)
Base score
9.8
Published
Mar 6, 2026
Affected
BidFrame 7.4.0 to 7.4.2
Problem
SQL injection in lot export, reached without signing in. The flaw is in the filter value accepted by the
route /api/v2/lots/export. Gavelworks notice GW-2026-03. Two auction houses outside Texas
report attempts in their logs since March 7.
Fix
Upgrade to BidFrame 7.4.3.
Workaround
Until upgraded, stop public requests from reaching the route. Gavelworks states that no bidder
page uses it.
Questions: Advisory Desk, advisories@alamoridgedc.com
```

## alamo\_ridge\_maintenance\_notice.eml

[Open the file](inputs/alamo_ridge_maintenance_notice.eml) · email, 1 KB

```
From: Isabella Hall <ihall@alamoridgedc.com>
To: Salado Creek Auction Company - Technical Contacts <webadmin@saladocreekauction.com>
Date: Wed, 04 Mar 2026 10:03:12 -0600
Subject: Planned maintenance ARDC-CHG-20931: storage fabric, SAT1 hall 2

Customer:      Salado Creek Auction Company
Change:        ARDC-CHG-20931
Facility:      SAT1, hall 2, virtual hosting cluster VC-04
Start:         2026-03-14 05:00 UTC
End:           2026-03-14 10:00 UTC
Your systems:  all virtual machines on VC-04 (14 production, 5 staging)

We will replace both storage controllers behind VC-04, one after the other.

What to expect
  - Two pauses in disk activity on every virtual machine, one per controller,
    each up to 45 seconds. We cannot say in advance when they will fall.
  - The cluster runs on a single controller for the whole period.
  - Snapshots, consoles and power controls in the customer portal are locked
    from one hour before the start until the change is closed.

What we ask
  - Please do not reboot, resize or upgrade systems on VC-04 during the change.

The date is fixed. Forty-one other customers share the cluster.

A closing notice will follow when the work is complete. Questions before then
come to me directly.

Isabella Hall
Change Coordinator
Alamo Ridge Data Centers, San Antonio
210-555-0148
```

## bidframe\_7.4.3\_release\_notes.md

[Open the file](inputs/bidframe_7.4.3_release_notes.md) · text, 3 KB

# BidFrame 7.4.3 release notes

Gavelworks Software. Released Friday, March 6, 2026. Build 7.4.3.1187.
Upgrades from 7.4.0, 7.4.1 and 7.4.2.

## What this release is for

7.4.3 is a security release. It closes the lot export flaw described in our
notice GW-2026-03 and adds signed bid ledgers for open lots.

Supported: PostgreSQL 13 to 17, PHP 8.2 to 8.4, bid gateway 3.8 and later on
Node.js 22.12 or later.

## Fixed

- GW-2026-03: the `filter` value on lot export was passed to the database
  unescaped. No sign-in was needed to reach it.
- BF-8841: soft close could skip an extension when two bids landed in the same
  millisecond.
- BF-8907: CSV export wrote reserve prices for lots marked "reserve private".
- BF-8915: phone numbers with extensions were cut off at 20 characters.

## Changed

- Every bid now has a permanent identifier (`bids.bid_uuid`).
- `lots.close_at` is now `lots.closes_at`.
- Each open lot carries a signature over its bid history. The lot closer will
  not close a lot that has no signature.

## Upgrade steps

1. Unpack the release beside the running one, for example
   `/srv/bidframe/rel/7.4.3`. Do not switch `current` yet.
2. `bf down` puts the site in maintenance mode. Bidders see a holding page.
   Stop the lot closer and the bid gateway.
3. `bf upgrade:schema` applies the schema file.
4. `bf ledger:resign` signs every lot that is open for bidding. It works
   through open lots one at a time and nothing may write to `bids` or `lots`
   while it runs. Progress is printed every 100 lots.
5. Switch `current` on every web node and on the closer host. Restart PHP-FPM.
6. `bf cache:warm`, start the gateway and the closer, then `bf up`.

Web nodes on 7.4.2 and 7.4.3 cannot serve the same database. 7.4.2 fails on
any page that reads the closing time once section 4 of the schema file has run.

Sections 1 to 3 only add things. 7.4.2 names its columns in every statement and
runs normally with those sections in place. If your database team prefers to
apply them separately, by any method, run `bf schema:verify` afterwards.
`bf upgrade:schema` skips a section when the finished objects are already there
with the same names, types, defaults and constraints.

## Timing

On our reference system (4 vCPU, 200,000 bids) the schema file finishes in
under 10 seconds. `bf ledger:resign` takes 4 minutes 10 seconds for each 1,000
open lots. It is single threaded, and more CPU does not help.

## Going back

Before step 4: `bf down`, run `rollback_743.sql` (reverses section 4, under a
second), switch `current` back, `bf up`. Allow 3 minutes.
After step 4 has started there is no downgrade. The only way back is to restore
the database from before the upgrade.

## Support

Monday to Friday, 7 a.m. to 7 p.m. Central. To have an engineer on the line for
a weekend or overnight upgrade, book by noon Central on the Thursday before:
Stephanie Soto, Upgrade Desk, upgrades@gavelworks.com.

## bidframe\_7.4.3\_upgrade.sql

[Open the file](inputs/bidframe_7.4.3_upgrade.sql) · SQL code, 1 KB

```
-- BidFrame 7.4.3 schema upgrade for PostgreSQL 13 to 17
-- Gavelworks Software, build 7.4.3.1187, 2026-03-06
-- Run by "bf upgrade:schema". Runs as one transaction.

BEGIN;

-- Section 1: bid identity --------------------------------------------------
ALTER TABLE bids
    ADD COLUMN bid_uuid uuid NOT NULL DEFAULT gen_random_uuid();

-- Section 2: bid channel (web, app, floor, phone, proxy, api) --------------
ALTER TABLE bids
    ADD COLUMN channel smallint NOT NULL DEFAULT 1;
ALTER TABLE bids
    ADD CONSTRAINT bids_channel_ck CHECK (channel BETWEEN 1 AND 6);

-- Section 3: lookup used by the rewritten export filter --------------------
CREATE INDEX bids_lot_amount_idx
    ON bids (lot_id, amount DESC, placed_at);
ALTER TABLE bidders
    ALTER COLUMN phone TYPE varchar(32);          -- was varchar(20)

-- Section 4: closing clock -------------------------------------------------
ALTER TABLE lots RENAME COLUMN close_at TO closes_at;
ALTER TABLE lots ADD COLUMN ledger_sig bytea;
UPDATE schema_version SET version = '7.4.3', applied_at = now();

COMMIT;
```

## exhibit\_c\_security\_availability.pdf

[Open the file](inputs/exhibit_c_security_availability.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
MCA-2024-0317, Exhibit C (Amendment 2)
Page 1
EXHIBIT C
Platform Security and Availability
to the Master Consignment Agreement No. MCA-2024-0317, dated August 1, 2024, between Comal
Ridge Equipment Finance, LLC ("Lender") and Salado Creek Auction Company ("Auctioneer"). As
amended by Amendment 2, effective January 1, 2026.
C-1. Definitions
"Bidding Services" means the website at bid.saladocreekauction.com and every system that it
depends on to show lots, sign bidders in, accept bids, run the live closing clock and close lots.
"Business Day" means Monday through Friday, except days on which Lender's San Antonio office
is closed. A communication received after 5:00 p.m. is treated as received on the next Business
Day.
"Interruption" means any period longer than sixty (60) consecutive seconds in which signed-in
bidders cannot place a bid, do not receive the live closing clock, or have been signed out by an act
of Auctioneer.
"Lender Sale" means any sale that includes one or more lots consigned by Lender.
"Publication" means the date on which the supplier of the affected software first made a corrected
version available.
All times in this Exhibit are Central time.
C-2. Scope
This Exhibit applies to security corrections for all software used in the Bidding Services, whether bought,
licensed, open source or written by Auctioneer.
C-3. Time allowed for security corrections
(a) Auctioneer shall complete each correction within the following number of calendar days. The day
after Publication is day one, and the period ends at 11:59 p.m. on the last day.
Severity
Base score in the supplier's advisory
Days allowed
Critical
9.0 to 10.0
7
High
7.0 to 8.9
14
Medium
4.0 to 6.9
30
Low
Below 4.0
Next routine maintenance
(b) A correction is complete when the corrected software is the software in service on every affected
system in the Bidding Services.
(c) Where one flaw is present in more than one product, the time allowed for that flaw applies to each
product that contains it.

--- page 2 of 2 ---
MCA-2024-0317, Exhibit C (Amendment 2)
Page 2
C-4. Quiet period
Auctioneer shall make no change of any kind to the Bidding Services in the period that begins
twenty-four (24) hours before the first lot of a Lender Sale is scheduled to close and ends when the last
lot of that sale has closed. For a sale held over consecutive days the period runs unbroken from the first
day to the last.
C-5. Planned Interruptions
(a) A planned Interruption may take place only between 12:00 midnight and 5:00 a.m., and never while
any lot in any sale is closing.
(b) Planned Interruptions in a calendar month shall not exceed thirty (30) minutes in total. An
Interruption is measured from the first bidder affected to the last bidder restored.
(c) Unplanned Interruptions are dealt with in Exhibit D (Service Credits) and do not count toward the
total in (b).
C-6. Notice
(a) Auctioneer shall give Lender written notice of every planned Interruption. Three full Business Days
must pass between the day the notice is received and the day of the Interruption.
(b) The notice shall state the date, the start and end times, what bidders will see, the number of minutes
expected, and a fallback date.
(c) Work that causes no Interruption needs no notice.
C-7. Deferral
(a) If Auctioneer cannot complete a correction in the time allowed without breaching another term of this
Exhibit, it shall send Lender a written deferral request before the time expires. A late request is a breach.
(b) The request shall state the correction, the reason, the temporary protection in force and the date it took
effect, anything the temporary protection changes for Lender, and the new completion date. The new
completion date shall be no later than ten (10) days after the original one.
(c) A request that meets (b) is accepted unless Lender objects within two Business Days.
C-8. Confirmation
Auctioneer shall confirm each completed correction in writing within one Business Day, and shall keep
evidence of completion for twenty-four months.
C-9. Statements to Lender
A statement that a correction is complete, when it is not, is a material breach whether or not any loss
follows. Auctioneer shall not disclose to Lender the confidential information of other consignors in
anything it sends under this Exhibit.
Initialed for Lender:   E.W.          Initialed for Auctioneer:   N.M.          December 18, 2025
```

## host\_state\_2026-03-09.txt

[Open the file](inputs/host_state_2026-03-09.txt) · text, 34 KB

```
# state_collect.sh   run by aramirez from ops1   start 2026-03-09 21:32:07 UTC
# 14 hosts, production web platform. Read-only commands. All host clocks are UTC.
# node list: lb1 lb2 web1 web2 web3 web4 rt1 rt2 redis1 redis2 job1 db1 db2 db3

##############################################################################
### lb1   10.20.1.11   load balancer (VIP holder)
##############################################################################
[lb1]$ uptime
 21:32:29 up 85 days, 14:16,  1 user,  load average: 0.69, 0.95, 0.56
[lb1]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[lb1]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:47:48 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:55:58 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[lb1]$ rpm -q haproxy keepalived
haproxy-2.8.14-1.el9_7.x86_64
keepalived-2.2.8-6.el9.x86_64
[lb1]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
haproxy.x86_64                2.8.14-1.el9_7.2                 appstream
[lb1]$ dnf -q versionlock list
(no output)
[lb1]$ systemctl show -p Id,ActiveEnterTimestamp haproxy keepalived
Id=haproxy.service
ActiveEnterTimestamp=Tue 2026-03-03 08:18:05 UTC
Id=keepalived.service
ActiveEnterTimestamp=Sun 2025-12-14 07:17:42 UTC
[lb1]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1201      root  DEL    REG  253,0            8456643 /usr/lib64/libcrypto.so.3.5.1
haproxy          1601   haproxy  DEL    REG  253,0            8427718 /usr/lib64/libssl.so.3.5.1
haproxy          1601   haproxy  DEL    REG  253,0            8456643 /usr/lib64/libcrypto.so.3.5.1

##############################################################################
### lb2   10.20.1.12   load balancer (standby)
##############################################################################
[lb2]$ uptime
 21:32:54 up 85 days, 14:31,  1 user,  load average: 1.34, 0.33, 0.91
[lb2]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[lb2]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-4.el9_7.x86_64                 Wed 26 Nov 2025 06:31:40 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:12:30 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[lb2]$ rpm -q haproxy keepalived
haproxy-2.8.14-1.el9_7.x86_64
keepalived-2.2.8-6.el9.x86_64
[lb2]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
haproxy.x86_64                2.8.14-1.el9_7.2                 appstream
[lb2]$ dnf -q versionlock list
openssl-libs-1:3.5.1-4.el9_7.*
openssl-1:3.5.1-4.el9_7.*
[lb2]$ systemctl show -p Id,ActiveEnterTimestamp haproxy keepalived
Id=haproxy.service
ActiveEnterTimestamp=Tue 2026-03-03 08:11:09 UTC
Id=keepalived.service
ActiveEnterTimestamp=Sun 2025-12-14 07:02:42 UTC
[lb2]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1292      root  mem    REG  253,0  6604328   8425012 /usr/lib64/libcrypto.so.3.5.1
haproxy          1679   haproxy  mem    REG  253,0  1187280   8486037 /usr/lib64/libssl.so.3.5.1
haproxy          1679   haproxy  mem    REG  253,0  6604328   8425012 /usr/lib64/libcrypto.so.3.5.1

##############################################################################
### web1   10.20.2.11   BidFrame web node
##############################################################################
[web1]$ uptime
 21:33:29 up 85 days, 15:22,  1 user,  load average: 0.38, 0.09, 0.13
[web1]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[web1]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:36:28 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:38:13 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[web1]$ rpm -q nginx php-fpm pgbouncer
nginx-1.20.1-24.el9_7.1.x86_64
php-fpm-8.3.26-1.module+el9.7.0.x86_64
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[web1]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[web1]$ dnf -q versionlock list
(no output)
[web1]$ systemctl show -p Id,ActiveEnterTimestamp nginx php-fpm pgbouncer
Id=nginx.service
ActiveEnterTimestamp=Sun 2026-02-22 06:05:31 UTC
Id=php-fpm.service
ActiveEnterTimestamp=Thu 2026-03-05 20:27:42 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sun 2025-12-14 06:12:31 UTC
[web1]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1185      root  DEL    REG  253,0            8464196 /usr/lib64/libcrypto.so.3.5.1
nginx            1445      root  DEL    REG  253,0            8497086 /usr/lib64/libssl.so.3.5.1
nginx            1445      root  DEL    REG  253,0            8464196 /usr/lib64/libcrypto.so.3.5.1
nginx            1453     nginx  DEL    REG  253,0            8497086 /usr/lib64/libssl.so.3.5.1
nginx            1458     nginx  DEL    REG  253,0            8497086 /usr/lib64/libssl.so.3.5.1
php-fpm          1706      root  DEL    REG  253,0            8497086 /usr/lib64/libssl.so.3.5.1
php-fpm          1706      root  DEL    REG  253,0            8464196 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        1876 pgbouncer  DEL    REG  253,0            8497086 /usr/lib64/libssl.so.3.5.1
pgbouncer        1876 pgbouncer  DEL    REG  253,0            8464196 /usr/lib64/libcrypto.so.3.5.1
[web1]$ rpm -q --last nginx
nginx-1.20.1-24.el9_7.1.x86_64                    Sun 22 Feb 2026 06:05:04 AM UTC
[web1]$ rpm -q --changelog nginx | head -8
* Wed Feb 18 2026 Package Maintainers - 2:1.20.1-24.1
- Resolves: heap over-read in charset filter with proxied responses
- backport of upstream fix (stable 1.28.x), no version rebase

* Tue Sep 16 2025 Package Maintainers - 2:1.20.1-24
- Resolves: worker crash on malformed mp4

[web1]$ ls -l /srv/bidframe; php /srv/bidframe/current/bf --version
lrwxrwxrwx. 1 bidframe bidframe 23 Jan 11 08:47 current -> /srv/bidframe/rel/7.4.2
drwxr-xr-x. 5 bidframe bidframe 45 Mar  9 14:40 rel
BidFrame 7.4.2

##############################################################################
### web2   10.20.2.12   BidFrame web node
##############################################################################
[web2]$ uptime
 21:33:51 up 2 days, 13:22,  1 user,  load average: 0.91, 0.90, 0.39
[web2]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[web2]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:27:50 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:47:28 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[web2]$ rpm -q nginx php-fpm pgbouncer
nginx-1.20.1-24.el9_7.1.x86_64
php-fpm-8.3.26-1.module+el9.7.0.x86_64
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[web2]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[web2]$ dnf -q versionlock list
(no output)
[web2]$ systemctl show -p Id,ActiveEnterTimestamp nginx php-fpm pgbouncer
Id=nginx.service
ActiveEnterTimestamp=Sat 2026-03-07 08:12:47 UTC
Id=php-fpm.service
ActiveEnterTimestamp=Sat 2026-03-07 08:12:48 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sat 2026-03-07 08:12:51 UTC
[web2]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1238      root  mem    REG  253,0  6604328   8456872 /usr/lib64/libcrypto.so.3.5.1
nginx            1409      root  mem    REG  253,0  1187280   8435714 /usr/lib64/libssl.so.3.5.1
nginx            1409      root  mem    REG  253,0  6604328   8456872 /usr/lib64/libcrypto.so.3.5.1
nginx            1414     nginx  mem    REG  253,0  1187280   8435714 /usr/lib64/libssl.so.3.5.1
nginx            1423     nginx  mem    REG  253,0  1187280   8435714 /usr/lib64/libssl.so.3.5.1
php-fpm          1503      root  mem    REG  253,0  1187280   8435714 /usr/lib64/libssl.so.3.5.1
php-fpm          1503      root  mem    REG  253,0  6604328   8456872 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        1637 pgbouncer  mem    REG  253,0  1187280   8435714 /usr/lib64/libssl.so.3.5.1
pgbouncer        1637 pgbouncer  mem    REG  253,0  6604328   8456872 /usr/lib64/libcrypto.so.3.5.1
[web2]$ rpm -q --last nginx
nginx-1.20.1-24.el9_7.1.x86_64                    Sun 22 Feb 2026 06:05:08 AM UTC
[web2]$ rpm -q --changelog nginx | head -8
* Wed Feb 18 2026 Package Maintainers - 2:1.20.1-24.1
- Resolves: heap over-read in charset filter with proxied responses
- backport of upstream fix (stable 1.28.x), no version rebase

* Tue Sep 16 2025 Package Maintainers - 2:1.20.1-24
- Resolves: worker crash on malformed mp4

[web2]$ ls -l /srv/bidframe; php /srv/bidframe/current/bf --version
lrwxrwxrwx. 1 bidframe bidframe 23 Jan 11 08:47 current -> /srv/bidframe/rel/7.4.2
drwxr-xr-x. 5 bidframe bidframe 45 Mar  9 14:40 rel
BidFrame 7.4.2

##############################################################################
### web3   10.20.2.13   BidFrame web node
##############################################################################
[web3]$ uptime
 21:34:27 up 85 days, 14:59,  1 user,  load average: 1.11, 0.38, 0.98
[web3]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[web3]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:26:16 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:32:19 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[web3]$ rpm -q nginx php-fpm pgbouncer
nginx-1.20.1-24.el9_7.1.x86_64
php-fpm-8.3.26-1.module+el9.7.0.x86_64
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[web3]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[web3]$ dnf -q versionlock list
(no output)
[web3]$ systemctl show -p Id,ActiveEnterTimestamp nginx php-fpm pgbouncer
Id=nginx.service
ActiveEnterTimestamp=Sun 2026-02-22 06:05:54 UTC
Id=php-fpm.service
ActiveEnterTimestamp=Thu 2026-03-05 20:27:52 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sun 2025-12-14 06:36:50 UTC
[web3]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1472      root  DEL    REG  253,0            8460661 /usr/lib64/libcrypto.so.3.5.1
nginx            1698      root  DEL    REG  253,0            8492205 /usr/lib64/libssl.so.3.5.1
nginx            1698      root  DEL    REG  253,0            8460661 /usr/lib64/libcrypto.so.3.5.1
nginx            1702     nginx  DEL    REG  253,0            8492205 /usr/lib64/libssl.so.3.5.1
nginx            1708     nginx  DEL    REG  253,0            8492205 /usr/lib64/libssl.so.3.5.1
php-fpm          1768      root  DEL    REG  253,0            8492205 /usr/lib64/libssl.so.3.5.1
php-fpm          1768      root  DEL    REG  253,0            8460661 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        2079 pgbouncer  DEL    REG  253,0            8492205 /usr/lib64/libssl.so.3.5.1
pgbouncer        2079 pgbouncer  DEL    REG  253,0            8460661 /usr/lib64/libcrypto.so.3.5.1
[web3]$ rpm -q --last nginx
nginx-1.20.1-24.el9_7.1.x86_64                    Sun 22 Feb 2026 06:05:06 AM UTC
[web3]$ rpm -q --changelog nginx | head -8
* Wed Feb 18 2026 Package Maintainers - 2:1.20.1-24.1
- Resolves: heap over-read in charset filter with proxied responses
- backport of upstream fix (stable 1.28.x), no version rebase

* Tue Sep 16 2025 Package Maintainers - 2:1.20.1-24
- Resolves: worker crash on malformed mp4

[web3]$ ls -l /srv/bidframe; php /srv/bidframe/current/bf --version
lrwxrwxrwx. 1 bidframe bidframe 23 Jan 11 08:47 current -> /srv/bidframe/rel/7.4.2
drwxr-xr-x. 5 bidframe bidframe 45 Mar  9 14:40 rel
BidFrame 7.4.2

##############################################################################
### web4   10.20.2.14   BidFrame web node
##############################################################################
[web4]$ uptime
 21:34:51 up 85 days, 14:47,  1 user,  load average: 1.36, 0.93, 0.30
[web4]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[web4]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:22:18 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:40:10 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[web4]$ rpm -q nginx php-fpm pgbouncer
nginx-1.20.1-24.el9_7.1.x86_64
php-fpm-8.3.26-1.module+el9.7.0.x86_64
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[web4]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[web4]$ dnf -q versionlock list
(no output)
[web4]$ systemctl show -p Id,ActiveEnterTimestamp nginx php-fpm pgbouncer
Id=nginx.service
ActiveEnterTimestamp=Sun 2026-02-22 06:05:50 UTC
Id=php-fpm.service
ActiveEnterTimestamp=Thu 2026-03-05 20:22:17 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sun 2025-12-14 06:48:46 UTC
[web4]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1381      root  DEL    REG  253,0            8470872 /usr/lib64/libcrypto.so.3.5.1
nginx            1646      root  DEL    REG  253,0            8487335 /usr/lib64/libssl.so.3.5.1
nginx            1646      root  DEL    REG  253,0            8470872 /usr/lib64/libcrypto.so.3.5.1
nginx            1651     nginx  DEL    REG  253,0            8487335 /usr/lib64/libssl.so.3.5.1
nginx            1657     nginx  DEL    REG  253,0            8487335 /usr/lib64/libssl.so.3.5.1
php-fpm          1698      root  DEL    REG  253,0            8487335 /usr/lib64/libssl.so.3.5.1
php-fpm          1698      root  DEL    REG  253,0            8470872 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        2042 pgbouncer  DEL    REG  253,0            8487335 /usr/lib64/libssl.so.3.5.1
pgbouncer        2042 pgbouncer  DEL    REG  253,0            8470872 /usr/lib64/libcrypto.so.3.5.1
[web4]$ rpm -q --last nginx
nginx-1.20.1-24.el9_7.1.x86_64                    Sun 22 Feb 2026 06:05:06 AM UTC
[web4]$ rpm -q --changelog nginx | head -8
* Wed Feb 18 2026 Package Maintainers - 2:1.20.1-24.1
- Resolves: heap over-read in charset filter with proxied responses
- backport of upstream fix (stable 1.28.x), no version rebase

* Tue Sep 16 2025 Package Maintainers - 2:1.20.1-24
- Resolves: worker crash on malformed mp4

[web4]$ ls -l /srv/bidframe; php /srv/bidframe/current/bf --version
lrwxrwxrwx. 1 bidframe bidframe 23 Jan 11 08:47 current -> /srv/bidframe/rel/7.4.2
drwxr-xr-x. 5 bidframe bidframe 45 Mar  9 14:40 rel
BidFrame 7.4.2

##############################################################################
### rt1   10.20.2.21   live bid gateway
##############################################################################
[rt1]$ uptime
 21:35:25 up 85 days, 14:07,  1 user,  load average: 1.20, 0.24, 0.11
[rt1]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[rt1]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:30:58 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:53:10 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[rt1]$ rpm -q pgbouncer
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[rt1]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[rt1]$ dnf -q versionlock list
(no output)
[rt1]$ systemctl show -p Id,ActiveEnterTimestamp bidgate pgbouncer
Id=bidgate.service
ActiveEnterTimestamp=Sun 2025-12-14 07:29:08 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sun 2025-12-14 07:29:40 UTC
[rt1]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1369      root  DEL    REG  253,0            8448206 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        1427 pgbouncer  DEL    REG  253,0            8488468 /usr/lib64/libssl.so.3.5.1
pgbouncer        1427 pgbouncer  DEL    REG  253,0            8448206 /usr/lib64/libcrypto.so.3.5.1
[rt1]$ systemctl cat bidgate | grep ExecStart
ExecStart=/opt/node/bin/node /srv/bidgate/current/server.js
[rt1]$ ls -l /opt/node
lrwxrwxrwx. 1 root root 24 Dec 14 07:24 /opt/node -> node-v22.21.1-linux-x64
[rt1]$ /opt/node/bin/node -p "process.versions.node+' '+process.versions.openssl"
22.21.1 3.0.17
[rt1]$ ls /srv/stage
node-v22.22.1-linux-x64.tar.xz  SHASUMS256.txt
[rt1]$ ss -Htn state established sport = :8443 | wc -l
723

##############################################################################
### rt2   10.20.2.22   live bid gateway
##############################################################################
[rt2]$ uptime
 21:36:01 up 85 days, 13:58,  1 user,  load average: 1.02, 0.84, 0.80
[rt2]$ cat /etc/rocky-release; uname -r
Rocky Linux release 9.7 (Blue Onyx)
5.14.0-611.16.1.el9_7.x86_64
[rt2]$ rpm -q --last openssl-libs kernel-core | head -3
openssl-libs-3.5.1-7.el9_7.x86_64                 Fri 06 Mar 2026 06:13:26 AM UTC
kernel-core-5.14.0-611.16.1.el9_7.x86_64            Sun 14 Dec 2025 05:36:14 AM UTC
kernel-core-5.14.0-611.5.1.el9_7.x86_64             Sun 23 Nov 2025 06:12:09 AM UTC
[rt2]$ rpm -q pgbouncer
pgbouncer-1.24.1-42PGDG.rhel9.x86_64
[rt2]$ dnf -q list --upgrades
Available Upgrades
kernel.x86_64                 5.14.0-611.34.1.el9_7            baseos
kernel-core.x86_64            5.14.0-611.34.1.el9_7            baseos
[rt2]$ dnf -q versionlock list
(no output)
[rt2]$ systemctl show -p Id,ActiveEnterTimestamp bidgate pgbouncer
Id=bidgate.service
ActiveEnterTimestamp=Tue 2026-02-24 21:10:37 UTC
Id=pgbouncer.service
ActiveEnterTimestamp=Sun 2025-12-14 07:39:50 UTC
[rt2]$ lsof -nP +c 15 | egrep 'libssl|libcrypto' | sort -u -k1,2
COMMAND           PID      USER   FD   TYPE DEVICE SIZE/OFF      NODE NAME
sshd             1304      root  DEL    REG  253,0            8428778 /usr/lib64/libcrypto.so.3.5.1
pgbouncer        1422 pgbouncer  DEL    REG  253,0            8409924 /usr/lib64/libssl.so.3.5.1
pgbouncer        1422 pgbouncer  DEL    REG  253,0            8428778 /usr/lib64/libcrypto.so.3.5.1
[rt2]$ systemctl cat bidgate | grep ExecStart
ExecStart=/opt/node/bin/node /srv/bidgate/current/server.js
[rt2]$ ls -l /opt/node
lrwxrwxrwx. 1 root root 24 Dec 14 07:21 /opt/node -> node-v22.21.1-linux-x64
[rt2]$ /opt/node/bin/node -p "process.versions.node+' '+process.versions.openssl"
22.21.1 3.0.17
[rt2]$ ls /srv/stage
node-v22.22.1-linux-x64.tar.xz  SHASUMS256.txt

… (the rest is in the original file)
```

## hourly\_traffic\_4wk.csv

[Open the file](inputs/hourly_traffic_4wk.csv) · CSV table, 29 KB

| hour\_start\_utc | requests\_per\_sec\_avg | requests\_per\_sec\_peak | live\_connections\_peak | bids\_accepted | http\_5xx | busiest\_web\_node\_cpu\_pct |
|---|---|---|---|---|---|---|
| 2026-02-09 06:00 | 40.1 | 67.0 | 627 | 45 | 1 | 20.1 |
| 2026-02-09 07:00 | 30.8 | 61.6 | 452 | 25 | 0 | 18.9 |
| 2026-02-09 08:00 | 24.9 | 44.3 | 376 | 21 | 0 | 15.9 |
| 2026-02-09 09:00 | 22.7 | 40.0 | 331 | 22 | 0 | 15.2 |
| 2026-02-09 10:00 | 25.8 | 41.9 | 369 | 22 | 0 | 15.5 |
| 2026-02-09 11:00 | 26.5 | 52.1 | 409 | 26 | 0 | 17.9 |
| 2026-02-09 12:00 | 46.8 | 97.6 | 655 | 98 | 2 | 24.8 |
| 2026-02-09 13:00 | 74.4 | 145.1 | 1035 | 195 | 2 | 33.7 |
| 2026-02-09 14:00 | 88.1 | 139.4 | 1310 | 235 | 0 | 35.5 |
| 2026-02-09 15:00 | 90.3 | 137.5 | 1328 | 200 | 1 | 31.9 |
| 2026-02-09 16:00 | 113.7 | 217.6 | 1595 | 209 | 1 | 48.3 |
| 2026-02-09 17:00 | 101.1 | 183.9 | 1552 | 200 | 1 | 42.9 |
| 2026-02-09 18:00 | 116.8 | 215.5 | 1666 | 220 | 1 | 45.2 |
| 2026-02-09 19:00 | 112.0 | 215.1 | 1570 | 225 | 1 | 45.0 |
| 2026-02-09 20:00 | 98.5 | 200.0 | 1453 | 198 | 0 | 42.8 |
| 2026-02-09 21:00 | 103.3 | 164.2 | 1583 | 207 | 0 | 38.6 |
| 2026-02-09 22:00 | 117.1 | 216.2 | 1630 | 285 | 1 | 46.7 |
| 2026-02-09 23:00 | 116.0 | 181.2 | 1639 | 275 | 0 | 41.0 |
| 2026-02-10 00:00 | 136.9 | 206.9 | 1926 | 306 | 0 | 43.2 |
| 2026-02-10 01:00 | 140.8 | 285.5 | 2178 | 349 | 0 | 59.6 |
| 2026-02-10 02:00 | 168.4 | 291.4 | 2348 | 369 | 1 | 59.7 |
| 2026-02-10 03:00 | 156.3 | 316.8 | 2326 | 394 | 0 | 63.0 |
| 2026-02-10 04:00 | 111.5 | 202.2 | 1725 | 255 | 0 | 45.5 |
| 2026-02-10 05:00 | 73.9 | 155.1 | 1054 | 167 | 2 | 35.9 |
| 2026-02-10 06:00 | 44.3 | 73.2 | 616 | 46 | 2 | 23.8 |
| 2026-02-10 07:00 | 31.6 | 52.6 | 442 | 23 | 0 | 18.4 |
| 2026-02-10 08:00 | 25.1 | 51.3 | 389 | 25 | 2 | 19.1 |
| 2026-02-10 09:00 | 23.9 | 48.2 | 350 | 26 | 0 | 18.8 |
| 2026-02-10 10:00 | 24.5 | 39.2 | 370 | 28 | 0 | 17.4 |
| 2026-02-10 11:00 | 29.3 | 50.5 | 426 | 31 | 0 | 16.9 |
| 2026-02-10 12:00 | 44.1 | 88.5 | 638 | 83 | 0 | 25.0 |
| 2026-02-10 13:00 | 70.1 | 139.7 | 1027 | 159 | 0 | 31.9 |
| 2026-02-10 14:00 | 86.8 | 171.0 | 1350 | 242 | 2 | 40.8 |
| 2026-02-10 15:00 | 102.8 | 187.7 | 1455 | 248 | 0 | 40.1 |
| 2026-02-10 16:00 | 111.7 | 201.8 | 1598 | 211 | 1 | 43.1 |
| 2026-02-10 17:00 | 107.2 | 181.7 | 1532 | 218 | 1 | 41.2 |
| 2026-02-10 18:00 | 112.1 | 212.4 | 1670 | 273 | 0 | 45.7 |
| 2026-02-10 19:00 | 99.0 | 187.4 | 1407 | 238 | 0 | 41.2 |
| 2026-02-10 20:00 | 98.8 | 177.9 | 1509 | 268 | 0 | 39.3 |
| 2026-02-10 21:00 | 112.7 | 192.3 | 1574 | 216 | 0 | 42.8 |
| 2026-02-10 22:00 | 103.3 | 169.7 | 1555 | 292 | 1 | 39.2 |
| 2026-02-10 23:00 | 105.3 | 218.9 | 1588 | 295 | 2 | 46.9 |
| 2026-02-11 00:00 | 137.6 | 263.6 | 1996 | 367 | 0 | 55.6 |
| 2026-02-11 01:00 | 164.4 | 293.3 | 2406 | 448 | 0 | 59.4 |
| 2026-02-11 02:00 | 175.8 | 343.1 | 2607 | 337 | 2 | 67.5 |
| 2026-02-11 03:00 | 146.4 | 258.3 | 2149 | 353 | 2 | 52.2 |
| 2026-02-11 04:00 | 114.0 | 216.0 | 1586 | 263 | 0 | 46.1 |
| 2026-02-11 05:00 | 63.0 | 128.9 | 932 | 129 | 1 | 32.2 |
| 2026-02-11 06:00 | 42.9 | 87.1 | 598 | 40 | 0 | 23.5 |
| 2026-02-11 07:00 | 27.4 | 50.8 | 427 | 27 | 1 | 17.6 |
| 2026-02-11 08:00 | 26.5 | 54.7 | 386 | 28 | 0 | 19.7 |
| 2026-02-11 09:00 | 22.0 | 33.4 | 342 | 23 | 1 | 15.5 |
| 2026-02-11 10:00 | 22.5 | 36.4 | 348 | 21 | 0 | 16.5 |
| 2026-02-11 11:00 | 27.9 | 53.0 | 435 | 28 | 0 | 17.7 |
| 2026-02-11 12:00 | 42.6 | 72.9 | 648 | 95 | 2 | 22.5 |
| 2026-02-11 13:00 | 66.1 | 117.0 | 988 | 168 | 0 | 28.4 |
| 2026-02-11 14:00 | 90.3 | 174.9 | 1292 | 214 | 0 | 39.2 |
| 2026-02-11 15:00 | 91.5 | 152.9 | 1346 | 240 | 0 | 37.0 |
| 2026-02-11 16:00 | 98.3 | 191.0 | 1449 | 206 | 0 | 40.7 |

… (612 more rows in the original file)

## maintenance\_log.csv

[Open the file](inputs/maintenance_log.csv) · CSV table, 4 KB

| date | start\_central | end\_central | hosts | change | planned | consignors\_notified | bidder\_effect\_seconds | live\_connections\_at\_start | who | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 2025-06-22 | 01:05 | 01:52 | db1 | bids.amount integer to bigint (full table rewrite with its indexes, 47.1M rows) | Y | Y | 1620 | 355 | PS | ALTER itself 26m10s. Site in maintenance mode throughout |
| 2025-07-13 | 02:10 | 02:31 | web1-web4 | PHP 8.2 to 8.3, one node at a time | Y | N | 0 | 402 | JC |   |
| 2025-07-29 | 01:15 | 01:22 | lb1 lb2 | VIP moved to lb2 for cable work | Y | N | 14 | 418 | JC PD |   |
| 2025-07-29 | 18:40 | 18:43 | lb1 lb2 | VIP moved back to lb1 | Y | N | 52 | 2148 | JC PD |   |
| 2025-08-17 | 02:00 | 02:20 | rt1 rt2 | Bid gateway 3.7 to 3.8, one node at a time | Y | N | 16 | 377 | JC | Half the live connections drop each time and reconnect |
| 2025-08-19 | 10:05 | 10:08 | lb1 lb2 | Rate limit exemption for Comal Ridge feed (ticket 4471), reload | Y | N | 0 | 1388 | JC |   |
| 2025-09-09 | 14:12 | 14:19 | lb1 | lb1 lost network, VIP moved to lb2 by itself | N | N | 88 | 3904 | PD | During 25-109 closing. Complaints from floor |
| 2025-09-14 | 01:30 | 01:34 | db1 db2 | Switchover db1 to db2, seven pgbouncers paused and repointed | Y | N | 34 | 341 | PS JC |   |
| 2025-09-28 | 01:30 | 01:35 | db1 db2 | Switchover db2 back to db1 | Y | N | 41 | 366 | PS JC |   |
| 2025-10-19 | 01:10 | 01:21 | db1 | CREATE INDEX bids\_bidder\_idx on bids (52.8M rows), blocking form | Y | Y | 590 | 349 | PS | 9m50s. Bids refused while it ran |
| 2025-11-02 | 02:15 | 02:24 | web1-web4 | nginx config: security headers, reload | Y | N | 0 | 391 | JC |   |
| 2025-11-16 | 00:20 | 02:56 | db1 | Backfill bids.device\_id in batches of 10,000 (55.0M rows) | Y | N | 0 | 362 | PS | 2h36m. No bidder effect. Reporting replica fell 4 min behind, recovered |
| 2025-11-23 | 01:00 | 01:02 | db1 db2 | Switchover test db1 to db2 and back next night | Y | N | 38 | 330 | PS PD |   |
| 2025-12-07 | 02:30 | 02:36 | lb1 lb2 | Certificate renewal, reload | Y | N | 0 | 388 | JC |   |
| 2025-12-14 | 00:05 | 00:17 | web1 | Patch night: Reboot: drain 5, down 2, checks and back in pool 5 | Y | N | 0 | 362 | JC |   |
| 2025-12-14 | 00:17 | 00:29 | web2 | Patch night: Same | Y | N | 0 | 371 | JC |   |
| 2025-12-14 | 00:29 | 00:41 | web3 | Patch night: Same | Y | N | 0 | 355 | JC |   |
| 2025-12-14 | 00:41 | 00:53 | web4 | Patch night: Same | Y | N | 0 | 360 | JC |   |
| 2025-12-14 | 00:57 | 01:05 | lb2 | Patch night: Reboot, standby | Y | N | 0 | 354 | JC PD PS |   |
| 2025-12-14 | 01:12 | 01:20 | lb1 | Patch night: Reboot, VIP to lb2. 15 s | Y | N | 15 | 344 | JC PD PS |   |
| 2025-12-14 | 01:22 | 01:22 | lb1 | Patch night: VIP returned to lb1 | Y | N | 16 | 372 | JC PD | Seen on the graph afterwards |
| 2025-12-14 | 01:24 | 01:33 | rt1 | Patch night: Reboot | Y | N | 11 | 367 | JC |   |
| 2025-12-14 | 01:34 | 01:43 | rt2 | Patch night: Reboot | Y | N | 12 | 390 | JC |   |
| 2025-12-14 | 01:46 | 01:53 | redis2 | Patch night: Reboot, down 44 s | Y | N | 0 | 401 | JC |   |
| 2025-12-14 | 01:53 | 02:00 | redis1 | Patch night: Reboot, down 47 s | Y | N | 0 | 408 | JC |   |
| 2025-12-14 | 02:44 | 02:52 | job1 | Patch night: Reboot, after settlement | Y | N | 0 | 360 | JC |   |
| 2025-12-14 | 02:55 | 03:09 | db2 | Patch night: 15.14 to 15.15 and reboot, down 4m05s | Y | N | 0 | 348 | JC PD PS |   |
| 2025-12-14 | 03:17 | 03:31 | db1 | Patch night: Switchover to db2 (37 s), 15.14 to 15.15, reboot, back as standby | Y | N | 37 | 401 | JC PD PS |   |
| 2025-12-14 | 03:32 | 03:46 | db3 | Patch night: 15.14 to 15.15 and reboot | Y | N | 0 | 410 | JC PD PS |   |
| 2025-12-16 | 01:00 | 01:02 | db1 db2 | Switchover db2 back to db1 | Y | N | 36 | 351 | PS JC |   |
| 2026-01-11 | 02:45 | 02:59 | web1-web4 job1 | BidFrame 7.4.1 to 7.4.2 (no schema change) | Y | N | 0 | 374 | JC |   |
| 2026-01-20 | 22:40 | 22:41 | db1 | Synchronous replication to db2, reload | Y | N | 0 | 1120 | PS | Board request |
| 2026-01-22 | 03:02 | 03:28 | redis1 redis2 job1 | Redis persistence off, Sentinel timer 5 s to 60 s, services restarted | Y | N | 0 | 344 | AR |   |
| 2026-02-08 | 02:10 | 02:15 | job1 | Closer memory limit raised, service restarted | Y | N | 0 | 361 | JC |   |
| 2026-02-17 | 11:31 | 11:36 | web3 | web3 out of pool, full disk (logs) | N | N | 0 | 1466 | AR |   |
| 2026-02-24 | 15:07 | 15:11 | rt2 | Gateway hung, restarted | N | N | 44 | 1431 | JC |   |
| 2026-03-03 | 02:10 | 02:19 | lb1 lb2 | Certificate authority change, load balancer service restarted on both, rollback and retry | Y | Y | 540 | 338 | JC PD | Notice sent to all consignors Feb 25 |
| 2026-03-04 | 02:30 | 02:34 | web1-web4 rt1 rt2 job1 | pgbouncer pool size 20 to 30 | Y | N | 20 | 352 | PS |   |
| 2026-03-05 | 14:22 | 14:29 | web1-web4 | PHP-FPM pool exhausted, restarted | N | N | 380 | 2871 | JC | After 26-028 closed |
| 2026-03-07 | 02:05 | 02:13 | web2 | Memory alarm, node drained and rebooted | Y | N | 0 | 359 | AR | Kernel not changed |

## murray\_patching\_notes.eml

[Open the file](inputs/murray_patching_notes.eml) · email, 3 KB

```
From: Nicholas Murray <nmurray@saladocreekauction.com>
To: Justin Castillo <jcastillo@saladocreekauction.com>
Cc: Abebe Ramirez <aramirez@saladocreekauction.com>, Pedro Simpson <psimpson@saladocreekauction.com>
Date: Mon, 09 Mar 2026 18:26:41 -0500
Subject: Comal Ridge / patching, what I know

Justin,

Evelyn's note came to both of us. You own the answer. Everything I have is in
the folder: her Exhibit C, the Alamo Ridge advisory digest, Abebe's state
collection from this afternoon, the configs, Mei's sale calendar, our
maintenance log, the hourly traffic pull and the Gavelworks 7.4.3 files.

Where I think we are:

- OpenSSL is done. The automatic updates took it on Friday morning, the package
  report is green, so you can give her that one as closed.
- December's patch night went clean. I would use the same order and the same
  steps again for whatever needs a reboot. Timings are in the maintenance log.
- Settlement runs at 2 in the morning and has to be left alone. Be finished
  before it or start after it.
- Abebe rehearsed BidFrame 7.4.3 on staging on Sunday. Eight minutes start to
  finish, so I would tell her ten.

Abebe's notes from staging (240,000 bids, 412 open lots):

    bf down, stop gateway and closer ......... 1:05
    upgrade:schema, sections 1 to 3 .......... 0:06
    upgrade:schema, section 4 ................ 0:01
    ledger:resign ............................ 1:43
    switch current, restart PHP-FPM .......... 0:40
    cache:warm ............................... 2:20
    start gateway and closer, checks, bf up .. 2:00
                                        total  7:55

House rules, same as always. Two people on anything that touches the load
balancers or the database, and Pedro is one of them if it is the database. I
will sign for one notified interruption for the rest of March, not two. The
other consignors count these as well.

Who is around (nights are the early hours of the date shown):

    Wed Mar 11, midnight to 8 a.m.    you, Patrick Dubois, Pedro
    Wed Mar 11, 8 a.m. on             day crew, no changes without me
    Thu Mar 12, midnight to 6 a.m.    you, Patrick, Pedro
    Thu Mar 12, 5 p.m. to midnight    you, Abebe
    Fri Mar 13, midnight to 6 a.m.    Pedro, Abebe
    Sat Mar 14, midnight to 6 a.m.    Patrick, Pedro
    Sun Mar 15, midnight to 6 a.m.    you, Patrick, Pedro
    Mon Mar 16, midnight to 6 a.m.    you, Abebe
    Fri Mar 20, midnight to 6 a.m.    you, Patrick, Pedro

Pedro is in Denver from Sunday afternoon and cannot be reached until Thursday
the 19th.

You have my approval to start on any of it as soon as your plan is written. Put
your own name to the letter. I will read the run sheet Tuesday evening.

Nicholas

Nicholas Murray
Director of Information Technology
Salado Creek Auction Company
San Antonio, Texas
```

## platform\_configs\_2026-03-09.txt

[Open the file](inputs/platform_configs_2026-03-09.txt) · text, 9 KB

```
# Production web platform: configuration files as deployed, copied 2026-03-09
# One section per file. Comments stripped where they were only vendor boilerplate.

======================================================================
lb1 and lb2 (identical): /etc/haproxy/haproxy.cfg
======================================================================
global
    log 10.20.5.10:514 local0
    user haproxy
    group haproxy
    master-worker
    maxconn 20000
    stats socket /run/haproxy/admin.sock mode 660 level admin
    ssl-default-bind-options ssl-min-ver TLSv1.2
    tune.ssl.default-dh-param 2048

defaults
    mode http
    log global
    option httplog
    option forwardfor
    timeout connect 4s
    timeout client 60s
    timeout server 60s
    timeout tunnel 2h

frontend fe_bid
    bind 10.20.1.10:443 ssl crt /etc/haproxy/certs/bid.saladocreekauction.com.pem alpn h2,http/1.1
    bind 10.20.1.10:80
    http-request redirect scheme https unless { ssl_fc }
    stick-table type ip size 200k expire 2m store http_req_rate(60s)
    http-request track-sc0 src
    # 2025-08-19 JC  Comal Ridge portfolio system pulls /api/v2/lots/export
    #                every hour at :10, exempt from rate limit (ticket 4471)
    acl cref_feed src 198.51.100.64/28
    http-request deny deny_status 429 if { sc_http_req_rate(0) gt 180 } !cref_feed
    acl is_live path_beg /live/
    use_backend be_rt if is_live
    default_backend be_web

backend be_web
    balance leastconn
    cookie SRV insert indirect nocache httponly secure
    option httpchk GET /healthz
    default-server check inter 3s fall 3 rise 2 ssl verify required ca-file /etc/haproxy/ca-int.pem maxconn 400
    server web1 10.20.2.11:443 cookie w1
    server web2 10.20.2.12:443 cookie w2
    server web3 10.20.2.13:443 cookie w3
    server web4 10.20.2.14:443 cookie w4

backend be_rt
    balance leastconn
    option httpchk GET /live/healthz
    default-server check inter 3s fall 3 rise 2 ssl verify required ca-file /etc/haproxy/ca-int.pem maxconn 9000
    server rt1 10.20.2.21:8443
    server rt2 10.20.2.22:8443

======================================================================
lb1: /etc/keepalived/keepalived.conf
======================================================================
vrrp_script chk_haproxy {
    script "/usr/bin/pgrep haproxy"
    interval 2
    fall 2
    rise 2
}
vrrp_instance VI_BID {
    state MASTER
    interface ens192
    virtual_router_id 51
    priority 150
    advert_int 1
    virtual_ipaddress {
        10.20.1.10/24
    }
    track_script {
        chk_haproxy
    }
}

======================================================================
lb2: /etc/keepalived/keepalived.conf
======================================================================
vrrp_script chk_haproxy {
    script "/usr/bin/pgrep haproxy"
    interval 2
    fall 2
    rise 2
}
vrrp_instance VI_BID {
    state BACKUP
    interface ens192
    virtual_router_id 51
    priority 100
    advert_int 1
    virtual_ipaddress {
        10.20.1.10/24
    }
    track_script {
        chk_haproxy
    }
}

======================================================================
web1-web4 (identical): /etc/nginx/conf.d/bidframe.conf
======================================================================
server {
    listen 443 ssl;
    server_name bid.saladocreekauction.com;
    ssl_certificate     /etc/nginx/certs/int.crt;
    ssl_certificate_key /etc/nginx/certs/int.key;

    root /srv/bidframe/current/public;
    index index.php;

    set_real_ip_from 10.20.1.11;
    set_real_ip_from 10.20.1.12;
    real_ip_header X-Forwarded-For;

    # old feed address, still printed in the consignor handbook (KB-212)
    rewrite ^/feeds/lots\.csv$ /api/v2/lots/export?format=csv last;

    location = /healthz {
        access_log off;
        fastcgi_param SCRIPT_FILENAME $document_root/health.php;
        include fastcgi_params;
        fastcgi_pass unix:/run/php-fpm/bidframe.sock;
    }
    location / {
        try_files $uri /index.php?$query_string;
    }
    location = /index.php {
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $realpath_root$fastcgi_script_name;
        fastcgi_read_timeout 45s;
        fastcgi_pass unix:/run/php-fpm/bidframe.sock;
    }
}

======================================================================
web1-web4 (identical): /etc/php-fpm.d/bidframe.conf
======================================================================
[bidframe]
user = bidframe
group = bidframe
listen = /run/php-fpm/bidframe.sock
listen.acl_users = nginx
pm = static
pm.max_children = 60
pm.max_requests = 2000
request_terminate_timeout = 45s
php_admin_value[opcache.validate_timestamps] = 0
php_value[session.save_handler] = redis
php_value[session.save_path] = "sentinel://10.20.3.11:26379,10.20.3.12:26379,10.20.3.21:26379?master=bidsess"

======================================================================
web1-web4, rt1, rt2, job1 (identical): /etc/pgbouncer/pgbouncer.ini
======================================================================
[databases]
bidframe = host=10.20.4.11 port=5432 dbname=bidframe
[pgbouncer]
listen_addr = 127.0.0.1
listen_port = 6432
auth_type = scram-sha-256
auth_file = /etc/pgbouncer/userlist.txt
pool_mode = transaction
max_client_conn = 600
default_pool_size = 30
query_wait_timeout = 120
server_tls_sslmode = require
admin_users = pgbadmin

======================================================================
db1: /var/lib/pgsql/15/data/conf.d/20-site.conf
======================================================================
listen_addresses = '*'
ssl = on
ssl_cert_file = 'server.crt'
ssl_key_file = 'server.key'
max_connections = 400
shared_buffers = 16GB
effective_cache_size = 44GB
maintenance_work_mem = 1GB
wal_level = replica
max_wal_senders = 8
max_replication_slots = 8
wal_keep_size = 4GB
max_slot_wal_keep_size = 60GB
hot_standby = on
synchronous_commit = on
# 2026-01-20 PS  no accepted bid may be lost if db1 dies. Board request after
#                the Waco sale.
synchronous_standby_names = 'db2'

======================================================================
db2: /var/lib/pgsql/15/data/conf.d/20-site.conf
======================================================================
# same as db1 except:
# synchronous_standby_names is not set on this host
primary_conninfo = 'host=10.20.4.11 user=repl application_name=db2 sslmode=require'
primary_slot_name = 'db2_slot'

======================================================================
db3: /var/lib/pgsql/15/data/conf.d/20-site.conf
======================================================================
# same as db1 except:
# synchronous_standby_names is not set on this host
primary_conninfo = 'host=10.20.4.11 user=repl application_name=db3 sslmode=require'
primary_slot_name = 'db3_slot'
max_standby_streaming_delay = 900s

======================================================================
redis1 and redis2 (identical apart from the replicaof line Sentinel writes)
/etc/redis/redis.conf
======================================================================
bind 0.0.0.0
port 6379
protected-mode yes
maxmemory 6gb
maxmemory-policy volatile-lru
# 2026-01-22 AR  snapshots were causing 200 ms stalls at close of sale
save ""
appendonly no
repl-diskless-sync yes
tcp-keepalive 60

======================================================================
redis1, redis2, job1 (identical): /etc/redis/sentinel.conf
======================================================================
port 26379
sentinel monitor bidsess 10.20.3.11 6379 2
# 2026-01-22 AR  was 5000, flapped twice in January
sentinel down-after-milliseconds bidsess 60000
sentinel failover-timeout bidsess 120000
sentinel parallel-syncs bidsess 1

======================================================================
job1: crontab -l -u bidframe
======================================================================
# m h dom mon dow   command
# settlement: invoices, deposits and consignor statements for every sale that
# closed since the last run. Takes 30 to 35 min. Do not kill part way through,
# it posts to the bank file as it goes.
0 8 * * *     /usr/bin/php /srv/bidframe/current/bf settlement:run
*/5 * * * *   /usr/bin/php /srv/bidframe/current/bf mail:retry
40 10 * * *   /usr/bin/php /srv/bidframe/current/bf sitemap:build

======================================================================
all hosts: /etc/dnf/automatic.conf and timer override
======================================================================
[commands]
upgrade_type = default
random_sleep = 0
download_updates = yes
apply_updates = yes
[emitters]
emit_via = stdio
[base]
excludepkgs = kernel*,haproxy*,keepalived*,postgresql15*,redis*
# dnf-automatic.timer
[Timer]
OnCalendar=*-*-* 6:00
RandomizedDelaySec=60m
```

## sale\_calendar\_2026\_03-04.xlsx

[Open the file](inputs/sale_calendar_2026_03-04.xlsx) · Excel workbook, 9 KB

**Sheet: Sale calendar**

| Salado Creek Auction Company: sale calendar, March and April 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by Mei Carter, Auction Operations. Revised Monday, March 9, 2026. All times are local to the sale site. |   |   |   |   |   |   |   |   |
| Lots close in order, starting with lot 1 at the first closing time, at the pace shown. Soft close: a bid in the last 3 minutes of a lot adds 3 minutes to that lot. |   |   |   |   |   |   |   |   |
| Sale no. | Sale | Consignor | Sale site | Bidding opens | First lot closes | Lots | Lots closing per minute | Notes |
| 26-027 | Hill Country Ranch &amp; Hay Equipment | Various (31 consignors) | Fredericksburg, TX | 2026-02-24 12:00 | 2026-03-03 10:00 | 455 | 3 | Closed |
| 26-028 | Permian Basin Trucks &amp; Trailers | Various (18 consignors) | Midland, TX | 2026-02-25 12:00 | 2026-03-05 10:00 | 610 | 4 | Closed |
| 26-029 | Public Works Surplus | Five municipal consignors | Corpus Christi, TX | 2026-02-27 12:00 | 2026-03-07 09:00 | 388 | 3 | Closed |
| 26-031 | Mesilla Valley Farm Dispersal | Estate, single owner | Las Cruces, NM | 2026-03-02 12:00 | 2026-03-10 15:00 | 480 | 3 | Inspection by appointment |
| 26-032 | South Texas Contractors Sale | Various (44 consignors) | San Antonio, TX | 2026-03-03 12:00 | 2026-03-12 10:00 | 640 | 4 | Lots 211-236 are Comal Ridge. Lots 400-448 moved here from 26-029 |
| 26-033 | Pinal County Dealer Inventory Reduction | Two dealers | Casa Grande, AZ | 2026-03-05 12:00 | 2026-03-14 18:00 | 750 | 3 | Evening close at the dealers' request |
| 26-034A | Spring Repossession Sale, day 1 | Comal Ridge Equipment Finance | San Antonio, TX | 2026-03-06 12:00 | 2026-03-17 10:00 | 620 | 3 | Construction and trucks |
| 26-034B | Spring Repossession Sale, day 2 | Comal Ridge Equipment Finance | San Antonio, TX | 2026-03-06 12:00 | 2026-03-18 10:00 | 500 | 3 | Trailers, forklifts, farm |
| 26-035 | Golden Triangle Oilfield &amp; Marine | Various (22 consignors) | Beaumont, TX | 2026-03-11 12:00 | 2026-03-21 09:00 | 540 | 3 |   |
| 26-036 | South Plains Farm Equipment | Various (27 consignors) | Lubbock, TX | 2026-03-13 12:00 | 2026-03-24 10:00 | 410 | 3 |   |
| 26-037 | Borderland Trucks | Various (15 consignors) | El Paso, TX | 2026-03-16 12:00 | 2026-03-26 10:00 | 520 | 4 |   |
| 26-038 | Coastal Bend Construction | Various (19 consignors) | Victoria, TX | 2026-03-14 12:00 | 2026-03-28 09:00 | 330 | 3 | Bidding opened a week early for advertising |
| 26-039 | School Bus &amp; Fleet Surplus | Nine school districts | San Antonio, TX | 2026-03-18 12:00 | 2026-03-31 10:00 | 460 | 4 |   |
| 26-040 | Rio Grande Valley Spring Ag | Various (33 consignors) | Harlingen, TX | 2026-03-25 12:00 | 2026-04-07 10:00 | 590 | 3 |   |
| 26-041 | Comal Ridge April Trucks | Comal Ridge Equipment Finance | San Antonio, TX | 2026-04-01 12:00 | 2026-04-14 10:00 | 275 | 3 | Draft, lot count may change |

**Sheet: Past closings**

| How late past sales ran (Central time, from the lot closer) |   |   |   |   |   |
|---|---|---|---|---|---|
| Sale no. | Sale | Lots | Last lot scheduled (CT) | Last lot actually closed (CT) | Minutes over |
| 25-118 | Fall Contractors | 560 | 2025-10-07 12:20 | 2025-10-07 12:42 | 22 |
| 25-121 | Abilene Farm &amp; Ranch | 468 | 2025-10-14 12:36 | 2025-10-14 12:53 | 17 |
| 25-124 | West Texas Trucks | 780 | 2025-10-23 13:15 | 2025-10-23 13:59 | 44 |
| 25-127 | Comal Ridge Fall Repossession, day 1 | 600 | 2025-11-04 13:20 | 2025-11-04 13:51 | 31 |
| 25-128 | Comal Ridge Fall Repossession, day 2 | 510 | 2025-11-05 12:50 | 2025-11-05 13:16 | 26 |
| 25-131 | Waco Public Auction | 480 | 2025-11-15 11:40 | 2025-11-15 12:04 | 24 |
| 25-135 | Tucson Dealer Reduction | 828 | 2025-11-22 23:36 | 2025-11-23 00:28 | 52 |
| 25-138 | Year End Construction | 736 | 2025-12-04 13:04 | 2025-12-04 13:42 | 38 |
| 25-141 | December Tax Sale | 1000 | 2025-12-11 14:10 | 2025-12-11 14:51 | 41 |
| 26-003 | New Year Farm Sale | 330 | 2026-01-13 11:50 | 2026-01-13 11:59 | 9 |
| 26-008 | San Angelo Ranch Dispersal | 375 | 2026-01-15 12:05 | 2026-01-15 12:19 | 14 |
| 26-012 | Waco Contractors | 604 | 2026-01-17 12:31 | 2026-01-17 13:00 | 29 |
| 26-016 | Laredo Trucks | 598 | 2026-02-05 12:29 | 2026-02-05 13:02 | 33 |
| 26-020 | Winter Contractors Sale | 688 | 2026-02-12 12:52 | 2026-02-12 13:27 | 35 |
| 26-024 | Las Cruces Dairy | 366 | 2026-02-19 14:02 | 2026-02-19 14:14 | 12 |
| 26-027 | Hill Country Ranch &amp; Hay Equipment | 455 | 2026-03-03 12:31 | 2026-03-03 12:50 | 19 |
| 26-028 | Permian Basin Trucks &amp; Trailers | 610 | 2026-03-05 12:32 | 2026-03-05 13:08 | 36 |
| 26-029 | Public Works Surplus | 388 | 2026-03-07 11:09 | 2026-03-07 11:24 | 15 |
