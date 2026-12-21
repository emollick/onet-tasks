# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_money\_and\_downtime.eml

[Open the file](inputs/RE_money_and_downtime.eml) · email, 2 KB

```
From: Marilyn Guerrero <mguerrero@antelopecreekmillwork.com>
To: Ravi Lane <rlane@antelopecreekmillwork.com>
Date: Mon, 09 Feb 2026 16:22:41 -0800
Subject: FW: RE: money and downtime

Both answers below. These are the limits.

Marilyn

-----Original Message-----
From: Ruth Knight
Sent: Monday, February 9, 2026 2:05 PM
To: Marilyn Guerrero
Cc: Gary Hill
Subject: RE: money and downtime

Marilyn,

Account 5470 (IT repair and replacement) has $5,600.00 uncommitted through
June 30. Parts, freight and outside labor all come out of it. I have nothing
to move into it. The new year opens July 1, and orders for it can be placed
that day, not before.

I cut POs on Tuesdays. The office is closed Monday the 16th, so the first
run is Tuesday, February 17. If something can't be done inside the number,
tell me what it is and what happens if we wait.

Ruth Knight
Chief Financial Officer

-----Original Message-----
From: Gary Hill
Sent: Monday, February 9, 2026 11:37 AM
To: Marilyn Guerrero; Ruth Knight
Subject: RE: money and downtime

Server room first. Anything that takes down ERP, the core switch or the
firewall, or leaves a VM host or the server room running on one leg, happens
on a down Sunday, 6 am to 4 pm. You have these:

   Sunday, February 15
   Sunday, March 1
   Sunday, March 15

After that we run Sundays through April 19 for the spring order book.

Closets: any weekday at shift change, 3:00 to 3:30 pm, if Julie Stewart has a
day's notice. A short blip on one building is fine then.

The backup server doesn't affect me. Your people tell me to stay out of
10 pm to 5 am, when the backups run.

Gary Hill
Operations Manager
```

## equipment\_register.xlsx

[Open the file](inputs/equipment_register.xlsx) · Excel workbook, 10 KB

**Sheet: Equipment**

| Asset | Tag | Location | Make / model | Role | In service | Warranty / support | UPS battery last replaced | Notes |
|---|---|---|---|---|---|---|---|---|
| SRV-VH1 | ACM-0412 | MDF rack 2 | Dell PowerEdge R740, 2 CPU, 12 x 32GB | VM host | 2021-03-12 | 2026-03-12 |   | ProSupport, next-business-day onsite, parts and labor. Svc tag 7QK2N93. DIMMs in A1-A6, B1-B6. |
| SRV-VH2 | ACM-0413 | MDF rack 2 | Dell PowerEdge R740, 2 CPU, 12 x 32GB | VM host | 2021-03-12 | 2026-03-12 |   | ProSupport, same contract. Svc tag 7QK2P93. |
| SRV-ERP1 | ACM-0291 | MDF rack 1 | Dell PowerEdge R730, H730P Mini, 8 x 1.2TB SAS RAID-10 | ERP application + database | 2017-08-21 | expired 2022-08 |   | Replacement is on the FY28 capital list. |
| SRV-MES1 | ACM-0467 | MDF rack 1 | Dell PowerEdge R640, H740P, 2 x 960GB SATA SSD RAID-1 | Chop line optimizer / scanner data | 2022-05-16 | expired 2025-05 |   | SSDs are PM883 960GB, rated 1,366 TBW. Original pair. |
| SRV-BK1 | ACM-0398 | MDF rack 3 | Dell PowerEdge R540, 12 x 8TB SATA RAID-6, one PSU | Backup repository | 2021-01-25 | expired 2024-01 |   | No hot spare, all bays in the array. Nightly copy to cloud. |
| SW-CORE | ACM-0440 | MDF rack 1 | Cisco C9500-24Y4C | Core switch | 2021-10-04 | SMARTnet to 2026-10 |   |   |
| SW-IDF1 | ACM-0441 | Moulder building | Cisco C9300-48P | Access switch | 2021-10-09 | limited lifetime |   | In filtered enclosure with UPS-IDF1. |
| SW-IDF2 | ACM-0442 | Finger-joint building | Cisco C9300-48P | Access switch | 2021-10-09 | limited lifetime |   |   |
| SW-IDF3 | ACM-0443 | Planer / dry shed | Cisco C9300-48P | Access switch | 2021-10-16 | limited lifetime |   |   |
| SW-IDF4 | ACM-0444 | Shipping | Cisco C9300-48P | Access switch | 2021-10-16 | limited lifetime |   |   |
| FW1 | ACM-0455 | MDF rack 1 | FortiGate 80F | Firewall | 2022-01-18 | FortiCare to 2027-01 |   | One power cord. |
| UPS-A | ACM-0301 | MDF rack 3 | APC SMT3000RM2U | MDF leg A | 2018-03-19 | expired | 2024-12-07 | AP9641 card, moves to a new chassis. |
| UPS-B | ACM-0302 | MDF rack 3 | APC SMT3000RM2U | MDF leg B | 2018-03-19 | expired | 2022-05-14 | AP9641 card. |
| UPS-IDF1 | ACM-0446 | Moulder building | APC SMT1500RM2U | Closet UPS | 2021-02-20 | expired | 2022-01-29 |   |
| UPS-IDF2 | ACM-0447 | Finger-joint building | APC SMT1500RM2U | Closet UPS | 2021-02-20 | expired | 2023-09-16 |   |
| UPS-IDF3 | ACM-0448 | Planer / dry shed | APC SMT1500RM2U | Closet UPS | 2021-02-20 | expired | original |   |
| UPS-IDF4 | ACM-0449 | Shipping | APC SMT1500RM2U | Closet UPS | 2021-02-20 | expired | 2023-09-16 |   |

**Sheet: MDF power**

| Device | Cord 1 | Cord 2 | Remarks |
|---|---|---|---|
| SRV-VH1 | UPS-A | UPS-B |   |
| SRV-VH2 | UPS-A | UPS-B |   |
| SRV-ERP1 | UPS-A | UPS-B |   |
| SRV-MES1 | UPS-A | UPS-B |   |
| SRV-BK1 | UPS-A | - | single supply |
| SW-CORE | UPS-A | UPS-B |   |
| FW1 | UPS-A | - | single cord |
| Scripted shutdown of all MDF servers on battery takes 9 minutes (timed 2025-10-26). |   |   |   |
| Current % load on each unit is in the UPS logs. |   |   |   |

**Sheet: VMs**

| VM | Host | RAM GB | Use | Can be off in a Sunday window? |
|---|---|---|---|---|
| DC1 | SRV-VH1 | 8 | Domain controller, DNS | no |
| FILE1 | SRV-VH1 | 32 | File shares | no |
| PRINT1 | SRV-VH1 | 8 | Print server | no |
| RDS1 | SRV-VH1 | 48 | Remote desktop, office | no |
| RDS2 | SRV-VH1 | 48 | Remote desktop, plant | no |
| SHOPAPP | SRV-VH1 | 32 | Work order kiosk app | no |
| WSUS | SRV-VH1 | 16 | Patching | yes |
| ERP-TEST | SRV-VH1 | 32 | ERP test copy | yes |
| DC2 | SRV-VH2 | 8 | Domain controller, DNS | no |
| ERPWEB | SRV-VH2 | 32 | ERP web front end | no |
| EDI1 | SRV-VH2 | 16 | Customer EDI | no |
| SHIP1 | SRV-VH2 | 24 | Shipping / labels | no |
| KILN1 | SRV-VH2 | 24 | Kiln historian | no |
| VMS1 | SRV-VH2 | 32 | Camera management | no |
| DEV1 | SRV-VH2 | 24 | Development | yes |
| UTIL1 | SRV-VH2 | 16 | Monitoring, syslog | no |
| Each host has 384 GB installed; 16 GB is reserved for the hypervisor. VM disks are on shared storage, so live migration works. RAM is not overcommitted. |   |   |   |   |

**Sheet: Spares shelf**

| Qty | Item | Part no. | Serial | Condition / tag | Put there |
|---|---|---|---|---|---|
| 1 | Hard drive 8TB 7.2K 3.5" 12Gb/s 512e, Dell carrier | ST8000NM001A | WSD8T20C | New, sealed. Cold spare for BK1 | 2025-10-06 |
| 1 | Hard drive 8TB 7.2K 3.5" 6Gb/s 512e, Dell carrier | ST8000NM000A | WRQ1K7PE | Tagged "BAD - BK1 bay 5" | 2025-09-14 |
| 1 | 10G optic | SFP-10G-SR | AVD2519K0PL | New, sealed | 2024-03-11 |
| 1 | 10G optic | SFP-10G-SR | AVD2140J7QX | Tagged "pulled from IDF4" | 2025-10-09 |
| 2 | 10G optic | SFP-10G-LR |   | New | 2022-02-02 |
| 1 | Switch power supply 715W | PWR-C1-715WAC-P |   | Tagged "pulled from IDF3, suspect" | 2025-12-13 |
| 4 | Patch cord LC-LC OM3 duplex 2m |   |   | New | 2024-03-11 |
| 1 | Fiber inspection scope and click cleaners (LC) |   |   | Good | 2023-06-20 |
| 1 | SAS/SATA USB dock |   |   | Good | 2022-09-01 |
| Enclosure filter media (24 x 24) is kept in maintenance stores, 9 on hand 2026-02-02, no charge to IT. |   |   |   |   |   |

## erp1\_disk\_perf\_hourly.csv

[Open the file](inputs/erp1_disk_perf_hourly.csv) · CSV table, 628 KB

| timestamp\_local | host | volume | read\_iops | write\_iops | avg\_read\_ms | avg\_write\_ms | avg\_queue\_depth | cpu\_pct | net\_mbps |
|---|---|---|---|---|---|---|---|---|---|
| 2025-02-10 00:00 | SRV-ERP1 | VD0 (D: data+log) | 534 | 69 | 6.9 | 0.9 | 3.77 | 16 | 17.0 |
| 2025-02-10 01:00 | SRV-ERP1 | VD0 (D: data+log) | 668 | 54 | 7.7 | 0.8 | 5.17 | 17 | 14.0 |
| 2025-02-10 02:00 | SRV-ERP1 | VD0 (D: data+log) | 100 | 53 | 5.6 | 1.0 | 0.62 | 15 | 18.1 |
| 2025-02-10 03:00 | SRV-ERP1 | VD0 (D: data+log) | 125 | 73 | 5.8 | 1.0 | 0.81 | 16 | 11.8 |
| 2025-02-10 04:00 | SRV-ERP1 | VD0 (D: data+log) | 102 | 68 | 5.7 | 1.1 | 0.66 | 16 | 17.2 |
| 2025-02-10 05:00 | SRV-ERP1 | VD0 (D: data+log) | 88 | 73 | 5.5 | 0.9 | 0.55 | 17 | 11.5 |
| 2025-02-10 06:00 | SRV-ERP1 | VD0 (D: data+log) | 355 | 169 | 6.1 | 1.2 | 2.37 | 36 | 31.4 |
| 2025-02-10 07:00 | SRV-ERP1 | VD0 (D: data+log) | 313 | 221 | 6.5 | 1.3 | 2.31 | 29 | 38.4 |
| 2025-02-10 08:00 | SRV-ERP1 | VD0 (D: data+log) | 302 | 190 | 6.6 | 1.1 | 2.19 | 36 | 30.5 |
| 2025-02-10 09:00 | SRV-ERP1 | VD0 (D: data+log) | 385 | 299 | 6.5 | 1.4 | 2.92 | 40 | 35.2 |
| 2025-02-10 10:00 | SRV-ERP1 | VD0 (D: data+log) | 443 | 250 | 7.5 | 1.1 | 3.6 | 35 | 51.3 |
| 2025-02-10 11:00 | SRV-ERP1 | VD0 (D: data+log) | 392 | 213 | 6.7 | 1.1 | 2.85 | 40 | 41.5 |
| 2025-02-10 12:00 | SRV-ERP1 | VD0 (D: data+log) | 431 | 221 | 6.9 | 1.0 | 3.18 | 37 | 57.2 |
| 2025-02-10 13:00 | SRV-ERP1 | VD0 (D: data+log) | 357 | 274 | 6.5 | 1.4 | 2.7 | 37 | 53.1 |
| 2025-02-10 14:00 | SRV-ERP1 | VD0 (D: data+log) | 447 | 250 | 7.0 | 1.1 | 3.38 | 37 | 49.6 |
| 2025-02-10 15:00 | SRV-ERP1 | VD0 (D: data+log) | 450 | 242 | 6.5 | 1.2 | 3.22 | 37 | 56.3 |
| 2025-02-10 16:00 | SRV-ERP1 | VD0 (D: data+log) | 289 | 162 | 6.3 | 1.1 | 2.0 | 28 | 28.1 |
| 2025-02-10 17:00 | SRV-ERP1 | VD0 (D: data+log) | 272 | 152 | 6.2 | 1.2 | 1.85 | 36 | 32.0 |
| 2025-02-10 18:00 | SRV-ERP1 | VD0 (D: data+log) | 320 | 170 | 6.3 | 1.0 | 2.2 | 31 | 29.7 |
| 2025-02-10 19:00 | SRV-ERP1 | VD0 (D: data+log) | 286 | 167 | 5.5 | 1.2 | 1.76 | 27 | 31.5 |
| 2025-02-10 20:00 | SRV-ERP1 | VD0 (D: data+log) | 323 | 210 | 6.1 | 1.2 | 2.24 | 30 | 34.5 |
| 2025-02-10 21:00 | SRV-ERP1 | VD0 (D: data+log) | 315 | 206 | 6.6 | 1.1 | 2.3 | 29 | 39.5 |
| 2025-02-10 22:00 | SRV-ERP1 | VD0 (D: data+log) | 758 | 153 | 7.7 | 1.2 | 6.01 | 34 | 46.6 |
| 2025-02-10 23:00 | SRV-ERP1 | VD0 (D: data+log) | 847 | 179 | 7.7 | 0.8 | 6.67 | 30 | 41.3 |
| 2025-02-11 00:00 | SRV-ERP1 | VD0 (D: data+log) | 576 | 59 | 7.2 | 0.9 | 4.2 | 16 | 12.1 |
| 2025-02-11 01:00 | SRV-ERP1 | VD0 (D: data+log) | 579 | 68 | 6.6 | 1.0 | 3.9 | 15 | 16.6 |
| 2025-02-11 02:00 | SRV-ERP1 | VD0 (D: data+log) | 90 | 62 | 5.8 | 0.9 | 0.58 | 17 | 17.8 |
| 2025-02-11 03:00 | SRV-ERP1 | VD0 (D: data+log) | 117 | 63 | 6.2 | 0.9 | 0.78 | 18 | 15.6 |
| 2025-02-11 04:00 | SRV-ERP1 | VD0 (D: data+log) | 110 | 74 | 6.1 | 1.0 | 0.75 | 17 | 11.8 |
| 2025-02-11 05:00 | SRV-ERP1 | VD0 (D: data+log) | 127 | 64 | 4.7 | 1.0 | 0.66 | 15 | 11.5 |
| 2025-02-11 06:00 | SRV-ERP1 | VD0 (D: data+log) | 318 | 195 | 6.5 | 1.1 | 2.27 | 36 | 40.2 |
| 2025-02-11 07:00 | SRV-ERP1 | VD0 (D: data+log) | 320 | 149 | 6.4 | 1.0 | 2.21 | 34 | 47.1 |
| 2025-02-11 08:00 | SRV-ERP1 | VD0 (D: data+log) | 250 | 180 | 6.5 | 1.1 | 1.8 | 35 | 43.5 |
| 2025-02-11 09:00 | SRV-ERP1 | VD0 (D: data+log) | 450 | 300 | 6.6 | 1.2 | 3.34 | 45 | 55.8 |
| 2025-02-11 10:00 | SRV-ERP1 | VD0 (D: data+log) | 399 | 209 | 6.5 | 1.3 | 2.86 | 37 | 62.3 |
| 2025-02-11 11:00 | SRV-ERP1 | VD0 (D: data+log) | 361 | 227 | 6.9 | 1.3 | 2.78 | 45 | 42.0 |
| 2025-02-11 12:00 | SRV-ERP1 | VD0 (D: data+log) | 400 | 289 | 6.4 | 1.2 | 2.88 | 47 | 56.3 |
| 2025-02-11 13:00 | SRV-ERP1 | VD0 (D: data+log) | 386 | 245 | 6.0 | 1.2 | 2.61 | 40 | 39.2 |
| 2025-02-11 14:00 | SRV-ERP1 | VD0 (D: data+log) | 390 | 213 | 6.0 | 1.1 | 2.6 | 42 | 37.1 |
| 2025-02-11 15:00 | SRV-ERP1 | VD0 (D: data+log) | 428 | 278 | 6.3 | 1.2 | 3.03 | 44 | 46.1 |
| 2025-02-11 16:00 | SRV-ERP1 | VD0 (D: data+log) | 346 | 149 | 6.8 | 1.1 | 2.51 | 28 | 30.8 |
| 2025-02-11 17:00 | SRV-ERP1 | VD0 (D: data+log) | 364 | 205 | 6.4 | 1.2 | 2.58 | 34 | 41.2 |
| 2025-02-11 18:00 | SRV-ERP1 | VD0 (D: data+log) | 269 | 189 | 6.1 | 1.1 | 1.86 | 28 | 27.3 |
| 2025-02-11 19:00 | SRV-ERP1 | VD0 (D: data+log) | 352 | 170 | 6.4 | 1.1 | 2.44 | 33 | 31.9 |
| 2025-02-11 20:00 | SRV-ERP1 | VD0 (D: data+log) | 315 | 174 | 6.3 | 1.1 | 2.18 | 30 | 45.4 |
| 2025-02-11 21:00 | SRV-ERP1 | VD0 (D: data+log) | 365 | 216 | 6.8 | 1.0 | 2.71 | 33 | 39.1 |
| 2025-02-11 22:00 | SRV-ERP1 | VD0 (D: data+log) | 847 | 219 | 7.1 | 1.1 | 6.24 | 35 | 37.7 |
| 2025-02-11 23:00 | SRV-ERP1 | VD0 (D: data+log) | 720 | 193 | 7.4 | 1.1 | 5.54 | 32 | 46.3 |
| 2025-02-12 00:00 | SRV-ERP1 | VD0 (D: data+log) | 554 | 73 | 6.5 | 1.2 | 3.69 | 17 | 16.5 |
| 2025-02-12 01:00 | SRV-ERP1 | VD0 (D: data+log) | 569 | 69 | 7.0 | 1.0 | 4.07 | 15 | 12.0 |
| 2025-02-12 02:00 | SRV-ERP1 | VD0 (D: data+log) | 104 | 74 | 5.5 | 1.0 | 0.64 | 17 | 17.9 |
| 2025-02-12 03:00 | SRV-ERP1 | VD0 (D: data+log) | 98 | 76 | 6.2 | 1.0 | 0.68 | 15 | 16.2 |
| 2025-02-12 04:00 | SRV-ERP1 | VD0 (D: data+log) | 127 | 61 | 5.8 | 1.0 | 0.8 | 15 | 16.1 |
| 2025-02-12 05:00 | SRV-ERP1 | VD0 (D: data+log) | 99 | 76 | 5.7 | 1.0 | 0.64 | 17 | 18.3 |
| 2025-02-12 06:00 | SRV-ERP1 | VD0 (D: data+log) | 264 | 220 | 5.9 | 1.0 | 1.77 | 36 | 38.0 |
| 2025-02-12 07:00 | SRV-ERP1 | VD0 (D: data+log) | 314 | 159 | 6.0 | 1.2 | 2.06 | 30 | 35.7 |
| 2025-02-12 08:00 | SRV-ERP1 | VD0 (D: data+log) | 296 | 210 | 5.9 | 1.3 | 2.02 | 29 | 40.1 |
| 2025-02-12 09:00 | SRV-ERP1 | VD0 (D: data+log) | 418 | 230 | 6.8 | 0.8 | 3.03 | 36 | 57.5 |
| 2025-02-12 10:00 | SRV-ERP1 | VD0 (D: data+log) | 346 | 235 | 7.3 | 1.1 | 2.78 | 46 | 44.9 |

