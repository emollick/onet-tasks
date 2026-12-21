# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Coop\_dates\_March\_2026.docx

[Open the file](inputs/Coop_dates_March_2026.docx) · Word document, 37 KB

#### Co-op dates, March 2026

Piscataquis Maple Producers Cooperative. Office copy, Betty H.

| When                         | What                                                                                          | For the website people                                     |
|------------------------------|-----------------------------------------------------------------------------------------------|------------------------------------------------------------|
| Sun 1                        | Sap run reports start, posted weekly on the main site                                         | \-                                                         |
| Thu 12, 6 to 9 am            | Morning TV piece from the Franklin sugarhouse                                                 | Shop will be busy                                          |
| Fri 13, 8 am to Tue 17, 5 pm | Spring wholesale order book open. Stores order at all hours, some of the big ones overnight   | Wholesale portal has to stay up the whole time, nights too |
| Mon 16                       | Bottle and label order deadline for members                                                   | Lots of label downloads during the day                     |
| Wed 18, noon to Mon 23, noon | FREEZE. Maple Weekend orders, then the weekend itself (Sat 21 and Sun 22, Maine Maple Sunday) | No changes to anything, please                             |
| Mon 23, 2 pm                 | Board meeting, Dover-Foxcroft                                                                 | \-                                                         |
| Tue 24, 8 am to Thu 26, 8 pm | FREEZE. Online voting for directors, on the members’ page                                     | No changes to anything, please                             |
| Fri 27                       | Results posted. Office closes at noon                                                         | \-                                                         |
| Tue 31                       | Quarter end, member statements go out by post                                                 | \-                                                         |

## MH-20418\_Schedule\_B\_Maintenance.pdf

