# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BranchLink\_System\_Requirements\_Jan2026.pdf

[Open the file](inputs/BranchLink_System_Requirements_Jan2026.pdf) · PDF, 4 KB

```
BranchLink system requirements, January 2026
Page 1
BranchLink ERP Connector
System requirements and supported platforms. Document BL-SR-31, revised January 12, 2026
1. Supported combinations
Release
Status
Operating system (x86-64)
PHP
Database
ionCube Loader
5.2
Security fixes until
06/30/2026
Ubuntu 20.04, 22.04
RHEL 8, 9 and rebuilds
8.1, 8.2
MySQL 8.0
12.0 or later
5.3 (current)
Released 10/2025.
Supported until 18
months after 5.4
Ubuntu 22.04, 24.04
RHEL 9 and rebuilds
Debian 12
8.2, 8.3
MySQL 8.0, 8.4
LTS
13.3 or later
5.4 (planned)
Second half of 2026.
Dates can change
Ubuntu 24.04, 26.04
RHEL 9, 10 and rebuilds
8.3, 8.4
MySQL 8.4 LTS
14.4 or later
A site must be on one listed release with the operating system, PHP and database versions on the same row. We cannot take
support cases for other versions.
2. Not supported
MariaDB, Percona Server and Amazon Aurora. The connector uses MySQL features that behave differently there.
Thread-safe (ZTS) builds of PHP. ARM processors.
3. Web server
Any web server that runs PHP as an Apache module (prefork) or through PHP-FPM. Apache 2.4 and nginx 1.18 or later are
both tested.
4. Memory and network
branchlinkd: plan 1.2 GB. Connector to ERP: TCP 8443 over a private network or VPN. Round trip under 60 ms
recommended; price lookups slow down noticeably above 100 ms.
5. Upgrading from 5.2 to 5.3
5.3 uses the same configuration file and the same database tables as 5.2. No change is needed in applications that use
branchlink/client 5.2 or later.
5.3 adds support for MySQL accounts that use caching_sha2_password. Release 5.2 needs mysql_native_password, which
MySQL 8.4 turns off by default. When moving to 8.4, change the connector account after 5.3 is installed.
License keys are tied to the host name. Moving to a new server with the same host name does not need a new key. Otherwise
request one from the customer portal; keys are issued automatically.
5.2 and 5.3 must not both be connected to the same ERP company at the same time. Stop branchlinkd on the old server
before starting it on the new one.
```

## Caprock\_Cloud\_Proposal\_26-1140.pdf

[Open the file](inputs/Caprock_Cloud_Proposal_26-1140.pdf) · PDF, 4 KB

```
Proposal 26-1140
Page 1
Caprock Cloud Services
Lubbock, TX  |  Regions: Dallas and Phoenix  |  (806) 555-0119
Proposal 26-1140    February 5, 2026    Prices held through March 6, 2026
Hueco Irrigation Supply, attn. Lauren Howell    From: Marvin Stevens, Solutions
Virtual servers on our Dallas cluster with storage, backup and management added to fit. If the physical host fails, your server
restarts on another one, normally in under 10 minutes.
1. Virtual server (36-month commitment)
CV-8
CV-16
Processor
8 vCPU (dedicated threads, AMD EPYC 9354)
16 vCPU (dedicated threads, AMD EPYC 9354)
Memory
32 GB
64 GB
System disk
80 GB NVMe
80 GB NVMe
Network
2 TB out a month included
2 TB out a month included
List price, monthly
$290.00
$530.00
36-month commitment
10% off list
10% off list
Ready
Same day
Same day
2. Add-ons
Item
Unit
Price
NVMe block storage, triple replicated. Can be enlarged with the server running, not
reduced.
GB a month
$0.10
Traffic out over the 2 TB
GB
$0.05
Nightly backup to Phoenix, kept 30 days. Billed on what is stored. For web servers that
is usually 1.6 times the data protected.
GB stored a month
$0.05
Managed OS: patching, monitoring, 24/7 response (Ubuntu or RHEL family)
server a month
$125.00
Firewall with site-to-site VPN gateway
each a month
$38.00
Setup and one onboarding session
one time
$0.00
The 10% commitment discount applies to the virtual server only.
3. Service levels and terms
Availability 99.95% a month. Backup restore about 250 GB an hour.
SOC 2 Type II, report period ending September 30, 2025. Dallas and Phoenix data centers. Multi-factor sign-in on the
console.
Billed monthly from the day the server is created. Moving to a larger size during the commitment is allowed at any time and
the commitment carries over. Moving to a smaller size is not.
Moving the sites and data is done by the customer. Early termination: remaining server fees at 40%. Sales tax not included.
Marvin Stevens  |  mstevens@caprockcloudservices.com  |  (806) 555-0119
```