… (8,701 more rows in the original file)

## hardware\_tickets.pdf

[Open the file](inputs/hardware_tickets.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
Export run 2026-02-09 09:40
Page 1
Antelope Creek Millwork - Help Desk
Hardware tickets, server room and closets, 2021 to 2026-02-09. Dates and times in notes are Pacific.
Ticket
Date
Equipment
Entered by
Notes
HD-08114
2021-04-10
UPS-A
R. Jordan
Replace-battery light. Installed new RBC43. Originals lasted
three years. Closed.
HD-09377
2022-01-29
UPS-IDF1
R. Jordan
Battery failed self-test, cooked from the enclosure heat.
Replaced.
HD-09702
2022-05-14
UPS-B
R. Jordan
Four years on original battery, replaced on schedule.
HD-10561
2023-01-21
SRV-BK1
R. Lane
Bay 9 logging CRC errors after the rack move. Drive was not
fully seated. Reseated it, ran a full read, no new errors.
HD-10644
2023-02-18
UPS-A
R. Jordan
Replace-battery light again. New RBC43. Old pack was hard to
slide out.
HD-10830
2023-04-11
SRV-BK1
R. Jordan
Bay 5 dropped out overnight with timeouts. Dell sent a
replacement under warranty. Installed, rebuilt, closed. S/N
WRQ1K7PE.
HD-11407
2023-09-16
UPS-IDF2,
UPS-IDF4
R. Jordan
Planned battery change on both.
HD-13290
2024-12-07
UPS-A
R. Jordan
Battery light. New RBC43. Case of the old pack bowed on the
sides, needed two of us to get it out. Runtime 14 min after
calibration.
HD-13688
2025-03-05
AP-114
R. Jordan
Access point over the moulder infeed dead. Swapped with
spare.
HD-13902
2025-05-04
SRV-VH2
R. Lane
PS1 input lost alert. Cord loose after cable tidy. Re-dressed.
HD-14041
2025-06-12
SW-IDF1
K. Pruitt
Enclosure at moulder building running hot. Filter was solid with
dust. Changed filter, vacuumed box, temperature came
straight down. Last change we can find was 2023. Added to
PM list.
HD-14120
2025-06-27
PRN-22
R. Jordan
Label printer in shipping, printhead worn. Replaced head.
HD-14377
2025-08-11
SRV-VH1
R. Lane
iDRAC memory alert, DIMM A3, correctable only. Watching it.
HD-14530
2025-09-14
SRV-BK1
R. Jordan
Bay 5 failed early Saturday. CRC errors all over it. Put in the
cold spare, S/N WRS2E4M1, rebuild running. Old drive tagged
BAD and put on the shelf. Ordered a new cold spare.
HD-14655
2025-10-03
Shipping
building
K. Pruitt
FYI for IT: moved conduit and two ceiling trays at dock 4 today
to make room for the new dust collector duct. Everything put
back.
HD-14661
2025-10-06
SW-IDF4
J. Stewart
Shipping stations slow since the weekend, labels take ages.
HD-14661
2025-10-09
SW-IDF4
R. Jordan
Receive power low on the IDF4 side. Changed the IDF4 optic
for a new one, no difference. Errors still counting but people
can work. Left open.
HD-14702
2025-10-18
SRV-ERP1
R. Lane
ERP upgraded to 11.4 today. Smoke tests passed, users back
on tonight.
HD-14718
2025-10-20
SRV-MES1
V. Wallace
Second vision scanner on the chop line commissioned today.
Board images now saved to MES1 from both scanners, 10-day
rolling retention.
HD-14725
2025-10-21
SRV-ERP1
M. Guerrero for
R. Knight
Accounting says posting batches has been slow since the
upgrade. Vendor case opened, vendor says indexes are fine.
HD-14790
2025-11-05
SRV-ERP1
R. Lane
Accounting reports ERP is back to normal this week. Closing,
assume vendor changed something.

--- page 2 of 2 ---
Export run 2026-02-09 09:40
Page 2
Ticket
Date
Equipment
Entered by
Notes
HD-14826
2025-11-12
SW-IDF3
G. Hill
Planer scanners and phones dead about 5 minutes at 3:30 this
morning. Came back by themselves.
HD-14835
2025-11-16
SRV-VH1
R. Jordan
Swapped A3 and B3 to see whether the memory alert moves.
Host back up, no errors so far. Closed.
HD-14869
2025-11-21
SRV-ERP1
M. Guerrero for
R. Knight
Slow posting again. Reopened.
HD-14888
2025-11-26
SW-IDF3
G. Hill
Planer network down again in the night. Same as two weeks
ago.
HD-14962
2025-12-13
SW-IDF3
R. Jordan
Third restart in a month. show version: "Last reload reason:
Power Failure or Unknown". UPS page shows green, 100%
battery, 38 minutes. Replaced switch power supply.
HD-14977
2025-12-18
SW-IDF3
R. Lane
Restarted again last evening, so not the power supply. Asked
Upper Rogue to look at it.
HD-15033
2026-01-07
SW-IDF3
G. Hill
Down again 3:30 am. This needs to stop.
HD-15071
2026-01-18
SRV-BK1
R. Lane
Quarterly restore test from the cloud copy. ERP database and
FILE1 restored and opened. Pass.
HD-15080
2026-01-19
UPS-A
R. Lane
Replace-battery alert. It is only 13 months old. Holding for
Upper Rogue visit.
HD-15102
2026-01-27
SW-IDF2
R. Lane
Low receive power warnings on the IDF2 uplink. Light
complaints from finger-joint.
HD-15127
2026-02-04
SW-IDF3
G. Hill
Again.
```

## raid\_controller\_events.txt

[Open the file](inputs/raid_controller_events.txt) · text, 34 KB

```
perccli /c0 show events  -- exported 2026-02-09 08:12, filter: none, window 2025-02-10 to 2026-02-09
Times are server local (Pacific, DST observed)

====================================================================================================
Host: SRV-ERP1
Controller: PERC H730P Mini   FW 25.5.9.0001   VD0 RAID-10, 8 x 1.2TB SAS 10K, default policy WB/RA/Direct
====================================================================================================
seqNum: 0x000052b6  2025-02-11 00:00:00  Info      Time established as 02/11/25 00:00:00; (1961280 seconds since power on)
seqNum: 0x000052b7  2025-02-15 03:00:00  Info      Patrol Read started
seqNum: 0x000052b8  2025-02-15 05:36:25  Info      Patrol Read complete
seqNum: 0x000052b9  2025-02-25 00:00:00  Info      Time established as 02/25/25 00:00:00; (3170880 seconds since power on)
seqNum: 0x000052ba  2025-03-09 00:20:00  Info      Battery relearn started
seqNum: 0x000052bb  2025-03-09 00:24:00  Info      Battery is discharging
seqNum: 0x000052bc  2025-03-09 02:07:00  Info      Battery relearn in progress
seqNum: 0x000052bd  2025-03-09 04:40:00  Info      Battery relearn completed
seqNum: 0x000052be  2025-03-11 00:01:00  Info      Time established as 03/11/25 00:00:00; (4380480 seconds since power on)
seqNum: 0x000052bf  2025-03-15 03:00:00  Info      Patrol Read started
seqNum: 0x000052c0  2025-03-15 05:37:07  Info      Patrol Read complete
seqNum: 0x000052c1  2025-03-25 00:00:00  Info      Time established as 03/25/25 00:00:00; (5590080 seconds since power on)
seqNum: 0x000052c2  2025-04-08 00:01:00  Info      Time established as 04/08/25 00:00:00; (6799680 seconds since power on)
seqNum: 0x000052c3  2025-04-12 03:00:00  Info      Patrol Read started
seqNum: 0x000052c4  2025-04-12 05:44:03  Info      Patrol Read complete
seqNum: 0x000052c5  2025-04-22 00:00:00  Info      Time established as 04/22/25 00:00:00; (8009280 seconds since power on)
seqNum: 0x000052c6  2025-05-06 00:00:00  Info      Time established as 05/06/25 00:00:00; (9218880 seconds since power on)
seqNum: 0x000052c7  2025-05-10 03:00:00  Info      Patrol Read started
seqNum: 0x000052c8  2025-05-10 05:38:00  Info      Patrol Read complete
seqNum: 0x000052c9  2025-05-20 00:02:00  Info      Time established as 05/20/25 00:00:00; (10428480 seconds since power on)
seqNum: 0x000052ca  2025-06-03 00:00:00  Info      Time established as 06/03/25 00:00:00; (11638080 seconds since power on)
seqNum: 0x000052cb  2025-06-07 03:00:00  Info      Patrol Read started
seqNum: 0x000052cc  2025-06-07 05:41:57  Info      Patrol Read complete
seqNum: 0x000052cd  2025-06-08 00:20:00  Info      Battery relearn started
seqNum: 0x000052ce  2025-06-08 00:24:00  Info      Battery is discharging
seqNum: 0x000052cf  2025-06-08 02:07:00  Info      Battery relearn in progress
seqNum: 0x000052d0  2025-06-08 04:40:00  Info      Battery relearn completed
seqNum: 0x000052d1  2025-06-17 00:00:00  Info      Time established as 06/17/25 00:00:00; (12847680 seconds since power on)
seqNum: 0x000052d2  2025-07-01 00:02:00  Info      Time established as 07/01/25 00:00:00; (14057280 seconds since power on)
seqNum: 0x000052d3  2025-07-05 03:00:00  Info      Patrol Read started
seqNum: 0x000052d4  2025-07-05 05:35:52  Info      Patrol Read complete
seqNum: 0x000052d5  2025-07-15 00:02:00  Info      Time established as 07/15/25 00:00:00; (15266880 seconds since power on)
seqNum: 0x000052d6  2025-07-29 00:01:00  Info      Time established as 07/29/25 00:00:00; (16476480 seconds since power on)
seqNum: 0x000052d7  2025-08-02 03:00:00  Info      Patrol Read started
seqNum: 0x000052d8  2025-08-02 05:36:21  Info      Patrol Read complete
seqNum: 0x000052d9  2025-08-12 00:01:00  Info      Time established as 08/12/25 00:00:00; (17686080 seconds since power on)
seqNum: 0x000052da  2025-08-26 00:00:00  Info      Time established as 08/26/25 00:00:00; (18895680 seconds since power on)
seqNum: 0x000052db  2025-08-30 03:00:00  Info      Patrol Read started
seqNum: 0x000052dc  2025-08-30 05:51:37  Info      Patrol Read complete
seqNum: 0x000052dd  2025-09-07 00:20:00  Info      Battery relearn started
seqNum: 0x000052de  2025-09-07 00:24:00  Info      Battery is discharging
seqNum: 0x000052df  2025-09-07 02:07:00  Info      Battery relearn in progress
seqNum: 0x000052e0  2025-09-07 04:40:00  Info      Battery relearn completed
seqNum: 0x000052e1  2025-09-09 00:02:00  Info      Time established as 09/09/25 00:00:00; (20105280 seconds since power on)
seqNum: 0x000052e2  2025-09-23 00:02:00  Info      Time established as 09/23/25 00:00:00; (21314880 seconds since power on)
seqNum: 0x000052e3  2025-09-27 03:00:00  Info      Patrol Read started
seqNum: 0x000052e4  2025-09-27 05:50:59  Info      Patrol Read complete
seqNum: 0x000052e5  2025-10-07 00:02:00  Info      Time established as 10/07/25 00:00:00; (22524480 seconds since power on)
seqNum: 0x000052e6  2025-10-11 02:13:51  Warning   Current capacity of the battery is below threshold
seqNum: 0x000052e7  2025-10-11 02:14:00  Warning   BBU disabled; changing WB virtual disks to WT, Forced WB VDs are not affected
seqNum: 0x000052e8  2025-10-11 02:14:01  Info      Policy change on VD 00/0 to [ID=00,dcp=0d,ccp=0c,ap=0,dc=0,dbgi=0] from [ID=00,dcp=0d,ccp=0d,ap=0,dc=0,dbgi=0]
seqNum: 0x000052e9  2025-10-21 00:00:00  Info      Time established as 10/21/25 00:00:00; (23734080 seconds since power on)
seqNum: 0x000052ea  2025-10-25 03:00:00  Info      Patrol Read started
seqNum: 0x000052eb  2025-10-25 05:45:16  Info      Patrol Read complete
seqNum: 0x000052ec  2025-11-02 00:20:00  Info      Battery relearn started
seqNum: 0x000052ed  2025-11-02 04:39:00  Info      Battery relearn completed
seqNum: 0x000052ee  2025-11-02 04:40:00  Info      BBU enabled; changing WT virtual disks to WB
seqNum: 0x000052ef  2025-11-02 04:40:01  Info      Policy change on VD 00/0 to [ID=00,dcp=0d,ccp=0d,ap=0,dc=0,dbgi=0] from [ID=00,dcp=0d,ccp=0c,ap=0,dc=0,dbgi=0]
seqNum: 0x000052f0  2025-11-04 00:00:00  Info      Time established as 11/04/25 00:00:00; (24943680 seconds since power on)
seqNum: 0x000052f1  2025-11-18 00:01:00  Info      Time established as 11/18/25 00:00:00; (26153280 seconds since power on)
seqNum: 0x000052f2  2025-11-19 23:51:51  Warning   Current capacity of the battery is below threshold
seqNum: 0x000052f3  2025-11-19 23:52:00  Warning   BBU disabled; changing WB virtual disks to WT, Forced WB VDs are not affected
seqNum: 0x000052f4  2025-11-19 23:52:01  Info      Policy change on VD 00/0 to [ID=00,dcp=0d,ccp=0c,ap=0,dc=0,dbgi=0] from [ID=00,dcp=0d,ccp=0d,ap=0,dc=0,dbgi=0]
seqNum: 0x000052f5  2025-11-22 03:00:00  Info      Patrol Read started
seqNum: 0x000052f6  2025-11-22 05:34:52  Info      Patrol Read complete
seqNum: 0x000052f7  2025-12-02 00:01:00  Info      Time established as 12/02/25 00:00:00; (27362880 seconds since power on)
seqNum: 0x000052f8  2025-12-14 00:11:00  Info      Battery relearn started
seqNum: 0x000052f9  2025-12-14 04:30:00  Info      Battery relearn completed
seqNum: 0x000052fa  2025-12-14 04:31:00  Info      BBU enabled; changing WT virtual disks to WB
seqNum: 0x000052fb  2025-12-14 04:31:01  Info      Policy change on VD 00/0 to [ID=00,dcp=0d,ccp=0d,ap=0,dc=0,dbgi=0] from [ID=00,dcp=0d,ccp=0c,ap=0,dc=0,dbgi=0]
seqNum: 0x000052fc  2025-12-16 00:01:00  Info      Time established as 12/16/25 00:00:00; (28572480 seconds since power on)
seqNum: 0x000052fd  2025-12-17 01:07:51  Warning   Current capacity of the battery is below threshold
seqNum: 0x000052fe  2025-12-17 01:08:00  Warning   BBU disabled; changing WB virtual disks to WT, Forced WB VDs are not affected
seqNum: 0x000052ff  2025-12-17 01:08:01  Info      Policy change on VD 00/0 to [ID=00,dcp=0d,ccp=0c,ap=0,dc=0,dbgi=0] from [ID=00,dcp=0d,ccp=0d,ap=0,dc=0,dbgi=0]
seqNum: 0x00005300  2025-12-17 07:08:00  Critical  Battery needs replacement - SOH Bad
seqNum: 0x00005301  2025-12-20 03:00:00  Info      Patrol Read started
seqNum: 0x00005302  2025-12-20 05:40:27  Info      Patrol Read complete
seqNum: 0x00005303  2025-12-30 00:00:00  Info      Time established as 12/30/25 00:00:00; (29782080 seconds since power on)
seqNum: 0x00005304  2026-01-13 00:02:00  Info      Time established as 01/13/26 00:00:00; (30991680 seconds since power on)
seqNum: 0x00005305  2026-01-17 03:00:00  Info      Patrol Read started
seqNum: 0x00005306  2026-01-17 05:42:31  Info      Patrol Read complete
seqNum: 0x00005307  2026-01-27 00:01:00  Info      Time established as 01/27/26 00:00:00; (32201280 seconds since power on)

====================================================================================================
Host: SRV-BK1
Controller: PERC H730P Mini   FW 25.5.9.0001   VD0 RAID-6, 12 x 8TB SATA 7.2K 512e (bays 0-11), hot spares: none, default policy WB/RA/Direct
====================================================================================================
seqNum: 0x0000521f  2025-02-11 00:01:00  Info      Time established as 02/11/25 00:00:00; (5582400 seconds since power on)
seqNum: 0x00005220  2025-02-16 03:00:00  Info      Patrol Read started
seqNum: 0x00005221  2025-02-16 23:03:53  Info      Patrol Read complete
seqNum: 0x00005222  2025-02-25 00:02:00  Info      Time established as 02/25/25 00:00:00; (6792000 seconds since power on)
seqNum: 0x00005223  2025-03-03 08:29:55  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 06 a1 73 80 00 00 02 00 00 00
seqNum: 0x00005224  2025-03-03 08:30:02  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005225  2025-03-11 00:02:00  Info      Time established as 03/11/25 00:00:00; (8001600 seconds since power on)
seqNum: 0x00005226  2025-03-16 03:00:00  Info      Patrol Read started
seqNum: 0x00005227  2025-03-16 23:19:44  Info      Patrol Read complete
seqNum: 0x00005228  2025-03-22 09:02:36  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005229  2025-03-25 00:00:00  Info      Time established as 03/25/25 00:00:00; (9211200 seconds since power on)
seqNum: 0x0000522a  2025-04-04 17:15:28  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000522b  2025-04-06 00:20:00  Info      Battery relearn started
seqNum: 0x0000522c  2025-04-06 00:24:00  Info      Battery is discharging
seqNum: 0x0000522d  2025-04-06 02:07:00  Info      Battery relearn in progress
seqNum: 0x0000522e  2025-04-06 04:40:00  Info      Battery relearn completed
seqNum: 0x0000522f  2025-04-08 00:01:00  Info      Time established as 04/08/25 00:00:00; (10420800 seconds since power on)
seqNum: 0x00005230  2025-04-13 03:00:00  Info      Patrol Read started
seqNum: 0x00005231  2025-04-13 23:37:12  Info      Patrol Read complete
seqNum: 0x00005232  2025-04-15 16:20:20  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 e4 fa fc 80 00 00 02 00 00 00
seqNum: 0x00005233  2025-04-15 16:20:27  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005234  2025-04-22 00:00:00  Info      Time established as 04/22/25 00:00:00; (11630400 seconds since power on)
seqNum: 0x00005235  2025-04-25 21:12:17  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005236  2025-05-02 16:26:13  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005237  2025-05-06 00:02:00  Info      Time established as 05/06/25 00:00:00; (12840000 seconds since power on)
seqNum: 0x00005238  2025-05-11 03:00:00  Info      Patrol Read started
seqNum: 0x00005239  2025-05-11 21:37:48  Info      Patrol Read complete
seqNum: 0x0000523a  2025-05-13 13:00:20  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 91 29 60 80 00 00 02 00 00 00
seqNum: 0x0000523b  2025-05-13 13:00:27  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000523c  2025-05-20 00:00:00  Info      Time established as 05/20/25 00:00:00; (14049600 seconds since power on)
seqNum: 0x0000523d  2025-05-21 02:22:08  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000523e  2025-05-25 22:34:47  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000523f  2025-06-03 00:01:00  Info      Time established as 06/03/25 00:00:00; (15259200 seconds since power on)
seqNum: 0x00005240  2025-06-03 04:01:27  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 df 9d 76 80 00 00 02 00 00 00
seqNum: 0x00005241  2025-06-03 04:01:34  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005242  2025-06-08 03:00:00  Info      Patrol Read started
seqNum: 0x00005243  2025-06-08 22:34:01  Info      Patrol Read complete
seqNum: 0x00005244  2025-06-09 20:54:40  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005245  2025-06-17 00:01:00  Info      Time established as 06/17/25 00:00:00; (16468800 seconds since power on)
seqNum: 0x00005246  2025-06-18 16:51:32  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005247  2025-06-24 07:18:05  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 00 a5 1a 80 00 00 02 00 00 00
seqNum: 0x00005248  2025-06-24 07:18:12  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005249  2025-07-01 00:02:00  Info      Time established as 07/01/25 00:00:00; (17678400 seconds since power on)
seqNum: 0x0000524a  2025-07-02 16:40:27  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000524b  2025-07-06 00:20:00  Info      Battery relearn started
seqNum: 0x0000524c  2025-07-06 00:24:00  Info      Battery is discharging
seqNum: 0x0000524d  2025-07-06 02:07:00  Info      Battery relearn in progress
seqNum: 0x0000524e  2025-07-06 03:00:00  Info      Patrol Read started
seqNum: 0x0000524f  2025-07-06 04:40:00  Info      Battery relearn completed
seqNum: 0x00005250  2025-07-06 23:21:12  Info      Patrol Read complete
seqNum: 0x00005251  2025-07-07 03:09:41  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005252  2025-07-14 11:19:13  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 85 51 85 80 00 00 02 00 00 00
seqNum: 0x00005253  2025-07-14 11:19:20  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005254  2025-07-15 00:00:00  Info      Time established as 07/15/25 00:00:00; (18888000 seconds since power on)
seqNum: 0x00005255  2025-07-19 05:48:53  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005256  2025-07-28 10:51:28  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005257  2025-07-29 00:02:00  Info      Time established as 07/29/25 00:00:00; (20097600 seconds since power on)
seqNum: 0x00005258  2025-08-01 22:18:32  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 3e ab 1d 80 00 00 02 00 00 00
seqNum: 0x00005259  2025-08-01 22:18:39  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000525a  2025-08-03 03:00:00  Info      Patrol Read started
seqNum: 0x0000525b  2025-08-03 21:33:46  Info      Patrol Read complete
seqNum: 0x0000525c  2025-08-08 01:45:31  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000525d  2025-08-12 00:01:00  Info      Time established as 08/12/25 00:00:00; (21307200 seconds since power on)
seqNum: 0x0000525e  2025-08-14 00:56:21  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000525f  2025-08-18 06:17:18  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 56 65 a6 80 00 00 02 00 00 00
seqNum: 0x00005260  2025-08-18 06:17:25  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005261  2025-08-24 04:25:47  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005262  2025-08-26 00:00:00  Info      Time established as 08/26/25 00:00:00; (22516800 seconds since power on)
seqNum: 0x00005263  2025-08-28 15:16:38  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005264  2025-08-31 03:00:00  Info      Patrol Read started
seqNum: 0x00005265  2025-08-31 21:58:54  Info      Patrol Read complete
seqNum: 0x00005266  2025-09-05 08:22:10  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 1c 1f d9 80 00 00 02 00 00 00
seqNum: 0x00005267  2025-09-05 08:22:17  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005268  2025-09-09 00:02:00  Info      Time established as 09/09/25 00:00:00; (23726400 seconds since power on)
seqNum: 0x00005269  2025-09-10 14:43:45  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000526a  2025-09-13 01:16:40  Critical  State change on PD 05(e0x20/s5) from ONLINE(18) to FAILED(11)
seqNum: 0x0000526b  2025-09-13 01:16:41  Critical  VD 00/0 is now PARTIALLY DEGRADED
seqNum: 0x0000526c  2025-09-14 09:31:02  Info      Removed: PD 05(e0x20/s5)
seqNum: 0x0000526d  2025-09-14 09:40:55  Info      Inserted: PD 05(e0x20/s5)
seqNum: 0x0000526e  2025-09-14 09:42:10  Info      Rebuild started on PD 05(e0x20/s5)
seqNum: 0x0000526f  2025-09-15 17:05:33  Info      Rebuild complete on PD 05(e0x20/s5)
seqNum: 0x00005270  2025-09-15 17:05:34  Info      VD 00/0 is now OPTIMAL
seqNum: 0x00005271  2025-09-23 00:01:00  Info      Time established as 09/23/25 00:00:00; (24936000 seconds since power on)
seqNum: 0x00005272  2025-09-28 03:00:00  Info      Patrol Read started
seqNum: 0x00005273  2025-09-28 22:43:23  Info      Patrol Read complete
seqNum: 0x00005274  2025-10-02 06:15:02  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 19 7a 2f 80 00 00 02 00 00 00
seqNum: 0x00005275  2025-10-02 06:15:09  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005276  2025-10-05 00:20:00  Info      Battery relearn started
seqNum: 0x00005277  2025-10-05 00:24:00  Info      Battery is discharging
seqNum: 0x00005278  2025-10-05 02:07:00  Info      Battery relearn in progress
seqNum: 0x00005279  2025-10-05 04:40:00  Info      Battery relearn completed
seqNum: 0x0000527a  2025-10-07 00:00:00  Info      Time established as 10/07/25 00:00:00; (26145600 seconds since power on)
seqNum: 0x0000527b  2025-10-15 16:12:45  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000527c  2025-10-21 00:01:00  Info      Time established as 10/21/25 00:00:00; (27355200 seconds since power on)
seqNum: 0x0000527d  2025-10-24 18:25:42  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x0000527e  2025-10-26 03:00:00  Info      Patrol Read started
seqNum: 0x0000527f  2025-10-26 22:03:50  Info      Patrol Read complete
seqNum: 0x00005280  2025-11-01 16:53:12  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005281  2025-11-04 00:00:00  Info      Time established as 11/04/25 00:00:00; (28564800 seconds since power on)
seqNum: 0x00005282  2025-11-07 16:47:25  Warning   Command timeout on PD 05(e0x20/s5) Path 500056b3a1c2d0c5, CDB: 88 00 00 00 00 01 9a 1c 74 80 00 00 02 00 00 00
seqNum: 0x00005283  2025-11-07 16:47:32  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005284  2025-11-14 23:33:24  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005285  2025-11-18 00:01:00  Info      Time established as 11/18/25 00:00:00; (29774400 seconds since power on)
seqNum: 0x00005286  2025-11-20 01:31:09  Warning   PD 05(e0x20/s5) Path 500056b3a1c2d0c5  reset (Type 03)
seqNum: 0x00005287  2025-11-20 09:59:18  Warning   Unexpected sense: PD 0a(e0x20/s10) Path 500056b3a1c2d0ca, CDB: 88 00 00 00 00 03 04 ca 17 00 00 00 02 00 00 00, Sense: 3/11/00
seqNum: 0x00005288  2025-11-23 03:00:00  Info      Patrol Read started

… (the rest is in the original file)
```

## smart\_weekly\_history.csv

[Open the file](inputs/smart_weekly_history.csv) · CSV table, 871 KB

| poll\_date | host | bay | serial | model | attr\_id | attr\_name | value | worst | thresh | raw\_value | health |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 79 | 64 | 44 | 210196622 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 7 | Seek\_Error\_Rate | 86 | 60 | 45 | 5074181312 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 9 | Power\_On\_Hours | 60 | 60 | 0 | 35345 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 188 | Command\_Timeout | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 194 | Temperature\_Celsius | 28 | 42 | 0 | 28 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 0 | WKD01P13 | ST8000NM000A | 199 | UDMA\_CRC\_Error\_Count | 200 | 200 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 80 | 64 | 44 | 16379698 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 7 | Seek\_Error\_Rate | 88 | 60 | 45 | 9471537894 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 9 | Power\_On\_Hours | 60 | 60 | 0 | 35356 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 188 | Command\_Timeout | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 194 | Temperature\_Celsius | 28 | 42 | 0 | 28 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 1 | WKD03DVN | ST8000NM000A | 199 | UDMA\_CRC\_Error\_Count | 200 | 200 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 83 | 64 | 44 | 112778548 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 312 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 7 | Seek\_Error\_Rate | 89 | 60 | 45 | 736339540 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 9 | Power\_On\_Hours | 60 | 60 | 0 | 35355 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 188 | Command\_Timeout | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 194 | Temperature\_Celsius | 28 | 42 | 0 | 28 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 2 | WKD0LV3Z | ST8000NM000A | 199 | UDMA\_CRC\_Error\_Count | 200 | 200 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 84 | 64 | 44 | 30162762 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 7 | Seek\_Error\_Rate | 89 | 60 | 45 | 9078227505 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 9 | Power\_On\_Hours | 60 | 60 | 0 | 35348 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 188 | Command\_Timeout | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 194 | Temperature\_Celsius | 28 | 42 | 0 | 28 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 3 | WKD0J9JZ | ST8000NM000A | 199 | UDMA\_CRC\_Error\_Count | 200 | 200 | 0 | 2 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 80 | 64 | 44 | 108300892 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 8 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 7 | Seek\_Error\_Rate | 89 | 60 | 45 | 9041114448 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 9 | Power\_On\_Hours | 60 | 60 | 0 | 35350 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 188 | Command\_Timeout | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 194 | Temperature\_Celsius | 29 | 42 | 0 | 29 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 4 | WKD0KZLR | ST8000NM000A | 199 | UDMA\_CRC\_Error\_Count | 200 | 200 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 1 | Raw\_Read\_Error\_Rate | 79 | 64 | 44 | 70715273 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 5 | Reallocated\_Sector\_Ct | 100 | 100 | 10 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 7 | Seek\_Error\_Rate | 88 | 60 | 45 | 632411941 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 9 | Power\_On\_Hours | 82 | 82 | 0 | 15990 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 187 | Reported\_Uncorrect | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 188 | Command\_Timeout | 100 | 98 | 0 | 4295032833 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 194 | Temperature\_Celsius | 29 | 42 | 0 | 29 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 197 | Current\_Pending\_Sector | 100 | 100 | 0 | 0 | PASSED |
| 2025-02-10 | SRV-BK1 | 5 | WRQ1K7PE | ST8000NM000A | 198 | Offline\_Uncorrectable | 100 | 100 | 0 | 0 | PASSED |

… (9,693 more rows in the original file)

## switch\_syslog\_utc.txt

[Open the file](inputs/switch_syslog_utc.txt) · text, 244 KB

```
# syslog collector log01  /var/log/network/switches.log  filter: sw-*   2025-11-01 .. 2026-02-09   timestamps = time received, UTC
2025-11-01T03:47:30Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to down
2025-11-01T04:26:20Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
2025-11-01T05:00:00Z sw-idf4 %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/1: Rx power low warning; Operating value: -10.5 dBm, Threshold value: -9.9 dBm.
2025-11-01T06:12:40Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to down
2025-11-01T06:33:26Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to up
2025-11-01T07:04:29Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
2025-11-01T07:09:00Z sw-core %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/5: Rx power low warning; Operating value: -10.8 dBm, Threshold value: -9.9 dBm.
2025-11-01T07:14:08Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to down
2025-11-01T07:16:05Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to up
2025-11-01T07:36:58Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
2025-11-01T10:36:34Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
2025-11-01T11:00:21Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
2025-11-01T13:45:31Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/1, changed state to down
2025-11-01T13:52:14Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/1, changed state to up
2025-11-01T15:21:24Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to down
2025-11-01T15:56:57Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
2025-11-01T16:15:26Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to down
2025-11-01T16:15:52Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to up
2025-11-01T16:17:05Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to down
2025-11-01T16:33:04Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
2025-11-01T17:14:26Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to down
2025-11-01T17:45:38Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to up
2025-11-01T17:58:09Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
2025-11-01T18:12:35Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/33, changed state to down
2025-11-01T18:22:59Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/33, changed state to up
2025-11-01T18:23:35Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
2025-11-01T20:04:32Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
2025-11-01T20:17:43Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
2025-11-01T22:26:03Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2025-11-01T22:43:14Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2025-11-02T01:56:05Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to down
2025-11-02T02:00:23Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to up
2025-11-02T03:34:36Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to down
2025-11-02T03:59:58Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to up
2025-11-02T04:05:30Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to down
2025-11-02T04:41:54Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
2025-11-02T04:45:03Z sw-idf1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_monitor] [Source: 10.20.4.37] [localport: 22]
2025-11-02T05:02:31Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
2025-11-02T05:34:23Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to down
2025-11-02T05:38:11Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
2025-11-02T05:40:42Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to up
2025-11-02T10:15:04Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to down
2025-11-02T10:24:40Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/3, changed state to down
2025-11-02T10:24:42Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/25, changed state to up
2025-11-02T10:43:51Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/3, changed state to up
2025-11-02T13:16:56Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2025-11-02T13:45:46Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to up
2025-11-02T14:44:26Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to down
2025-11-02T15:24:25Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
2025-11-02T17:57:26Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to down
2025-11-02T18:05:08Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to up
2025-11-02T18:46:05Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2025-11-02T19:25:12Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2025-11-02T20:27:07Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to down
2025-11-02T20:51:56Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to up
2025-11-02T21:46:48Z sw-core %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_backupcfg] [Source: 10.20.4.21] [localport: 22]
2025-11-02T23:28:08Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to down
2025-11-02T23:47:04Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/28, changed state to up
2025-11-03T00:30:46Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to down
2025-11-03T01:03:03Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2025-11-03T01:05:25Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/6, changed state to up
2025-11-03T01:18:08Z sw-idf2 %ILPOWER-5-DETECT: Interface Gi1/0/8: Power Device detected: IEEE PD
2025-11-03T01:29:18Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2025-11-03T02:08:27Z sw-core %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_monitor] [Source: 10.20.4.21] [localport: 22]
2025-11-03T03:00:00Z sw-idf4 %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/1: Rx power low warning; Operating value: -10.7 dBm, Threshold value: -9.9 dBm.
2025-11-03T03:49:51Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
2025-11-03T03:50:00Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
2025-11-03T06:28:00Z sw-core %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/5: Rx power low warning; Operating value: -10.8 dBm, Threshold value: -9.9 dBm.
2025-11-03T10:44:50Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to down
2025-11-03T11:00:41Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/3, changed state to down
2025-11-03T11:05:52Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/3, changed state to up
2025-11-03T11:18:51Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to up
2025-11-03T13:51:00Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down
2025-11-03T14:14:27Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to up
2025-11-03T15:43:52Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to down
2025-11-03T16:09:33Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to up
2025-11-03T21:59:31Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down
2025-11-03T22:04:12Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
2025-11-03T22:08:51Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to up
2025-11-03T22:15:34Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
2025-11-03T22:37:30Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
2025-11-03T22:52:24Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
2025-11-04T01:34:59Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2025-11-04T02:00:08Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to up
2025-11-04T05:39:23Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to down
2025-11-04T06:00:00Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to up
2025-11-04T07:28:04Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to down
2025-11-04T07:49:56Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to down
2025-11-04T08:02:08Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/33, changed state to down
2025-11-04T08:07:34Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to up
2025-11-04T08:07:52Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to up
2025-11-04T08:24:53Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/33, changed state to up
2025-11-04T09:33:27Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to down
2025-11-04T09:35:58Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/5, changed state to up
2025-11-04T10:53:18Z sw-idf3 %ILPOWER-5-DETECT: Interface Gi1/0/5: Power Device detected: IEEE PD
2025-11-04T11:29:20Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/16, changed state to down
2025-11-04T11:52:49Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/16, changed state to up
2025-11-04T16:10:41Z sw-idf1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: rlane] [Source: 10.20.4.40] [localport: 22]
2025-11-04T16:48:53Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to down
2025-11-04T16:52:01Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to up
2025-11-04T17:36:50Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to down
2025-11-04T17:56:23Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/8, changed state to up
2025-11-05T02:18:26Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to down
2025-11-05T02:47:18Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/41, changed state to up
2025-11-05T03:26:03Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to down
2025-11-05T03:35:38Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to up
2025-11-05T05:26:43Z sw-idf1 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_backupcfg] [Source: 10.20.4.40] [localport: 22]
2025-11-05T05:49:47Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
2025-11-05T06:03:50Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
2025-11-05T06:45:44Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2025-11-05T06:46:01Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
2025-11-05T06:58:54Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2025-11-05T06:59:16Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2025-11-05T07:24:51Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
2025-11-05T07:27:52Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to up
2025-11-05T07:58:43Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to down
2025-11-05T08:19:40Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to up
2025-11-05T09:12:59Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to down
2025-11-05T09:15:10Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/34, changed state to up
2025-11-05T09:20:47Z sw-idf2 %ILPOWER-5-DETECT: Interface Gi1/0/37: Power Device detected: IEEE PD
2025-11-05T11:41:53Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2025-11-05T11:59:59Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2025-11-05T14:55:00Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to down
2025-11-05T15:00:00Z sw-idf4 %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/1: Rx power low warning; Operating value: -10.6 dBm, Threshold value: -9.9 dBm.
2025-11-05T15:18:46Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/44, changed state to up
2025-11-05T18:51:00Z sw-core %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/5: Rx power low warning; Operating value: -11.0 dBm, Threshold value: -9.9 dBm.
2025-11-05T20:48:03Z sw-core %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_monitor] [Source: 10.20.4.21] [localport: 22]
2025-11-05T22:31:20Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to down
2025-11-05T22:41:09Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/29, changed state to up
2025-11-06T00:03:26Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to down
2025-11-06T00:39:48Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/40, changed state to up
2025-11-06T02:08:48Z sw-idf2 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: rlane] [Source: 10.20.4.21] [localport: 22]
2025-11-06T02:13:03Z sw-core %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: rlane] [Source: 10.20.4.37] [localport: 22]
2025-11-06T03:35:03Z sw-idf3 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_monitor] [Source: 10.20.4.40] [localport: 22]
2025-11-06T04:05:54Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to down
2025-11-06T04:25:58Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/27, changed state to up
2025-11-06T05:07:32Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to down
2025-11-06T05:12:44Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/42, changed state to down
2025-11-06T05:25:00Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/14, changed state to up
2025-11-06T05:32:09Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/42, changed state to up
2025-11-06T06:49:43Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
2025-11-06T07:13:18Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
2025-11-06T08:53:11Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to down
2025-11-06T08:56:57Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/11, changed state to up
2025-11-06T18:58:44Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to down
2025-11-06T19:28:12Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/30, changed state to up
2025-11-06T22:31:52Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to down
2025-11-06T22:34:06Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/20, changed state to up
2025-11-06T22:52:25Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2025-11-06T23:32:20Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2025-11-07T02:57:52Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to down
2025-11-07T03:26:35Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/39, changed state to up
2025-11-07T07:25:52Z sw-idf3 %ILPOWER-5-DETECT: Interface Gi1/0/45: Power Device detected: IEEE PD
2025-11-07T08:37:59Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to down
2025-11-07T08:53:29Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/4, changed state to up
2025-11-07T09:00:00Z sw-idf4 %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/1: Rx power low warning; Operating value: -10.8 dBm, Threshold value: -9.9 dBm.
2025-11-07T09:13:26Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to down
2025-11-07T09:47:18Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/26, changed state to up
2025-11-07T09:48:00Z sw-core %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/5: Rx power low warning; Operating value: -10.9 dBm, Threshold value: -9.9 dBm.
2025-11-07T10:37:20Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to down
2025-11-07T10:42:59Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/36, changed state to up
2025-11-07T15:59:27Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
2025-11-07T16:12:40Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
2025-11-07T20:38:08Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to down
2025-11-07T20:40:08Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to down
2025-11-07T20:46:05Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/35, changed state to up
2025-11-07T21:14:24Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/23, changed state to up
2025-11-07T23:28:10Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/31, changed state to down
2025-11-07T23:49:03Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/31, changed state to up
2025-11-08T06:56:45Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to down
2025-11-08T07:10:37Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/24, changed state to up
2025-11-08T07:37:13Z sw-idf4 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: rlane] [Source: 10.20.4.37] [localport: 22]
2025-11-08T12:08:50Z sw-idf4 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: svc_backupcfg] [Source: 10.20.4.40] [localport: 22]
2025-11-08T14:49:53Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to down
2025-11-08T14:59:24Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/10, changed state to up
2025-11-08T21:57:48Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to down
2025-11-08T22:21:30Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/38, changed state to up
2025-11-09T00:34:33Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to down
2025-11-09T00:36:12Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/13, changed state to up
2025-11-09T01:06:57Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to down
2025-11-09T01:15:25Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/12, changed state to up
2025-11-09T03:06:28Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to down
2025-11-09T03:31:34Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/9, changed state to up
2025-11-09T04:15:25Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to down
2025-11-09T04:19:27Z sw-idf2 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/7, changed state to up
2025-11-09T09:04:14Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to down
2025-11-09T09:09:43Z sw-idf1 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/22, changed state to up
2025-11-09T11:04:18Z sw-idf2 %SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: rlane] [Source: 10.20.4.37] [localport: 22]
2025-11-09T14:57:05Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/42, changed state to down
2025-11-09T15:16:46Z sw-idf4 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/42, changed state to up
2025-11-09T17:22:47Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/32, changed state to down
2025-11-09T17:26:47Z sw-idf3 %LINK-3-UPDOWN: Interface GigabitEthernet1/0/32, changed state to up
2025-11-09T20:00:00Z sw-idf4 %SFF8472-5-THRESHOLD_VIOLATION: Te1/1/1: Rx power low warning; Operating value: -10.9 dBm, Threshold value: -9.9 dBm.

