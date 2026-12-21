# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PMPC\_March\_2026\_Maintenance\_Schedule.xlsx

[Open the file](output/PMPC_March_2026_Maintenance_Schedule.xlsx) · Excel workbook, 36 KB

**Sheet: Overview**

| March 2026 maintenance schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Piscataquis Maple Producers Cooperative  \|  Account 20418  \|  Based on the pending list of March 11, 2026  \|  All times Eastern |   |   |   |   |   |   |
| Of the 114 lines on the list, 104 are done this month, all by their due dates, and 10 are not (reasons below). |   |   |   |   |   |   |
| Staging is updated on Thursday, March 12. The live servers are done on three nights: March 17, 18 and 24. March 31 is held in reserve. |   |   |   |   |   |   |
| When each site is down |   |   |   |   |   |   |
| Night | Time | Site | Minutes down | Run sheet step |   | What people see |
| 2026-03-17 | 12:30 to 12:45 a.m. | Shop, Main site | 5 | 1.1 |   | Maintenance page |
| 2026-03-17 | 2:15 to 2:35 a.m. | Media (photos, labels, forms) | 10 | 1.6 |   | Photos and downloads do not load |
| 2026-03-18 | 12:30 to 1:05 a.m. | Wholesale portal | 20 | 2.1 |   | Maintenance page, then sign in again |
| 2026-03-18 | 1:30 to 1:45 a.m. | Shop | 5 | 2.5 |   | Maintenance page. Shoppers are signed out and carts are emptied |
| 2026-03-24 | 2:45 to 2:50 a.m. | Shop, Main site, Sugarhouse map, Wholesale portal | 2 | 3.2 |   | Error or very slow page, then normal |
| The time is the slot the work is done in. The site is down for only part of it. |   |   |   |   |   |   |
| Planned outage per site in March (limit is 30 minutes) |   |   |   |   |   |   |
| Site | Already used | This round | Total | Left | Within limit? | Note |
| Shop | 0 | 12 | 12 | 18 | Yes |   |
| Main site | 0 | 7 | 7 | 23 | Yes |   |
| Sugarhouse map | 0 | 2 | 2 | 28 | Yes |   |
| Wholesale portal | 6 | 22 | 28 | 2 | Yes | 6 minutes on Mar 4 (extra memory). No room for other planned portal work in March. |
| Media | 0 | 10 | 10 | 20 | Yes |   |
| Order of work |   |   |   |   |   |   |
| When | Hours (Eastern) | Servers, in order |   |   |   | Why then |
| Thu, Mar 12 (staging) | 9:00 to 11:15 a.m. | stg01 (shop, main site, map), then stg02 (wholesale portal) |   |   |   | Ready for your check on Friday morning |
| Tue, Mar 17 (live) | 12:30 to 2:35 a.m. | WordPress release on shop and main site, lb02, web01, web02, web03, img01 |   |   |   | Last day for the critical forms fix. Portal untouched: order book is open |
| Wed, Mar 18 (live) | 12:30 to 1:45 a.m. | app01, lb01, cache01 |   |   |   | Order book has closed. Last night before the freeze |
| Tue, Mar 24 (live) | 1:50 to 3:15 a.m. | db02, switchover, db01 |   |   |   | Between the two freezes, and done before voting opens at 8:00 a.m. |
| Tue, Mar 31 (live) | Reserve | Nothing planned |   |   |   | In case the database work has to be repeated |
| Not being done this month |   |   |   |   |   |   |
| What | Lines | Where | Why |   |   |   |
| PHP 8.4 | 023, 032, 041, 087 | web01, web02, web03, stg01 | New major version. Not part of the monthly round (Schedule B, B1.2); quoted separately. PHP 8.3 gets its own update this month. |   |   |   |
| MariaDB 11.8 | 064, 071, 089 | db01, db02, stg01 | As above. MariaDB 10.11 gets its own update this month. |   |   |   |
| Tomcat 11 | 050, 098 | app01, stg02 | As above. Tomcat 10.1 gets its own update this month. |   |   |   |
| Server web04 | 042 | web04 | Retired on February 26 and deleted. It still appears on the list because it has not been taken off the update tool. |   |   |   |

