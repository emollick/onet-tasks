# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BRR-2026\_business\_recovery\_requirements.docx

[Open the file](inputs/BRR-2026_business_recovery_requirements.docx) · Word document, 39 KB

**Barrow & Crane Residential Management Corp.**

Business Recovery Requirements

Document BRR-2026, version 2.0. Approved by the Operations Committee on 9 June 2026. Replaces version 1.3 (March 2022).

#### 1. Purpose

This document states what the business needs from the backup and recovery of its computer systems. It applies to every server the company operates. It covers the loss of a file, a database, a server or the production storage. Loss of the 38th Street building is dealt with in the Business Continuity Plan and is outside this document, apart from the offsite copy in BR-3.

#### 2. Definitions

Recovery point objective (RPO): the most work, measured in time, the business can afford to lose. It is measured from the scheduled time of one usable restore point to the scheduled time of the next. A job that ends with a warning but creates a restore point counts as usable.

Recovery time objective (RTO): the time from the decision to restore until users can work, including checks. It includes every server the application depends on.

Business day: Monday to Friday, excluding company holidays. In 2026 these include Memorial Day (25 May), Juneteenth (19 June) and Independence Day (observed 3 July).

#### 3. Recovery tiers

| **Tier** | **Description**                                   | **RPO**  | **RTO**         | **Keep daily restore points for** | **Restore test** |
|----------|---------------------------------------------------|----------|-----------------|-----------------------------------|------------------|
| 1        | Money and tenant accounts                         | 1 hour   | 4 hours         | 35 days                           | Every 3 months   |
| 2        | Needed the same day to serve residents and boards | 4 hours  | 8 hours         | 35 days                           | Every 6 months   |
| 3        | Needed by the next day                            | 24 hours | 24 hours        | 30 days                           | Every 12 months  |
| 4        | Reference and test                                | 7 days   | 5 business days | 14 days                           | Not required     |

#### 4. Applications and tiers

| **Application**                                 | **Tier** | **Business owner**                        |
|-------------------------------------------------|----------|-------------------------------------------|
| Property accounting and receivables             | 1        | Julia Jimenez, Controller                 |
| Payment and lockbox processing                  | 1        | Julia Jimenez, Controller                 |
| Work orders and resident service                | 2        | Charlotte Howell, VP Resident Services    |
| Document management                             | 2        | Hannah Mendoza, Records Manager           |
| Board portal                                    | 2        | Charlotte Howell, VP Resident Services    |
| Directory, DNS and sign-on                      | 2        | Paul Henderson, IT Operations Manager     |
| Shared files                                    | 3        | Hannah Mendoza, Records Manager           |
| Building staff payroll and timekeeping          | 3        | Robert Maldonado, Chief Operating Officer |
| Violations and compliance tracking              | 3        | Jennifer Butler, Director of Compliance   |
| Energy benchmarking                             | 3        | Jennifer Butler, Director of Compliance   |
| Management reporting                            | 3        | Julia Jimenez, Controller                 |
| Remote desktop                                  | 3        | Paul Henderson, IT Operations Manager     |
| Print services                                  | 3        | Paul Henderson, IT Operations Manager     |
| Infrastructure management (vCenter, monitoring) | 3        | Paul Henderson, IT Operations Manager     |
| Legacy accounting archive                       | 4        | Julia Jimenez, Controller                 |
| Test and training                               | 4        | Paul Henderson, IT Operations Manager     |

The backup server itself is protected by its own configuration backup and is not tiered.

#### 5. Requirements

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                                     |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-1    | Recovery point. Each server meets the RPO of its tier throughout the month.                                                                                                                                                                                                                                         |
| BR-2    | Recovery time. Each application can be restored within the RTO of its tier.                                                                                                                                                                                                                                         |
| BR-3    | Offsite copy. Tiers 1 to 3 have a copy at Long Island City within 24 hours of each daily backup, kept at least 14 days.                                                                                                                                                                                             |
| BR-4    | Retention. Daily restore points are kept for at least the period in section 3. Where backups run more often than daily, one point per day is enough beyond the first 7 days. Records retention (leases, ledgers, minutes) is met by the document management and accounting systems, not by backup.                  |
| BR-5    | Protected copy. At least one copy of Tiers 1 to 3 cannot be altered or deleted by anyone, administrators included, for 14 days. This is also a condition of the cyber insurance policy renewing 1 October 2026.                                                                                                     |
| BR-6    | Working hours. Backups of production servers are finished by 06:00 on business days. Between 06:00 and 20:00 on business days only SQL log backups, replication and incremental backups of Tier 1 and 2 servers may run, and no single run may exceed 30 minutes. Copies from one repository to another are exempt. |
| BR-7    | Reliability. In each calendar month at least 95% of the scheduled sessions of every backup job produce a usable restore point.                                                                                                                                                                                      |
| BR-8    | Restore tests. Every application is tested at the interval in section 3, covering each of its servers. For an identical pair, one server is enough. A file-level restore does not count as a test of a server.                                                                                                      |
| BR-9    | Capacity. No repository is more than 80% full, now or over the next 24 months at the growth of the past year.                                                                                                                                                                                                       |
| BR-10   | Coverage. Every production server is in a backup job within 5 business days of entering service.                                                                                                                                                                                                                    |

#### 6. Approval

Approved: Robert Maldonado, Chief Operating Officer, for the Operations Committee, 9 June 2026.

Next review: June 2027.

## backup\_configuration\_2026-07-01.xlsx

[Open the file](inputs/backup_configuration_2026-07-01.xlsx) · Excel workbook, 9 KB

**Sheet: Jobs**