… (the rest is in the original file)
```

## switch\_weekly\_poll.xlsx

[Open the file](inputs/switch_weekly_poll.xlsx) · Excel workbook, 39 KB

**Sheet: DOM weekly**

| poll\_date | link | switch | port | optic | temp\_C | bias\_mA | tx\_dBm | rx\_dBm |
|---|---|---|---|---|---|---|---|---|
| 2025-02-10 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34 | 6.5 | -2.4 | -4.8 |
| 2025-02-10 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 39.3 | 6.9 | -2.5 | -4.7 |
| 2025-02-10 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 33 | 6.4 | -2.4 | -5.3 |
| 2025-02-10 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 36.7 | 6.6 | -2.5 | -5.2 |
| 2025-02-10 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 33 | 6.5 | -2.4 | -4.8 |
| 2025-02-10 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 36.4 | 6.3 | -2.3 | -4.9 |
| 2025-02-10 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 34.2 | 6.5 | -2.3 | -4.8 |
| 2025-02-10 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 35.2 | 6.4 | -2.2 | -4.9 |
| 2025-02-17 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34.2 | 6.6 | -2.3 | -4.9 |
| 2025-02-17 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 40.3 | 6.7 | -2.5 | -4.6 |
| 2025-02-17 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 33.1 | 6.5 | -2.4 | -5.4 |
| 2025-02-17 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 36 | 6.7 | -2.5 | -5.3 |
| 2025-02-17 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 33.7 | 6.5 | -2.5 | -4.7 |
| 2025-02-17 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 35.6 | 6.3 | -2.2 | -5 |
| 2025-02-17 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 34.2 | 6.6 | -2.4 | -4.7 |
| 2025-02-17 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 35.2 | 6.3 | -2.2 | -5 |
| 2025-02-24 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 33.9 | 6.5 | -2.4 | -4.9 |
| 2025-02-24 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 39.5 | 6.8 | -2.6 | -4.7 |
| 2025-02-24 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 33.6 | 6.4 | -2.5 | -5.3 |
| 2025-02-24 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 35.6 | 6.6 | -2.5 | -5.2 |
| 2025-02-24 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 33.4 | 6.5 | -2.5 | -4.6 |
| 2025-02-24 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 35.2 | 6.2 | -2.2 | -5 |
| 2025-02-24 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 34.3 | 6.5 | -2.6 | -4.8 |
| 2025-02-24 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 36.6 | 6.4 | -2.2 | -5.1 |
| 2025-03-03 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 33.9 | 6.5 | -2.3 | -4.9 |
| 2025-03-03 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 40.4 | 6.8 | -2.5 | -4.6 |
| 2025-03-03 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 33.6 | 6.4 | -2.4 | -5.4 |
| 2025-03-03 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 35.8 | 6.5 | -2.6 | -5.1 |
| 2025-03-03 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 32.7 | 6.4 | -2.6 | -4.7 |
| 2025-03-03 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 35.6 | 6.4 | -2.3 | -5 |
| 2025-03-03 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 33.6 | 6.4 | -2.4 | -4.8 |
| 2025-03-03 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 36.3 | 6.5 | -2.2 | -5 |
| 2025-03-10 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34.6 | 6.5 | -2.3 | -4.9 |
| 2025-03-10 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 40.8 | 6.8 | -2.6 | -4.6 |
| 2025-03-10 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 34 | 6.4 | -2.4 | -5.4 |
| 2025-03-10 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 36.1 | 6.7 | -2.5 | -5.2 |
| 2025-03-10 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 32.7 | 6.5 | -2.4 | -4.7 |
| 2025-03-10 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 36.9 | 6.4 | -2.2 | -4.9 |
| 2025-03-10 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 33.9 | 6.5 | -2.4 | -4.8 |
| 2025-03-10 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 35.8 | 6.3 | -2.2 | -5 |
| 2025-03-17 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34 | 6.5 | -2.3 | -4.9 |
| 2025-03-17 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 41.1 | 6.7 | -2.7 | -4.7 |
| 2025-03-17 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 34.6 | 6.4 | -2.4 | -5.3 |
| 2025-03-17 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 35.5 | 6.5 | -2.6 | -5.2 |
| 2025-03-17 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 33.9 | 6.6 | -2.4 | -4.8 |
| 2025-03-17 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 37 | 6.3 | -2.3 | -4.9 |
| 2025-03-17 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 34.2 | 6.4 | -2.4 | -4.8 |
| 2025-03-17 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 36.6 | 6.3 | -2.2 | -5 |
| 2025-03-24 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34.8 | 6.5 | -2.3 | -4.9 |
| 2025-03-24 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 42.2 | 6.9 | -2.6 | -4.6 |
| 2025-03-24 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 34.3 | 6.4 | -2.4 | -5.4 |
| 2025-03-24 | MDF-IDF2 | SW-IDF2 | Te1/1/1 | SFP-10G-SR | 36.9 | 6.6 | -2.5 | -5.3 |
| 2025-03-24 | MDF-IDF3 | SW-CORE | Te1/1/4 | SFP-10G-SR | 34.5 | 6.4 | -2.4 | -4.7 |
| 2025-03-24 | MDF-IDF3 | SW-IDF3 | Te1/1/1 | SFP-10G-SR | 36.3 | 6.2 | -2.2 | -4.9 |
| 2025-03-24 | MDF-IDF4 | SW-CORE | Te1/1/5 | SFP-10G-SR | 33.8 | 6.5 | -2.3 | -4.8 |
| 2025-03-24 | MDF-IDF4 | SW-IDF4 | Te1/1/1 | SFP-10G-SR | 36.8 | 6.4 | -2.2 | -4.9 |
| 2025-03-31 | MDF-IDF1 | SW-CORE | Te1/1/2 | SFP-10G-SR | 34.2 | 6.5 | -2.3 | -4.9 |
| 2025-03-31 | MDF-IDF1 | SW-IDF1 | Te1/1/1 | SFP-10G-SR | 41.6 | 6.8 | -2.6 | -4.6 |
| 2025-03-31 | MDF-IDF2 | SW-CORE | Te1/1/3 | SFP-10G-SR | 33.7 | 6.4 | -2.4 | -5.4 |

… (365 more rows in the original file)

**Sheet: Uplink errors**

| month | switch | port | input\_errors | crc | output\_drops |
|---|---|---|---|---|---|
| 2025-03 | SW-CORE | Te1/1/2 | 0 | 0 | 19 |
| 2025-03 | SW-IDF1 | Te1/1/1 | 0 | 0 | 28 |
| 2025-03 | SW-CORE | Te1/1/3 | 0 | 0 | 13 |
| 2025-03 | SW-IDF2 | Te1/1/1 | 0 | 0 | 24 |
| 2025-03 | SW-CORE | Te1/1/4 | 1 | 1 | 27 |
| 2025-03 | SW-IDF3 | Te1/1/1 | 0 | 0 | 10 |
| 2025-03 | SW-CORE | Te1/1/5 | 1 | 1 | 9 |
| 2025-03 | SW-IDF4 | Te1/1/1 | 0 | 0 | 24 |
| 2025-04 | SW-CORE | Te1/1/2 | 0 | 0 | 3 |
| 2025-04 | SW-IDF1 | Te1/1/1 | 0 | 0 | 26 |
| 2025-04 | SW-CORE | Te1/1/3 | 1 | 1 | 33 |
| 2025-04 | SW-IDF2 | Te1/1/1 | 1 | 1 | 36 |
| 2025-04 | SW-CORE | Te1/1/4 | 0 | 0 | 32 |
| 2025-04 | SW-IDF3 | Te1/1/1 | 0 | 0 | 6 |
| 2025-04 | SW-CORE | Te1/1/5 | 0 | 0 | 6 |
| 2025-04 | SW-IDF4 | Te1/1/1 | 0 | 0 | 16 |
| 2025-05 | SW-CORE | Te1/1/2 | 0 | 0 | 33 |
| 2025-05 | SW-IDF1 | Te1/1/1 | 0 | 0 | 36 |
| 2025-05 | SW-CORE | Te1/1/3 | 0 | 0 | 34 |
| 2025-05 | SW-IDF2 | Te1/1/1 | 0 | 0 | 11 |
| 2025-05 | SW-CORE | Te1/1/4 | 1 | 1 | 26 |
| 2025-05 | SW-IDF3 | Te1/1/1 | 0 | 0 | 24 |
| 2025-05 | SW-CORE | Te1/1/5 | 0 | 0 | 21 |
| 2025-05 | SW-IDF4 | Te1/1/1 | 1 | 1 | 30 |
| 2025-06 | SW-CORE | Te1/1/2 | 1 | 1 | 16 |
| 2025-06 | SW-IDF1 | Te1/1/1 | 0 | 0 | 13 |
| 2025-06 | SW-CORE | Te1/1/3 | 0 | 0 | 17 |
| 2025-06 | SW-IDF2 | Te1/1/1 | 0 | 0 | 39 |
| 2025-06 | SW-CORE | Te1/1/4 | 0 | 0 | 1 |
| 2025-06 | SW-IDF3 | Te1/1/1 | 0 | 0 | 26 |
| 2025-06 | SW-CORE | Te1/1/5 | 0 | 0 | 11 |
| 2025-06 | SW-IDF4 | Te1/1/1 | 0 | 0 | 28 |
| 2025-07 | SW-CORE | Te1/1/2 | 0 | 0 | 16 |
| 2025-07 | SW-IDF1 | Te1/1/1 | 0 | 0 | 23 |
| 2025-07 | SW-CORE | Te1/1/3 | 0 | 0 | 22 |
| 2025-07 | SW-IDF2 | Te1/1/1 | 1 | 1 | 1 |
| 2025-07 | SW-CORE | Te1/1/4 | 0 | 0 | 13 |
| 2025-07 | SW-IDF3 | Te1/1/1 | 0 | 0 | 32 |
| 2025-07 | SW-CORE | Te1/1/5 | 0 | 0 | 11 |
| 2025-07 | SW-IDF4 | Te1/1/1 | 0 | 0 | 36 |
| 2025-08 | SW-CORE | Te1/1/2 | 0 | 0 | 23 |
| 2025-08 | SW-IDF1 | Te1/1/1 | 1 | 1 | 6 |
| 2025-08 | SW-CORE | Te1/1/3 | 1 | 1 | 32 |
| 2025-08 | SW-IDF2 | Te1/1/1 | 1 | 1 | 18 |
| 2025-08 | SW-CORE | Te1/1/4 | 0 | 0 | 40 |
| 2025-08 | SW-IDF3 | Te1/1/1 | 0 | 0 | 8 |
| 2025-08 | SW-CORE | Te1/1/5 | 0 | 0 | 13 |
| 2025-08 | SW-IDF4 | Te1/1/1 | 0 | 0 | 16 |
| 2025-09 | SW-CORE | Te1/1/2 | 0 | 0 | 36 |
| 2025-09 | SW-IDF1 | Te1/1/1 | 1 | 1 | 29 |
| 2025-09 | SW-CORE | Te1/1/3 | 0 | 0 | 1 |
| 2025-09 | SW-IDF2 | Te1/1/1 | 0 | 0 | 38 |
| 2025-09 | SW-CORE | Te1/1/4 | 0 | 0 | 32 |
| 2025-09 | SW-IDF3 | Te1/1/1 | 0 | 0 | 12 |
| 2025-09 | SW-CORE | Te1/1/5 | 0 | 0 | 26 |
| 2025-09 | SW-IDF4 | Te1/1/1 | 0 | 0 | 38 |
| 2025-10 | SW-CORE | Te1/1/2 | 0 | 0 | 3 |
| 2025-10 | SW-IDF1 | Te1/1/1 | 1 | 1 | 11 |
| 2025-10 | SW-CORE | Te1/1/3 | 1 | 1 | 21 |

… (38 more rows in the original file)

**Sheet: Environment**

| poll\_date | device | inlet\_C | fan1\_rpm | fan2\_rpm | fan3\_rpm | fan\_status | psu\_status | cpu\_5min\_pct |
|---|---|---|---|---|---|---|---|---|
| 2025-02-10 | SW-CORE | 23 | 5160 | 5199 | 5221 | OK | OK | 7 |
| 2025-02-10 | SW-IDF1 | 36 | 7996 | 7977 | 7939 | OK | OK | 11 |
| 2025-02-10 | SW-IDF2 | 25 | 5313 | 5287 | 5309 | OK | OK | 14 |
| 2025-02-10 | SW-IDF3 | 25 | 5325 | 5285 | 5363 | OK | OK | 13 |
| 2025-02-10 | SW-IDF4 | 24 | 5173 | 5219 | 5223 | OK | OK | 8 |
| 2025-02-10 | FW1 | 24 | 5190 | 5158 |   | OK | OK | 8 |
| 2025-02-17 | SW-CORE | 23 | 5229 | 5165 | 5172 | OK | OK | 14 |
| 2025-02-17 | SW-IDF1 | 37 | 8331 | 8343 | 8405 | OK | OK | 14 |
| 2025-02-17 | SW-IDF2 | 25 | 5289 | 5377 | 5339 | OK | OK | 10 |
| 2025-02-17 | SW-IDF3 | 27 | 5743 | 5675 | 5685 | OK | OK | 6 |
| 2025-02-17 | SW-IDF4 | 22 | 5202 | 5143 | 5160 | OK | OK | 8 |
| 2025-02-17 | FW1 | 23 | 5176 | 5154 |   | OK | OK | 11 |
| 2025-02-24 | SW-CORE | 24 | 5229 | 5157 | 5156 | OK | OK | 6 |
| 2025-02-24 | SW-IDF1 | 37 | 8242 | 8175 | 8214 | OK | OK | 11 |
| 2025-02-24 | SW-IDF2 | 26 | 5322 | 5271 | 5380 | OK | OK | 6 |
| 2025-02-24 | SW-IDF3 | 26 | 5460 | 5456 | 5410 | OK | OK | 14 |
| 2025-02-24 | SW-IDF4 | 24 | 5229 | 5171 | 5227 | OK | OK | 7 |
| 2025-02-24 | FW1 | 24 | 5190 | 5238 |   | OK | OK | 11 |
| 2025-03-03 | SW-CORE | 24 | 5159 | 5141 | 5146 | OK | OK | 8 |
| 2025-03-03 | SW-IDF1 | 38 | 8508 | 8471 | 8416 | OK | OK | 11 |
| 2025-03-03 | SW-IDF2 | 26 | 5447 | 5444 | 5475 | OK | OK | 10 |
| 2025-03-03 | SW-IDF3 | 27 | 5696 | 5673 | 5748 | OK | OK | 7 |
| 2025-03-03 | SW-IDF4 | 24 | 5180 | 5164 | 5214 | OK | OK | 8 |
| 2025-03-03 | FW1 | 24 | 5245 | 5178 |   | OK | OK | 6 |
| 2025-03-10 | SW-CORE | 23 | 5215 | 5171 | 5156 | OK | OK | 11 |
| 2025-03-10 | SW-IDF1 | 38 | 8651 | 8646 | 8606 | OK | OK | 10 |
| 2025-03-10 | SW-IDF2 | 26 | 5379 | 5385 | 5414 | OK | OK | 7 |
| 2025-03-10 | SW-IDF3 | 27 | 5732 | 5721 | 5717 | OK | OK | 10 |
| 2025-03-10 | SW-IDF4 | 24 | 5202 | 5146 | 5167 | OK | OK | 12 |
| 2025-03-10 | FW1 | 24 | 5166 | 5236 |   | OK | OK | 14 |
| 2025-03-17 | SW-CORE | 23 | 5249 | 5166 | 5194 | OK | OK | 9 |
| 2025-03-17 | SW-IDF1 | 39 | 8714 | 8750 | 8716 | OK | OK | 13 |
| 2025-03-17 | SW-IDF2 | 27 | 5646 | 5605 | 5680 | OK | OK | 10 |
| 2025-03-17 | SW-IDF3 | 27 | 5654 | 5674 | 5711 | OK | OK | 12 |
| 2025-03-17 | SW-IDF4 | 24 | 5236 | 5146 | 5238 | OK | OK | 8 |
| 2025-03-17 | FW1 | 24 | 5232 | 5250 |   | OK | OK | 10 |
| 2025-03-24 | SW-CORE | 23 | 5215 | 5237 | 5249 | OK | OK | 6 |
| 2025-03-24 | SW-IDF1 | 39 | 8950 | 8971 | 8887 | OK | OK | 12 |
| 2025-03-24 | SW-IDF2 | 26 | 5524 | 5521 | 5592 | OK | OK | 13 |
| 2025-03-24 | SW-IDF3 | 28 | 5821 | 5901 | 5907 | OK | OK | 12 |
| 2025-03-24 | SW-IDF4 | 25 | 5254 | 5148 | 5220 | OK | OK | 10 |
| 2025-03-24 | FW1 | 25 | 5236 | 5183 |   | OK | OK | 8 |
| 2025-03-31 | SW-CORE | 23 | 5161 | 5210 | 5146 | OK | OK | 9 |
| 2025-03-31 | SW-IDF1 | 40 | 9104 | 9086 | 9120 | OK | OK | 10 |
| 2025-03-31 | SW-IDF2 | 27 | 5755 | 5789 | 5738 | OK | OK | 10 |
| 2025-03-31 | SW-IDF3 | 28 | 6074 | 6119 | 6037 | OK | OK | 8 |
| 2025-03-31 | SW-IDF4 | 25 | 5218 | 5212 | 5190 | OK | OK | 7 |
| 2025-03-31 | FW1 | 23 | 5236 | 5208 |   | OK | OK | 14 |
| 2025-04-07 | SW-CORE | 23 | 5209 | 5242 | 5220 | OK | OK | 11 |
| 2025-04-07 | SW-IDF1 | 40 | 9155 | 9175 | 9237 | OK | OK | 7 |
| 2025-04-07 | SW-IDF2 | 27 | 5868 | 5841 | 5797 | OK | OK | 9 |
| 2025-04-07 | SW-IDF3 | 28 | 6093 | 6040 | 6055 | OK | OK | 10 |
| 2025-04-07 | SW-IDF4 | 25 | 5316 | 5263 | 5267 | OK | OK | 6 |
| 2025-04-07 | FW1 | 24 | 5209 | 5253 |   | OK | OK | 10 |
| 2025-04-14 | SW-CORE | 24 | 5196 | 5226 | 5235 | OK | OK | 12 |
| 2025-04-14 | SW-IDF1 | 41 | 9361 | 9329 | 9279 | OK | OK | 14 |
| 2025-04-14 | SW-IDF2 | 27 | 5750 | 5810 | 5820 | OK | OK | 14 |
| 2025-04-14 | SW-IDF3 | 29 | 6179 | 6167 | 6137 | OK | OK | 11 |
| 2025-04-14 | SW-IDF4 | 26 | 5373 | 5451 | 5448 | OK | OK | 8 |

… (259 more rows in the original file)

**Sheet: Thresholds**

| item | high alarm | high warn | low warn | low alarm |
|---|---|---|---|---|
| SFP-10G-SR Tx power (dBm) | 1.7 | -1.3 | -7.3 | -11.3 |
| SFP-10G-SR Rx power (dBm) | 2 | -1 | -9.9 | -13.9 |
| SFP-10G-SR bias (mA) | 13 | 12.5 | 2 | 1 |
| C9300 inlet temp (C) | 56 (red) | 46 (yellow) |   |   |
| As read from the devices. All four uplinks are OM3, LC-LC, 85-210 m. |   |   |   |   |

## upper\_rogue\_health\_check\_quote.pdf

[Open the file](inputs/upper_rogue_health_check_quote.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
URB-26-0217
Page 1
Upper Rogue Business Systems, Inc.
Grants Pass, OR    541-555-0142
Hardware health check and quote URB-26-0217
February 3, 2026. Prices good through March 13, 2026.
For: Antelope Creek Millwork, Medford, OR. Attn: Marilyn Guerrero
Prepared by: Evelyn Andrews, Account Manager
We reviewed console status pages and current readings on site January 29 and 30. Seventeen units were looked at.
Section A. Recommended replacements
#
Equipment
Finding and recommendation
Item
Qty
Unit
Extended
1
SRV-ERP1
Average write latency 14 ms, should be
1-2 ms. Platform is 8 years old and out of
support. Replace server.
PowerEdge R760
replacement server
1
$21,480.00
$21,480.00
2
SW-IDF3
8 unplanned restarts since Nov 12. Power
supply already replaced by customer.
Points to system board. Replace switch.
C9300-48P-E, 3-yr support
1
$6,940.00
$6,940.00
3
SW-IDF1
Inlet over 46 C. Heat-stressed, replace
before it fails.
C9300-48P-E, 3-yr support
1
$6,940.00
$6,940.00
4
SW-IDF2
Receive power low and CRC errors on
uplink. Replace optic at IDF2.
SFP-10G-SR
1
$465.00
$465.00
5
SW-IDF4
Receive power low both ends. Replace
both optics.
SFP-10G-SR
2
$465.00
$930.00
6
UPS-A
Battery at end of life, runtime 6 min.
Replace battery.
APCRBC43 battery
cartridge
1
$512.00
$512.00
7
SRV-VH1
Repeated correctable errors on DIMM A3.
Replace as a pair.
32GB RDIMM
2
$415.00
$830.00
8
SRV-BK1
High error counts on drives 2, 5, 7 and 9.
Replace all four.
8TB 7.2K SATA 512e,
ST8000NM000A
4
$329.00
$1,316.00
Installation labor (fixed)
$3,200.00
$3,200.00
Section A total
$42,613.00
No action recommended on: SRV-VH2 (clean), SRV-MES1 (SSDs healthy, 26% life left), SW-CORE (no alarms), FW1, UPS-B,
UPS-IDF1, UPS-IDF2, UPS-IDF3 (100% charge, 38 min runtime, no alarms), UPS-IDF4. On SRV-BK1 all other drives report PASSED.
Section B. Unit prices for other parts and services
Item
Part
Unit price
Lead time (business
days from PO)
Smart-UPS 3000VA rackmount, new, battery included
SMT3000RM2UC
$2,985.00
10
Battery cartridge, SMT3000RM2U
APCRBC43
$512.00
3
Battery cartridge, SMT1500RM2U
APCRBC133
$219.00
3
RAID controller battery, R730 H730P Mini
$148.00
5
Drive backplane, R540 12 x 3.5", tested pull, 90-day warranty
$264.00
5
Mini-SAS cable, R540 backplane to controller
$48.00
5
8TB 7.2K SATA 512e, Dell carrier
ST8000NM000A
$329.00
3
960GB SATA SSD, read intensive, 1,752 TBW, Dell carrier
PM893
$398.00
20 to 25

--- page 2 of 2 ---
URB-26-0217
Page 2
Item
Part
Unit price
Lead time (business
days from PO)
960GB SATA SSD, mixed use, 5,256 TBW, Dell carrier
PM897
$648.00
20 to 25
10G optic
SFP-10G-SR
$465.00
3
32GB RDIMM, R740
$415.00
3
Fiber technician, one link: inspect, OTDR both ends, re-terminate
as needed. Fixed price
$740.00
7
Freight, small parts, per order (any quantity)
$35.00
Freight, rackmount UPS
$145.00
Items may be ordered individually from either section at the prices shown. Installation labor applies only if Section A is accepted in full.
Oregon has no sales tax. Opened parts are not returnable.
Accepted by: ______________________________    Date: ______________
```