**Sheet: Run sheet**

| Run sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Piscataquis Maple Producers Cooperative  \|  Account 20418  \|  Based on the pending list of March 11, 2026  \|  All times Eastern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Date | Start | Finish | Server | Lines on list (KU2603-) | Site down | Min down | Before you start | Do | Done when | If it goes wrong | Actual start | Actual finish | Actual min down |
| Read first |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Production: Oscar Fontenot, one step at a time, in this order. Staging: day staff. Stuck or unsure: Leilani Cunningham (leilani.cunningham@kenduskeagcomm.com) or Kyle Cruz (kyle.cruz@kenduskeagcomm.com). Phone on the night (please fill in): \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Every server step means: VM snapshot, all listed updates, one reboot, checks. The minutes allow for all of it. Never reboot a server twice in the round. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| OS set = kernel 5.14.0-611.38.1.el9\_7, openssl-libs 3.5.1-7.el9\_7, glibc 2.34-231.el9\_7.6, curl 7.76.1-35.el9\_7.3, tzdata 2026a-1.el9. Full version strings are on the Update list; filter by step. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Install only the versions listed. Anything newer has not been on staging. Do not switch streams or majors: PHP stays 8.3, MariaDB 10.11, Tomcat 10.1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only one production server out at a time, and at least two web pool servers in. Plan to finish by 03:30. From 03:30 to 04:30 is for backing out only. If a step is late, recheck its "Before you start" before going on. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No production work from Wed Mar 18, 12:00 to Mon Mar 23, 12:00, or from Tue Mar 24, 08:00 to Thu Mar 26, 20:00. These are customer freezes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Thu, Mar 12  \|  STAGING, daytime  \|  finish by 11:15 so the staging copies are ready for the Friday check |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| S1 | 2026-03-12 | 09:00 | 10:30 | stg01 | 079-086, 088, 090, 107-114 | Staging only |   | Nothing to wait for. | OS set, nginx 1.26.3-2, php-fpm 8.3.30, libxml2 2.9.13-14, mariadb-server 10.11.16, redis 7.2.12. Reboot once.<br>Then the site code for shop and www, in the order given in step 1.1. | Shop, www and map all open on staging. Test checkout and a test form submission both work on the new versions. | Fix and repeat by Fri 16:00. That still leaves more than 72 hours before step 1.1, but tell Betty Harrison before Friday morning. |   |   |   |
| S2 | 2026-03-12 | 10:30 | 11:15 | stg02 | 091-097 | Staging only |   | S1 finished. | OS set, java-21-openjdk 21.0.10, tomcat 10.1.52 (not 11). Reboot once. | Portal opens on staging. Sign-in and a test order work. | As S1. |   |   |   |
| Fri, Mar 13, morning |   |   |   | Betty Harrison and Frances Gonzales check the staging copies (VPN needed), then Betty sends the notice. It should go out Friday: the first outage is Tue 00:30. |   |   |   |   |   |   |   |   |   |   |
| Mon, Mar 16 |   |   |   | Leilani Cunningham confirms to Oscar that staging has no open faults. No production step starts without this. |   |   |   |   |   |   |   |   |   |   |
| Tue, Mar 17  \|  PRODUCTION NIGHT 1  \|  00:30 to 02:35  \|  the wholesale portal must stay up |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.1 | 2026-03-17 | 00:30 | 00:45 | Web pool: web01, web02, web03 | 099-106 | Shop, Main site | 5 | Fresh copy of both WordPress databases taken and readable. Must be clear of the database backup (01:00-01:45). | Maintenance page on. Then, in this order:<br>1. WordPress core 6.9.3<br>2. formgrove-pro 5.2.1 (will not run on core below 6.9.2)<br>3. Shop only: woocommerce 10.4.4, then run its database update<br>4. Shop only: tapwright-shipping 3.8.2<br>5. sugarbush theme 2.15<br>Same files on all three … | Versions match on all three servers. Test checkout on shop and a form on each site work. Look in both uploads folders for script files that should not be there, because the old forms plugin allowed uploads without sign-in. | Restore code and database copy BEFORE the maintenance page comes off, or new orders are lost. Retry once after 01:45 (between web pool servers), starting by 03:00. The forms fix is due today: if the retry fails, call that night. |   |   |   |
| 1.2 | 2026-03-17 | 00:45 | 01:00 | lb02 (standby) | 008-014 | None | 0 | lb01 holds the shared address. | OS set, haproxy 2.8.14-1.el9\_7.3, keepalived 2.2.8-7. Reboot once. Leave it as standby tonight: the wholesale order book is open until 17:00. | HAProxy config check passes, all back ends show up, keepalived reports BACKUP, address still on lb01. | Restore snapshot. lb01 carries on alone. Do not start 2.2 tomorrow until lb02 is right. |   |   |   |
| 1.3 | 2026-03-17 | 01:00 | 01:25 | web01 | 015-022 | None | 0 | web02 and web03 in the pool and healthy. | Drain. OS set, nginx 1.26.3-2, php-fpm 8.3.30, libxml2 2.9.13-14. Reboot once. Return to pool. | Shop, www and map all open directly from this server. Healthy in the pool. | Restore snapshot and leave it out of the pool. Do not take the next one out until this one is back. |   |   |   |
| 1.4 | 2026-03-17 | 01:25 | 01:50 | web02 | 024-031 | None | 0 | web01 back, web03 healthy. | As 1.3. | As 1.3. | As 1.3. |   |   |   |
| 1.5 | 2026-03-17 | 01:50 | 02:15 | web03 | 033-040 | None | 0 | web01 and web02 back and healthy. | As 1.3. | As 1.3. | As 1.3. |   |   |   |
| 1.6 | 2026-03-17 | 02:15 | 02:35 | img01 | 051-057 | Media | 10 | Start by 02:50 so it is clear of the media snapshot (03:15-03:45). | OS set, nginx 1.26.3-2, rsync 3.2.5-5. Reboot once. | A label file downloads and shop photos load. Check at 03:45 that the media snapshot completed on the new rsync. | Restore snapshot. Due before Wed 12:00, so call: the only other slot is tomorrow night, and Betty Harrison has to agree to the short notice. |   |   |   |
| Wed, Mar 18  \|  PRODUCTION NIGHT 2  \|  00:30 to 01:45  \|  last night before the Maple Weekend freeze (12:00 today) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2.1 | 2026-03-18 | 00:30 | 01:05 | app01 | 043-049 | Wholesale portal | 20 | Never before Tue 17:00 (order book). Must be clear of the order export (02:00-02:40). | Maintenance page on. OS set, java-21-openjdk 21.0.10, tomcat 10.1.52 (not 11). Reboot once. Maintenance page off. | Portal opens, sign-in works, orders are visible. Note the exact minutes down. At 02:40 check the export completed. | Not up by 01:30: restore snapshot so the export can run at 02:00. Then call. A retry is possible from 02:45 but breaks the portal's 30-minute limit, and this is the last night before the freeze. |   |   |   |
| 2.2 | 2026-03-18 | 01:05 | 01:10 | lb01 to lb02 | - | None | 0 | lb02 finished in 1.2 and healthy. | Move the shared address to lb02. Under 5 seconds. | All five sites open through lb02. | Move the address back to lb01 and call. |   |   |   |
| 2.3 | 2026-03-18 | 01:10 | 01:25 | lb01 (now standby) | 001-007 | None | 0 | lb02 holds the shared address. | As 1.2, on lb01. Reboot once. | HAProxy config check passes, all back ends show up, keepalived reports BACKUP. | Restore snapshot. Leave the address on lb02 and call. Due before 12:00 today. |   |   |   |
| 2.4 | 2026-03-18 | 01:25 | 01:30 | lb02 to lb01 | - | None | 0 | lb01 healthy. | Move the shared address back to lb01, its normal home. | All five sites open through lb01. | Leave the address on lb02. |   |   |   |
| 2.5 | 2026-03-18 | 01:30 | 01:45 | cache01 | 072-078 | Shop | 5 | Nothing to wait for. Carts and sessions are lost; this is in the customer notice. | Shop maintenance page on. OS set, redis 7.2.12. Reboot ONCE, straight onto kernel 611.38.1. That also closes the February kernel (072). Maintenance page off. | uname -r shows 5.14.0-611.38.1.el9\_7. Shop sign-in works and an item stays in the cart. | Restore snapshot. Second chance is Tue Mar 24 at 00:30. Tell Leilani the same morning so a new notice can go out. |   |   |   |
| Tue, Mar 24  \|  PRODUCTION NIGHT 3  \|  01:50 to 03:15  \|  starts after the nightly backup; director voting freeze begins 08:00 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3.1 | 2026-03-24 | 01:50 | 02:15 | db02 (replica) | 065-070 | None | 0 | db02 is still the replica. Tonight's backup has finished (due 01:45). | OS set, mariadb-server 10.11.16. Reboot once. Let it catch up. | Replication running, no lag, version 10.11.16. | Restore snapshot. Do not do 3.2 or 3.3. Reserve night is Tue Mar 31. |   |   |   |
| 02:15 to 02:45 |   |   |   | Wait for the wholesale order export (02:00-02:40) to finish. No switchover while it runs. |   |   |   |   |   |   |   |   |   |   |
| 3.2 | 2026-03-24 | 02:45 | 02:50 | db01 to db02 | - | Shop, Main site, Sugarhouse map, Wholesale portal | 2 | Wholesale order export has finished (due 02:40). db02 has no lag. Latest start 03:00. The portal was down 22 minutes or less on Mar 18; if more, do not switch; call instead, because it would break its 30-minute limit for March. | Switch the primary role from db01 to db02. One switchover only; leave the role on db02 afterward. | db02 is primary and takes writes, db01 is replicating. Shop, www, map and portal all open. | Return the role to db01 and call. That uses the last 2 minutes of the portal's limit for March. |   |   |   |
| 3.3 | 2026-03-24 | 02:50 | 03:15 | db01 (now replica) | 058-063 | None | 0 | db02 is primary and stable. | OS set, mariadb-server 10.11.16. Reboot once. Let it catch up. | Replication running, no lag, version 10.11.16. The members' page opens on www (director voting starts at 08:00). On Wed, check the backup ran on db01. | Restore snapshot and let it catch up. Finish on Tue Mar 31. |   |   |   |
| Tue, Mar 31  \|  RESERVE NIGHT  \|  nothing planned |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 00:30 to 03:30 |   |   |   | Only for database work that did not finish on Mar 24. If it is needed, Betty Harrison must have the new notice by noon on Fri, Mar 27. Database updates rated Moderate or Low are due this day. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Update list**

