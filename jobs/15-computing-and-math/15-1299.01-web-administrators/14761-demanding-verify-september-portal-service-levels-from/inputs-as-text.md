# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08-28\_maintenance\_notice.eml

[Open the file](inputs/2026-08-28_maintenance_notice.eml) · email, 1 KB

```
From: Marvin Hansen <marvin.hansen@ormewoodcold.com>
To: DockBook Customer Notices <dockbook-notices@ormewoodcold.com>
Cc: Scott Richards <scott.richards@ormewoodcold.com>, Lars Reid <lars.reid@ormewoodcold.com>
Date: Fri, 28 Aug 2026 10:42:17 -0400
Subject: DockBook maintenance, Thursday September 10, 4:00 to 5:00 a.m. Eastern

To all DockBook customers (Harvest Row Markets: attn. Angela Vandenberg)

DockBook will be down for maintenance on Thursday, September 10, 2026,
from 4:00 a.m. to 5:00 a.m. Eastern while we install release 4.8.0.
Carriers will see a maintenance page during that hour.

The Harvest Row purchase order file will be loaded early that night,
starting at 2:45 a.m., so that it is in place before we begin.

Appointments already booked are not affected. Dock-office staff can
take walk-in changes by hand until the portal is back.

Marvin Hansen
Customer Systems Coordinator
Ormewood Cold Storage, Inc., Atlanta
```

## DockBook\_service\_levels\_2026-08.docx

[Open the file](inputs/DockBook_service_levels_2026-08.docx) · Word document, 36 KB

#### DockBook service levels: August 2026

Prepared for Harvest Row Markets by Ormewood Cold Storage, Inc. (M. Bryant, September 3, 2026)

| Service Level            | Target              | August         | Result |
|--------------------------|---------------------|----------------|--------|
| SL-1 Availability        | 99.50%              | 99.97%         | Met    |
| SL-2 Response            | 95.00% within 2.0 s | Average 0.21 s | Met    |
| SL-3 Failed bookings     | 1.00% or less       | 0.04%          | Met    |
| SL-4 Purchase order file | All but two days    | 31 of 31 days  | Met    |

Notes

- Availability: share of one-minute uptime probes answered 200.

- Response: mean of rt over all lines in the edge01 access log.

- Failed bookings: lines with status 500 to 599 over all lines in the edge01 access log.

- Purchase order file: END time in the import log on app02.

No service credit is due for August. Release 4.8.0 is planned for September 10 and will be announced separately.

## MSA-2024-0117\_Exhibit-C\_rev2.pdf