## ups\_data\_log.csv

[Open the file](inputs/ups_data_log.csv) · CSV table, 649 KB

| ups | date | time | Vmin | Vmax | Vout | %Wout | Freq | %Cap | Vbat | TupsC | RunT\_min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| UPS-A | 02/10/2025 | 02:08:00 | 120.2 | 121.8 | 121.0 | 44.8 | 60.0 | 100.0 | 56.0 | 27.5 | 14 |
| UPS-A | 02/10/2025 | 08:08:00 | 120.0 | 121.7 | 120.9 | 45.8 | 60.0 | 100.0 | 56.0 | 26.6 | 14 |
| UPS-A | 02/10/2025 | 14:08:00 | 120.6 | 123.3 | 121.9 | 45.1 | 60.0 | 100.0 | 56.1 | 27.0 | 14 |
| UPS-A | 02/10/2025 | 20:08:00 | 120.2 | 121.2 | 120.7 | 46.4 | 60.0 | 100.0 | 56.1 | 27.6 | 14 |
| UPS-A | 02/11/2025 | 02:08:00 | 120.7 | 121.7 | 121.2 | 45.1 | 60.0 | 100.0 | 56.2 | 27.5 | 14 |
| UPS-A | 02/11/2025 | 08:08:00 | 120.8 | 123.6 | 122.2 | 45.5 | 60.0 | 100.0 | 56.1 | 27.1 | 14 |
| UPS-A | 02/11/2025 | 14:08:00 | 120.1 | 123.2 | 121.7 | 45.7 | 60.0 | 100.0 | 56.2 | 28.2 | 14 |
| UPS-A | 02/11/2025 | 20:08:00 | 119.8 | 121.7 | 120.8 | 47.1 | 60.0 | 100.0 | 56.1 | 27.7 | 14 |
| UPS-A | 02/12/2025 | 02:08:00 | 118.9 | 120.5 | 119.7 | 45.6 | 60.0 | 100.0 | 56.0 | 27.0 | 14 |
| UPS-A | 02/12/2025 | 08:08:00 | 119.3 | 120.4 | 119.9 | 45.6 | 60.0 | 100.0 | 56.1 | 27.3 | 14 |
| UPS-A | 02/12/2025 | 14:08:00 | 119.5 | 120.8 | 120.1 | 45.7 | 60.0 | 100.0 | 56.1 | 27.5 | 14 |
| UPS-A | 02/12/2025 | 20:08:00 | 120.1 | 122.9 | 121.5 | 45.4 | 60.0 | 100.0 | 56.1 | 27.1 | 14 |
| UPS-A | 02/13/2025 | 02:08:00 | 118.8 | 120.1 | 119.5 | 44.0 | 60.0 | 100.0 | 56.1 | 27.0 | 14 |
| UPS-A | 02/13/2025 | 08:08:00 | 119.3 | 122.4 | 120.9 | 45.2 | 60.0 | 100.0 | 56.0 | 27.9 | 14 |
| UPS-A | 02/13/2025 | 14:08:00 | 118.9 | 121.2 | 120.0 | 47.2 | 60.0 | 100.0 | 56.1 | 27.3 | 14 |
| UPS-A | 02/13/2025 | 20:08:00 | 118.1 | 121.3 | 119.7 | 47.0 | 60.0 | 100.0 | 56.2 | 27.8 | 14 |
| UPS-A | 02/14/2025 | 02:08:00 | 119.0 | 121.6 | 120.3 | 44.2 | 60.0 | 100.0 | 56.1 | 28.0 | 14 |
| UPS-A | 02/14/2025 | 08:08:00 | 119.8 | 121.1 | 120.5 | 46.2 | 60.0 | 100.0 | 56.1 | 27.1 | 14 |
| UPS-A | 02/14/2025 | 14:08:00 | 119.6 | 120.7 | 120.1 | 46.3 | 60.0 | 100.0 | 56.1 | 27.8 | 14 |
| UPS-A | 02/14/2025 | 20:08:00 | 120.2 | 121.2 | 120.7 | 46.7 | 60.0 | 100.0 | 56.2 | 27.5 | 14 |
| UPS-A | 02/15/2025 | 02:08:00 | 117.6 | 120.7 | 119.2 | 45.4 | 60.0 | 100.0 | 56.2 | 27.7 | 14 |
| UPS-A | 02/15/2025 | 08:08:00 | 119.6 | 122.3 | 121.0 | 45.0 | 60.0 | 100.0 | 56.1 | 26.9 | 14 |
| UPS-A | 02/15/2025 | 14:08:00 | 119.3 | 120.3 | 119.8 | 45.7 | 60.0 | 100.0 | 56.0 | 27.4 | 14 |
| UPS-A | 02/15/2025 | 20:08:00 | 119.4 | 122.4 | 120.9 | 47.1 | 60.0 | 100.0 | 56.2 | 27.9 | 14 |
| UPS-A | 02/16/2025 | 02:08:00 | 120.1 | 122.3 | 121.2 | 45.2 | 60.0 | 100.0 | 56.2 | 27.5 | 14 |
| UPS-A | 02/16/2025 | 08:08:00 | 120.7 | 122.3 | 121.5 | 44.6 | 60.0 | 100.0 | 56.2 | 27.8 | 14 |
| UPS-A | 02/16/2025 | 14:08:00 | 119.0 | 121.6 | 120.3 | 43.3 | 60.0 | 100.0 | 56.1 | 27.0 | 14 |
| UPS-A | 02/16/2025 | 20:08:00 | 119.7 | 121.0 | 120.3 | 45.2 | 60.0 | 100.0 | 56.1 | 27.4 | 14 |
| UPS-A | 02/17/2025 | 02:08:00 | 120.2 | 122.9 | 121.6 | 44.3 | 60.0 | 100.0 | 56.2 | 27.4 | 14 |
| UPS-A | 02/17/2025 | 08:08:00 | 120.5 | 122.9 | 121.7 | 46.9 | 60.0 | 100.0 | 56.0 | 27.8 | 14 |
| UPS-A | 02/17/2025 | 14:08:00 | 119.4 | 120.8 | 120.1 | 46.2 | 60.0 | 100.0 | 56.1 | 27.6 | 14 |
| UPS-A | 02/17/2025 | 20:08:00 | 119.4 | 120.7 | 120.1 | 45.2 | 60.0 | 100.0 | 56.1 | 27.4 | 14 |
| UPS-A | 02/18/2025 | 02:08:00 | 120.5 | 121.8 | 121.1 | 44.1 | 60.0 | 100.0 | 56.2 | 27.9 | 14 |
| UPS-A | 02/18/2025 | 08:08:00 | 119.6 | 121.8 | 120.7 | 44.3 | 60.0 | 100.0 | 56.1 | 27.6 | 14 |
| UPS-A | 02/18/2025 | 14:08:00 | 119.1 | 122.0 | 120.5 | 46.6 | 60.0 | 100.0 | 56.2 | 27.0 | 14 |
| UPS-A | 02/18/2025 | 20:08:00 | 118.9 | 121.8 | 120.3 | 45.6 | 60.0 | 100.0 | 56.1 | 27.7 | 14 |
| UPS-A | 02/19/2025 | 02:08:00 | 119.0 | 121.1 | 120.0 | 44.6 | 60.0 | 100.0 | 56.2 | 28.0 | 14 |
| UPS-A | 02/19/2025 | 08:08:00 | 118.4 | 120.8 | 119.6 | 45.0 | 60.0 | 100.0 | 56.2 | 27.7 | 14 |
| UPS-A | 02/19/2025 | 14:08:00 | 121.3 | 123.9 | 122.6 | 45.0 | 60.0 | 100.0 | 56.1 | 27.9 | 14 |
| UPS-A | 02/19/2025 | 20:08:00 | 120.2 | 123.1 | 121.7 | 45.6 | 60.0 | 100.0 | 56.2 | 27.6 | 14 |
| UPS-A | 02/20/2025 | 02:08:00 | 119.9 | 121.9 | 120.9 | 43.8 | 60.0 | 100.0 | 56.3 | 28.0 | 14 |
| UPS-A | 02/20/2025 | 08:08:00 | 119.0 | 120.2 | 119.6 | 45.1 | 60.0 | 100.0 | 56.1 | 27.8 | 14 |
| UPS-A | 02/20/2025 | 14:08:00 | 119.3 | 122.2 | 120.8 | 44.8 | 60.0 | 100.0 | 56.2 | 27.6 | 14 |
| UPS-A | 02/20/2025 | 20:08:00 | 119.3 | 122.4 | 120.9 | 45.6 | 60.0 | 100.0 | 56.2 | 27.8 | 14 |
| UPS-A | 02/21/2025 | 02:08:00 | 119.3 | 122.2 | 120.7 | 43.8 | 60.0 | 100.0 | 56.1 | 27.8 | 14 |
| UPS-A | 02/21/2025 | 08:08:00 | 118.9 | 122.0 | 120.4 | 46.6 | 60.0 | 100.0 | 56.2 | 28.2 | 14 |
| UPS-A | 02/21/2025 | 14:08:00 | 118.7 | 120.6 | 119.6 | 45.8 | 60.0 | 100.0 | 56.2 | 27.8 | 14 |
| UPS-A | 02/21/2025 | 20:08:00 | 119.4 | 122.1 | 120.7 | 46.5 | 60.0 | 100.0 | 56.1 | 27.5 | 14 |
| UPS-A | 02/22/2025 | 02:08:00 | 119.8 | 121.7 | 120.8 | 45.4 | 60.0 | 100.0 | 56.2 | 27.9 | 14 |
| UPS-A | 02/22/2025 | 08:08:00 | 118.6 | 119.7 | 119.1 | 46.3 | 60.0 | 100.0 | 56.2 | 28.1 | 14 |
| UPS-A | 02/22/2025 | 14:08:00 | 119.1 | 120.9 | 120.0 | 45.3 | 60.0 | 100.0 | 56.1 | 28.2 | 14 |
| UPS-A | 02/22/2025 | 20:08:00 | 119.1 | 121.8 | 120.4 | 46.7 | 60.0 | 100.0 | 56.3 | 28.3 | 14 |
| UPS-A | 02/23/2025 | 02:08:00 | 119.3 | 121.7 | 120.5 | 44.3 | 60.0 | 100.0 | 56.3 | 27.6 | 14 |
| UPS-A | 02/23/2025 | 08:08:00 | 120.3 | 123.1 | 121.7 | 44.4 | 60.0 | 100.0 | 56.1 | 27.7 | 14 |
| UPS-A | 02/23/2025 | 14:08:00 | 119.2 | 120.9 | 120.1 | 45.6 | 60.0 | 100.0 | 56.1 | 28.3 | 14 |
| UPS-A | 02/23/2025 | 20:08:00 | 117.9 | 119.5 | 118.7 | 43.9 | 60.0 | 100.0 | 56.1 | 27.6 | 14 |
| UPS-A | 02/24/2025 | 02:08:00 | 120.6 | 122.1 | 121.4 | 43.0 | 60.0 | 100.0 | 56.2 | 27.9 | 14 |
| UPS-A | 02/24/2025 | 08:08:00 | 119.8 | 121.9 | 120.8 | 45.3 | 60.0 | 100.0 | 56.2 | 27.7 | 14 |
| UPS-A | 02/24/2025 | 14:08:00 | 119.2 | 120.5 | 119.9 | 44.0 | 60.0 | 100.0 | 56.3 | 27.8 | 14 |