| Update list: every line, with due date and planned date |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Piscataquis Maple Producers Cooperative  \|  Account 20418  \|  Based on the pending list of March 11, 2026  \|  All times Eastern |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "Latest allowed" is the due date, brought forward where it falls in a freeze (Schedule B, B7.1). For staging it is the close of work on Thursday, so the copies are ready for the Friday check. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Server | Exposure | Update | Installed now | Updating to | Severity | Fix released | Date due | Latest allowed | Date planned | Days early | Step | This month? | Reason or note | Date completed |
| KU2603-001 | lb01 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-18 | 1 | 2.3 | Yes |   |   |
| KU2603-002 | lb01 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-18 | 2 | 2.3 | Yes |   |   |
| KU2603-003 | lb01 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.3 | Yes |   |   |
| KU2603-004 | lb01 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.3 | Yes |   |   |
| KU2603-005 | lb01 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.3 | Yes |   |   |
| KU2603-006 | lb01 | Internet-facing | haproxy | 2.8.14-1.el9\_7.1 | 2.8.14-1.el9\_7.3 | Important | 2026-03-04 | 2026-03-18 | 2026-03-18 12:00 | 2026-03-18 | 0 | 2.3 | Yes | Not on staging, which has no load balancer. Standby is updated a day before it carries traffic. |   |
| KU2603-007 | lb01 | Internet-facing | keepalived | 2.2.8-6.el9 | 2.2.8-7.el9 | Low | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.3 | Yes | Not on staging, which has no load balancer. Standby is updated a day before it carries traffic. |   |
| KU2603-008 | lb02 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-17 | 2 | 1.2 | Yes |   |   |
| KU2603-009 | lb02 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.2 | Yes |   |   |
| KU2603-010 | lb02 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.2 | Yes |   |   |
| KU2603-011 | lb02 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.2 | Yes |   |   |
| KU2603-012 | lb02 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.2 | Yes |   |   |
| KU2603-013 | lb02 | Internet-facing | haproxy | 2.8.14-1.el9\_7.1 | 2.8.14-1.el9\_7.3 | Important | 2026-03-04 | 2026-03-18 | 2026-03-18 12:00 | 2026-03-17 | 1 | 1.2 | Yes | Not on staging, which has no load balancer. Standby is updated a day before it carries traffic. |   |
| KU2603-014 | lb02 | Internet-facing | keepalived | 2.2.8-6.el9 | 2.2.8-7.el9 | Low | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.2 | Yes | Not on staging, which has no load balancer. Standby is updated a day before it carries traffic. |   |
| KU2603-015 | web01 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-17 | 2 | 1.3 | Yes |   |   |
| KU2603-016 | web01 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.3 | Yes |   |   |
| KU2603-017 | web01 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.3 | Yes |   |   |
| KU2603-018 | web01 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.3 | Yes |   |   |
| KU2603-019 | web01 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.3 | Yes |   |   |
| KU2603-020 | web01 | Internet-facing | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.3 | Yes |   |   |
| KU2603-021 | web01 | Internet-facing | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.3 | Yes |   |   |
| KU2603-022 | web01 | Internet-facing | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.3 | Yes |   |   |
| KU2603-023 | web01 | Internet-facing | php module stream | 8.3 | 8.4 | None given | 2026-02-25 | No due date | - | Not this month | - | - | No | New major version, not a fix. Not part of the monthly round (B1.2); quoted separately. PHP 8.3 gets its own update this month. |   |
| KU2603-024 | web02 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-17 | 2 | 1.4 | Yes |   |   |
| KU2603-025 | web02 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.4 | Yes |   |   |
| KU2603-026 | web02 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.4 | Yes |   |   |
| KU2603-027 | web02 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.4 | Yes |   |   |
| KU2603-028 | web02 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.4 | Yes |   |   |
| KU2603-029 | web02 | Internet-facing | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.4 | Yes |   |   |
| KU2603-030 | web02 | Internet-facing | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.4 | Yes |   |   |
| KU2603-031 | web02 | Internet-facing | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.4 | Yes |   |   |
| KU2603-032 | web02 | Internet-facing | php module stream | 8.3 | 8.4 | None given | 2026-02-25 | No due date | - | Not this month | - | - | No | New major version, not a fix. Not part of the monthly round (B1.2); quoted separately. PHP 8.3 gets its own update this month. |   |
| KU2603-033 | web03 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-17 | 2 | 1.5 | Yes |   |   |
| KU2603-034 | web03 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.5 | Yes |   |   |
| KU2603-035 | web03 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.5 | Yes |   |   |
| KU2603-036 | web03 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.5 | Yes |   |   |
| KU2603-037 | web03 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.5 | Yes |   |   |
| KU2603-038 | web03 | Internet-facing | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.5 | Yes |   |   |
| KU2603-039 | web03 | Internet-facing | php-fpm (php:8.3) | 8.3.29-1.el9 | 8.3.30-1.el9 | Moderate | 2026-03-03 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.5 | Yes |   |   |
| KU2603-040 | web03 | Internet-facing | libxml2 | 2.9.13-12.el9\_6 | 2.9.13-14.el9\_7 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.5 | Yes |   |   |
| KU2603-041 | web03 | Internet-facing | php module stream | 8.3 | 8.4 | None given | 2026-02-25 | No due date | - | Not this month | - | - | No | New major version, not a fix. Not part of the monthly round (B1.2); quoted separately. PHP 8.3 gets its own update this month. |   |
| KU2603-042 | web04 | Internet-facing | (server no longer exists) |   |   | None given |   | No due date | - | Not this month | - | - | No | Server was retired on Feb 26, 2026 and deleted. There is nothing left to update. Kyle Cruz to take it off the update tool. |   |
| KU2603-043 | app01 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-18 | 1 | 2.1 | Yes |   |   |
| KU2603-044 | app01 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-18 | 2 | 2.1 | Yes |   |   |
| KU2603-045 | app01 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.1 | Yes |   |   |
| KU2603-046 | app01 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.1 | Yes |   |   |
| KU2603-047 | app01 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.1 | Yes |   |   |
| KU2603-048 | app01 | Internet-facing | tomcat | 10.1.49 | 10.1.52 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-18 | 1 | 2.1 | Yes |   |   |
| KU2603-049 | app01 | Internet-facing | java-21-openjdk-headless | 21.0.9.0.10-1.el9 | 21.0.10.0.7-1.el9 | Moderate | 2026-02-25 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-18 | 13 | 2.1 | Yes |   |   |
| KU2603-050 | app01 | Internet-facing | tomcat | 10.1.49 | 11.0.18 | None given | 2026-03-05 | No due date | - | Not this month | - | - | No | New major version, not a fix. Not part of the monthly round (B1.2); quoted separately. Tomcat 10.1 gets its own update this month. |   |
| KU2603-051 | img01 | Internet-facing | kernel | 5.14.0-611.34.1.el9\_7 | 5.14.0-611.38.1.el9\_7 | Important | 2026-03-05 | 2026-03-19 | 2026-03-18 12:00 | 2026-03-17 | 2 | 1.6 | Yes |   |   |
| KU2603-052 | img01 | Internet-facing | openssl-libs | 3.5.1-5.el9\_7 | 3.5.1-7.el9\_7 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.6 | Yes |   |   |
| KU2603-053 | img01 | Internet-facing | glibc | 2.34-231.el9\_7.2 | 2.34-231.el9\_7.6 | Moderate | 2026-02-26 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.6 | Yes |   |   |
| KU2603-054 | img01 | Internet-facing | curl | 7.76.1-34.el9 | 7.76.1-35.el9\_7.3 | Moderate | 2026-02-27 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.6 | Yes |   |   |
| KU2603-055 | img01 | Internet-facing | tzdata | 2025b-2.el9 | 2026a-1.el9 | Low | 2026-03-02 | 2026-03-31 | 2026-03-31 23:59 | 2026-03-17 | 14 | 1.6 | Yes |   |   |
| KU2603-056 | img01 | Internet-facing | nginx | 1.26.3-1.el9 | 1.26.3-2.el9\_7.1 | Important | 2026-03-06 | 2026-03-20 | 2026-03-18 12:00 | 2026-03-17 | 3 | 1.6 | Yes |   |   |