[Open the file](inputs/MSA-2024-0117_Exhibit-C_rev2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
MSA-2024-0117  Exhibit C, Rev. 2  (effective January 1, 2026)
Page C-1
EXHIBIT C
PORTAL SERVICE LEVELS
This Exhibit forms part of Master Services Agreement No. MSA-2024-0117 between Ormewood Cold
Storage, Inc., Atlanta, Georgia ("Ormewood") and Harvest Row Markets ("Customer"). It replaces Exhibit
C, Rev. 1.
C.1 Definitions
"Portal" means the DockBook appointment system as reached at dockbook.ormewoodcold.com (the
"Public Address").
"Carrier" means a motor carrier or freight broker booking dock appointments for deliveries to Customer's
account. Ormewood's own staff, equipment and test scripts are not Carriers.
"Booking Request" means a request made by a Carrier through the Public Address, on Customer's account,
to create, change or cancel an appointment.
"Failed Booking Request" means a Booking Request in answer to which the Carrier was given neither a
confirmation nor a refusal under the booking rules (for example, slot taken or purchase order not found).
"Service Hours" means 4:00 a.m. to 10:00 p.m. Eastern, every day of the year, holidays included.
"Excluded Maintenance" means work on the Portal announced to Customer in writing at least five
Business Days beforehand, for the hours announced and no longer.
"Business Day" means Monday to Friday other than a federal holiday.
C.2 Service Levels
Each Service Level is measured over a calendar month.
No.
Service Level
How it is measured
Target
SL-1
Availability
Clock minutes in Service Hours in which the Portal was answering
at the Public Address, as a percentage of all clock minutes in
Service Hours. The Portal was not answering in a minute if it could
not be reached, or if every request it received in that minute met a
server error or no answer.
99.50% or more
SL-2
Response
Booking Requests answered within 2.0 seconds, as a percentage of
all Booking Requests. Time runs from receipt of the request to the
last byte of the reply. A Failed Booking Request does not count as
answered in time, however quick the reply.
95.00% or more
SL-3
Failed bookings
Failed Booking Requests as a percentage of all Booking Requests.
1.00% or less
SL-4
Purchase order
file
Customer's daily purchase order file is loaded in full by 4:30 a.m.
Eastern.
Met on all but two
days of the month,
or better
C.3 Measurement
(a) SL-2 and SL-3 cover Booking Requests received in Service Hours. (b) Excluded Maintenance is left out
of both sides of every calculation. (c) Percentages are stated to two decimal places. (d) Ormewood shall keep
the records from which the figures are drawn for thirteen months, and shall say so where a figure rests on

--- page 2 of 2 ---
MSA-2024-0117  Exhibit C, Rev. 2  (effective January 1, 2026)
Page C-2
any record other than the Portal's access record at the Public Address.
C.4 Service credits
The monthly Portal fee is $7,850.00. Where Service Levels are missed, Ormewood shall credit the following
share of that month's Portal fee against the next invoice. The shares are not added together.
Service Levels missed in the month
Credit
One
4% of the monthly Portal fee
Two
10% of the monthly Portal fee
Three or four
18% of the monthly Portal fee
C.5 Reporting
Ormewood shall report its results against each Service Level to Customer by the fifth day of the following
month. Customer may ask for the calculations behind any figure.
C.6 Other customers
The Portal is shared with other Ormewood customers. Nothing in this Exhibit entitles Customer to
information about them, their carriers or their freight.
For Ormewood Cold Storage, Inc.
For Harvest Row Markets
Signed: Scott Richards, Director of Information
Technology
December 11, 2025
Signed: Angela Vandenberg, Director of Inbound
Transportation
December 15, 2025
```

## app01-dockbook-202609.log.gz

[Open the file](inputs/app01-dockbook-202609.log.gz) · GZ file, 1.1 MB

GZ file (1,118 KB).

## app01-gc-202609.log.gz

[Open the file](inputs/app01-gc-202609.log.gz) · GZ file, 149 KB

GZ file (149 KB).

## app02-dockbook-202609.log.gz

[Open the file](inputs/app02-dockbook-202609.log.gz) · GZ file, 1.1 MB

GZ file (1,127 KB).

## app02-gc-202609.log.gz

[Open the file](inputs/app02-gc-202609.log.gz) · GZ file, 123 KB

GZ file (123 KB).

## app02-poimport-202609.log

[Open the file](inputs/app02-poimport-202609.log) · log, 16 KB

```
2026-09-01 03:30:01 poimport[60500] START batch=20260901 file=HRM_PO_20260901.txt trigger=cron
2026-09-01 03:30:06   sftp get ok, 320575 bytes
2026-09-01 03:30:13   trailer record count=2716
2026-09-01 03:38:50   validated 500
2026-09-01 03:47:27   validated 1000
2026-09-01 03:56:04   validated 1500
2026-09-01 04:04:41   validated 2000
2026-09-01 04:13:18   validated 2500
2026-09-01 04:17:21   rows read=2716 loaded=2716 rejected=0
2026-09-01 04:17:30   END batch=20260901 status=OK exit=0
2026-09-02 03:30:01 poimport[41877] START batch=20260902 file=HRM_PO_20260902.txt trigger=cron
2026-09-02 03:30:07   sftp get ok, 371914 bytes
2026-09-02 03:30:10   trailer record count=3151
2026-09-02 03:36:41   validated 500
2026-09-02 03:43:11   validated 1000
2026-09-02 03:52:40   ERROR staging table lock not granted within 300 s
2026-09-02 03:52:41   END batch=20260902 status=FAILED exit=4
2026-09-02 04:21:08 poimport[21561] START batch=20260902 file=HRM_PO_20260902.txt trigger=manual(lreid)
2026-09-02 04:21:12   sftp get ok, 371896 bytes
2026-09-02 04:21:20   trailer record count=3151
2026-09-02 04:29:21   validated 500
2026-09-02 04:37:22   validated 1000
2026-09-02 04:45:23   validated 1500
2026-09-02 04:53:24   validated 2000
2026-09-02 05:01:25   validated 2500
2026-09-02 05:09:26   validated 3000
2026-09-02 05:12:11   rows read=3151 loaded=3151 rejected=0
2026-09-02 05:12:20   END batch=20260902 status=OK exit=0
2026-09-03 03:30:01 poimport[42665] START batch=20260903 file=HRM_PO_20260903.txt trigger=cron
2026-09-03 03:30:11   sftp get ok, 397137 bytes
2026-09-03 03:30:13   trailer record count=3365
2026-09-03 03:36:15   validated 500
2026-09-03 03:42:17   validated 1000
2026-09-03 03:48:19   validated 1500
2026-09-03 03:54:21   validated 2000
2026-09-03 04:00:23   validated 2500
2026-09-03 04:06:25   validated 3000
2026-09-03 04:11:09   rows read=3365 loaded=3365 rejected=0
2026-09-03 04:11:18   END batch=20260903 status=OK exit=0
2026-09-04 03:30:01 poimport[24186] START batch=20260904 file=HRM_PO_20260904.txt trigger=cron
2026-09-04 03:30:06   sftp get ok, 319035 bytes
2026-09-04 03:30:13   trailer record count=2703
2026-09-04 03:37:42   validated 500
2026-09-04 03:45:12   validated 1000
2026-09-04 03:52:42   validated 1500
2026-09-04 04:00:11   validated 2000
2026-09-04 04:07:41   validated 2500
2026-09-04 04:11:03   rows read=2703 loaded=2703 rejected=0
2026-09-04 04:11:12   END batch=20260904 status=OK exit=0
2026-09-05 03:30:01 poimport[40779] START batch=20260905 file=HRM_PO_20260905.txt trigger=cron
2026-09-05 03:30:06   sftp get ok, 314786 bytes
2026-09-05 03:30:13   trailer record count=2667
2026-09-05 03:37:50   validated 500
2026-09-05 03:45:27   validated 1000
2026-09-05 03:53:04   validated 1500
2026-09-05 04:00:41   validated 2000
2026-09-05 04:08:18   validated 2500
2026-09-05 04:11:10   rows read=2667 loaded=2667 rejected=0
2026-09-05 04:11:19   END batch=20260905 status=OK exit=0
2026-09-06 03:30:01 poimport[23707] START batch=20260906 file=HRM_PO_20260906.txt trigger=cron
2026-09-06 03:30:11   sftp get ok, 330836 bytes
2026-09-06 03:30:13   trailer record count=2803
2026-09-06 03:37:26   validated 500
2026-09-06 03:44:39   validated 1000
2026-09-06 03:51:52   validated 1500
2026-09-06 03:59:06   validated 2000
2026-09-06 04:06:19   validated 2500
2026-09-06 04:11:01   rows read=2803 loaded=2803 rejected=0
2026-09-06 04:11:10   END batch=20260906 status=OK exit=0
2026-09-07 03:30:01 poimport[31408] START batch=20260907 file=HRM_PO_20260907.txt trigger=cron
2026-09-07 03:30:08   sftp get ok, 224735 bytes
2026-09-07 03:30:13   trailer record count=1904
2026-09-07 03:41:17   validated 500
2026-09-07 03:52:22   validated 1000
2026-09-07 04:03:27   validated 1500
2026-09-07 04:12:44   rows read=1904 loaded=1904 rejected=0
2026-09-07 04:12:53   END batch=20260907 status=OK exit=0
2026-09-08 03:30:01 poimport[25898] START batch=20260908 file=HRM_PO_20260908.txt trigger=cron
2026-09-08 03:30:10   sftp get ok, 358805 bytes
2026-09-08 03:30:13   trailer record count=3040
2026-09-08 03:39:22   validated 500
2026-09-08 03:48:31   validated 1000
2026-09-08 03:57:40   validated 1500
2026-09-08 04:06:49   validated 2000
2026-09-08 04:15:58   validated 2500
2026-09-08 04:25:08   validated 3000
2026-09-08 04:26:11   rows read=3040 loaded=3040 rejected=0
2026-09-08 04:26:20   END batch=20260908 status=OK exit=0
2026-09-09 03:30:01 poimport[31577] START batch=20260909 file=HRM_PO_20260909.txt trigger=cron
2026-09-09 03:30:04   sftp get ok, 318797 bytes
2026-09-09 03:30:13   trailer record count=2701
2026-09-09 03:38:14   validated 500
2026-09-09 03:46:16   validated 1000
2026-09-09 03:54:18   validated 1500
2026-09-09 04:02:20   validated 2000
2026-09-09 04:10:22   validated 2500
2026-09-09 04:13:55   rows read=2701 loaded=2701 rejected=0
2026-09-09 04:14:04   END batch=20260909 status=OK exit=0
2026-09-10 02:45:01 poimport[54627] START batch=20260910 file=HRM_PO_20260910.txt trigger=manual-schedule
2026-09-10 02:45:08   sftp get ok, 381560 bytes
2026-09-10 02:45:13   trailer record count=3233
2026-09-10 02:53:20   validated 500
2026-09-10 03:01:28   validated 1000
2026-09-10 03:09:35   validated 1500
2026-09-10 03:17:43   validated 2000
2026-09-10 03:25:51   validated 2500
2026-09-10 03:33:58   validated 3000
2026-09-10 03:38:05   rows read=3233 loaded=3233 rejected=0
2026-09-10 03:38:14   END batch=20260910 status=OK exit=0
2026-09-11 03:30:01 poimport[38085] START batch=20260911 file=HRM_PO_20260911.txt trigger=cron
2026-09-11 03:30:10   sftp get ok, 378845 bytes
2026-09-11 03:30:13   trailer record count=3210
2026-09-11 03:37:28   validated 500
2026-09-11 03:44:43   validated 1000
2026-09-11 03:51:58   validated 1500
2026-09-11 03:59:13   validated 2000
2026-09-11 04:06:29   validated 2500
2026-09-11 04:13:44   validated 3000
2026-09-11 04:17:06   rows read=3210 loaded=3210 rejected=0
2026-09-11 04:17:15   END batch=20260911 status=OK exit=0
2026-09-12 03:30:01 poimport[41396] START batch=20260912 file=HRM_PO_20260912.txt trigger=cron
2026-09-12 03:30:04   sftp get ok, 408837 bytes
2026-09-12 03:30:13   trailer record count=3464
2026-09-12 03:38:10   validated 500
2026-09-12 03:46:08   validated 1000
2026-09-12 03:54:05   validated 1500
2026-09-12 04:02:03   validated 2000
2026-09-12 04:10:01   validated 2500
2026-09-12 04:17:58   validated 3000
2026-09-12 04:25:41   rows read=3464 loaded=3464 rejected=0
2026-09-12 04:25:50   END batch=20260912 status=OK exit=0
2026-09-13 03:30:01 poimport[39283] START batch=20260913 file=HRM_PO_20260913.txt trigger=cron
2026-09-13 03:30:08   sftp get ok, 349828 bytes
2026-09-13 03:30:13   trailer record count=2964
2026-09-13 03:37:20   validated 500
2026-09-13 03:44:27   validated 1000
2026-09-13 03:51:34   validated 1500
2026-09-13 03:58:42   validated 2000
2026-09-13 04:05:49   validated 2500
2026-09-13 04:12:45   rows read=2964 loaded=2964 rejected=0
2026-09-13 04:12:54   END batch=20260913 status=OK exit=0
2026-09-14 03:30:01 poimport[63459] START batch=20260914 file=HRM_PO_20260914.txt trigger=cron
2026-09-14 03:30:09   sftp get ok, 320330 bytes
2026-09-14 03:30:13   trailer record count=2714
2026-09-14 03:40:46   validated 500
2026-09-14 03:51:20   validated 1000
2026-09-14 04:01:54   validated 1500
2026-09-14 04:12:28   validated 2000
2026-09-14 04:23:02   validated 2500
2026-09-14 04:27:53   rows read=2714 loaded=2714 rejected=0
2026-09-14 04:28:02   END batch=20260914 status=OK exit=0
2026-09-15 03:30:01 poimport[32799] START batch=20260915 file=HRM_PO_20260915.txt trigger=cron
2026-09-15 03:30:10   sftp get ok, 376487 bytes
2026-09-15 03:30:13   trailer record count=3190
2026-09-15 03:38:35   validated 500
2026-09-15 03:46:58   validated 1000
2026-09-15 03:55:21   validated 1500
2026-09-15 04:03:44   validated 2000
2026-09-15 04:12:07   validated 2500
2026-09-15 04:20:30   validated 3000
2026-09-15 04:24:01   rows read=3190 loaded=3190 rejected=0
2026-09-15 04:24:10   END batch=20260915 status=OK exit=0
2026-09-16 03:30:01 poimport[40929] START batch=20260916 file=HRM_PO_20260916.txt trigger=cron
2026-09-16 03:30:08   sftp get ok, 340147 bytes
2026-09-16 03:30:13   trailer record count=2882
2026-09-16 03:38:21   validated 500
2026-09-16 03:46:30   validated 1000
2026-09-16 03:54:38   validated 1500
2026-09-16 04:02:47   validated 2000
2026-09-16 04:10:55   validated 2500
2026-09-16 04:17:28   rows read=2882 loaded=2882 rejected=0
2026-09-16 04:17:37   END batch=20260916 status=OK exit=0
2026-09-17 03:30:01 poimport[47588] START batch=20260917 file=HRM_PO_20260917.txt trigger=cron
2026-09-17 03:30:07   sftp get ok, 339435 bytes
2026-09-17 03:30:13   trailer record count=2876
2026-09-17 03:39:58   validated 500
2026-09-17 03:49:44   validated 1000
2026-09-17 03:59:29   validated 1500
2026-09-17 04:09:15   validated 2000
2026-09-17 04:19:00   validated 2500
2026-09-17 04:26:40   rows read=2876 loaded=2876 rejected=0
2026-09-17 04:26:49   END batch=20260917 status=OK exit=0
2026-09-18 03:30:01 poimport[48454] START batch=20260918 file=HRM_PO_20260918.txt trigger=cron
2026-09-18 03:30:10   sftp get ok, 409312 bytes
2026-09-18 03:30:13   trailer record count=3468
2026-09-18 03:36:24   validated 500
2026-09-18 03:42:35   validated 1000
2026-09-18 03:48:46   validated 1500
2026-09-18 03:54:58   validated 2000
2026-09-18 04:01:09   validated 2500
2026-09-18 04:07:20   validated 3000
2026-09-18 04:13:27   rows read=3468 loaded=3468 rejected=0
2026-09-18 04:13:36   END batch=20260918 status=OK exit=0
2026-09-19 03:30:01 poimport[30621] START batch=20260919 file=HRM_PO_20260919.txt trigger=cron
2026-09-19 03:30:06   sftp get ok, 326693 bytes
2026-09-19 03:30:13   trailer record count=2768
2026-09-19 03:40:29   validated 500
2026-09-19 03:50:45   validated 1000
2026-09-19 04:01:01   validated 1500
2026-09-19 04:11:18   validated 2000
2026-09-19 04:21:34   validated 2500
2026-09-19 04:27:24   rows read=2768 loaded=2768 rejected=0
2026-09-19 04:27:33   END batch=20260919 status=OK exit=0
2026-09-20 03:30:01 poimport[38358] START batch=20260920 file=HRM_PO_20260920.txt trigger=cron
2026-09-20 03:30:11   sftp get ok, 320800 bytes
2026-09-20 03:30:13   trailer record count=2718
2026-09-20 03:38:24   validated 500
2026-09-20 03:46:36   validated 1000
2026-09-20 03:54:48   validated 1500
2026-09-20 04:03:00   validated 2000
2026-09-20 04:11:12   validated 2500
2026-09-20 04:15:06   rows read=2718 loaded=2718 rejected=0
2026-09-20 04:15:15   END batch=20260920 status=OK exit=0
2026-09-21 03:30:01 poimport[45588] START batch=20260921 file=HRM_PO_20260921.txt trigger=cron
2026-09-21 03:30:04   sftp get ok, 401859 bytes
2026-09-21 03:30:13   trailer record count=3405
2026-09-21 03:38:16   validated 500
2026-09-21 03:46:19   validated 1000
2026-09-21 03:54:22   validated 1500
2026-09-21 04:02:25   validated 2000
2026-09-21 04:10:28   validated 2500
2026-09-21 04:18:31   validated 3000
2026-09-21 04:25:22   rows read=3405 loaded=3405 rejected=0
2026-09-21 04:25:31   END batch=20260921 status=OK exit=0
2026-09-22 03:30:01 poimport[42133] START batch=20260922 file=HRM_PO_20260922.txt trigger=cron
2026-09-22 03:30:06   sftp get ok, 402465 bytes
2026-09-22 03:30:13   trailer record count=3410
2026-09-22 03:38:11   validated 500
2026-09-22 03:46:09   validated 1000
2026-09-22 03:54:07   validated 1500
2026-09-22 04:02:05   validated 2000
2026-09-22 04:10:03   validated 2500
2026-09-22 04:18:01   validated 3000
2026-09-22 04:24:53   rows read=3410 loaded=3410 rejected=0
2026-09-22 04:25:02   END batch=20260922 status=OK exit=0
2026-09-23 03:30:01 poimport[26876] START batch=20260923 file=HRM_PO_20260923.txt trigger=cron
2026-09-23 03:30:09   sftp get ok, 315359 bytes
2026-09-23 03:30:13   trailer record count=2672
2026-09-23 03:38:52   validated 500
2026-09-23 03:47:32   validated 1000
2026-09-23 03:56:11   validated 1500
2026-09-23 04:04:51   validated 2000
2026-09-23 04:13:31   validated 2500
2026-09-23 04:16:49   rows read=2672 loaded=2672 rejected=0

… (the rest is in the original file)
```

## edge01-access-202609.log.gz

[Open the file](inputs/edge01-access-202609.log.gz) · GZ file, 1.5 MB

GZ file (1,583 KB).

## log-notes.txt

[Open the file](inputs/log-notes.txt) · text, 2 KB

```
DockBook log notes                                   Lars Reid, rev. 2026-07-14
==============================================================================

LAYOUT
  carriers --> edge01 (nginx, dockbook.ormewoodcold.com) --> app01:8080 (10.20.4.21)
                                                         --> app02:8080 (10.20.4.22)
  edge01 takes the two app servers in turn. Both use one PostgreSQL database.
  Dock-office kiosks (10.20.8.11 to .14) call app01/app02 directly on the LAN.

REQUEST SOURCES THAT ARE NOT CARRIERS
  198.18.44.7   UptimeProbe/2.1. Outside monitoring service, GET /healthz once a
                minute. /healthz is answered by the app server and checks the database.
  10.20.2.9     DockBook-SynthCheck/1.4. Our scripted booking, every 15 minutes: books
                PO TEST-0000 on the hrm account and cancels it. Carrier code ZZTEST.

ACCOUNTS
  hrm = Harvest Row Markets. pbd, cfs and swp are other customers.

edge01-access-YYYYMM.log     nginx access log, edge01 local time
  ip - - [time] "request" status bytes "agent" rt= uaddr= ust= urt= rid=
    rt     $request_time, seconds
    uaddr  $upstream_addr        ust  $upstream_status     urt  $upstream_response_time
    rid    request id made by edge01 and passed to the app server
  Static files are not logged.

app01-/app02-dockbook-YYYYMM.log     application log, UTC
  RequestLog      one line when a request finishes: rid, source, account, carrier,
                  request, status, time taken in the app server
  BookingService  what was asked for and what was done with it. Same rid.
  Requests that did not come through edge01 get a rid beginning lan-
  Status codes: create 201, change 200, cancel 204. Refusals 409 or 422 with a reason.
  A PO can hold one active appointment. A second create for it is refused
  PO_ALREADY_BOOKED.

app01-/app02-gc-YYYYMM.log     Java garbage collector log (-Xlog:gc), server local time
  G1, -Xms4g -Xmx4g, -XX:+ExitOnOutOfMemoryError. systemd restarts the service.

app02-poimport-YYYYMM.log     nightly Harvest Row purchase order load. Runs on app02 from
  cron at 03:30, app02 local time. When a load ends the app servers are sent an
  "import event" and reload their PO cache.

syslog-all-hosts-YYYYMM.log     syslog of edge01, app01 and app02, one host after another.
  Each line carries the sending server's own time.

sar-all-hosts-YYYYMM.txt     sar -u and sar -r, 10-minute samples, one day after another.
  app01 and app02: 4 vCPU, 16 GB. edge01: 2 vCPU, 4 GB.
```

## sar-all-hosts-202609.txt.gz

[Open the file](inputs/sar-all-hosts-202609.txt.gz) · GZ file, 483 KB

GZ file (483 KB).

## syslog-all-hosts-202609.log.gz

[Open the file](inputs/syslog-all-hosts-202609.log.gz) · GZ file, 36 KB

GZ file (36 KB).