… (8,683 more rows in the original file)

## ups\_event\_logs.txt

[Open the file](inputs/ups_event_logs.txt) · text, 33 KB

```
Network management card event logs, all six units. Pulled 02/09/2026.
One section per card, as exported. Window 02/10/2025 - 02/09/2026.

------------------------------------------------------------------------------------------------
Name: UPS-A   Model: Smart-UPS SMT3000RM2U   IP: 10.20.9.11
Date/Time source: NTP (10.20.4.5)   Time zone: UTC-08:00   DST: automatic (US)
Self-test schedule: every 14 days   Load: 46% (at export)
------------------------------------------------------------------------------------------------
02/10/2025  06:58:00  System: Web user 'rlane' logged in from 10.20.4.37.
02/10/2025  07:13:00  System: Web user session ended.
02/11/2025  04:00:00  UPS: Started a self-test.
02/11/2025  04:00:12  UPS: Passed a self-test.
02/25/2025  04:00:00  UPS: Started a self-test.
02/25/2025  04:00:12  UPS: Passed a self-test.
03/02/2025  11:35:00  System: Web user 'apc' logged in from 10.20.4.22.
03/02/2025  11:50:00  System: Web user session ended.
03/02/2025  23:35:00  System: Web user 'apc' logged in from 10.20.4.21.
03/02/2025  23:50:00  System: Web user session ended.
03/11/2025  04:00:00  UPS: Started a self-test.
03/11/2025  04:00:11  UPS: Passed a self-test.
03/25/2025  04:00:00  UPS: Started a self-test.
03/25/2025  04:00:12  UPS: Passed a self-test.
03/27/2025  16:41:10  UPS: On battery power in response to an input power problem.
03/27/2025  16:41:13  UPS: No longer on battery power.
04/03/2025  07:42:00  System: Web user 'rlane' logged in from 10.20.4.22.
04/03/2025  07:45:00  System: Web user session ended.
04/08/2025  04:00:00  UPS: Started a self-test.
04/08/2025  04:00:09  UPS: Passed a self-test.
04/22/2025  04:00:00  UPS: Started a self-test.
04/22/2025  04:00:09  UPS: Passed a self-test.
05/06/2025  04:00:00  UPS: Started a self-test.
05/06/2025  04:00:12  UPS: Passed a self-test.
05/07/2025  20:22:00  System: Web user 'rlane' logged in from 10.20.4.22.
05/07/2025  20:30:00  System: Web user session ended.
05/20/2025  04:00:00  UPS: Started a self-test.
05/20/2025  04:00:10  UPS: Passed a self-test.
06/03/2025  04:00:00  UPS: Started a self-test.
06/03/2025  04:00:12  UPS: Passed a self-test.
06/08/2025  08:10:00  UPS: Started runtime calibration.
06/08/2025  08:18:48  UPS: Completed runtime calibration.
06/08/2025  08:18:50  UPS: Estimated runtime updated (14 min to 11 min at present load).
06/15/2025  00:00:00  System: Web user 'rjordan' logged in from 10.20.4.21.
06/15/2025  00:10:00  System: Web user session ended.
06/17/2025  04:00:00  UPS: Started a self-test.
06/17/2025  04:00:10  UPS: Passed a self-test.
07/01/2025  04:00:00  UPS: Started a self-test.
07/01/2025  04:00:11  UPS: Passed a self-test.
07/04/2025  02:36:00  System: Web user 'rlane' logged in from 10.20.4.22.
07/04/2025  02:51:00  System: Web user session ended.
07/15/2025  04:00:00  UPS: Started a self-test.
07/15/2025  04:00:13  UPS: Passed a self-test.
07/18/2025  05:54:00  System: Web user 'rjordan' logged in from 10.20.4.22.
07/18/2025  06:00:00  System: Web user session ended.
07/29/2025  04:00:00  UPS: Started a self-test.
07/29/2025  04:00:11  UPS: Passed a self-test.
08/12/2025  04:00:00  UPS: Started a self-test.
08/12/2025  04:00:13  UPS: Passed a self-test.
08/22/2025  17:55:31  UPS: On battery power in response to an input power problem.
08/22/2025  17:55:36  UPS: No longer on battery power.
08/26/2025  04:00:00  UPS: Started a self-test.
08/26/2025  04:00:10  UPS: Passed a self-test.
09/09/2025  04:00:00  UPS: Started a self-test.
09/09/2025  04:00:11  UPS: Passed a self-test.
09/12/2025  16:21:00  System: Web user 'apc' logged in from 10.20.4.21.
09/12/2025  16:27:00  System: Web user session ended.
09/23/2025  04:00:00  UPS: Started a self-test.
09/23/2025  04:00:10  UPS: Passed a self-test.
10/07/2025  04:00:00  UPS: Started a self-test.
10/07/2025  04:00:09  UPS: Passed a self-test.
10/21/2025  04:00:00  UPS: Started a self-test.
10/21/2025  04:00:10  UPS: Passed a self-test.
11/04/2025  04:00:00  UPS: Started a self-test.
11/04/2025  04:00:13  UPS: Passed a self-test.
11/07/2025  19:11:00  System: Web user 'rjordan' logged in from 10.20.4.22.
11/07/2025  19:26:00  System: Web user session ended.
11/17/2025  16:28:00  System: Web user 'rjordan' logged in from 10.20.4.37.
11/17/2025  16:41:00  System: Web user session ended.
11/18/2025  04:00:00  UPS: Started a self-test.
11/18/2025  04:00:11  UPS: Passed a self-test.
12/02/2025  04:00:00  UPS: Started a self-test.
12/02/2025  04:00:13  UPS: Passed a self-test.
12/07/2025  08:05:00  UPS: Started runtime calibration.
12/07/2025  08:09:48  UPS: Completed runtime calibration.
12/07/2025  08:09:50  UPS: Estimated runtime updated (11 min to 6 min at present load).
12/16/2025  04:00:00  UPS: Started a self-test.
12/16/2025  04:00:11  UPS: Passed a self-test.
12/17/2025  19:46:20  UPS: On battery power in response to an input power problem.
12/17/2025  19:46:24  UPS: No longer on battery power.
12/30/2025  04:00:00  UPS: Started a self-test.
12/30/2025  04:00:12  UPS: Passed a self-test.
01/03/2026  11:35:00  System: Web user 'rjordan' logged in from 10.20.4.21.
01/03/2026  11:43:00  System: Web user session ended.
01/13/2026  04:00:00  UPS: Started a self-test.
01/13/2026  04:00:11  UPS: Passed a self-test.
01/19/2026  09:12:00  UPS: The battery needs replacement.
01/19/2026  13:15:00  System: Web user 'rlane' logged in from 10.20.4.37.
01/19/2026  13:18:00  System: Web user session ended.
01/24/2026  06:12:45  UPS: On battery power in response to an input power problem.
01/24/2026  06:12:51  UPS: No longer on battery power.
01/24/2026  14:23:00  System: Web user 'rjordan' logged in from 10.20.4.21.
01/24/2026  14:34:00  System: Web user session ended.
01/26/2026  09:12:00  UPS: The battery needs replacement.
01/27/2026  04:00:00  UPS: Started a self-test.
01/27/2026  04:00:09  UPS: Passed a self-test.
02/02/2026  09:12:00  UPS: The battery needs replacement.
02/09/2026  07:12:00  UPS: The battery needs replacement.

------------------------------------------------------------------------------------------------
Name: UPS-B   Model: Smart-UPS SMT3000RM2U   IP: 10.20.9.12
Date/Time source: NTP (10.20.4.5)   Time zone: UTC-08:00   DST: automatic (US)
Self-test schedule: every 14 days   Load: 41% (at export)
------------------------------------------------------------------------------------------------
02/13/2025  04:00:00  UPS: Started a self-test.
02/13/2025  04:00:12  UPS: Passed a self-test.
02/19/2025  00:13:00  System: Web user 'rjordan' logged in from 10.20.4.37.
02/19/2025  00:20:00  System: Web user session ended.
02/27/2025  04:00:00  UPS: Started a self-test.
02/27/2025  04:00:13  UPS: Passed a self-test.
03/13/2025  04:00:00  UPS: Started a self-test.
03/13/2025  04:00:12  UPS: Passed a self-test.
03/16/2025  15:48:00  System: Web user 'apc' logged in from 10.20.4.37.
03/16/2025  16:03:00  System: Web user session ended.
03/27/2025  04:00:00  UPS: Started a self-test.
03/27/2025  04:00:10  UPS: Passed a self-test.
03/27/2025  16:41:09  UPS: On battery power in response to an input power problem.
03/27/2025  16:41:12  UPS: No longer on battery power.
04/10/2025  04:00:00  UPS: Started a self-test.
04/10/2025  04:00:09  UPS: Passed a self-test.
04/18/2025  22:50:00  System: Web user 'apc' logged in from 10.20.4.21.
04/18/2025  23:01:00  System: Web user session ended.
04/19/2025  05:12:00  System: Web user 'rjordan' logged in from 10.20.4.22.
04/19/2025  05:23:00  System: Web user session ended.
04/24/2025  04:00:00  UPS: Started a self-test.
04/24/2025  04:00:09  UPS: Passed a self-test.
05/08/2025  04:00:00  UPS: Started a self-test.
05/08/2025  04:00:11  UPS: Passed a self-test.
05/19/2025  13:49:00  System: Web user 'apc' logged in from 10.20.4.21.
05/19/2025  14:04:00  System: Web user session ended.
05/22/2025  04:00:00  UPS: Started a self-test.
05/22/2025  04:00:12  UPS: Passed a self-test.
06/05/2025  04:00:00  UPS: Started a self-test.
06/05/2025  04:00:10  UPS: Passed a self-test.
06/15/2025  08:15:00  UPS: Started runtime calibration.
06/15/2025  08:27:48  UPS: Completed runtime calibration.
06/15/2025  08:27:50  UPS: Estimated runtime updated (17 min to 16 min at present load).
06/19/2025  04:00:00  UPS: Started a self-test.
06/19/2025  04:00:10  UPS: Passed a self-test.
06/26/2025  01:39:00  System: Web user 'rlane' logged in from 10.20.4.21.
06/26/2025  01:52:00  System: Web user session ended.
07/03/2025  04:00:00  UPS: Started a self-test.
07/03/2025  04:00:13  UPS: Passed a self-test.
07/04/2025  17:17:00  System: Web user 'apc' logged in from 10.20.4.22.
07/04/2025  17:25:00  System: Web user session ended.
07/17/2025  04:00:00  UPS: Started a self-test.
07/17/2025  04:00:13  UPS: Passed a self-test.
07/18/2025  03:54:00  System: Web user 'rlane' logged in from 10.20.4.37.
07/18/2025  04:01:00  System: Web user session ended.
07/28/2025  20:59:00  System: Web user 'apc' logged in from 10.20.4.22.
07/28/2025  21:06:00  System: Web user session ended.
07/31/2025  04:00:00  UPS: Started a self-test.
07/31/2025  04:00:09  UPS: Passed a self-test.
08/14/2025  04:00:00  UPS: Started a self-test.
08/14/2025  04:00:13  UPS: Passed a self-test.
08/22/2025  17:55:31  UPS: On battery power in response to an input power problem.
08/22/2025  17:55:36  UPS: No longer on battery power.
08/28/2025  04:00:00  UPS: Started a self-test.
08/28/2025  04:00:13  UPS: Passed a self-test.
09/11/2025  04:00:00  UPS: Started a self-test.
09/11/2025  04:00:11  UPS: Passed a self-test.
09/25/2025  04:00:00  UPS: Started a self-test.
09/25/2025  04:00:12  UPS: Passed a self-test.
10/08/2025  15:46:00  System: Web user 'apc' logged in from 10.20.4.21.
10/08/2025  15:53:00  System: Web user session ended.
10/09/2025  04:00:00  UPS: Started a self-test.
10/09/2025  04:00:10  UPS: Passed a self-test.
10/23/2025  04:00:00  UPS: Started a self-test.
10/23/2025  04:00:13  UPS: Passed a self-test.
10/24/2025  13:17:00  System: Web user 'apc' logged in from 10.20.4.21.
10/24/2025  13:30:00  System: Web user session ended.
11/06/2025  04:00:00  UPS: Started a self-test.
11/06/2025  04:00:09  UPS: Passed a self-test.
11/13/2025  19:28:00  System: Web user 'apc' logged in from 10.20.4.37.
11/13/2025  19:31:00  System: Web user session ended.
11/20/2025  04:00:00  UPS: Started a self-test.
11/20/2025  04:00:09  UPS: Passed a self-test.
12/04/2025  04:00:00  UPS: Started a self-test.
12/04/2025  04:00:10  UPS: Passed a self-test.
12/14/2025  08:10:00  UPS: Started runtime calibration.
12/14/2025  08:22:00  UPS: Completed runtime calibration.
12/14/2025  08:22:02  UPS: Estimated runtime updated (16 min to 15 min at present load).
12/17/2025  19:46:21  UPS: On battery power in response to an input power problem.
12/17/2025  19:46:25  UPS: No longer on battery power.
12/18/2025  04:00:00  UPS: Started a self-test.
12/18/2025  04:00:13  UPS: Passed a self-test.
01/01/2026  04:00:00  UPS: Started a self-test.
01/01/2026  04:00:10  UPS: Passed a self-test.
01/15/2026  04:00:00  UPS: Started a self-test.
01/15/2026  04:00:10  UPS: Passed a self-test.
01/24/2026  06:12:44  UPS: On battery power in response to an input power problem.
01/24/2026  06:12:50  UPS: No longer on battery power.
01/29/2026  04:00:00  UPS: Started a self-test.
01/29/2026  04:00:13  UPS: Passed a self-test.
01/30/2026  15:51:00  System: Web user 'rjordan' logged in from 10.20.4.22.
01/30/2026  16:04:00  System: Web user session ended.
02/04/2026  19:19:00  System: Web user 'rjordan' logged in from 10.20.4.37.
02/04/2026  19:22:00  System: Web user session ended.

------------------------------------------------------------------------------------------------
Name: UPS-IDF1   Model: Smart-UPS SMT1500RM2U   IP: 10.20.9.21
Date/Time source: NTP (10.20.4.5)   Time zone: UTC-08:00   DST: automatic (US)
Self-test schedule: every 14 days   Load: 24% (at export)
------------------------------------------------------------------------------------------------
02/17/2025  03:30:00  UPS: Started a self-test.
02/17/2025  03:30:10  UPS: Passed a self-test.
02/18/2025  01:33:00  System: Web user 'rjordan' logged in from 10.20.4.22.
02/18/2025  01:48:00  System: Web user session ended.
03/01/2025  00:56:00  System: Web user 'apc' logged in from 10.20.4.22.
03/01/2025  01:06:00  System: Web user session ended.
03/03/2025  03:30:00  UPS: Started a self-test.
03/03/2025  03:30:13  UPS: Passed a self-test.
03/03/2025  18:24:00  System: Web user 'rjordan' logged in from 10.20.4.21.
03/03/2025  18:32:00  System: Web user session ended.
03/17/2025  03:30:00  UPS: Started a self-test.
03/17/2025  03:30:13  UPS: Passed a self-test.
03/21/2025  19:39:00  System: Web user 'rlane' logged in from 10.20.4.21.
03/21/2025  19:53:00  System: Web user session ended.
03/27/2025  16:41:10  UPS: On battery power in response to an input power problem.
03/27/2025  16:41:13  UPS: No longer on battery power.
03/31/2025  03:30:00  UPS: Started a self-test.
03/31/2025  03:30:09  UPS: Passed a self-test.
04/14/2025  03:30:00  UPS: Started a self-test.
04/14/2025  03:30:13  UPS: Passed a self-test.
04/28/2025  03:30:00  UPS: Started a self-test.
04/28/2025  03:30:13  UPS: Passed a self-test.
05/12/2025  03:30:00  UPS: Started a self-test.
05/12/2025  03:30:13  UPS: Passed a self-test.
05/16/2025  00:07:00  System: Web user 'rjordan' logged in from 10.20.4.21.
05/16/2025  00:16:00  System: Web user session ended.
05/23/2025  02:21:00  System: Web user 'apc' logged in from 10.20.4.21.
05/23/2025  02:29:00  System: Web user session ended.
05/26/2025  03:30:00  UPS: Started a self-test.
05/26/2025  03:30:09  UPS: Passed a self-test.
06/09/2025  03:30:00  UPS: Started a self-test.
06/09/2025  03:30:11  UPS: Passed a self-test.
06/15/2025  20:13:00  System: Web user 'apc' logged in from 10.20.4.37.
06/15/2025  20:26:00  System: Web user session ended.
06/23/2025  03:30:00  UPS: Started a self-test.
06/23/2025  03:30:11  UPS: Passed a self-test.
07/07/2025  03:30:00  UPS: Started a self-test.
07/07/2025  03:30:10  UPS: Passed a self-test.
07/13/2025  08:20:00  UPS: Started runtime calibration.
07/13/2025  08:41:36  UPS: Completed runtime calibration.
07/13/2025  08:41:38  UPS: Estimated runtime updated (34 min to 27 min at present load).
07/21/2025  03:30:00  UPS: Started a self-test.
07/21/2025  03:30:09  UPS: Passed a self-test.
08/04/2025  03:30:00  UPS: Started a self-test.
08/04/2025  03:30:11  UPS: Passed a self-test.
08/18/2025  03:30:00  UPS: Started a self-test.
08/18/2025  03:30:11  UPS: Passed a self-test.
08/22/2025  17:55:32  UPS: On battery power in response to an input power problem.
08/22/2025  17:55:37  UPS: No longer on battery power.
09/01/2025  03:30:00  UPS: Started a self-test.
09/01/2025  03:30:13  UPS: Passed a self-test.
09/05/2025  14:03:00  System: Web user 'apc' logged in from 10.20.4.21.
09/05/2025  14:10:00  System: Web user session ended.
09/15/2025  03:30:00  UPS: Started a self-test.
09/15/2025  03:30:11  UPS: Passed a self-test.
09/18/2025  18:15:00  System: Web user 'rlane' logged in from 10.20.4.22.
09/18/2025  18:24:00  System: Web user session ended.
09/23/2025  04:30:00  System: Web user 'apc' logged in from 10.20.4.22.
09/23/2025  04:42:00  System: Web user session ended.
09/29/2025  03:30:00  UPS: Started a self-test.
09/29/2025  03:30:09  UPS: Passed a self-test.
10/08/2025  09:51:00  System: Web user 'apc' logged in from 10.20.4.37.
10/08/2025  09:58:00  System: Web user session ended.
10/10/2025  05:31:00  System: Web user 'apc' logged in from 10.20.4.22.
10/10/2025  05:43:00  System: Web user session ended.
10/13/2025  03:30:00  UPS: Started a self-test.
10/13/2025  03:30:09  UPS: Passed a self-test.
10/27/2025  03:30:00  UPS: Started a self-test.
10/27/2025  03:30:10  UPS: Passed a self-test.
11/10/2025  03:30:00  UPS: Started a self-test.
11/10/2025  03:30:13  UPS: Passed a self-test.
11/24/2025  03:30:00  UPS: Started a self-test.
11/24/2025  03:30:11  UPS: Passed a self-test.
12/08/2025  03:30:00  UPS: Started a self-test.
12/08/2025  03:30:12  UPS: Passed a self-test.
12/17/2025  19:46:20  UPS: On battery power in response to an input power problem.
12/17/2025  19:46:24  UPS: No longer on battery power.
12/22/2025  03:30:00  UPS: Started a self-test.
12/22/2025  03:30:13  UPS: Passed a self-test.
01/05/2026  03:30:00  UPS: Started a self-test.
01/05/2026  03:30:09  UPS: Passed a self-test.
01/16/2026  12:49:00  System: Web user 'apc' logged in from 10.20.4.22.
01/16/2026  12:55:00  System: Web user session ended.
01/17/2026  23:14:00  System: Web user 'apc' logged in from 10.20.4.22.
01/17/2026  23:23:00  System: Web user session ended.
01/19/2026  03:30:00  UPS: Started a self-test.
01/19/2026  03:30:09  UPS: Passed a self-test.
01/24/2026  06:12:44  UPS: On battery power in response to an input power problem.
01/24/2026  06:12:50  UPS: No longer on battery power.
02/02/2026  03:30:00  UPS: Started a self-test.
02/02/2026  03:30:09  UPS: Passed a self-test.

------------------------------------------------------------------------------------------------
Name: UPS-IDF2   Model: Smart-UPS SMT1500RM2U   IP: 10.20.9.22
Date/Time source: NTP (10.20.4.5)   Time zone: UTC-08:00   DST: automatic (US)
Self-test schedule: every 14 days   Load: 21% (at export)
------------------------------------------------------------------------------------------------
02/18/2025  03:30:00  UPS: Started a self-test.
02/18/2025  03:30:13  UPS: Passed a self-test.
03/04/2025  03:30:00  UPS: Started a self-test.
03/04/2025  03:30:11  UPS: Passed a self-test.
03/18/2025  03:30:00  UPS: Started a self-test.
03/18/2025  03:30:13  UPS: Passed a self-test.
03/27/2025  16:41:10  UPS: On battery power in response to an input power problem.
03/27/2025  16:41:13  UPS: No longer on battery power.
04/01/2025  03:30:00  UPS: Started a self-test.
04/01/2025  03:30:10  UPS: Passed a self-test.
04/15/2025  03:30:00  UPS: Started a self-test.
04/15/2025  03:30:13  UPS: Passed a self-test.
04/27/2025  10:40:00  System: Web user 'apc' logged in from 10.20.4.21.
04/27/2025  10:50:00  System: Web user session ended.
04/29/2025  03:30:00  UPS: Started a self-test.
04/29/2025  03:30:12  UPS: Passed a self-test.
05/13/2025  03:30:00  UPS: Started a self-test.
05/13/2025  03:30:13  UPS: Passed a self-test.
05/27/2025  03:30:00  UPS: Started a self-test.
05/27/2025  03:30:12  UPS: Passed a self-test.
06/10/2025  03:30:00  UPS: Started a self-test.
06/10/2025  03:30:12  UPS: Passed a self-test.
06/24/2025  03:30:00  UPS: Started a self-test.
06/24/2025  03:30:13  UPS: Passed a self-test.
06/27/2025  05:33:00  System: Web user 'rjordan' logged in from 10.20.4.21.
06/27/2025  05:43:00  System: Web user session ended.
06/29/2025  04:51:00  System: Web user 'apc' logged in from 10.20.4.21.
06/29/2025  04:59:00  System: Web user session ended.
07/03/2025  07:15:00  System: Web user 'apc' logged in from 10.20.4.21.
07/03/2025  07:27:00  System: Web user session ended.
07/08/2025  03:30:00  UPS: Started a self-test.
07/08/2025  03:30:13  UPS: Passed a self-test.
07/21/2025  12:44:00  System: Web user 'apc' logged in from 10.20.4.21.
07/21/2025  12:53:00  System: Web user session ended.
07/22/2025  03:30:00  UPS: Started a self-test.
07/22/2025  03:30:13  UPS: Passed a self-test.
08/05/2025  03:30:00  UPS: Started a self-test.
08/05/2025  03:30:09  UPS: Passed a self-test.
08/06/2025  14:28:00  System: Web user 'apc' logged in from 10.20.4.37.
08/06/2025  14:32:00  System: Web user session ended.
08/19/2025  03:30:00  UPS: Started a self-test.
08/19/2025  03:30:09  UPS: Passed a self-test.
08/22/2025  17:55:32  UPS: On battery power in response to an input power problem.
08/22/2025  17:55:37  UPS: No longer on battery power.
08/26/2025  16:10:00  System: Web user 'apc' logged in from 10.20.4.37.
08/26/2025  16:21:00  System: Web user session ended.
08/30/2025  00:35:00  System: Web user 'apc' logged in from 10.20.4.37.

… (the rest is in the original file)
```