| Veeam Backup &amp; Replication 12 - job settings on BCVBR01 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exported 1 July 2026, N. Alexander. Schedules are Eastern time. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Type | Schedule | Servers selected | Selection method | Method | Synthetic full | Active full | Retention | Application-aware processing | SQL log handling | Automatic retry | Target repository | Other settings |
| INFRA | Backup | Daily 20:00 | BCDC01, BCDC02, BCPRT01, BCRDS01, BCRDS02, BCVC01, BCMON01 | By name | Forward incremental | Saturday | None | 14 restore points | On | Do not touch logs | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| PROD-APP | Backup | Daily 20:30 | BCAPP01, BCAPP02, BCPAY01, BCWO01, BCHR01, BCCMP01, BCRPT01 | By name | Forward incremental | Saturday | None | 14 restore points | On | Do not touch logs | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| FILE | Backup | Daily 21:00 | BCFS01 | By name | Forward incremental | None | Weekly, Sunday | 30 restore points | Off | n/a | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| PROD-SQL | Backup | Daily 22:00 | BCSQL01, BCWOSQL01 | By name | Forward incremental | Saturday | None | 14 restore points | On | Truncate logs | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| DMS | Backup | Daily 23:30 | BCDMS01, BCDMSFS01 | By name | Forward incremental | None | Weekly, Friday | 14 restore points | On | Truncate logs | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| LEGACY-TEST | Backup | Daily 00:30 | BCLEG01, BCTST01, BCTST02 | By name | Forward incremental | None | Weekly, Sunday | 60 restore points | Off | n/a | Off | REPO-NYC01 | Pre-job script: check\_repo\_space.ps1 |
| COPY-PROD-SQL | Backup copy | Daily 06:30 | Latest restore point of job PROD-SQL | By job | Forever forward incremental (changed blocks only; full is built at target) | - | - | 14 restore points | - | - | 3 times, 10 min | REPO-LIC01 |   |
| COPY-PROD-APP | Backup copy | Daily 06:40 | Latest restore point of job PROD-APP | By job | Forever forward incremental (changed blocks only; full is built at target) | - | - | 14 restore points | - | - | 3 times, 10 min | REPO-LIC01 |   |
| COPY-INFRA | Backup copy | Daily 06:50 | Latest restore point of job INFRA | By job | Forever forward incremental (changed blocks only; full is built at target) | - | - | 14 restore points | - | - | 3 times, 10 min | REPO-LIC01 |   |
| COPY-FILE | Backup copy | Daily 10:30 | Latest restore point of job FILE | By job | Forever forward incremental (changed blocks only; full is built at target) | - | - | 14 restore points | - | - | 3 times, 10 min | REPO-LIC01 |   |
| COPY-LEGACY-TEST | Backup copy | Daily 12:00 | Latest restore point of job LEGACY-TEST | By job | Forever forward incremental (changed blocks only; full is built at target) | - | - | 60 restore points | - | - | 3 times, 10 min | REPO-LIC01 |   |

**Sheet: Repository use**

| Space by job |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| At 18:00 on 30 June 2026. Space is compressed size on disk. |   |   |   |   |   |   |
| Repository | Job | Full chains held | Restore points held | Space used TB | Size of latest full TB | Average incremental GB (June) |
| REPO-NYC01 | INFRA | 1 | 14 | 0.44 | 0.34 | 7.5 |
| REPO-NYC01 | PROD-APP | 1 | 14 | 1 | 0.78 | 17.1 |
| REPO-NYC01 | FILE | 5 | 30 | 13.76 | 2.57 | 37 |
| REPO-NYC01 | PROD-SQL | 1 | 14 | 1.36 | 1.03 | 25.4 |
| REPO-NYC01 | DMS | 3 | 15 | 14.37 | 4.65 | 40 |
| REPO-NYC01 | LEGACY-TEST | 10 | 65 | 21.86 | 2.14 | 15.8 |
| REPO-NYC01 | Total |   |   | 52.79 |   |   |
| REPO-LIC01 | COPY-LEGACY-TEST | 1 | 60 | 2.65 | 2.14 | 15.8 |
| REPO-LIC01 | COPY-PROD-SQL | 1 | 14 | 1.4 | 1.03 | 25.4 |
| REPO-LIC01 | COPY-PROD-APP | 1 | 14 | 1.02 | 0.78 | 17.1 |
| REPO-LIC01 | COPY-INFRA | 1 | 14 | 0.45 | 0.34 | 7.5 |
| REPO-LIC01 | COPY-FILE | 1 | 14 | 3.05 | 2.57 | 37 |
| REPO-LIC01 | Total |   |   | 8.57 |   |   |

**Sheet: Repositories and licences**

| Repositories and licences |   |
|---|---|
| From the console, 1 July 2026 |   |
| Item | Value |
| REPO-NYC01 | Windows Server 2022, ReFS 64 KB. Fast clone available (synthetic fulls reuse blocks already on disk). 56.4 TB usable, data centre floor, 38th Street |
| REPO-LIC01 | Rocky Linux 9, XFS with reflink, own physical server with local disks. 20.0 TB usable, Long Island City. Registered as a standard Linux repository; immutability not turned on |
| Licence | Veeam Universal Licence, 30 instances, support to 31 March 2028. 22 instances in use |
| Licence scope | One instance per protected virtual server, covering backup, SQL log backup, backup copy, replication and Instant Recovery of that server |
| Replication jobs | None defined |
| Configuration backup | Nightly 19:30 to REPO-LIC01, encrypted, 30 kept |
| Traffic rule | BCVBR01 to Long Island City: 300 Mbps 07:00-19:00 Monday to Friday, 450 Mbps at other times |

## backup\_environment\_sheet.pdf