… (58 more rows in the original file)

**Sheet: Rules and dates**

| Rules and dates behind the plan |   |   |   |
|---|---|---|---|
| Piscataquis Maple Producers Cooperative  \|  Account 20418  \|  Based on the pending list of March 11, 2026  \|  All times Eastern |   |   |   |
| Production nights available in March |   |   |   |
| Night (00:30 to 04:30) | Used? | Why |   |
| Thu, Mar 12 | No | Updates are not on staging yet. The critical fix needs 24 hours there and everything else 72. |   |
| Tue, Mar 17 | Night 1 | Wholesale order book is open until 5:00 p.m., so nothing that interrupts the portal. Last day for the critical forms fix. |   |
| Wed, Mar 18 | Night 2 | Order book has closed and the freeze starts at noon. Only night the portal server can be done on time. |   |
| Thu, Mar 19 | No | Maple Weekend freeze. |   |
| Tue, Mar 24 | Night 3 | Falls between the two freezes (from noon Mon to 8:00 a.m. Tue). |   |
| Wed, Mar 25 and Thu, Mar 26 | No | Director voting freeze. |   |
| Tue, Mar 31 | Reserve | Kept free in case the database work has to be repeated. |   |
| Freezes |   |   |   |
| Freeze | Starts | Ends |   |
| Maple Weekend | 2026-03-18 12:00 | 2026-03-23 12:00 | Anything due Mar 18 to 23 is done before the start. |
| Director voting | 2026-03-24 08:00 | 2026-03-26 20:00 | Anything due Mar 24 to 26 is done before the start. |
| Time limits (Schedule B, B2) |   |   |   |
| Severity | Internet-facing | Internal | Counting |
| Critical | 7 | 7 | Calendar days after the release date. The last day counts, so released Mar 10 plus 7 days is due Mar 17. |
| Important | 14 | 30 | As above. |
| Moderate or Low | 2026-03-31 | 2026-03-31 | End of the month of the round. |
| How the plan meets the rest of Schedule B |   |   |   |
| Rule | Plan |   | Detail |
| B4.1 Staging first, 72 hours (24 if critical) | Met, except for five lines |   | Staging finishes Thu, Mar 12 at 11:15; the first production step is 109 hours later. Staging has no load balancer and no rsync update on the list, so haproxy, keepalived and rsync (lines 006, 007, 013, 014, 057) cannot be tried there. For the load balancers, the standby is updated a day before it … |
| B5.1 One server out at a time | Met |   | All steps run one after another. Two of the three web pool servers are always in. |
| B5.2 One reboot per server per round | Met |   | cache01 gets both the February and March kernels with one reboot. |
| B5.3 Planned outage, 30 minutes per site per month | Met |   | See Overview. The wholesale portal is closest, at 28 minutes including 6 on Mar 4. |
| B6.1 72 hours' notice | Met if sent Friday |   | The first outage is Tue, Mar 17 at 12:30 a.m.; 72 hours before that is 12:30 a.m. on Sat, Mar 14. |
| B7.1 Up to ten freeze days | Met |   | Nine calendar days are touched by the two freezes. |
| Nightly jobs the steps work around |   |   |   |
| Job | When | Runs on | What is kept clear |
| Database backup | Daily, 01:00-01:45 | The replica: db02 until step 3.2, then db01 | WordPress release, replica restart, switchover |
| Wholesale order export | Daily, 02:00-02:40 | app01, reading the primary | app01 restart, primary restart, switchover |
| Media file snapshot | Daily, 03:15-03:45 | img01 | img01 restart |
| Assumptions |   |   |   |
| Step times and minutes down are averages of the last six rounds, so actual times can differ by a few minutes. |   |   |   |
| Schedule B sets limits for production only. Staging lines are shown against the limits for internal servers so that every line has a due date. |   |   |   |
| Staging is done by day staff on Thu, Mar 12. Oscar Fontenot does the three production nights. |   |   |   |