## vmhost\_hardware\_log.csv

[Open the file](inputs/vmhost_hardware_log.csv) · CSV table, 19 KB

| timestamp\_local | host | severity | message\_id | message |
|---|---|---|---|---|
| 2025-02-12 06:11:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-02-12 06:14:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-02-22 20:44:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.37 and GUI. |
| 2025-02-23 19:38:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.21 and REDFISH. |
| 2025-02-24 08:26:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.37 and REDFISH. |
| 2025-02-24 21:01:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.21 and WS-MAN. |
| 2025-02-28 14:59:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.22 and WS-MAN. |
| 2025-03-01 01:15:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.21 and REDFISH. |
| 2025-03-01 05:18:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.22 and WS-MAN. |
| 2025-03-05 08:01:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.21 and GUI. |
| 2025-03-07 02:05:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.22 and GUI. |
| 2025-03-08 19:28:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.37 and GUI. |
| 2025-03-10 08:06:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.21 and GUI. |
| 2025-03-11 20:05:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.22 and WS-MAN. |
| 2025-03-14 06:13:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-03-14 06:40:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-03-14 08:09:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.21 and WS-MAN. |
| 2025-03-21 03:08:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.37 and WS-MAN. |
| 2025-03-23 07:12:00 | SRV-VH1 | Informational | SYS1003 | System restart requested by operator (hypervisor patching). |
| 2025-03-23 07:42:00 | SRV-VH2 | Informational | SYS1003 | System restart requested by operator (hypervisor patching). |
| 2025-04-05 23:04:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.22 and WS-MAN. |
| 2025-04-07 08:47:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.22 and REDFISH. |
| 2025-04-07 19:26:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rlane, from 10.20.4.22 and GUI. |
| 2025-04-10 04:42:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.22 and GUI. |
| 2025-04-12 20:07:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rlane, from 10.20.4.37 and REDFISH. |
| 2025-04-13 06:15:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-04-13 06:38:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-04-14 02:30:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.21 and GUI. |
| 2025-04-20 09:40:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.21 and GUI. |
| 2025-04-29 12:28:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rlane, from 10.20.4.22 and WS-MAN. |
| 2025-05-04 01:55:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.37 and GUI. |
| 2025-05-04 09:14:02 | SRV-VH2 | Critical | PSU0003 | The power input for power supply 1 is lost. |
| 2025-05-04 09:15:27 | SRV-VH2 | Informational | PSU0800 | Power Supply 1: the input power has been restored (cable re-dressed). |
| 2025-05-05 12:01:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.37 and WS-MAN. |
| 2025-05-08 03:47:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.21 and WS-MAN. |
| 2025-05-13 02:58:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.37 and GUI. |
| 2025-05-13 06:14:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-05-13 06:35:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-05-20 10:29:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.37 and REDFISH. |
| 2025-05-29 19:58:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.22 and WS-MAN. |
| 2025-06-04 05:11:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.22 and GUI. |
| 2025-06-06 16:34:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.22 and GUI. |
| 2025-06-08 01:20:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rlane, from 10.20.4.37 and WS-MAN. |
| 2025-06-10 05:12:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.21 and WS-MAN. |
| 2025-06-12 06:21:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-06-12 06:23:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-06-20 12:30:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.22 and GUI. |
| 2025-06-23 01:21:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.22 and WS-MAN. |
| 2025-06-26 02:58:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.21 and GUI. |
| 2025-06-26 11:44:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using rlane, from 10.20.4.22 and GUI. |
| 2025-06-29 08:56:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.21 and WS-MAN. |
| 2025-07-04 18:39:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using rjordan, from 10.20.4.21 and WS-MAN. |
| 2025-07-06 03:55:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.37 and WS-MAN. |
| 2025-07-08 03:24:00 | SRV-VH1 | Informational | USR0030 | Successfully logged in using svc\_monitor, from 10.20.4.22 and REDFISH. |
| 2025-07-12 06:03:00 | SRV-VH1 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-07-12 06:09:00 | SRV-VH2 | Informational | SUP0516 | Update job: catalog check completed, no applicable updates. |
| 2025-07-13 05:26:00 | SRV-VH2 | Informational | USR0030 | Successfully logged in using marilyn.g, from 10.20.4.21 and GUI. |
| 2025-07-13 06:40:00 | SRV-VH1 | Informational | SYS1003 | System restart requested by operator (hypervisor patching). |
| 2025-07-13 07:10:00 | SRV-VH2 | Informational | SYS1003 | System restart requested by operator (hypervisor patching). |

… (110 more rows in the original file)