## FranklinPeak\_Quote\_FP-26-0217.pdf

[Open the file](inputs/FranklinPeak_Quote_FP-26-0217.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Quote FP-26-0217
Page 1
Franklin Peak Data Services
6140 Gateway Blvd East, El Paso, TX 79905  |  (915) 555-0142
Quote FP-26-0217    Date: February 4, 2026    Good through: February 27, 2026
For: Hueco Irrigation Supply, attn. Lauren Howell    Prepared by: Wanda Lynch, Account Manager
Reference: existing agreement FP-19-0388, server HSW01
1. Dedicated server options, 36-month term
Option A: keep HSW01
Option B: FP-R8
Option C: FP-R16
Processor
Intel Xeon E3-1240 v6
4 cores / 8 threads, 3.7 GHz
AMD EPYC 4344P
8 cores / 16 threads, 3.8 GHz
AMD EPYC 4564P
16 cores / 32 threads, 4.5 GHz
Memory
32 GB DDR4 ECC (up from 16 GB)
64 GB DDR5 ECC
128 GB DDR5 ECC
Storage
Existing 2 x 480 GB SATA SSD,
RAID 1
2 x 960 GB NVMe SSD, RAID 1
2 x 1.92 TB NVMe SSD, RAID 1
Network
1 Gbps port, 5 TB a month
1 Gbps port, 10 TB a month
10 Gbps port, 20 TB a month
Monthly
$239.00
$385.00
$565.00
One-time setup
$75.00
$250.00
$450.00
Ready
2 business days after order.
Two-hour shutdown to fit memory.
5 business days after signed order. In
stock.
5 to 6 weeks after signed order. Built
to order.
Traffic over the monthly allowance is $0.02 per GB. Option B can go to 128 GB memory later for $48.00 a month, one-hour
shutdown, no setup fee.
2. Services, any option
Service
What it covers
Monthly
Managed OS
Ubuntu, Debian or RHEL-family install, security patching, 24/7 monitoring
and response
$95.00
Managed firewall + VPN
Shared firewall pair, rate limiting, one site-to-site VPN tunnel
$25.00
Offsite backup, up to 250 GB
protected
Nightly, 30 daily copies kept, stored in our San Antonio facility. Priced on the
size of the data protected, not the copies.
$30.00
Offsite backup, up to 1 TB protected
Same
$65.00
Offsite backup, up to 2 TB protected
Same
$110.00
Your current bill for comparison: HSW01 $229.00, Managed OS $95.00, firewall + VPN $25.00, offsite backup 1 TB $65.00.
Total $414.00 a month.

--- page 2 of 2 ---
Quote FP-26-0217
Page 2
3. Service levels
Item
Commitment
Hardware failure
Failed part or whole server replaced within 4 hours, 24/7
Restore from San Antonio
About 200 GB an hour to a replacement server on our network
Power and network
99.95% a month, credit of 5% of monthly fee per hour below
Facility
El Paso, TX. SOC 2 Type II report dated October 2025, available on request
Control panel
Multi-factor sign-in required on all accounts
4. Terms
4.1 The 36-month term and billing start on the day the server is handed over, ready for your use.
4.2 Agreement FP-19-0388 for HSW01 ends March 31, 2026. It renews for 12 months at $229.00 a month unless we have
written notice at least 30 days before that date. Ordering Option B or C does not cancel it. Please send the notice separately
to contracts@franklinpeakdata.com.
4.3 HSW01 stays on and billed at the current rate through March 31, 2026, so both servers can run side by side during a
move.
4.4 Managed OS covers the operating system and packages from the operating system vendor or the official vendor
repositories you name on the order. Application code is yours.
4.5 Copying data and moving the sites to the new server is done by the customer. A private link between the two servers is
included at no charge.
4.6 Early termination: 50% of remaining monthly fees. Sales tax not included; your exemption and tax status are on file.
To order, reply with the option, services, operating system and any build instructions.
Wanda Lynch  |  wlynch@franklinpeakdata.com  |  (915) 555-0142 ext. 208
```

## Web\_Hosting\_Requirements\_v1.3.docx

[Open the file](inputs/Web_Hosting_Requirements_v1.3.docx) · Word document, 37 KB

#### Web Hosting Requirements

Hueco Irrigation Supply \| Version 1.3, September 9, 2025 \| Owner: Lauren Howell, Web and Digital Manager \| Reviewed: Alan Sims, Barbara Carpenter

Applies to any server that runs the public website or the contractor portal, whoever hosts it.

##### 1. Capacity

**1.1** Size for the busiest weekday hour expected in the last spring season inside the agreement term, not for an average day.

**1.2** CPU at or under 65% busy in that hour. Compare threads to threads: one vCPU counts as one thread.

**1.3** Memory at or under 80% committed in that hour, with no swapping. Include a database buffer pool large enough for the tables the sites read every day (data and index). Log and archive tables do not have to fit.

**1.4** File systems at or under 75% full at the end of the term. NVMe or equivalent storage, mirrored.

##### 2. Software support

**2.1** The operating system, web server, PHP and database must all be getting security fixes on go-live day and for at least 12 months after.

**2.2** If one of them runs out of support before the agreement ends, the recommendation says when it has to be upgraded.

**2.3** The ERP connector has to run on a combination its vendor supports.

##### 3. Recovery

**3.1** Back in service within 8 hours of a total server failure, including hardware replacement and restore.

**3.2** Lose no more than 24 hours of data. Daily backup kept 30 days, with the copy in a different city from the server.

##### 4. Security and location

**4.1** Data center in the United States with a current SOC 2 Type II report.

**4.2** Managed firewall, multi-factor sign-in on the provider control panel, and a site-to-site VPN to the HQ network on Doniphan Drive for the ERP connector.

**4.3** Operating system patching and monitoring done by the provider. We do not have the staff to cover nights.

##### 5. Cost and timing

**5.1** Compare offers on total cost over a 36-month term: server, patching, backup, firewall and VPN, storage, traffic and setup.

**5.2** No production server changes from March 16 through July 31.

**5.3** Cutovers are done on a Saturday night or Sunday. The old server stays available for at least one week after.

## hsw01\_inventory\_2026-02-06.txt

[Open the file](inputs/hsw01_inventory_2026-02-06.txt) · text, 7 KB

```
HSW01 - SERVER INVENTORY
Collected Fri 02/06/2026 16:20-16:55 MST by A. Sims (read-only, nothing changed)
Serves: www.huecoirrigation.com (WordPress) and pro.huecoirrigation.com (contractor portal + its database)
Dedicated server at Franklin Peak Data Services, El Paso. Installed June 2019. Agreement FP-19-0388.

======================================================================
1. HARDWARE
======================================================================
$ lscpu | egrep 'Model name|^CPU\(s\)|Thread|Core|MHz'
CPU(s):                          8
Thread(s) per core:              2
Core(s) per socket:              4
Model name:                      Intel(R) Xeon(R) CPU E3-1240 v6 @ 3.70GHz

$ free -m          (quiet Friday afternoon)
              total        used        free      shared  buff/cache   available
Mem:          15906       11214         391         212        4301        4120
Swap:          4095           0        4095

$ cat /proc/mdstat
md1 : active raid1 sda2[0] sdb2[1]      462908416 blocks super 1.2 [2/2] [UU]
md0 : active raid1 sda1[0] sdb1[1]      4190208 blocks super 1.2 [2/2] [UU]   (swap)

$ smartctl -a /dev/sda | egrep 'Model|Hours|Used|Reallocated'      (sdb within 1% of this)
Device Model:     INTEL SSDSC2KB480G8        (480 GB SATA)
Reallocated_Sector_Ct      14
Power_On_Hours             58241
Percentage Used            71%

$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/md1        434G  281G  132G  69% /

$ du -sh  (what is using it)
 14G   operating system, packages, home
 46G   /var/lib/mysql   (37G tables, 9G binary logs)
104G   /srv/portal/storage/documents    invoice + proof-of-delivery PDFs, 7 yr retention
 98G   /srv/portal/public/media         product photos, spec sheets
 11G   /var/www/wordpress/wp-content
  8G   /var/log

======================================================================
2. SOFTWARE
======================================================================
Ubuntu 20.04.6 LTS   kernel 5.4.0-216-generic   up 124 days   (Ubuntu Pro / ESM: not attached)
Apache 2.4.41        MPM prefork, PHP runs as mod_php inside Apache
PHP 8.2.29           from the ondrej PPA. PPA no longer builds for 20.04, so no more updates on this box
MySQL 8.0.42         Ubuntu package
memcached 1.5.22     sessions and page fragments
ionCube Loader 13.0.2
BranchLink 5.2.1     ERP connector (PHP module + branchlinkd daemon). On maintenance thru 10/31/2026,
                     new releases included
WordPress 6.9        PHP 7.4 or later
Portal 4.11          Laravel, see composer.json below

$ cat /srv/portal/composer.json   (require section)
    "php": "^8.2",
    "ext-bcmath": "*", "ext-gd": "*", "ext-intl": "*", "ext-memcached": "*", "ext-pdo_mysql": "*",
    "branchlink/client": "^5.2",
    "barryvdh/laravel-dompdf": "^3.1",
    "laravel/framework": "^12.0",
    "laravel/sanctum": "^4.0"

$ find /srv/portal /var/www -name .htaccess | wc -l
9          (portal: front controller, 212 redirects from the 2021 site, basic auth on /vendor-docs;
            WordPress: permalinks, uploads lockdown, 2 plugins that write their own rules)

======================================================================
3. APACHE
======================================================================
$ grep -v '#' /etc/apache2/mods-enabled/mpm_prefork.conf
    StartServers             10
    MinSpareServers          10
    MaxSpareServers          20
    MaxRequestWorkers       100
    MaxConnectionsPerChild 2000
KeepAlive On, KeepAliveTimeout 5

Private memory per apache2 process (smaps Pss, 22 processes):  avg 88 MB, max 131 MB

$ zgrep -c 'server reached MaxRequestWorkers' /var/log/apache2/error.log*      (kept since March 2025)
  2025-03: 8    2025-04: 34   2025-05: 31   2025-06: 20   2025-07: 2
  2025-08: 4 (crawler)        2025-09 to 2026-02: 0

Access log, week of 04/14/2025, both sites, by type of request:
  images, css, js, fonts, PDFs       69%   median    6 ms
  portal pages (PHP)                 19%   median  410 ms
  portal API / price lookups (PHP)    9%   median  290 ms
  WordPress pages (PHP)               3%   median  350 ms

======================================================================
4. MYSQL
======================================================================
innodb_buffer_pool_size     6G        mysqld resident 6.9 GB
innodb_flush_log_at_trx_commit 1      max_connections 200 (high-water 118)
Buffer pool hit rate, quiet week 99.6%;  04/14-04/18/2025 6-8 am 93.8%

Table size, data + index, GB
  table                   02/2026     02/2025   use
  audit_log                   7.80        5.60   log - written, read only by nightly report
  order_lines_archive         6.60        6.60   archive - orders before 2021, frozen
  api_request_log             5.10        3.30   log - written, read only when debugging
  order_lines                 4.90        3.90   portal/website
  price_matrix                4.60        4.40   portal/website
  invoices                    2.60        2.00   portal/website
  inventory_snapshot          1.70        1.50   portal/website
  orders                      1.50        1.20   portal/website
  products                    0.90        0.80   portal/website
  wp_hueco (all tables)       0.60        0.40   portal/website
  customers                   0.40        0.35   portal/website
  cart_items                  0.30        0.25   portal/website
  TOTAL                      37.00       30.30

$ mysql -e "select user, plugin from mysql.user"      (application accounts)
  portal_app     caching_sha2_password
  wp_hueco       caching_sha2_password
  branchlink     mysql_native_password
  report_ro      mysql_native_password

======================================================================
5. OTHER PROCESSES (resident memory)
======================================================================
branchlinkd    0.95 GB     talks to the ERP at HQ over the site-to-site VPN
memcached      0.9 GB      (-m 1024)
OS, monitoring agent, cron jobs, ssh   about 0.9 GB

======================================================================
6. EVENTS, for anyone reading the metrics export
======================================================================
07/12-07/13/2025  Monitoring agent down 20 hours, blank rows. Server was up.
08/16-08/17/2025  Scraper hammered product pages Sat 10 pm - Sun 2 am. Blocked at the Franklin Peak
                  firewall Sunday morning, rate limit in place since. Not customer traffic.
10/05/2025        Kernel reboot, 5 am Sunday.
nightly 1-3 am    Backup and catalog sync from the ERP.

Metrics export: hourly averages, local time (so one hour is skipped 03/09 and one repeats 11/02).
apache_busy_max is the highest reading in the hour. cpu_busy_pct is across all 8 threads and does not
include iowait. resp_p95_ms is 95th percentile page time, PHP requests only. Sizes from df are GiB.
```

## hsw01\_metrics\_hourly\_2025-01\_to\_2026-01.csv

[Open the file](inputs/hsw01_metrics_hourly_2025-01_to_2026-01.csv) · CSV table, 624 KB

| ts\_local | requests | cpu\_busy\_pct | iowait\_pct | load15 | mem\_used\_mb | swap\_used\_mb | apache\_busy\_max | disk\_util\_pct | disk\_used\_gb | net\_out\_gb | resp\_p95\_ms |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-01-01 00:00 | 689 | 3.2 | 0.7 | 0.29 | 10154 | 0 | 8 | 2.5 | 211.6 | 0.03 | 275 |
| 2025-01-01 01:00 | 594 | 11.3 | 6.9 | 1.25 | 10345 | 0 | 8 | 33.9 | 211.6 | 0.03 | 227 |
| 2025-01-01 02:00 | 507 | 11.9 | 6.6 | 1.28 | 10067 | 0 | 8 | 33.6 | 211.6 | 0.02 | 187 |
| 2025-01-01 03:00 | 492 | 1.6 | 0.8 | 0.17 | 10189 | 0 | 8 | 3.4 | 211.6 | 0.02 | 228 |
| 2025-01-01 04:00 | 696 | 3.2 | 1.3 | 0.32 | 10273 | 0 | 8 | 4.0 | 211.6 | 0.03 | 217 |
| 2025-01-01 05:00 | 1779 | 1.9 | 0.6 | 0.18 | 10441 | 0 | 9 | 3.9 | 211.6 | 0.09 | 232 |
| 2025-01-01 06:00 | 3867 | 5.9 | 0.6 | 0.5 | 10489 | 0 | 11 | 3.0 | 211.6 | 0.18 | 272 |
| 2025-01-01 07:00 | 4676 | 3.7 | 0.8 | 0.33 | 10508 | 0 | 12 | 5.0 | 211.6 | 0.21 | 235 |
| 2025-01-01 08:00 | 5113 | 4.3 | 0.8 | 0.39 | 10309 | 0 | 13 | 3.8 | 211.6 | 0.25 | 259 |
| 2025-01-01 09:00 | 5397 | 4.8 | 0.7 | 0.42 | 10917 | 0 | 13 | 3.8 | 211.6 | 0.25 | 226 |
| 2025-01-01 10:00 | 5157 | 4.0 | 0.6 | 0.35 | 10534 | 0 | 12 | 5.2 | 211.6 | 0.23 | 247 |
| 2025-01-01 11:00 | 4872 | 3.4 | 0.7 | 0.31 | 10627 | 0 | 12 | 5.3 | 211.6 | 0.23 | 255 |
| 2025-01-01 12:00 | 4809 | 6.3 | 0.6 | 0.53 | 10748 | 0 | 12 | 8.1 | 211.6 | 0.23 | 226 |
| 2025-01-01 13:00 | 3817 | 4.8 | 0.6 | 0.41 | 10529 | 0 | 11 | 4.2 | 211.6 | 0.18 | 256 |
| 2025-01-01 14:00 | 3864 | 3.3 | 0.7 | 0.3 | 10451 | 0 | 11 | 3.0 | 211.6 | 0.17 | 225 |
| 2025-01-01 15:00 | 3530 | 2.9 | 0.8 | 0.28 | 10294 | 0 | 11 | 6.2 | 211.6 | 0.16 | 212 |
| 2025-01-01 16:00 | 3487 | 4.6 | 1.0 | 0.42 | 10924 | 0 | 11 | 2.8 | 211.6 | 0.16 | 267 |
| 2025-01-01 17:00 | 3301 | 4.5 | 0.9 | 0.41 | 10632 | 0 | 11 | 3.0 | 211.6 | 0.14 | 223 |
| 2025-01-01 18:00 | 3329 | 3.9 | 0.6 | 0.34 | 10309 | 0 | 11 | 3.1 | 211.6 | 0.15 | 263 |
| 2025-01-01 19:00 | 3023 | 3.4 | 0.6 | 0.3 | 10538 | 0 | 11 | 2.7 | 211.6 | 0.14 | 233 |
| 2025-01-01 20:00 | 2959 | 5.0 | 1.0 | 0.45 | 10429 | 0 | 10 | 3.6 | 211.6 | 0.13 | 230 |
| 2025-01-01 21:00 | 2479 | 4.8 | 0.8 | 0.43 | 10321 | 0 | 10 | 3.8 | 211.6 | 0.12 | 240 |
| 2025-01-01 22:00 | 1505 | 4.6 | 0.7 | 0.4 | 10285 | 0 | 9 | 3.3 | 211.6 | 0.07 | 220 |
| 2025-01-01 23:00 | 1059 | 5.3 | 0.8 | 0.47 | 10416 | 0 | 8 | 2.6 | 211.6 | 0.05 | 223 |
| 2025-01-02 00:00 | 2088 | 4.0 | 0.5 | 0.35 | 10281 | 0 | 10 | 2.7 | 211.6 | 0.1 | 230 |
| 2025-01-02 01:00 | 2029 | 11.0 | 6.9 | 1.23 | 10601 | 0 | 9 | 34.0 | 211.6 | 0.1 | 245 |
| 2025-01-02 02:00 | 1827 | 8.8 | 7.0 | 1.05 | 10552 | 0 | 9 | 37.0 | 211.6 | 0.08 | 223 |
| 2025-01-02 03:00 | 2073 | 4.1 | 0.6 | 0.36 | 10214 | 0 | 9 | 3.6 | 211.6 | 0.09 | 241 |
| 2025-01-02 04:00 | 5736 | 6.7 | 0.8 | 0.57 | 10743 | 0 | 13 | 4.9 | 211.7 | 0.27 | 224 |
| 2025-01-02 05:00 | 21171 | 16.1 | 1.0 | 1.34 | 11541 | 0 | 29 | 9.1 | 211.7 | 0.95 | 219 |
| 2025-01-02 06:00 | 42083 | 27.8 | 2.2 | 2.33 | 13125 | 0 | 51 | 18.0 | 211.7 | 1.76 | 301 |
| 2025-01-02 07:00 | 44064 | 27.5 | 2.3 | 2.31 | 13281 | 0 | 48 | 18.9 | 211.7 | 2.09 | 300 |
| 2025-01-02 08:00 | 38198 | 24.0 | 2.1 | 2.02 | 12535 | 0 | 47 | 16.3 | 211.7 | 1.79 | 309 |
| 2025-01-02 09:00 | 29806 | 20.2 | 1.6 | 1.7 | 12346 | 0 | 36 | 12.1 | 211.7 | 1.44 | 232 |
| 2025-01-02 10:00 | 27524 | 18.5 | 1.5 | 1.56 | 12028 | 0 | 34 | 11.7 | 211.7 | 1.24 | 311 |
| 2025-01-02 11:00 | 24639 | 18.7 | 1.3 | 1.56 | 11693 | 0 | 30 | 11.5 | 211.7 | 1.08 | 269 |
| 2025-01-02 12:00 | 23091 | 17.5 | 1.1 | 1.45 | 11779 | 0 | 31 | 9.6 | 211.7 | 1.02 | 243 |
| 2025-01-02 13:00 | 25697 | 18.2 | 1.1 | 1.51 | 12123 | 0 | 33 | 12.0 | 211.7 | 1.14 | 249 |
| 2025-01-02 14:00 | 24040 | 15.8 | 1.0 | 1.31 | 11746 | 0 | 30 | 11.7 | 211.7 | 1.18 | 235 |
| 2025-01-02 15:00 | 24093 | 14.8 | 1.3 | 1.25 | 11841 | 0 | 31 | 11.8 | 211.7 | 1.04 | 258 |
| 2025-01-02 16:00 | 19117 | 12.7 | 1.1 | 1.07 | 11675 | 0 | 25 | 9.4 | 211.7 | 0.94 | 271 |
| 2025-01-02 17:00 | 14570 | 10.1 | 0.8 | 0.85 | 11209 | 0 | 22 | 7.2 | 211.7 | 0.66 | 264 |
| 2025-01-02 18:00 | 11601 | 10.0 | 0.7 | 0.83 | 11214 | 0 | 19 | 6.6 | 211.7 | 0.5 | 274 |
| 2025-01-02 19:00 | 11233 | 9.0 | 0.7 | 0.75 | 11043 | 0 | 19 | 6.4 | 211.7 | 0.54 | 258 |
| 2025-01-02 20:00 | 10135 | 9.0 | 1.0 | 0.77 | 10977 | 0 | 18 | 7.3 | 211.7 | 0.47 | 264 |
| 2025-01-02 21:00 | 8399 | 7.3 | 0.6 | 0.61 | 10568 | 0 | 16 | 5.6 | 211.8 | 0.42 | 266 |
| 2025-01-02 22:00 | 6264 | 6.2 | 1.1 | 0.55 | 10672 | 0 | 14 | 4.6 | 211.8 | 0.28 | 263 |
| 2025-01-02 23:00 | 3773 | 3.1 | 0.9 | 0.29 | 10477 | 0 | 11 | 3.4 | 211.8 | 0.16 | 268 |
| 2025-01-03 00:00 | 1949 | 3.5 | 0.5 | 0.31 | 10524 | 0 | 9 | 2.6 | 211.8 | 0.09 | 189 |
| 2025-01-03 01:00 | 1905 | 9.6 | 6.5 | 1.1 | 10339 | 0 | 9 | 34.5 | 211.8 | 0.09 | 246 |
| 2025-01-03 02:00 | 1561 | 11.0 | 6.6 | 1.21 | 10238 | 0 | 9 | 34.1 | 211.8 | 0.07 | 272 |
| 2025-01-03 03:00 | 1818 | 5.4 | 0.8 | 0.47 | 10345 | 0 | 9 | 2.4 | 211.8 | 0.08 | 215 |
| 2025-01-03 04:00 | 5113 | 5.3 | 0.5 | 0.45 | 10689 | 0 | 13 | 5.8 | 211.8 | 0.25 | 249 |
| 2025-01-03 05:00 | 18227 | 13.9 | 0.9 | 1.16 | 11503 | 0 | 25 | 8.7 | 211.8 | 0.88 | 285 |
| 2025-01-03 06:00 | 40799 | 25.6 | 1.8 | 2.14 | 12887 | 0 | 52 | 17.7 | 211.8 | 1.86 | 300 |
| 2025-01-03 07:00 | 41709 | 26.1 | 2.3 | 2.2 | 13337 | 0 | 46 | 17.4 | 211.8 | 2.01 | 334 |
| 2025-01-03 08:00 | 33424 | 20.9 | 1.8 | 1.76 | 12367 | 0 | 40 | 15.3 | 211.8 | 1.58 | 292 |
| 2025-01-03 09:00 | 24677 | 14.7 | 1.3 | 1.24 | 12000 | 0 | 31 | 11.3 | 211.8 | 1.16 | 292 |
| 2025-01-03 10:00 | 24889 | 17.1 | 1.2 | 1.43 | 12050 | 0 | 32 | 10.9 | 211.8 | 1.18 | 283 |

… (9,445 more rows in the original file)

## portal\_order\_forecast\_2026-2028.xlsx

[Open the file](inputs/portal_order_forecast_2026-2028.xlsx) · Excel workbook, 12 KB

**Sheet: Actuals**

| Portal orders and accounts - actuals |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: BranchLink order export, portal channel only (counter and phone orders excluded) |   |   |   |   |   |   |
| Month | 2023 orders | 2024 orders | 2025 orders | 2024 vs 2023 | 2025 vs 2024 | Active accounts, month-end 2025 |
| Jan | 3300 | 4158 | 5014 | 0.26 | 0.2059 | 2017 |
| Feb | 4235 | 5341 | 6362 | 0.2612 | 0.1912 | 2029 |
| Mar | 6449 | 7738 | 9254 | 0.1999 | 0.1959 | 2041 |
| Apr | 7811 | 9586 | 11568 | 0.2272 | 0.2068 | 2066 |
| May | 7762 | 9364 | 10990 | 0.2064 | 0.1736 | 2091 |
| Jun | 6792 | 8145 | 9833 | 0.1992 | 0.2072 | 2116 |
| Jul | 6103 | 7647 | 8965 | 0.253 | 0.1724 | 2141 |
| Aug | 5861 | 7054 | 8483 | 0.2035 | 0.2026 | 2166 |
| Sep | 5323 | 6506 | 7905 | 0.2222 | 0.215 | 2197 |
| Oct | 4910 | 6158 | 7326 | 0.2542 | 0.1897 | 2228 |
| Nov | 4012 | 4807 | 5784 | 0.1982 | 0.2032 | 2253 |
| Dec | 3235 | 4029 | 4916 | 0.2454 | 0.2202 | 2278 |
| Total | 65793 | 80533 | 96400 | 0.224 | 0.197 |   |

**Sheet: Forecast 2026-28**

| Portal order forecast 2026-2028 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Approved by R. Marshall 01/22/2026 - same numbers as the sales plan |   |   |   |   |   |   |   |   |   |   |
| Growth from existing branches | 2026 | 2027 | 2028 |   |   |   |   |   |   |   |
| Over prior year | 0.15 | 0.12 | 0.1 |   |   |   |   |   |   |   |
| New branch, orders per average month |   |   |   |   |   |   |   |   |   |   |
| Alamogordo (opens Jun 2026) | 110 | 230 | 270 |   |   |   |   |   |   |   |
| Midland (opens Feb 2027) | 0 | 190 | 360 |   |   |   |   |   |   |   |
| Month | 2025 actual | 2026 existing | 2027 existing | 2028 existing | New branches 2026 | New branches 2027 | New branches 2028 | 2026 total | 2027 total | 2028 total |
| Jan | 5014 | 5766 | 6458 | 7104 | 0 | 144 | 393 | 5766 | 6602 | 7497 |
| Feb | 6362 | 7316 | 8194 | 9013 | 0 | 333 | 499 | 7316 | 8527 | 9512 |
| Mar | 9254 | 10642 | 11919 | 13111 | 0 | 484 | 726 | 10642 | 12403 | 13837 |
| Apr | 11568 | 13303 | 14899 | 16389 | 0 | 605 | 907 | 13303 | 15504 | 17296 |
| May | 10990 | 12638 | 14155 | 15571 | 0 | 575 | 862 | 12638 | 14730 | 16433 |
| Jun | 9833 | 11308 | 12665 | 13932 | 135 | 514 | 771 | 11443 | 13179 | 14703 |
| Jul | 8965 | 10310 | 11547 | 12702 | 123 | 469 | 703 | 10433 | 12016 | 13405 |
| Aug | 8483 | 9755 | 10926 | 12019 | 116 | 444 | 665 | 9871 | 11370 | 12684 |
| Sep | 7905 | 9091 | 10182 | 11200 | 108 | 413 | 620 | 9199 | 10595 | 11820 |
| Oct | 7326 | 8425 | 9436 | 10380 | 100 | 383 | 575 | 8525 | 9819 | 10955 |
| Nov | 5784 | 6652 | 7450 | 8195 | 79 | 302 | 454 | 6731 | 7752 | 8649 |
| Dec | 4916 | 5653 | 6331 | 6964 | 67 | 257 | 386 | 5720 | 6588 | 7350 |
| Total | 96400 | 110859 | 124162 | 136580 | 728 | 4923 | 7561 | 111587 | 129085 | 144141 |
| vs prior year |   |   |   |   |   |   |   | 0.1575 | 0.1568 | 0.1166 |

**Sheet: Notes**

- Notes from Roger Marshall, 01/22/2026
- Busy season is mid-March through end of July. Contractors order before they roll out, so 6 to 8 am is when it has to work.
- New branch orders are spread across the year the same way as the existing branches.
- No forecast past 2028. If you need early 2029, carry the 2028 month.
- When Lauren and I compared them last fall, portal and website traffic was rising at about the same rate as portal orders.
- Counter staff also use the portal to look up prices. That is already in the traffic numbers, not in the orders.

## version\_support\_dates.csv

[Open the file](inputs/version_support_dates.csv) · CSV table, 1 KB

| component | version | released | bug\_fixes\_until | security\_fixes\_until | note |
|---|---|---|---|---|---|
| Ubuntu LTS | 20.04 | 2020-04 | 2025-05 | 2025-05 | Standard support. Later fixes only with Ubuntu Pro (ESM) |
| Ubuntu LTS | 22.04 | 2022-04 | 2027-04 | 2027-04 | Standard support. Ships PHP 8.1 and MySQL 8.0 |
| Ubuntu LTS | 24.04 | 2024-04 | 2029-04 | 2029-04 | Standard support. Ships PHP 8.3 / MySQL 8.0 / Apache 2.4.58 / nginx 1.24 |
| PHP | 8.2 | 2022-12 | 2024-12-31 | 2026-12-31 | php.net dates |
| PHP | 8.3 | 2023-11 | 2025-12-31 | 2027-12-31 | php.net dates |
| PHP | 8.4 | 2024-11 | 2026-12-31 | 2028-12-31 | php.net dates |
| PHP | 8.5 | 2025-11 | 2027-12-31 | 2029-12-31 | php.net dates |
| MySQL | 8.0 | 2018-04 | 2026-04 | 2026-04 | Oracle end of life. No fixes after this |
| MySQL | 8.4 LTS | 2024-04 | 2029-04 | 2032-04 | Premier then extended support. Oracle has an apt repo for Ubuntu 22.04 and 24.04 |
| MariaDB | 10.11 LTS | 2023-02 | 2028-02 | 2028-02 |   |
| MariaDB | 11.4 LTS | 2024-05 | 2029-05 | 2029-05 |   |
| Apache httpd | 2.4 | 2012-02 | open | open | No end date announced |
| nginx | 1.28 stable | 2025-04 | until next stable | until next stable | New stable branch about every April |