[Open the file](inputs/backup_environment_sheet.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Backup environment sheet, 2 July 2026
Page 1
Barrow & Crane Residential Management Corp. | IT Operations
Backup environment sheet
Prepared by Paul Henderson, IT Operations Manager. 2 July 2026. 1 TB = 1,000 GB.
38th Street, Manhattan (head office)
Long Island City
Production cluster
BCESX-NYC01 / 02 / 03
24 virtual servers
3 x 512 GB RAM
NYC-SAN01
Production storage
28.0 TB usable, 17.2 TB used
BCVBR01
Backup server (physical)
Veeam B&R 12
10 GbE
REPO-NYC01
56.4 TB usable
ReFS 64 KB
BCESX-LIC01
Standby host
256 GB RAM
LIC-DS01 6.0 TB
REPO-LIC01
20.0 TB usable
Linux, XFS
no replication
jobs set up
backup copies
500 Mbps
point-to-point
circuit
Components
Item
Details
Production
Three hosts, vSphere 8, 512 GB RAM each. NYC-SAN01 holds all 24 virtual servers: 28.0 TB usable, 17.2
TB used.
BCVBR01
Physical Windows server, 2 x 16 cores, 10 GbE to the cluster and SAN. REPO-NYC01 is its own RAID 6
volume. Not joined to the domain.
BCESX-LIC01
Standby host bought February 2025. 2 x 16 cores, 256 GB RAM, local datastore LIC-DS01 6.0 TB usable
with 0.4 TB used (templates and ISO files). Managed by the same vCenter. No production servers run on it.
Production networks are extended to Long Island City, so a server started there keeps its address.
REPO-LIC01
Physical Linux server in the Long Island City office. Separate login from BCVBR01. 12 local disks.
Circuit
500 Mbps point-to-point, 2 ms. Also carries Long Island City staff traffic and phones, so backup traffic is
limited to 300 Mbps 07:00-19:00 on weekdays and 450 Mbps otherwise.
Operating notes
Job setup. The six backup jobs date from the 2022 build and were last reviewed in February 2023. New servers are
added to a job by hand.
LEGACY-TEST. Retention was set to 60 points in September 2022, when the old accounting system closed, as a
precaution during the first two quarter ends. J. Jimenez confirmed on 11 June 2026 that the extra history is no longer
needed.
FILE and DMS. Weekly active fulls were kept from the previous repository, which did not support fast clone. INFRA,
PROD-APP and PROD-SQL were changed to synthetic fulls in 2023; FILE and DMS were not.
17-22 June. At the request of outside counsel, an uncompressed export of BCDMSFS01 (4.9 TB) was placed on
REPO-NYC01 on the evening of 17 June. The DMS full did not run on 19, 20 and 21 June because the space check
failed. The office was closed on Friday 19 June and the alert was seen on Monday. On 22 June the export was moved to

--- page 2 of 2 ---
Backup environment sheet, 2 July 2026
Page 2
an encrypted disk, the oldest DMS chain was deleted by hand and the full ran that night.
24 June. PROD-SQL failed on a VSS timeout on BCSQL01 while an index rebuild was running. The rebuild has since
been moved to Sunday 14:00.
10 June. PROD-APP could not reach vCenter during an appliance update. The update ended at 20:50.
Alerts. Job results go by email to the IT Operations mailbox, which is not watched at weekends or on holidays.
Budget. No capital is set aside for backup in 2026. Anything bought before January needs a separate request to the
Operations Committee.
Staff time. N. Alexander can give about two days a week to backup work from 27 July.
```

## backup\_sessions\_2026-06.csv

[Open the file](inputs/backup_sessions_2026-06.csv) · CSV table, 42 KB

| SessionID | JobName | JobType | RunType | ScheduledStart | ActualStart | End | DurationMin | Result | RestorePointCreated | ProcessedGB | ReadGB | TransferredGB | Message |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48118 | LEGACY-TEST | Backup | Incremental | 2026-06-01 00:30 | 2026-06-01 00:30:36 | 2026-06-01 00:38:08 | 7.5 | Success | Yes | 3883.3 | 2.7 | 1.5 |   |
| 48120 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-01 06:30 | 2026-06-01 06:30:12 | 2026-06-01 06:36:21 | 6.2 | Success | Yes |   | 9.7 | 9.7 |   |
| 48122 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-01 06:40 | 2026-06-01 06:40:38 | 2026-06-01 06:46:44 | 6.1 | Success | Yes |   | 7.2 | 7.2 |   |
| 48123 | COPY-INFRA | BackupCopy | Incremental | 2026-06-01 06:50 | 2026-06-01 06:50:05 | 2026-06-01 06:55:01 | 4.9 | Success | Yes |   | 2.9 | 2.9 |   |
| 48126 | COPY-FILE | BackupCopy | Incremental | 2026-06-01 10:30 | 2026-06-01 10:30:16 | 2026-06-01 10:40:40 | 10.4 | Success | Yes |   | 13.4 | 13.4 |   |
| 48127 | COPY-LEGACY-TEST | BackupCopy | Incremental | 2026-06-01 12:00 | 2026-06-01 12:00:08 | 2026-06-01 12:05:05 | 5.0 | Success | Yes |   | 1.5 | 1.5 |   |
| 48128 | INFRA | Backup | Incremental | 2026-06-01 20:00 | 2026-06-01 20:00:29 | 2026-06-01 20:16:56 | 16.5 | Success | Yes | 683.8 | 19.2 | 9.6 |   |
| 48129 | PROD-APP | Backup | Incremental | 2026-06-01 20:30 | 2026-06-01 20:30:16 | 2026-06-01 20:52:27 | 22.2 | Success | Yes | 1555.7 | 41.1 | 20.6 |   |
| 48130 | FILE | Backup | Incremental | 2026-06-01 21:00 | 2026-06-01 21:00:19 | 2026-06-01 21:17:23 | 17.1 | Success | Yes | 3283.4 | 58.0 | 45.3 |   |
| 48131 | PROD-SQL | Backup | Incremental | 2026-06-01 22:00 | 2026-06-01 22:00:23 | 2026-06-01 22:18:36 | 18.2 | Success | Yes | 2045.2 | 61.1 | 30.6 |   |
| 48132 | DMS | Backup | Incremental | 2026-06-01 23:30 | 2026-06-01 23:30:12 | 2026-06-01 23:47:16 | 17.1 | Success | Yes | 5075.1 | 52.5 | 45.9 |   |
| 48135 | LEGACY-TEST | Backup | Incremental | 2026-06-02 00:30 | 2026-06-02 00:30:35 | 2026-06-02 00:39:48 | 9.2 | Success | Yes | 3883.5 | 7.8 | 4.3 |   |
| 48138 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-02 06:30 | 2026-06-02 06:30:06 | 2026-06-02 06:42:54 | 12.8 | Success | Yes |   | 30.6 | 30.6 |   |
| 48139 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-02 06:40 | 2026-06-02 06:40:05 | 2026-06-02 06:50:55 | 10.8 | Success | Yes |   | 20.6 | 20.6 |   |
| 48140 | COPY-INFRA | BackupCopy | Incremental | 2026-06-02 06:50 | 2026-06-02 06:50:33 | 2026-06-02 06:57:15 | 6.7 | Success | Yes |   | 9.6 | 9.6 |   |
| 48143 | COPY-FILE | BackupCopy | Incremental | 2026-06-02 10:30 | 2026-06-02 10:30:14 | 2026-06-02 10:55:58 | 25.7 | Success | Yes |   | 45.3 | 45.3 |   |
| 48144 | COPY-LEGACY-TEST | BackupCopy | Incremental | 2026-06-02 12:00 | 2026-06-02 12:00:18 | 2026-06-02 12:05:02 | 4.7 | Success | Yes |   | 4.3 | 4.3 |   |
| 48145 | INFRA | Backup | Incremental | 2026-06-02 20:00 | 2026-06-02 20:00:47 | 2026-06-02 20:17:41 | 16.9 | Success | Yes | 684.0 | 18.8 | 9.4 |   |
| 48148 | PROD-APP | Backup | Incremental | 2026-06-02 20:30 | 2026-06-02 20:30:19 | 2026-06-02 20:51:16 | 21.0 | Success | Yes | 1556.1 | 39.0 | 19.5 |   |
| 48151 | FILE | Backup | Incremental | 2026-06-02 21:00 | 2026-06-02 21:00:34 | 2026-06-02 21:15:39 | 15.1 | Success | Yes | 3284.0 | 45.2 | 35.2 |   |
| 48152 | PROD-SQL | Backup | Incremental | 2026-06-02 22:00 | 2026-06-02 22:00:16 | 2026-06-02 22:19:24 | 19.1 | Success | Yes | 2045.8 | 65.3 | 32.7 |   |
| 48155 | DMS | Backup | Incremental | 2026-06-02 23:30 | 2026-06-02 23:30:03 | 2026-06-02 23:47:11 | 17.1 | Success | Yes | 5077.4 | 57.9 | 51.3 |   |
| 48158 | LEGACY-TEST | Backup | Incremental | 2026-06-03 00:30 | 2026-06-03 00:30:43 | 2026-06-03 00:39:18 | 8.6 | Success | Yes | 3883.7 | 7.7 | 4.2 |   |
| 48159 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-03 06:30 | 2026-06-03 06:30:11 | 2026-06-03 06:43:58 | 13.8 | Success | Yes |   | 32.7 | 32.7 |   |
| 48160 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-03 06:40 | 2026-06-03 06:40:25 | 2026-06-03 06:50:45 | 10.3 | Success | Yes |   | 19.5 | 19.5 |   |
| 48162 | COPY-INFRA | BackupCopy | Incremental | 2026-06-03 06:50 | 2026-06-03 06:50:10 | 2026-06-03 06:56:20 | 6.2 | Success | Yes |   | 9.4 | 9.4 |   |
| 48164 | COPY-FILE | BackupCopy | Incremental | 2026-06-03 10:30 | 2026-06-03 10:30:34 | 2026-06-03 10:51:57 | 21.4 | Success | Yes |   | 35.2 | 35.2 |   |
| 48165 | COPY-LEGACY-TEST | BackupCopy | Incremental | 2026-06-03 12:00 | 2026-06-03 12:00:25 | 2026-06-03 12:06:54 | 6.5 | Success | Yes |   | 4.2 | 4.2 |   |
| 48166 | INFRA | Backup | Incremental | 2026-06-03 20:00 | 2026-06-03 20:00:27 | 2026-06-03 20:17:30 | 17.1 | Success | Yes | 684.1 | 17.8 | 8.9 |   |
| 48167 | PROD-APP | Backup | Incremental | 2026-06-03 20:30 | 2026-06-03 20:30:19 | 2026-06-03 20:52:27 | 22.1 | Success | Yes | 1556.5 | 43.9 | 21.9 |   |
| 48170 | FILE | Backup | Incremental | 2026-06-03 21:00 | 2026-06-03 21:00:47 | 2026-06-03 21:15:48 | 15.0 | Success | Yes | 3284.6 | 45.5 | 35.5 |   |
| 48171 | PROD-SQL | Backup | Incremental | 2026-06-03 22:00 | 2026-06-03 22:00:26 | 2026-06-03 22:18:01 | 17.6 | Success | Yes | 2046.3 | 58.6 | 29.3 |   |
| 48172 | DMS | Backup | Incremental | 2026-06-03 23:30 | 2026-06-03 23:30:21 | 2026-06-03 23:45:30 | 15.2 | Success | Yes | 5079.7 | 46.8 | 41.0 |   |
| 48173 | LEGACY-TEST | Backup | Incremental | 2026-06-04 00:30 | 2026-06-04 00:30:42 | 2026-06-04 00:41:13 | 10.5 | Success | Yes | 3884.0 | 8.7 | 4.8 |   |
| 48174 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-04 06:30 | 2026-06-04 06:30:39 | 2026-06-04 06:43:40 | 13.0 | Success | Yes |   | 29.3 | 29.3 |   |
| 48177 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-04 06:40 | 2026-06-04 06:40:35 | 2026-06-04 06:51:30 | 10.9 | Success | Yes |   | 21.9 | 21.9 |   |
| 48179 | COPY-INFRA | BackupCopy | Incremental | 2026-06-04 06:50 | 2026-06-04 06:50:27 | 2026-06-04 06:56:31 | 6.1 | Success | Yes |   | 8.9 | 8.9 |   |
| 48180 | COPY-FILE | BackupCopy | Incremental | 2026-06-04 10:30 | 2026-06-04 10:30:19 | 2026-06-04 10:50:57 | 20.6 | Success | Yes |   | 35.5 | 35.5 |   |
| 48182 | COPY-LEGACY-TEST | BackupCopy | Incremental | 2026-06-04 12:00 | 2026-06-04 12:00:16 | 2026-06-04 12:06:04 | 5.8 | Success | Yes |   | 4.8 | 4.8 |   |
| 48184 | INFRA | Backup | Incremental | 2026-06-04 20:00 | 2026-06-04 20:00:36 | 2026-06-04 20:16:35 | 16.0 | Success | Yes | 684.3 | 18.0 | 9.0 |   |
| 48187 | PROD-APP | Backup | Incremental | 2026-06-04 20:30 | 2026-06-04 20:30:16 | 2026-06-04 20:51:46 | 21.5 | Warning | Yes | 1557.0 | 40.7 | 20.3 | BCRPT01: Guest file system indexing failed. Image backup completed. |
| 48188 | FILE | Backup | Incremental | 2026-06-04 21:00 | 2026-06-04 21:00:10 | 2026-06-04 21:15:34 | 15.4 | Success | Yes | 3285.2 | 49.2 | 38.4 |   |
| 48189 | PROD-SQL | Backup | Incremental | 2026-06-04 22:00 | 2026-06-04 22:00:27 | 2026-06-04 22:16:39 | 16.2 | Success | Yes | 2046.8 | 55.8 | 27.9 |   |
| 48190 | DMS | Backup | Incremental | 2026-06-04 23:30 | 2026-06-04 23:30:07 | 2026-06-04 23:48:21 | 18.2 | Success | Yes | 5082.0 | 58.8 | 52.1 |   |
| 48191 | LEGACY-TEST | Backup | Incremental | 2026-06-05 00:30 | 2026-06-05 00:30:04 | 2026-06-05 00:38:27 | 8.4 | Success | Yes | 3884.2 | 7.6 | 4.2 |   |
| 48192 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-05 06:30 | 2026-06-05 06:30:11 | 2026-06-05 06:43:14 | 13.1 | Success | Yes |   | 27.9 | 27.9 |   |
| 48193 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-05 06:40 | 2026-06-05 06:40:10 | 2026-06-05 06:50:16 | 10.1 | Success | Yes |   | 20.3 | 20.3 |   |
| 48195 | COPY-INFRA | BackupCopy | Incremental | 2026-06-05 06:50 | 2026-06-05 06:50:06 | 2026-06-05 06:55:45 | 5.7 | Success | Yes |   | 9.0 | 9.0 |   |
| 48197 | COPY-FILE | BackupCopy | Incremental | 2026-06-05 10:30 | 2026-06-05 10:30:32 | 2026-06-05 10:52:28 | 21.9 | Success | Yes |   | 38.4 | 38.4 |   |
| 48200 | COPY-LEGACY-TEST | BackupCopy | Incremental | 2026-06-05 12:00 | 2026-06-05 12:00:07 | 2026-06-05 12:05:33 | 5.4 | Success | Yes |   | 4.2 | 4.2 |   |
| 48201 | INFRA | Backup | Incremental | 2026-06-05 20:00 | 2026-06-05 20:00:37 | 2026-06-05 20:17:39 | 17.0 | Success | Yes | 684.4 | 18.6 | 9.3 |   |
| 48204 | PROD-APP | Backup | Incremental | 2026-06-05 20:30 | 2026-06-05 20:30:15 | 2026-06-05 20:51:08 | 20.9 | Success | Yes | 1557.4 | 45.3 | 22.7 |   |
| 48205 | FILE | Backup | Incremental | 2026-06-05 21:00 | 2026-06-05 21:00:41 | 2026-06-05 21:14:44 | 14.1 | Success | Yes | 3285.8 | 42.9 | 33.4 |   |
| 48208 | PROD-SQL | Backup | Incremental | 2026-06-05 22:00 | 2026-06-05 22:00:26 | 2026-06-05 22:17:46 | 17.3 | Success | Yes | 2047.3 | 58.5 | 29.2 |   |
| 48209 | DMS | Backup | Full | 2026-06-05 23:30 | 2026-06-05 23:30:31 | 2026-06-06 11:56:04 | 745.6 | Success | Yes | 5084.3 | 5084.3 | 4601.3 |   |
| 48210 | LEGACY-TEST | Backup | Incremental | 2026-06-06 00:30 | 2026-06-06 00:30:16 | 2026-06-06 00:40:07 | 9.9 | Success | Yes | 3884.4 | 7.9 | 4.3 |   |
| 48212 | COPY-PROD-SQL | BackupCopy | Incremental | 2026-06-06 06:30 | 2026-06-06 06:30:14 | 2026-06-06 06:42:32 | 12.3 | Success | Yes |   | 29.2 | 29.2 |   |
| 48213 | COPY-PROD-APP | BackupCopy | Incremental | 2026-06-06 06:40 | 2026-06-06 06:40:16 | 2026-06-06 06:50:31 | 10.3 | Success | Yes |   | 22.7 | 22.7 |   |
| 48214 | COPY-INFRA | BackupCopy | Incremental | 2026-06-06 06:50 | 2026-06-06 06:50:36 | 2026-06-06 06:56:54 | 6.3 | Success | Yes |   | 9.3 | 9.3 |   |

… (271 more rows in the original file)

## quote\_KP-26-20417\_storage\_expansion.pdf

[Open the file](inputs/quote_KP-26-20417_storage_expansion.pdf) · PDF, 3 KB

```
KP-26-20417
Page 1
Kestrel Point Technology Group
252 West 29th Street, 6th Floor, New York, NY 10001 | (212) 555-0148
Quotation KP-26-20417
Prepared for
Quote details
Paul Henderson, IT Operations Manager
Barrow & Crane Residential Management Corp.
West 38th Street, New York, NY 10018
Date: 24 June 2026
Valid to: 31 July 2026
Terms: net 30
Delivery: 3 to 4 weeks from order
Qty
Part
Description
Unit price
Amount
1
SX-1224E
Storage expansion shelf, 12 bay, dual SAS expander, rails
$9,850.00
$9,850.00
9
HD8T-SAS72
8 TB 7,200 rpm SAS drive (8 in RAID 6, 1 hot spare)
$785.00
$7,065.00
1
CBL-SASHD-2
SAS HD cable kit, 2 m
$240.00
$240.00
1
SUP-3NBD
Support, 3 years, next business day on site
$2,980.00
$2,980.00
1
SVC-INST
Installation and volume expansion, one day, 38th Street
$2,200.00
$2,200.00
Subtotal
$22,335.00
Sales tax, New York City 8.875%
$1,982.23
Total
$24,317.23
Scope. Expands the existing REPO-NYC01 volume on BCVBR01 by 48 TB usable, from 56.4 TB to 104.4 TB. The
existing RAID controller has a free external port. No change to software or licences.
Restocking charge of 15% applies to opened equipment returned within 30 days.
Prepared by: Account Services, Kestrel Point Technology Group
```

## repository\_capacity\_daily.csv

[Open the file](inputs/repository_capacity_daily.csv) · CSV table, 6 KB

| DateTime | Repository | CapacityTB | UsedTB | FreeTB | UsedPct |
|---|---|---|---|---|---|
| 2026-05-01 18:00 | REPO-NYC01 | 56.4 | 45.30 | 11.10 | 80.3 |
| 2026-05-01 18:00 | REPO-LIC01 | 20.0 | 8.17 | 11.83 | 40.9 |
| 2026-05-02 18:00 | REPO-NYC01 | 56.4 | 49.90 | 6.50 | 88.5 |
| 2026-05-02 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-03 18:00 | REPO-NYC01 | 56.4 | 52.06 | 4.34 | 92.3 |
| 2026-05-03 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-04 18:00 | REPO-NYC01 | 56.4 | 54.59 | 1.81 | 96.8 |
| 2026-05-04 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-05 18:00 | REPO-NYC01 | 56.4 | 51.92 | 4.48 | 92.1 |
| 2026-05-05 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-06 18:00 | REPO-NYC01 | 56.4 | 49.87 | 6.53 | 88.4 |
| 2026-05-06 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-07 18:00 | REPO-NYC01 | 56.4 | 49.95 | 6.45 | 88.6 |
| 2026-05-07 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-08 18:00 | REPO-NYC01 | 56.4 | 45.31 | 11.09 | 80.3 |
| 2026-05-08 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-09 18:00 | REPO-NYC01 | 56.4 | 49.94 | 6.46 | 88.5 |
| 2026-05-09 18:00 | REPO-LIC01 | 20.0 | 8.15 | 11.85 | 40.8 |
| 2026-05-10 18:00 | REPO-NYC01 | 56.4 | 52.10 | 4.30 | 92.4 |
| 2026-05-10 18:00 | REPO-LIC01 | 20.0 | 8.15 | 11.85 | 40.7 |
| 2026-05-11 18:00 | REPO-NYC01 | 56.4 | 54.63 | 1.77 | 96.9 |
| 2026-05-11 18:00 | REPO-LIC01 | 20.0 | 8.15 | 11.85 | 40.7 |
| 2026-05-12 18:00 | REPO-NYC01 | 56.4 | 51.97 | 4.43 | 92.1 |
| 2026-05-12 18:00 | REPO-LIC01 | 20.0 | 8.15 | 11.85 | 40.7 |
| 2026-05-13 18:00 | REPO-NYC01 | 56.4 | 49.91 | 6.49 | 88.5 |
| 2026-05-13 18:00 | REPO-LIC01 | 20.0 | 8.15 | 11.85 | 40.7 |
| 2026-05-14 18:00 | REPO-NYC01 | 56.4 | 49.99 | 6.41 | 88.6 |
| 2026-05-14 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-15 18:00 | REPO-NYC01 | 56.4 | 45.36 | 11.04 | 80.4 |
| 2026-05-15 18:00 | REPO-LIC01 | 20.0 | 8.16 | 11.84 | 40.8 |
| 2026-05-16 18:00 | REPO-NYC01 | 56.4 | 50.01 | 6.39 | 88.7 |
| 2026-05-16 18:00 | REPO-LIC01 | 20.0 | 8.17 | 11.83 | 40.9 |
| 2026-05-17 18:00 | REPO-NYC01 | 56.4 | 52.18 | 4.22 | 92.5 |
| 2026-05-17 18:00 | REPO-LIC01 | 20.0 | 8.17 | 11.83 | 40.9 |
| 2026-05-18 18:00 | REPO-NYC01 | 56.4 | 54.71 | 1.69 | 97.0 |
| 2026-05-18 18:00 | REPO-LIC01 | 20.0 | 8.17 | 11.83 | 40.9 |
| 2026-05-19 18:00 | REPO-NYC01 | 56.4 | 52.07 | 4.33 | 92.3 |
| 2026-05-19 18:00 | REPO-LIC01 | 20.0 | 8.18 | 11.82 | 40.9 |
| 2026-05-20 18:00 | REPO-NYC01 | 56.4 | 50.01 | 6.39 | 88.7 |
| 2026-05-20 18:00 | REPO-LIC01 | 20.0 | 8.18 | 11.82 | 40.9 |
| 2026-05-21 18:00 | REPO-NYC01 | 56.4 | 50.11 | 6.29 | 88.9 |
| 2026-05-21 18:00 | REPO-LIC01 | 20.0 | 8.20 | 11.80 | 41.0 |
| 2026-05-22 18:00 | REPO-NYC01 | 56.4 | 45.45 | 10.95 | 80.6 |
| 2026-05-22 18:00 | REPO-LIC01 | 20.0 | 8.20 | 11.80 | 41.0 |
| 2026-05-23 18:00 | REPO-NYC01 | 56.4 | 50.12 | 6.28 | 88.9 |
| 2026-05-23 18:00 | REPO-LIC01 | 20.0 | 8.21 | 11.79 | 41.0 |
| 2026-05-24 18:00 | REPO-NYC01 | 56.4 | 52.28 | 4.12 | 92.7 |
| 2026-05-24 18:00 | REPO-LIC01 | 20.0 | 8.21 | 11.79 | 41.0 |
| 2026-05-25 18:00 | REPO-NYC01 | 56.4 | 54.81 | 1.59 | 97.2 |
| 2026-05-25 18:00 | REPO-LIC01 | 20.0 | 8.21 | 11.79 | 41.0 |
| 2026-05-26 18:00 | REPO-NYC01 | 56.4 | 52.16 | 4.24 | 92.5 |
| 2026-05-26 18:00 | REPO-LIC01 | 20.0 | 8.20 | 11.80 | 41.0 |
| 2026-05-27 18:00 | REPO-NYC01 | 56.4 | 50.11 | 6.29 | 88.8 |
| 2026-05-27 18:00 | REPO-LIC01 | 20.0 | 8.21 | 11.79 | 41.1 |
| 2026-05-28 18:00 | REPO-NYC01 | 56.4 | 50.19 | 6.21 | 89.0 |
| 2026-05-28 18:00 | REPO-LIC01 | 20.0 | 8.22 | 11.78 | 41.1 |
| 2026-05-29 18:00 | REPO-NYC01 | 56.4 | 45.52 | 10.88 | 80.7 |
| 2026-05-29 18:00 | REPO-LIC01 | 20.0 | 8.23 | 11.77 | 41.1 |
| 2026-05-30 18:00 | REPO-NYC01 | 56.4 | 50.20 | 6.20 | 89.0 |

… (63 more rows in the original file)

## restore\_test\_log.xlsx

[Open the file](inputs/restore_test_log.xlsx) · Excel workbook, 7 KB

**Sheet: Restore tests**

| Restore test log, 1 July 2025 to 30 June 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Restore minutes: start of restore to server powered on. Check minutes: power-on to released as usable. |   |   |   |   |   |   |   |   |   |   |
| Test no. | Start | Server(s) | Method | Restored from | Restored GB | Restore minutes | Check minutes | Result | Remarks | Done by |
| RT-25-07 | 2025-07-22 09:30 | BCPRT01 | Full server | REPO-NYC01 | 72 | 16 | 10 | Pass | Test page printed from isolated network | P. Henderson |
| RT-25-08 | 2025-08-19 08:15 | BCFS01 | Full server | REPO-NYC01 | 3112 | 562 | 35 | Pass | Started early, finished same evening. Folder permissions checked | P. Henderson |
| RT-25-09 | 2025-09-16 10:00 | BCWO01, BCWOSQL01 | Full server | REPO-NYC01 | 531 | 96 | 25 | Pass | Both servers restored in one job | P. Henderson |
| RT-25-10 | 2025-10-14 13:00 | BCHR01 | Full server | REPO-NYC01 | 201 | 38 | 20 | Pass |   | N. Alexander |
| RT-25-11 | 2025-11-18 08:00 | BCSQL01 | Full server | REPO-NYC01 | 1551 | 276 | 45 | Pass | Includes database consistency check. J. Jimenez signed off balances | N. Alexander |
| RT-26-01 | 2026-01-20 10:15 | BCDMS01 | Full server | REPO-NYC01 | 231 | 43 | 20 | Pass | Application server only. Content store not included: no room on the test datastore | N. Alexander |
| RT-26-02 | 2026-02-10 09:45 | BCDC02 | Full server | REPO-NYC01 | 67 | 15 | 20 | Pass | Isolated network | N. Alexander |
| RT-26-03 | 2026-03-10 14:00 | BCCMP01 | Instant Recovery | REPO-NYC01 | 181 | 6 | 15 | Pass | Server ran from the repository; J. Butler's team used it for an hour. Slower screens, usable | N. Alexander |
| RT-26-04 | 2026-04-21 09:00 | BCPAY01 | Full server | REPO-NYC01 | 94 | 20 | 15 | Pass | Bank agent started, no live transfer | N. Alexander |
| RT-26-05 | 2026-04-21 13:30 | BCAPP01 | Full server | REPO-NYC01 | 139 | 27 | 15 | Pass | Connected to live BCSQL01 read-only | N. Alexander |
| RT-26-06 | 2026-05-12 11:00 | BCFS01 | File level (38 files) | REPO-NYC01 | 0.4 | 9 | 5 | Pass | User request, logged as test | N. Alexander |
| RT-26-07 | 2026-06-09 10:30 | BCRDS01 | Instant Recovery | REPO-LIC01 | 132 | 11 | 10 | Pass | Run on BCESX-LIC01 from the Long Island City copy | N. Alexander |
| Instant Recovery powers the server on directly from the backup; moving it back to production storage then runs in the background. |   |   |   |   |   |   |   |   |   |   |

## server\_inventory\_2026-06-30.xlsx

[Open the file](inputs/server_inventory_2026-06-30.xlsx) · Excel workbook, 10 KB

**Sheet: Servers**

| Barrow &amp; Crane Residential Management Corp. - Virtual server inventory |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| As of 30 June 2026. All servers run on the New York cluster. 1 TB = 1,000 GB throughout. |   |   |   |   |   |   |   |   |   |   |   |
| Server | Application | Function | Operating system | vCPU | RAM GB | Provisioned GB | Used GB 30-Jun-2026 | Used GB 30-Jun-2025 | Avg daily change GB (June 2026) | In service | Notes |
| BCSQL01 | Property accounting and receivables | SQL Server 2022, accounting databases | Windows Server 2022 | 12 | 128 | 2400 | 1640 | 1496 | 42.1 | 2022-09-12 | Also holds the LOCKBOX database used by BCPAY01 |
| BCAPP01 | Property accounting and receivables | Accounting application server (pair) | Windows Server 2022 | 8 | 32 | 200 | 140 | 131 | 2.6 | 2022-09-12 |   |
| BCAPP02 | Property accounting and receivables | Accounting application server (pair) | Windows Server 2022 | 8 | 32 | 200 | 138 | 130 | 2.4 | 2022-09-12 |   |
| BCPAY01 | Payment and lockbox processing | Lockbox import, ACH files, bank transfer agent | Windows Server 2022 | 4 | 16 | 160 | 95 | 84 | 3.5 | 2023-02-06 | Bank files arrive hourly 07:00-19:00 |
| BCWO01 | Work orders and resident service | Application and web server | Windows Server 2019 | 6 | 24 | 250 | 160 | 149 | 3.4 | 2021-05-17 |   |
| BCWOSQL01 | Work orders and resident service | SQL Server 2019 | Windows Server 2019 | 6 | 48 | 600 | 420 | 372 | 9.3 | 2021-05-17 |   |
| BCDMS01 | Document management | Application server and index database | Windows Server 2022 | 8 | 48 | 400 | 240 | 214 | 6 | 2023-06-19 |   |
| BCDMSFS01 | Document management | Content store (leases, alteration files, board minutes) | Windows Server 2022 | 4 | 24 | 6000 | 4900 | 4080 | 40.1 | 2023-06-19 | Scanning backlog project continues |
| BCBRD01 | Board portal | Application and database, single server | Windows Server 2022 | 4 | 24 | 450 | 320 | new | 4.9 | 2026-04-14 | Moved in-house from hosted service |
| BCDC01 | Directory, DNS and sign-on | Domain controller (pair) | Windows Server 2022 | 2 | 12 | 120 | 70 | 66 | 1.8 | 2022-03-01 | FSMO roles |
| BCDC02 | Directory, DNS and sign-on | Domain controller (pair) | Windows Server 2022 | 2 | 12 | 120 | 68 | 65 | 1.7 | 2022-03-01 |   |
| BCFS01 | Shared files | Department and home folders | Windows Server 2019 | 4 | 24 | 4000 | 3300 | 3085 | 43.5 | 2020-11-09 | 4 data disks |
| BCHR01 | Building staff payroll and timekeeping | Application and database, single server | Windows Server 2019 | 4 | 24 | 300 | 210 | 196 | 3.9 | 2021-01-04 | Payroll itself is processed by outside bureau |
| BCCMP01 | Violations and compliance tracking | Application and database, single server | Windows Server 2019 | 4 | 16 | 300 | 185 | 158 | 3.2 | 2021-08-23 | HPD / DOB / ECB items |
| BCNRG01 | Energy benchmarking | Application and meter data | Windows Server 2022 | 4 | 16 | 400 | 260 | new | 2.9 | 2026-05-06 | LL84 / LL97 reporting |
| BCRPT01 | Management reporting | Reporting data warehouse | Windows Server 2019 | 8 | 64 | 900 | 640 | 560 | 15.5 | 2021-03-15 | Rebuilt nightly from source systems 02:30 |
| BCRDS01 | Remote desktop | Session host (pair) | Windows Server 2022 | 8 | 64 | 200 | 132 | 121 | 2.8 | 2022-10-03 |   |
| BCRDS02 | Remote desktop | Session host (pair) | Windows Server 2022 | 8 | 64 | 200 | 129 | 119 | 2.8 | 2022-10-03 |   |
| BCPRT01 | Print services | Print server | Windows Server 2019 | 2 | 8 | 120 | 75 | 72 | 1 | 2020-11-09 |   |
| BCVC01 | Infrastructure management | vCenter Server Appliance | Photon OS | 4 | 24 | 600 | 96 | 90 | 2.6 | 2024-03-11 |   |
| BCMON01 | Infrastructure management | Monitoring | Ubuntu 22.04 LTS | 4 | 16 | 200 | 118 | 101 | 2.4 | 2023-09-25 |   |
| BCLEG01 | Legacy accounting archive | Former accounting system, read-only since Sept 2022 | Windows Server 2016 | 4 | 16 | 3200 | 2900 | 2900 | 0.3 | 2016-02-08 | Look-ups only, about 2 a month |
| BCTST01 | Test and training | Accounting test application | Windows Server 2022 | 4 | 16 | 500 | 380 | 365 | 2.5 | 2022-11-14 |   |
| BCTST02 | Test and training | Accounting test database | Windows Server 2022 | 6 | 32 | 900 | 610 | 540 | 21.7 | 2022-11-14 | Refreshed from production 16 Jun |
| Total (24) |   |   |   | 128 | 784 | 22720 | 17226 | 15094 | 222.9 |   |   |

**Sheet: Databases**

| SQL Server databases |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From the instance properties and msdb history, 30 June 2026. Master, model, msdb and tempdb omitted. |   |   |   |   |   |   |   |
| Server | Database | Data GB | Log file GB | Recovery model | Last log backup | Log generated GB/day | Used by |
| BCSQL01 | PMACCT | 1184 | 62 | FULL | Nightly truncation by PROD-SQL; no log backups kept | 21.4 | Property accounting |
| BCSQL01 | LOCKBOX | 97 | 8 | FULL | Nightly truncation by PROD-SQL; no log backups kept | 2.6 | Payment and lockbox processing |
| BCSQL01 | VENDORAP | 141 | 11 | FULL | Nightly truncation by PROD-SQL; no log backups kept | 3.1 | Property accounting |
| BCWOSQL01 | WORKORD | 288 | 14 | SIMPLE | n/a | 6.2 | Work orders and resident service |
| BCDMS01 | DMSINDEX | 88 | 6 | FULL | Nightly truncation by DMS; no log backups kept | 1.9 | Document management |
| BCBRD01 | BOARDPRTL | 71 | 118 | FULL | Never | 1.6 | Board portal |
| BCHR01 | TIMEKEEP | 64 | 5 | SIMPLE | n/a | 1.1 | Building staff payroll and timekeeping |
| BCCMP01 | VIOLTRK | 43 | 4 | SIMPLE | n/a | 0.8 | Violations and compliance tracking |
| BCNRG01 | METERDATA | 112 | 9 | SIMPLE | n/a | 1.4 | Energy benchmarking |
| BCRPT01 | RPTDW | 478 | 21 | SIMPLE | n/a | 12.8 | Management reporting |