## PMPC\_March\_2026\_Website\_Notice.docx

[Open the file](output/PMPC_March_2026_Website_Notice.docx) · Word document, 37 KB

#### Short website outages on three nights in March

Piscataquis Maple Producers Cooperative, March 13, 2026

We are updating our websites in the early morning on March 17, 18 and 24. Each site will be off for a few minutes, then come back on its own.

##### Tuesday, March 17 (Monday night into Tuesday)

**Online shop and main site**  
12:30 to 12:45 a.m.  
A maintenance page for about 5 minutes.

**Label artwork, forms and shop photos**  
2:15 to 2:35 a.m.  
Downloads and photos will not load for about 10 minutes.

##### Wednesday, March 18 (Tuesday night into Wednesday)

**Wholesale portal**  
12:30 to 1:05 a.m.  
A maintenance page for about 20 minutes. You will need to sign in again afterward.

**Online shop**  
1:30 to 1:45 a.m.  
A maintenance page for about 5 minutes. You will be signed out and your cart will be emptied, so please check out before 1:30.

##### Tuesday, March 24 (Monday night into Tuesday)

**Online shop, main site, sugarhouse map and wholesale portal**  
2:45 to 2:50 a.m.  
An error or a very slow page for about 2 minutes. Wait a moment and try again.

##### Good to know

The wholesale portal stays open, day and night, for the whole spring order book, through 5 p.m. on Tuesday, March 17.

No work is planned over Maple Weekend or while online voting for directors is open.

If a job runs long, it will still be finished by 4:30 a.m. that morning. Questions? Just reply to this message.

Betty Harrison  
Operations Manager