[Open the file](inputs/MH-20418_Schedule_B_Maintenance.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Managed Hosting Agreement MH-20418, Schedule B, rev. 3 (1 July 2025)
Page 1
Schedule B: Maintenance and Updates
Managed Hosting Agreement MH-20418
Kenduskeag Communications, Bangor, Maine (“Kenduskeag”)
Piscataquis Maple Producers Cooperative, Dover-Foxcroft, Maine (“the Customer”)
B1. What is covered
B1.1 Kenduskeag applies updates to the Customer’s servers in a monthly round. The round covers the
operating system, web and application servers, language runtimes, databases, and the WordPress core,
plugins and theme.
B1.2 Moving to a new major version or a new module stream is not part of the monthly round.
Kenduskeag quotes for it separately.
B2. Time limits
B2.1 Each update is applied to production within the limit below, counted in calendar days from the
day the fix was released. The last day counts.
Severity
Internet-facing servers and sites
Internal servers
Critical
7 days
7 days
Important
14 days
30 days
Moderate or Low
End of the month of the round
End of the month of the round
B2.2 A server is internet-facing if it takes public traffic, whether directly or through the load balancers.
B3. Maintenance windows
B3.1 Production work is done on Tuesday, Wednesday and Thursday mornings between 00:30 and
04:30 Eastern time. Work is planned to finish by 03:30. The last hour is kept for backing out.
B3.2 Staging work is done Monday to Friday between 09:00 and 16:00.
B4. Staging first
B4.1 Every update goes to staging before production. It runs there for at least 72 hours, or at least 24
hours if it is Critical.
B5. Keeping the sites up
B5.1 Only one production server is out of service at a time. At least two web pool servers stay in
service throughout.
B5.2 Each server is rebooted no more than once in a round.
B5.3 Planned outage is limited to 30 minutes for each site in a calendar month, counting all planned
work in that month.

--- page 2 of 2 ---
Managed Hosting Agreement MH-20418, Schedule B, rev. 3 (1 July 2025)
Page 2
B6. Notice
B6.1 The Customer has at least 72 hours’ notice of any planned outage, or 24 hours where the work is
for a Critical update. Kenduskeag supplies the wording and the Customer passes it on to its users.
B7. Customer freezes
B7.1 The Customer may name up to ten days in a month when no production changes are made. Where
a time limit in B2 would fall inside a freeze, the update is applied before the freeze starts.
```

## PMPC\_hosting\_record.xlsx

[Open the file](inputs/PMPC_hosting_record.xlsx) · Excel workbook, 12 KB

**Sheet: Servers**

| Servers |   |   |   |   |   |
|---|---|---|---|---|---|
| Account 20418  \|  Piscataquis Maple Producers Cooperative  \|  updated 9 Mar 2026, K. Cruz |   |   |   |   |   |
| Server | Role | OS | Exposure | In service | Notes |
| pmpc-lb01 | Load balancer (HAProxy, keepalived) | Rocky Linux 9.7 | Internet-facing | Yes | Normally holds the shared address. Pair with lb02 |
| pmpc-lb02 | Load balancer (HAProxy, keepalived) | Rocky Linux 9.7 | Internet-facing | Yes | Standby |
| pmpc-web01 | Web pool (nginx, PHP-FPM 8.3) | Rocky Linux 9.7 | Internet-facing | Yes | Serves shop, www and map |
| pmpc-web02 | Web pool (nginx, PHP-FPM 8.3) | Rocky Linux 9.7 | Internet-facing | Yes | As web01 |
| pmpc-web03 | Web pool (nginx, PHP-FPM 8.3) | Rocky Linux 9.7 | Internet-facing | Yes | As web01 |
| pmpc-web04 | Web pool | Rocky Linux 9.6 | Internet-facing | No | Extra node for the holidays. Retired 26 Feb 2026, VM deleted. Still to come off the update tool |
| pmpc-app01 | Wholesale portal (Tomcat 10.1, Java 21) | Rocky Linux 9.7 | Internet-facing | Yes | Single server |
| pmpc-img01 | Media server (nginx) | Rocky Linux 9.7 | Internet-facing | Yes | Single server. Product photos, label artwork, forms |
| pmpc-db01 | MariaDB 10.11 | Rocky Linux 9.7 | Internal | Yes | PRIMARY since the 24 Feb round. Either server can hold the role; we leave it where it lands |
| pmpc-db02 | MariaDB 10.11 | Rocky Linux 9.7 | Internal | Yes | REPLICA since the 24 Feb round |
| pmpc-cache01 | Redis 7.2 (shop sessions and carts) | Rocky Linux 9.7 | Internal | Yes | Single server. Not rebooted on 24 Feb |
| pmpc-stg01 | Staging: shop, www, map, with own database and Redis | Rocky Linux 9.7 | Internal | Yes | VPN only |
| pmpc-stg02 | Staging: wholesale portal | Rocky Linux 9.7 | Internal | Yes | VPN only |

**Sheet: Sites**

| Sites and what they depend on |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account 20418  \|  Piscataquis Maple Producers Cooperative  \|  updated 9 Mar 2026, K. Cruz |   |   |   |   |   |   |
| Site | Address | Used by | Runs on | Uses database | Uses Redis | Notes |
| Shop | shop.piscataquismaple.com | Public | web01-03 | Yes | Yes | WordPress + WooCommerce. Product photos come from the media server. Pages still load without it, with blank photos |
| Main site | www.piscataquismaple.com | Public, members | web01-03 | Yes | No | WordPress. Members' page is here, including online voting |
| Sugarhouse map | map.piscataquismaple.com | Public | web01-03 | Yes | No | Small PHP application. Not part of the WordPress releases |
| Wholesale portal | wholesale.piscataquismaple.com | Stores, distributors | app01 | Yes | No | Java application. Keeps its own sign-ins |
| Media | media.piscataquismaple.com | Shop pages, members | img01 | No | No | Members download label artwork and forms from here |

**Sheet: Nightly jobs**

| Scheduled jobs (Eastern time) |   |   |   |   |   |
|---|---|---|---|---|---|
| Account 20418  \|  Piscataquis Maple Producers Cooperative  \|  updated 9 Mar 2026, K. Cruz |   |   |   |   |   |
| Job | Days | Start | End | Runs on | Keep clear while it runs |
| Log rotation | Daily | 00:05 | 00:10 | All servers | - |
| Database backup | Daily | 01:00 | 01:45 | Whichever database server is the replica | Restart of the replica, database switchover, WordPress release |
| Wholesale order export to warehouse | Daily | 02:00 | 02:40 | app01, reading the primary database | Restart of app01 or the primary, database switchover |
| Media file snapshot | Daily | 03:15 | 03:45 | img01 | Restart of img01 |
| Certificate renewal check | Daily | 04:45 | 04:50 | lb01, lb02 | - |
| Shop search index rebuild | Sunday | 03:00 | 04:10 | web01 | Restart of web01 |

**Sheet: Step times**

| Step times for planning |   |   |   |   |
|---|---|---|---|---|
| Averages from the last six rounds. One engineer, one step at a time. Each server step includes the VM snapshot, all pending updates, one reboot and checks. |   |   |   |   |
| Step | Minutes to allow | Minutes site is down | Who is affected | What they see |
| Load balancer, standby member | 15 | 0 | Nobody |   |
| Move shared address between load balancers | 5 | 0 | Nobody | Under 5 seconds, browsers retry. Not logged as an outage |
| Web pool node (drain, update, reboot, check, return to pool) | 25 | 0 | Nobody | Other nodes carry the traffic |
| WordPress release, shop and www together (includes fresh database copy) | 15 | 5 | Shop, main site | Maintenance page |
| app01 | 35 | 20 | Wholesale portal | Maintenance page. Users have to sign in again |
| img01 | 20 | 10 | Media | Photos and downloads do not load |
| Database server while it is the replica (includes catching up) | 25 | 0 | Nobody |   |
| Database switchover | 5 | 2 | Shop, main site, map, wholesale portal | Error or very slow page, then normal |
| cache01 | 15 | 5 | Shop | Maintenance page. Shoppers are signed out and carts are emptied |
| stg01 | 90 |   | Staging only |   |
| stg02 | 45 |   | Staging only |   |

**Sheet: Outage log**

| Outage log 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Account 20418  \|  Piscataquis Maple Producers Cooperative  \|  updated 9 Mar 2026, K. Cruz |   |   |   |   |   |   |
| Date | Site | Start | Minutes | Planned? | Ticket | Reason |
| 2026-01-20 | Shop | 01:10 | 5 | Yes | KC-118204 | January round, WordPress release |
| 2026-01-20 | Main site | 01:10 | 5 | Yes | KC-118204 | January round, WordPress release |
| 2026-01-21 | Wholesale portal | 00:35 | 22 | Yes | KC-118204 | January round, app01 |
| 2026-01-21 | Media | 01:15 | 9 | Yes | KC-118204 | January round, img01 |
| 2026-02-06 | Sugarhouse map | 14:22 | 17 | No | KC-119037 | Bad map tile key, replaced |
| 2026-02-17 | Shop | 01:50 | 5 | Yes | KC-119411 | February round, WordPress release |
| 2026-02-17 | Main site | 01:50 | 5 | Yes | KC-119411 | February round, WordPress release |
| 2026-02-18 | Wholesale portal | 00:40 | 19 | Yes | KC-119411 | February round, app01 |
| 2026-02-18 | Media | 01:20 | 11 | Yes | KC-119411 | February round, img01 |
| 2026-02-24 | Shop | 03:05 | 2 | Yes | KC-119411 | February round, database switchover (db02 to db01) |
| 2026-02-24 | Main site | 03:05 | 2 | Yes | KC-119411 | February round, database switchover |
| 2026-02-24 | Sugarhouse map | 03:05 | 2 | Yes | KC-119411 | February round, database switchover |
| 2026-02-24 | Wholesale portal | 03:05 | 2 | Yes | KC-119411 | February round, database switchover |
| 2026-03-04 | Wholesale portal | 01:15 | 6 | Yes | KC-120066 | More memory for Tomcat ahead of the spring order book, at customer's request |

## pmpc\_pending\_updates\_2026-03-11.csv

[Open the file](inputs/pmpc_pending_updates_2026-03-11.csv) · CSV table, 12 KB

| ref | host | type | item | installed | available | severity | fix\_released | restart\_needed | status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| KU2603-001 | pmpc-lb01 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-002 | pmpc-lb01 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-003 | pmpc-lb01 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-004 | pmpc-lb01 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-005 | pmpc-lb01 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-006 | pmpc-lb01 | Service | haproxy | 2.8.14-1.el9\_7.1 | 2.8.14-1.el9\_7.3 | Important | 2026-03-04 | haproxy | Available |   |
| KU2603-007 | pmpc-lb01 | Service | keepalived | 2.2.8-6.el9 | 2.2.8-7.el9 | Low | 2026-02-26 | keepalived | Available |   |
| KU2603-008 | pmpc-lb02 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-009 | pmpc-lb02 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-010 | pmpc-lb02 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-011 | pmpc-lb02 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-012 | pmpc-lb02 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-013 | pmpc-lb02 | Service | haproxy | 2.8.14-1.el9\_7.1 | 2.8.14-1.el9\_7.3 | Important | 2026-03-04 | haproxy | Available |   |
| KU2603-014 | pmpc-lb02 | Service | keepalived | 2.2.8-6.el9 | 2.2.8-7.el9 | Low | 2026-02-26 | keepalived | Available |   |
| KU2603-015 | pmpc-web01 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-016 | pmpc-web01 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-017 | pmpc-web01 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-018 | pmpc-web01 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-019 | pmpc-web01 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-020 | pmpc-web01 | Service | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | nginx | Available |   |
| KU2603-021 | pmpc-web01 | Service | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | php-fpm | Available |   |
| KU2603-022 | pmpc-web01 | OS | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | php-fpm | Available |   |
| KU2603-023 | pmpc-web01 | Service | php module stream | 8.3 | 8.4 | - | 2026-02-25 | php-fpm | Available | New stream offered (major) |
| KU2603-024 | pmpc-web02 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-025 | pmpc-web02 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-026 | pmpc-web02 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-027 | pmpc-web02 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-028 | pmpc-web02 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-029 | pmpc-web02 | Service | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | nginx | Available |   |
| KU2603-030 | pmpc-web02 | Service | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | php-fpm | Available |   |
| KU2603-031 | pmpc-web02 | OS | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | php-fpm | Available |   |
| KU2603-032 | pmpc-web02 | Service | php module stream | 8.3 | 8.4 | - | 2026-02-25 | php-fpm | Available | New stream offered (major) |
| KU2603-033 | pmpc-web03 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-034 | pmpc-web03 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-035 | pmpc-web03 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-036 | pmpc-web03 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-037 | pmpc-web03 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-038 | pmpc-web03 | Service | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | nginx | Available |   |
| KU2603-039 | pmpc-web03 | Service | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | php-fpm | Available |   |
| KU2603-040 | pmpc-web03 | OS | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | php-fpm | Available |   |
| KU2603-041 | pmpc-web03 | Service | php module stream | 8.3 | 8.4 | - | 2026-02-25 | php-fpm | Available | New stream offered (major) |
| KU2603-042 | pmpc-web04 | - | (host not reporting) |   |   |   |   |   | No contact | Last seen 2026-02-25 16:42 |
| KU2603-043 | pmpc-app01 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-044 | pmpc-app01 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-045 | pmpc-app01 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-046 | pmpc-app01 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-047 | pmpc-app01 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-048 | pmpc-app01 | Service | tomcat | 10.1.49 | 10.1.52 | Important | 2026-03-05 | tomcat | Available |   |
| KU2603-049 | pmpc-app01 | Service | java-21-openjdk-headless | 21.0.9.0.10-1.el9 | 21.0.10.0.7-1.el9 | Moderate | 2026-02-25 | tomcat | Available |   |
| KU2603-050 | pmpc-app01 | Service | tomcat | 10.1.49 | 11.0.18 | - | 2026-03-05 | tomcat | Available | New major version |
| KU2603-051 | pmpc-img01 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-052 | pmpc-img01 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |
| KU2603-053 | pmpc-img01 | OS | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | Reboot | Available |   |
| KU2603-054 | pmpc-img01 | OS | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | None | Available |   |
| KU2603-055 | pmpc-img01 | OS | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | None | Available |   |
| KU2603-056 | pmpc-img01 | Service | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | nginx | Available |   |
| KU2603-057 | pmpc-img01 | Service | rsync | 3.2.5-3.el9 | 3.2.5-5.el9\_7 | Moderate | 2026-03-03 | None | Available |   |
| KU2603-058 | pmpc-db01 | OS | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | Reboot | Available |   |
| KU2603-059 | pmpc-db01 | OS | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | All linked services | Available |   |

… (55 more rows in the original file)
