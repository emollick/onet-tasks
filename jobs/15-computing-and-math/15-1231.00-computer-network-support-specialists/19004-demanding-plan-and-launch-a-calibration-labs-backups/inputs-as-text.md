# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Backup\_kit\_and\_quotes.xlsx

[Open the file](inputs/Backup_kit_and_quotes.xlsx) · Excel workbook, 8 KB

**Sheet: BKP01 and ArcVault**

| Backup kit |   |
|---|---|
| Item | Detail |
| BKP01 chassis | Refurb 24-bay, 2 x 12-core, 192 GB RAM, 10 Gb NIC. Bought in May, paid for. Free PCIe slot for a SAS card |
| BKP01 repository | 24 x 2 TB SAS, RAID 6. Usable 44.0 TB (40.0 TiB as Windows shows it). Empty |
| BKP01 software | Kestrel Backup 12, site licence paid to May 2029. Installed, no jobs yet |
| BKP01 set-up | Joined to STCL domain. Kestrel console signs in with STCL\\svc\_backup, which is in Domain Admins. Same rack as HV01 and HV02 |
| ArcVault appliance (old) | Leased. Reverse-incremental, 35 days kept, older points purged nightly. 2.9 TB free. Jobs can be edited until the lease ends |
| ArcVault lease | Ends 30 June 2026. Jobs stop at midnight. Vendor lets us keep the unit switched on for restores only until 31 July, then it goes back |
| ArcVault cloud replica | Copy of everything on the appliance, same 35 days. Vendor deletes it at the end of 30 June |
| Tape | No drive on site. 20 unopened LTO-6 cartridges in the server room cabinet from the old place, can go in the new drive and save buying any |

**Sheet: Quotes**

| Quotes in hand - all prices include tax and freight, good to 30 June 2026 |   |   |   |   |
|---|---|---|---|---|
| Ref | Supplier | What | Price | Terms |
| Q-71180 | Calaveras Data Supply, Fremont | LTO-8 external SAS tape drive with SAS card and cable | \$3,980 | Delivered to the door on the 5th business day after the order day. Orders in by 3 pm count as that day. Closed federal holidays |
| Q-71180 | Calaveras Data Supply | LTO-8 cartridge, 12 TB native / 30 TB compressed, labelled | \$72 each | In stock, ships with drive or alone |
| Q-71180 | Calaveras Data Supply | LTO cleaning cartridge | \$58 | One lasts years |
| TV-0626-14 | Two Rivers Records &amp; Media Vault | Weekly media pickup and return, Monday 09:00 - 11:00, Milpitas vault | \$148 / month | Account opens 3 business days after signature. Max 10 cartridges. Extra pickup, any business day, \$55. No weekends or holidays. 12-month term |
| TV-0626-14 | Two Rivers Records &amp; Media Vault | Same service, Tracy vault | \$170 / month | As above |
| BL-20931 | Bayline Object Storage | S3-type storage, Oregon region, object lock included | \$6.95 / TB / month | Every object is billed for at least 90 days even if deleted sooner. No egress fee. Live same day |
| BL-20931 | Bayline Object Storage | Seed disk, 10 TB, encrypted | \$395 per trip | Arrives 4th business day after order. Data is in the bucket 5 business days after they receive it back. Return shipping is overnight, prepaid |
| NR-5518 | NorthRim Cold Vault | Archive object storage, Montreal region | \$2.40 / TB / month | 180-day minimum. Retrieval starts 12 to 48 hours after request |
| MB-3307 | Mailkeep | Microsoft 365 backup to their cloud, immutable, 1 year kept | \$2.90 / user / month | 36 users. Live same day. 12-month term |
| SG-88102 | SouthGate Fiber | 200 / 200 Mbps fiber | \$329 / month + \$900 install | 36-month term. Install 45 to 60 days from signature |
| CD-71204 | Calaveras Data Supply | 12-bay disk shelf for BKP01, 12 x 4 TB | \$5,850 | 3 weeks |

## CalTrace\_support\_case\_48817.eml

[Open the file](inputs/CalTrace_support_case_48817.eml) · email, 2 KB

```
From: Tamika Yoshida <tyoshida@caltracesoftware.com>
To: Justin Fox <jfox@santateresacal.com>
Date: Thu, 11 Jun 2026 14:42:07 -0700
Subject: RE: [Case 48817] Moving SQL01 to a new backup product

Hi Justin,

Answers in your order.

1) Can the new product back up the databases directly? Yes. Plenty of sites
do it. We only ask that both databases come from the same product.

2) Our SQL Agent jobs. The CT_ jobs go in with every install, whether or not
there is another backup. They are yours to change, turn off or move, and it
doesn't affect support. CT_CheckDB we would leave on.

3) Index rebuild. The app does slow down after three weeks or so without it,
so please keep it weekly. The time of day is up to you. It has to finish
before CT_CheckDB starts.

4) CertStore recovery model. We ship it as SIMPLE because it is small and
most sites only take it nightly. FULL is fine with us. It can be changed
with people logged in.

5) Raw files. CalTrace writes the database row after the raw file has closed
on the NAS, with the path and a checksum. Same for the PDF and CertStore.
After a restore, the Integrity Check screen lists rows whose file is missing
or doesn't match. A file with no row is listed too but as information only,
and the operator can re-link it.

Regards,
Tamika Yoshida
Support Engineer, CalTrace Software

> From: Justin Fox
> Sent: Wednesday, June 10, 2026 4:11 PM
>
> Hi, we're replacing our ArcVault with Kestrel on a new box. Questions:
> 1. can Kestrel do the SQL databases itself
> 2. what about the jobs you guys put on there
> 3. rebuild index runs Sunday 2am, is it needed
> 4. CertStore says SIMPLE, does it matter to you
> 5. anything we should know about the raw files
> Thanks, Justin
```

## Cyber\_Endorsement\_SH-CY-2206.pdf

[Open the file](inputs/Cyber_Endorsement_SH-CY-2206.pdf) · PDF, 3 KB

```
SH-CY-2206 (06/26)  |  Policy CYB-4410927  |  Santa Teresa Calibration Laboratory, Inc.
Page 1
Sequoia Harbor Insurance Company
Data Restoration and Extortion Endorsement
Named insured
Policy
Endorsement effective
Santa Teresa Calibration Laboratory, Inc., 6280 Via Cordera,
San Jose, CA 95119
CYB-4410927
1 July 2026, 12:01 a.m.
This endorsement changes the policy. Please read it carefully. Broker: Dennis Gardner, Gardner Pell
Insurance Services, San Jose.
A. Limit
The limit for data restoration and extortion loss is $1,000,000 if every condition in B was met on the date of
loss. If any was not met, the limit for that loss is $50,000.
B. Conditions
1. Business systems are the insured's servers, business data, databases and hosted email. Each is
backed up at least once every working day.
2. For each business system at least 14 days of restore points are held in a form that cannot be altered or
deleted in that time, or that is off-line.
3. Taking over any account that administers the insured's network does not give control of the backup
system or of its stored copies. Sign-in to the backup system needs a second factor.
4. Backups that leave the premises are encrypted. The keys are kept somewhere other than on the backup
system.
5. The insured has restored each critical system from the backup system now in use, as a test, and has
kept the result. Critical systems are those without which the insured cannot issue work to its customers.
C. Signed statement
An officer of the insured signs a statement that conditions 1 to 5 are met. It reaches the company by 30
June 2026. A statement that is untrue when signed may void this endorsement.
D. Items not covered
Cost of recreating data that was never backed up. Cost of improving systems after a loss. Security camera
footage.
```

## Kestrel\_Backup\_12\_planning\_notes.pdf

[Open the file](inputs/Kestrel_Backup_12_planning_notes.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Kestrel Backup 12  |  Planning notes for small sites  |  KB12-PN-03, March 2026
Page 1
Kestrel Data Systems
Kestrel Backup 12: planning notes for small sites
These notes cover what you need in order to size and schedule a Kestrel 12 site before you create jobs.
Menus and screens are in the Operator Guide.
1. Jobs and chains
A job has one or more sources, a schedule and one chain of restore points. A chain starts with a full and
carries on with incrementals until the next full starts a new chain. Sources can be whole VMs, folders or
shares (with exclusions), or SQL databases. Two jobs can select different folders on the same server.
Every full is an active full: it reads everything from the source and is written to the repository at full size.
Kestrel 12 has no synthetic full or merge on a locked repository. You choose how often a full runs, from
weekly to never again.
Incrementals can run as often as every 15 minutes. While a job's full is running, the incrementals of that
job wait. One job at a time reads from any one server or NAS. Jobs on different servers can run side by
side, up to three.
A read limit in MB/s can be set on a job. Incrementals on file shares first walk the folder list, which is light
on disks.
2. Keeping and locking
Keep is set per job in days. A restore point needs every earlier point in its chain back to the full. Kestrel
deletes a chain as one unit, at the end of the day on which its newest point reaches its keep age. Nothing
in a chain is deleted before that.
Lock is set per job in days and cannot be longer than keep. The lock on the whole chain is moved out
each time a point is added. While a lock is on, no one can shorten it or delete the chain, and that includes
the repository owner and Kestrel support. A chain left open with no new points and no new full stays until
you retire it; its lock can be renewed.
3. Repository space
A job will not start when less than 10% of the repository is free. Plan for the fullest day, after the keep
period has run in, not for an average day.
Stored size depends on the data. If you are moving from another product, its job history is the best guide.
Data already compressed at the source does not shrink again.
4. Read speed
Small sites are nearly always held back by the source, not by the repository. Use the rates your present full
backups reach. Restores over a 1 Gb link to a server or NAS run at about 100 MB/s.
5. SQL databases
The SQL job uses the normal SQL Server backup commands: full, differential and log, each with its own
schedule. Output is compressed by SQL Server. Differential and log files belong to the same chain as the
full before them. Copy-only fulls can be chosen but cannot start a chain.
6. Cloud copies

--- page 2 of 2 ---
Kestrel Backup 12  |  Planning notes for small sites  |  KB12-PN-03, March 2026
Page 2
A cloud copy follows a job and sends its new restore points to a bucket, oldest first, with its own keep and
lock. Files are tracked by block, so a later full of a file share or VM sends only the blocks that have
changed since the last one. SQL output is sent whole each time.
A restore from the cloud needs the full and every later point of that chain to be in the cloud. The first full
can be sent on a seed disk. Incrementals can be uploaded while the disk is on its way, and join up when it
has been loaded.
Cloud data is encrypted with AES-256 before it leaves the server. Kestrel cannot recover a lost
passphrase.
7. Tape
Kestrel 12 writes to LTO-7 and later drives. A tape job copies the newest full chain of the jobs you select
from the repository; it does not read the source servers. Allow 200 MB/s. One drive writes one tape at a
time, and a person has to change it. Tape can be encrypted with a passphrase set per tape pool. A pool
overwrites its oldest tape when that tape's protect period ends.
USB disks can be used for cloud seeding only, not as a place to keep backups.
8. Agents
Windows 10, Windows 11 and Server 2016 or later. NAS shares are read over SMB or NFS and need no
agent. Switch and firewall configuration can be fetched on a schedule as text. Microsoft 365 is not covered
by Kestrel 12.
9. Console sign-in
The console accepts local Kestrel accounts or Windows accounts. Time-based one-time codes can be
required for local Kestrel accounts. BKP01-class servers run the same in a domain or in a workgroup; jobs
hold their own credentials for each source.
```

## Lab\_operating\_calendar\_Jun-Jul\_2026.docx

[Open the file](inputs/Lab_operating_calendar_Jun-Jul_2026.docx) · Word document, 37 KB

#### Lab operating calendar, June and July 2026

Soo-ah Woods, dimensional lab. Posted 9 June 2026. Replaces the May sheet.

##### Normal week

| Days               | Lab open      | Unattended overnight runs                                  |
|--------------------|---------------|------------------------------------------------------------|
| Monday to Thursday | 06:00 - 19:00 | 20:00 - 04:00, interferometer drift runs, writing to NAS01 |
| Friday             | 06:00 - 19:00 | None                                                       |
| Saturday           | 07:00 - 17:00 | None                                                       |
| Sunday             | Closed        | None                                                       |

##### NAS01

- Please keep anything that reads NAS01 hard away from lab hours and drift runs. Above roughly 10 MB/s the interferometers drop samples and we lose the run. Light reads below that are fine at any time.

- The quiet times are Friday 20:00 to Saturday 06:00 and Saturday 18:00 to Monday 06:00.

- Volume 1 reached 97% in May. On Sunday 10 May we moved the 2026 working set to volume 2. It is now \\NAS01\RawData2\2026. Earlier years stay where they were.

- Finished quarters are not edited. If a job is reopened the new data goes into the current month. The gauge block stability study under 2023 is the exception and gets new readings every week until 2028.

- \_Scratch is interferometer temp files and renders. We can make all of it again from raw data. Do not worry about it.

- If you need a drift run cancelled, ask me by noon the same day. One night costs us a re-run but not a customer date.

##### Dates

| Date                     | What                                                    |
|--------------------------|---------------------------------------------------------|
| Fri 19 June              | Juneteenth. Lab open, normal hours. Front office closed |
| Mon 29 June - Wed 1 July | Accounting month-end and half-year close                |
| Fri 3 July               | Closed, Independence Day observed                       |
| Sat 4 July               | Closed                                                  |
| Mon 20 - Tue 21 July     | Accreditation surveillance visit, Susan Butler hosting  |

##### Who is in the building for IT jobs

Justin Fox: Monday to Friday 07:30 - 16:30, and Saturdays by arrangement. Nobody on Sundays. He can start jobs from home but cannot change a tape from there.

## PFC-QS-114\_RevD\_Data\_Protection.pdf

[Open the file](inputs/PFC-QS-114_RevD_Data_Protection.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
PFC-QS-114 Rev D  |  Pacheco Flight Controls, Inc., Hollister, CA  |  Uncontrolled when printed
Page 1
Pacheco Flight Controls, Inc.
Supplier Quality Requirement PFC-QS-114
Data Protection for Calibration and Test Suppliers
Revision
Issued
Effective
Owner
D
22 May 2026
1 July 2026
A. Hudson, Supplier Quality
1. Scope and definitions
1.1 This requirement is invoked by purchase order and applies to every supplier that calibrates or tests
equipment used to accept PFC flight hardware.
1.2 Calibration Record means the certificate, the as-found and as-left readings, the uncertainty and
environmental data and the raw measurement files behind them, whether held in a database, in files or on
an instrument controller.
1.3 Buyer Technical Data means drawings, models, specifications and other technical information that
PFC supplies to the supplier, for a purchase order or for a quotation, and any working copy of it. Some
Buyer Technical Data is export controlled. PFC releases it only through its supplier portal, never by email.
2. Record retention
2.1 Calibration Records are kept for ten years after the certificate date.
3. Backup of Calibration Records
3.1 No single equipment failure, and no malicious act, shall lose more than four hours of Calibration
Records.
3.2 A backup of each Calibration Record shall be at an off-site location within 24 hours of the record being
created. This applies every day on which the supplier works.
3.3 The supplier shall be able to return to any backup taken in the previous 30 days. During those 30 days
no person, including a system administrator, shall be able to alter or delete it.
3.4 After equipment failure the supplier shall restore Calibration Records dated within the previous 12
months in no more than 8 hours. Older records, and all records after loss of the supplier's site, shall be
restored within 5 business days.
3.5 A restored Calibration Record is acceptable only if the certificate, the database entry and the raw files
agree with one another. PFC may ask to see this demonstrated.
3.6 The off-site location shall be in the United States, with controlled access. A private home is not
acceptable. It shall be placed so that one regional event would not be expected to affect both it and the
supplier.
4. Backup of Buyer Technical Data
4.1 Buyer Technical Data shall not be placed in third-party cloud storage, encrypted or not, without prior
written approval from PFC Export Compliance. Allow 60 days for a decision.
4.2 Buyer Technical Data shall be backed up every working day, encrypted, with a weekly copy held
off-line and off-site.

--- page 2 of 2 ---
PFC-QS-114 Rev D  |  Pacheco Flight Controls, Inc., Hollister, CA  |  Uncontrolled when printed
Page 2
4.3 Within 30 calendar days of final shipment under a purchase order, the supplier shall destroy all Buyer
Technical Data for that order. Within 30 calendar days of a quotation being declined, the same applies to
data supplied for that quotation. Backup copies are included. Overwriting, or destruction of the only
encryption key, counts as destruction.
4.4 The periods in 3.3 do not apply to Buyer Technical Data. The supplier sets its own.
5. Deviations
5.1 A supplier that cannot meet a clause of section 3 by the effective date may ask for a time-limited
deviation. The request shall be in writing to the document owner, not less than five business days before
the effective date, and shall state the clause, the gap, the interim protection and the date on which the
clause will be met.
5.2 No deviation will be granted to section 4.
6. Confirmation
6.1 The supplier shall confirm conformity in writing, clause by clause, by the effective date. PFC may verify
on site.
```

## SQL01\_msdb\_backupset\_export.csv

[Open the file](inputs/SQL01_msdb_backupset_export.csv) · CSV table, 216 KB

| backup\_set\_id | database\_name | backup\_start\_date | backup\_finish\_date | type | is\_copy\_only | is\_snapshot | backup\_size | compressed\_backup\_size | first\_lsn | last\_lsn | differential\_base\_lsn | database\_backup\_lsn | recovery\_model | physical\_device\_name | user\_name |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 90412 | CalTrace | 2026-05-16 00:00:05 | 2026-05-16 00:00:09 | L | 0 | 0 | 519969961 | 152345885 | 4844075685605600001 | 4844081932586600001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0000.trn | STCL\\svc\_sqlagent |
| 90413 | CalTrace | 2026-05-16 00:10:02 | 2026-05-16 00:10:03 | L | 0 | 0 | 28328803 | 8332000 | 4844081932586600001 | 4844082274514500001 |   | 4837617123665600001 | FULL | {4BC9A744-1E98-3014-EECB-4E5BBB02B9B1}1 | STCL\\svc\_arcvault |
| 90414 | CalTrace | 2026-05-16 01:00:09 | 2026-05-16 01:00:10 | L | 0 | 0 | 124174297 | 35863251 | 4844082274514500001 | 4844083745338400001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0100.trn | STCL\\svc\_sqlagent |
| 90415 | CalTrace | 2026-05-16 01:03:11 | 2026-05-16 01:03:19 | D | 1 | 1 | 312000000000 |   | 4844083745328400001 | 4844083745343400001 |   | 4837617123665600001 | FULL | {CAEF8350-1227-18A4-503D-EC5EE530A174}3 | STCL\\svc\_arcvault |
| 90416 | CertStore | 2026-05-16 01:03:11 | 2026-05-16 01:03:19 | D | 1 | 1 | 40000000000 |   | 4844083745328400001 | 4844083745343400001 |   | 4837617123665600001 | SIMPLE | {79DE9602-A815-9199-828F-3036658E6F7E}3 | STCL\\svc\_arcvault |
| 90417 | CalTrace | 2026-05-16 02:00:09 | 2026-05-16 02:00:11 | L | 0 | 0 | 198215669 | 58924267 | 4844083745338400001 | 4844086161440900001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0200.trn | STCL\\svc\_sqlagent |
| 90418 | CalTrace | 2026-05-16 03:00:03 | 2026-05-16 03:00:05 | L | 0 | 0 | 184091277 | 56990451 | 4844086161440900001 | 4844088498286200001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0300.trn | STCL\\svc\_sqlagent |
| 90419 | CalTrace | 2026-05-16 04:00:03 | 2026-05-16 04:00:06 | L | 0 | 0 | 191849752 | 59209747 | 4844088498286200001 | 4844090925991500001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0400.trn | STCL\\svc\_sqlagent |
| 90420 | CalTrace | 2026-05-16 04:10:09 | 2026-05-16 04:10:11 | L | 0 | 0 | 28360127 | 8341214 | 4844090925991500001 | 4844091268193600001 |   | 4837617123665600001 | FULL | {A29B8C58-5A71-1F42-516E-63BB115973C8}1 | STCL\\svc\_arcvault |
| 90421 | CalTrace | 2026-05-16 05:00:08 | 2026-05-16 05:00:11 | L | 0 | 0 | 152800897 | 45858366 | 4844091268193600001 | 4844093149215300001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0500.trn | STCL\\svc\_sqlagent |
| 90422 | CalTrace | 2026-05-16 06:00:09 | 2026-05-16 06:00:11 | L | 0 | 0 | 163201442 | 46008019 | 4844093149215300001 | 4844095035808900001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0600.trn | STCL\\svc\_sqlagent |
| 90423 | CalTrace | 2026-05-16 07:00:07 | 2026-05-16 07:00:09 | L | 0 | 0 | 163541406 | 49421297 | 4844095035808900001 | 4844097062966400001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0700.trn | STCL\\svc\_sqlagent |
| 90424 | CalTrace | 2026-05-16 08:00:04 | 2026-05-16 08:00:11 | L | 0 | 0 | 1797112975 | 528644751 | 4844097062966400001 | 4844118737728800001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0800.trn | STCL\\svc\_sqlagent |
| 90425 | CalTrace | 2026-05-16 08:10:02 | 2026-05-16 08:10:04 | L | 0 | 0 | 254217090 | 72730526 | 4844118737728800001 | 4844121720262700001 |   | 4837617123665600001 | FULL | {29D9AA49-DBBE-9B4A-5E7E-0C5413DBE187}1 | STCL\\svc\_arcvault |
| 90426 | CalTrace | 2026-05-16 09:00:05 | 2026-05-16 09:00:09 | L | 0 | 0 | 1435986812 | 421929605 | 4844121720262700001 | 4844139019744700001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_0900.trn | STCL\\svc\_sqlagent |
| 90427 | CalTrace | 2026-05-16 10:00:02 | 2026-05-16 10:00:06 | L | 0 | 0 | 1361065560 | 400851304 | 4844139019744700001 | 4844155455419200001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1000.trn | STCL\\svc\_sqlagent |
| 90428 | CalTrace | 2026-05-16 11:00:02 | 2026-05-16 11:00:08 | L | 0 | 0 | 1508150807 | 445091391 | 4844155455419200001 | 4844173704667000001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1100.trn | STCL\\svc\_sqlagent |
| 90429 | CalTrace | 2026-05-16 12:00:05 | 2026-05-16 12:00:12 | L | 0 | 0 | 1668732475 | 491709255 | 4844173704667000001 | 4844193865334400001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1200.trn | STCL\\svc\_sqlagent |
| 90430 | CalTrace | 2026-05-16 12:10:05 | 2026-05-16 12:10:08 | L | 0 | 0 | 240903262 | 73248341 | 4844193865334400001 | 4844196868941500001 |   | 4837617123665600001 | FULL | {EEB5FC58-B5E3-1C94-40D4-76F30A282EB1}1 | STCL\\svc\_arcvault |
| 90431 | CalTrace | 2026-05-16 13:00:03 | 2026-05-16 13:00:07 | L | 0 | 0 | 1274497752 | 372017480 | 4844196868941500001 | 4844212121791500001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1300.trn | STCL\\svc\_sqlagent |
| 90432 | CalTrace | 2026-05-16 14:00:02 | 2026-05-16 14:00:08 | L | 0 | 0 | 1403680955 | 413453723 | 4844212121791500001 | 4844229073894800001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1400.trn | STCL\\svc\_sqlagent |
| 90433 | CalTrace | 2026-05-16 15:00:07 | 2026-05-16 15:00:13 | L | 0 | 0 | 1737165335 | 509459889 | 4844229073894800001 | 4844249962024100001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1500.trn | STCL\\svc\_sqlagent |
| 90434 | CalTrace | 2026-05-16 16:00:07 | 2026-05-16 16:00:12 | L | 0 | 0 | 1429669193 | 418993306 | 4844249962024100001 | 4844267141243700001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1600.trn | STCL\\svc\_sqlagent |
| 90435 | CalTrace | 2026-05-16 16:10:05 | 2026-05-16 16:10:08 | L | 0 | 0 | 285878665 | 84175093 | 4844267141243700001 | 4844270593225800001 |   | 4837617123665600001 | FULL | {2AB4E9A5-7BFA-A8FF-3374-9C34810A027F}1 | STCL\\svc\_arcvault |
| 90436 | CalTrace | 2026-05-16 17:00:02 | 2026-05-16 17:00:08 | L | 0 | 0 | 1389905467 | 408881054 | 4844270593225800001 | 4844287358180000001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1700.trn | STCL\\svc\_sqlagent |
| 90437 | CalTrace | 2026-05-16 18:00:08 | 2026-05-16 18:00:09 | L | 0 | 0 | 189096291 | 57869533 | 4844287358180000001 | 4844289731429600001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1800.trn | STCL\\svc\_sqlagent |
| 90438 | CalTrace | 2026-05-16 19:00:07 | 2026-05-16 19:00:09 | L | 0 | 0 | 169466422 | 48231781 | 4844289731429600001 | 4844291709307600001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_1900.trn | STCL\\svc\_sqlagent |
| 90439 | CalTrace | 2026-05-16 20:00:06 | 2026-05-16 20:00:07 | L | 0 | 0 | 193196656 | 53985454 | 4844291709307600001 | 4844293923373800001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_2000.trn | STCL\\svc\_sqlagent |
| 90440 | CalTrace | 2026-05-16 20:10:03 | 2026-05-16 20:10:05 | L | 0 | 0 | 26314028 | 7739420 | 4844293923373800001 | 4844294240910000001 |   | 4837617123665600001 | FULL | {16A82FF4-02B7-CA4C-3B5F-C5D321FB180D}1 | STCL\\svc\_arcvault |
| 90441 | CalTrace | 2026-05-16 21:00:07 | 2026-05-16 21:00:09 | L | 0 | 0 | 132105013 | 41781771 | 4844294240910000001 | 4844295954182500001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_2100.trn | STCL\\svc\_sqlagent |
| 90442 | CalTrace | 2026-05-16 22:00:04 | 2026-05-16 22:00:06 | L | 0 | 0 | 150260943 | 43706677 | 4844295954182500001 | 4844297746690800001 |   | 4837617123665600001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_2200.trn | STCL\\svc\_sqlagent |
| 90443 | CalTrace | 2026-05-16 22:02:03 | 2026-05-16 22:39:11 | D | 0 | 0 | 311990893845 | 104889451830 | 4844297746621700001 | 4844297746716700001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Full\\CalTrace\_20260516.bak | STCL\\svc\_sqlagent |
| 90444 | CertStore | 2026-05-16 22:40:10 | 2026-05-16 22:44:55 | D | 0 | 0 | 40007437350 | 14066734796 | 721136399995000001 | 721136400090000001 |   | 721136400000000001 | SIMPLE | E:\\SQLBackup\\Full\\CertStore\_20260516.bak | STCL\\svc\_sqlagent |
| 90445 | CalTrace | 2026-05-16 23:00:05 | 2026-05-16 23:00:08 | L | 0 | 0 | 197303213 | 56280060 | 4844297746690800001 | 4844300054662800001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260516\_2300.trn | STCL\\svc\_sqlagent |
| 90446 | CalTrace | 2026-05-17 00:00:08 | 2026-05-17 00:00:09 | L | 0 | 0 | 172084423 | 52040365 | 4844300054662800001 | 4844302188579800001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0000.trn | STCL\\svc\_sqlagent |
| 90447 | CalTrace | 2026-05-17 00:10:05 | 2026-05-17 00:10:06 | L | 0 | 0 | 13946728 | 4101978 | 4844302188579800001 | 4844302357161100001 |   | 4844297746626700001 | FULL | {AEB3375E-D0EF-ADB0-3B75-C9B023444E8F}1 | STCL\\svc\_arcvault |
| 90448 | CalTrace | 2026-05-17 01:00:04 | 2026-05-17 01:00:05 | L | 0 | 0 | 84096069 | 27134526 | 4844302357161100001 | 4844303470310200001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0100.trn | STCL\\svc\_sqlagent |
| 90449 | CalTrace | 2026-05-17 01:03:11 | 2026-05-17 01:03:19 | D | 1 | 1 | 312000000000 |   | 4844303470300200001 | 4844303470315200001 |   | 4844297746626700001 | FULL | {00421109-DF95-3C7B-EC3F-8E3F19F0D474}3 | STCL\\svc\_arcvault |
| 90450 | CertStore | 2026-05-17 01:03:11 | 2026-05-17 01:03:19 | D | 1 | 1 | 40000000000 |   | 4844303470300200001 | 4844303470315200001 |   | 4844297746626700001 | SIMPLE | {30A87238-742A-C155-627B-571CAE89AFAB}3 | STCL\\svc\_arcvault |
| 90451 | CalTrace | 2026-05-17 02:00:09 | 2026-05-17 02:00:12 | L | 0 | 0 | 108425790 | 30265858 | 4844303470310200001 | 4844304711805000001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0200.trn | STCL\\svc\_sqlagent |
| 90452 | CalTrace | 2026-05-17 03:00:09 | 2026-05-17 03:04:06 | L | 0 | 0 | 88650840757 | 26074428808 | 4844304711805000001 | 4845373763707900001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0300.trn | STCL\\svc\_sqlagent |
| 90453 | CalTrace | 2026-05-17 04:00:02 | 2026-05-17 04:05:16 | L | 0 | 0 | 118332073129 | 34800932860 | 4845373763707900001 | 4846800602392500001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0400.trn | STCL\\svc\_sqlagent |
| 90454 | CalTrace | 2026-05-17 04:10:05 | 2026-05-17 04:10:47 | L | 0 | 0 | 14800433034 | 4350158519 | 4846800602392500001 | 4846978959412600001 |   | 4844297746626700001 | FULL | {967BCEFE-EE9B-4094-AB18-8F255D7C453E}1 | STCL\\svc\_arcvault |
| 90455 | CalTrace | 2026-05-17 05:00:08 | 2026-05-17 05:03:38 | L | 0 | 0 | 78788276517 | 23171066188 | 4846978959412600001 | 4847928973773800001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0500.trn | STCL\\svc\_sqlagent |
| 90456 | CalTrace | 2026-05-17 06:00:06 | 2026-05-17 06:00:07 | L | 0 | 0 | 65277793 | 21425109 | 4847928973773800001 | 4847929852525100001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0600.trn | STCL\\svc\_sqlagent |
| 90457 | CalTrace | 2026-05-17 07:00:08 | 2026-05-17 07:00:11 | L | 0 | 0 | 100629905 | 28051837 | 4847929852525100001 | 4847931003468900001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0700.trn | STCL\\svc\_sqlagent |
| 90458 | CalTrace | 2026-05-17 08:00:03 | 2026-05-17 08:00:04 | L | 0 | 0 | 102726775 | 32705500 | 4847931003468900001 | 4847932345267000001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0800.trn | STCL\\svc\_sqlagent |
| 90459 | CalTrace | 2026-05-17 08:10:04 | 2026-05-17 08:10:07 | L | 0 | 0 | 12388818 | 3643770 | 4847932345267000001 | 4847932495406800001 |   | 4844297746626700001 | FULL | {666F78F7-2018-ACC3-6BD5-3116559F6718}1 | STCL\\svc\_arcvault |
| 90460 | CalTrace | 2026-05-17 09:00:04 | 2026-05-17 09:00:06 | L | 0 | 0 | 99218638 | 27770499 | 4847932495406800001 | 4847933634287400001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_0900.trn | STCL\\svc\_sqlagent |
| 90461 | CalTrace | 2026-05-17 10:00:04 | 2026-05-17 10:00:05 | L | 0 | 0 | 114105726 | 30737475 | 4847933634287400001 | 4847934895035100001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1000.trn | STCL\\svc\_sqlagent |
| 90462 | CalTrace | 2026-05-17 11:00:03 | 2026-05-17 11:00:04 | L | 0 | 0 | 77558078 | 24900560 | 4847934895035100001 | 4847935916567900001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1100.trn | STCL\\svc\_sqlagent |
| 90463 | CalTrace | 2026-05-17 12:00:07 | 2026-05-17 12:00:09 | L | 0 | 0 | 121764286 | 34077132 | 4847935916567900001 | 4847937314274900001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1200.trn | STCL\\svc\_sqlagent |
| 90464 | CalTrace | 2026-05-17 12:10:02 | 2026-05-17 12:10:05 | L | 0 | 0 | 18409535 | 5414569 | 4847937314274900001 | 4847937536770500001 |   | 4844297746626700001 | FULL | {7B25A9C6-5666-A1B8-FBE9-01D5495659D2}1 | STCL\\svc\_arcvault |
| 90465 | CalTrace | 2026-05-17 13:00:04 | 2026-05-17 13:00:05 | L | 0 | 0 | 99257517 | 27172664 | 4847937536770500001 | 4847938651725700001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1300.trn | STCL\\svc\_sqlagent |
| 90466 | CalTrace | 2026-05-17 14:00:09 | 2026-05-17 14:00:12 | L | 0 | 0 | 98343188 | 30468415 | 4847938651725700001 | 4847939901324800001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1400.trn | STCL\\svc\_sqlagent |
| 90467 | CalTrace | 2026-05-17 15:00:06 | 2026-05-17 15:00:07 | L | 0 | 0 | 100610451 | 30546926 | 4847939901324800001 | 4847941154578800001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1500.trn | STCL\\svc\_sqlagent |
| 90468 | CalTrace | 2026-05-17 16:00:04 | 2026-05-17 16:00:07 | L | 0 | 0 | 129779449 | 36284229 | 4847941154578800001 | 4847942642727900001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1600.trn | STCL\\svc\_sqlagent |
| 90469 | CalTrace | 2026-05-17 16:10:08 | 2026-05-17 16:10:11 | L | 0 | 0 | 17289820 | 5085241 | 4847942642727900001 | 4847942852009000001 |   | 4844297746626700001 | FULL | {72674721-BB4A-953F-3D89-861672622365}1 | STCL\\svc\_arcvault |
| 90470 | CalTrace | 2026-05-17 17:00:03 | 2026-05-17 17:00:06 | L | 0 | 0 | 78423014 | 25660225 | 4847942852009000001 | 4847943904415400001 |   | 4844297746626700001 | FULL | E:\\SQLBackup\\Log\\CalTrace\_20260517\_1700.trn | STCL\\svc\_sqlagent |

… (995 more rows in the original file)

## STCL\_systems\_inventory.xlsx

[Open the file](inputs/STCL_systems_inventory.xlsx) · Excel workbook, 10 KB

**Sheet: Servers**

| STCL systems - servers and storage (J. Fox, updated 12 June 2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| Name | Role | Type / OS | Used (GB) | In AV job | Notes |
| HV01 | Hyper-V host | Physical, Server 2022 | - | no | Runs DC01, SQL01, APP01, LIC01 |
| HV02 | Hyper-V host | Physical, Server 2022 | - | no | Runs DC02, FS01, FIN01, WSUS01 |
| DC01 | Domain controller, DNS, DHCP | VM, Server 2022 | 78 | AV-VM-CORE | Holds FSMO roles |
| DC02 | Domain controller, DNS | VM, Server 2022 | 74 | AV-VM-CORE |   |
| APP01 | CalTrace application and customer certificate portal | VM, Server 2022 | 226 | AV-VM-CORE | Portal is public facing |
| FIN01 | QuickBooks Enterprise, payroll | VM, Server 2019 | 112 | AV-VM-CORE | Doris Bell. Month-end close 29 June - 1 July, no restarts |
| SQL01 | SQL Server 2019 Standard (CalTrace, CertStore) | VM, Server 2022 | 741 | AV-SQL01-IMG, AV-SQL01-LOG | See Databases tab. E: is a local data disk on this VM |
| FS01 | File server: Certs, Dept, QMS, Home | VM, Server 2022 | 3140 | AV-FS01 |   |
| LIC01 | Software licence and dongle server, label templates, CalTrace interface service | VM, Server 2022 | 61 |   | Built 3 March 2026. Bench software will not start without it |
| WSUS01 | Windows updates | VM, Server 2019 | 418 | no | Microsoft content only |
| NAS01 | Dimensional and electrical lab raw data | NAS appliance, 2 volumes | 11737 | AV-NAS | Job source: \\\\NAS01\\RawData and \\\\NAS01\\Customer\_Furnished |
| NVR01 | Door and lobby cameras | Appliance | 5900 | no | Overwrites itself every 30 days |
| BKP01 | New backup server | Physical, Server 2022 | 0 | no | Racked 11 June, see kit workbook |
| Sizes everywhere in these files are decimal: 1 GB = 1,000,000,000 bytes, 1 TB = 1,000 GB. Folder detail is in the share tree report. |   |   |   |   |   |

**Sheet: Databases**

| SQL01 databases and Agent jobs |   |   |   |   |
|---|---|---|---|---|
| Database | Data (GB) | Full backup, compressed (GB) | Recovery model | What is in it |
| CalTrace | 312 | 104 | FULL | Work orders, instruments, as-found / as-left readings, uncertainty budgets, pointer and checksum for every raw file on NAS01 |
| CertStore | 40 | 14 | SIMPLE | Certificate numbers, signatures, issue and revision status, pointer to each PDF on FS01\\Certs |
| master, msdb, model | 0.4 | 0.1 | SIMPLE | System |
| SQL Agent job | Schedule | What it does | Output | Last runs |
| CT\_Maint\_Full | Sat 22:00 | Full, both databases | E:\\SQLBackup\\Full, keep 2 | 13 Jun OK |
| CT\_Maint\_Diff | Sun-Fri 21:00 | Differential, both databases | E:\\SQLBackup\\Diff, keep 8 days | 15 Jun OK |
| CT\_Log | Hourly on the hour | Log backup, every database in FULL | E:\\SQLBackup\\Log, keep 48 hours | 16 Jun 07:00 OK |
| CT\_IndexRebuild | Sun 02:00 | Rebuilds all CalTrace indexes | about 2 h 50 min | 14 Jun OK, 7 Jun OK, 31 May OK, 24 May FAILED TO START (host patching), 17 May OK |
| CT\_CheckDB | Sun 12:00 | DBCC CHECKDB, both databases | about 1 h 40 min | 14 Jun OK, no errors |

**Sheet: Bench PCs**

| Bench controllers |   |   |   |   |
|---|---|---|---|---|
| Name | Station | OS | Where results are written | Notes |
| BENCH-01 | DIM - interferometer 1 | Windows 11 | NAS01 direct |   |
| BENCH-02 | DIM - interferometer 2 | Windows 11 | NAS01 direct |   |
| BENCH-03 | DIM - CMM | Windows 7 Embedded | C:\\GageData, operator copies to NAS01 on Fridays | Controller is locked by the CMM maker. SMB works. About 0.3 GB a day |
| BENCH-04 | DIM - surface / roundness | Windows 10 | NAS01 direct |   |
| BENCH-05 | ELEC - multifunction calibrator | Windows 11 | NAS01 direct |   |
| BENCH-06 | ELEC - RF | Windows 11 | NAS01 direct |   |
| BENCH-07 | PRESS - deadweight | Windows 7 Embedded | C:\\GageData, operator copies to NAS01 on Fridays | SMB works. Under 0.1 GB a day |
| BENCH-08 | TEMP - dry well / bath | Windows 11 | NAS01 direct |   |

**Sheet: Network and cloud**

| Other |   |   |
|---|---|---|
| Item | Detail | Backed up now |
| Microsoft 365 Business Premium | 36 mailboxes, 34 OneDrive, 2 SharePoint sites. 590 GB | No |
| Core switch, 2 access switches, firewall, 4 APs | Configs exported by hand | Last export 19 Nov 2024, on Justin's laptop |
| Internet | Cable, 600 down / 35 up. Traffic rules on the firewall hold backup traffic to 20 Mbps up from 19:00 to 06:00 and all day Sunday, 5 Mbps up at all other times. The rest is for phones and the portal | - |
| LAN | 1 Gb to every server and to NAS01; BKP01 has 10 Gb to the core switch | - |

## arcvault\_job\_history\_2026-04-20\_to\_2026-06-16.csv

[Open the file](inputs/arcvault_job_history_2026-04-20_to_2026-06-16.csv) · CSV table, 57 KB

| run\_id | job | run\_type | start | end | status | source\_read\_gb | stored\_gb | objects\_processed | oldest\_restore\_point | message |
|---|---|---|---|---|---|---|---|---|---|---|
| 118204 | AV-SQL01-LOG | Log | 2026-04-20 00:10 | 2026-04-20 00:10 | Success | 0.09 | 0.03 | 1 | 2026-03-16 |   |
| 118207 | AV-SQL01-LOG | Log | 2026-04-20 04:10 | 2026-04-20 04:10 | Success | 0.07 | 0.02 | 1 | 2026-03-16 |   |
| 118210 | AV-SQL01-LOG | Log | 2026-04-20 08:10 | 2026-04-20 08:10 | Success | 0.5 | 0.15 | 1 | 2026-03-16 |   |
| 118213 | AV-SQL01-LOG | Log | 2026-04-20 12:10 | 2026-04-20 12:10 | Success | 0.59 | 0.17 | 1 | 2026-03-16 |   |
| 118216 | AV-SQL01-LOG | Log | 2026-04-20 16:10 | 2026-04-20 16:10 | Success | 0.64 | 0.19 | 1 | 2026-03-16 |   |
| 118219 | AV-SQL01-LOG | Log | 2026-04-20 20:10 | 2026-04-20 20:10 | Success | 0.07 | 0.02 | 1 | 2026-03-16 |   |
| 118222 | AV-VM-CORE | Incremental | 2026-04-20 21:00 | 2026-04-20 21:08 | Success | 17.1 | 9.0 | 4 | 2026-03-16 |   |
| 118225 | AV-FS01 | Incremental | 2026-04-20 22:30 | 2026-04-20 23:01 | Success | 16.3 | 13.4 | 6328 | 2026-03-16 |   |
| 118228 | AV-SQL01-LOG | Log | 2026-04-21 00:10 | 2026-04-21 00:10 | Success | 0.06 | 0.02 | 1 | 2026-03-17 |   |
| 118231 | AV-SQL01-IMG | Incremental | 2026-04-21 01:00 | 2026-04-21 01:12 | Success | 33.4 | 20.9 | 1 | 2026-03-16 |   |
| 118234 | AV-SQL01-LOG | Log | 2026-04-21 04:10 | 2026-04-21 04:10 | Success | 0.07 | 0.02 | 1 | 2026-03-17 |   |
| 118237 | AV-NAS | Incremental | 2026-04-21 04:15 | 2026-04-21 04:59 | Success | 13.6 | 13.2 | 2841 | 2026-03-16 |   |
| 118240 | AV-CLOUD-REPL | Replica | 2026-04-21 05:30 | 2026-04-21 08:17 | Success |   | 51.3 |   | 2026-03-16 |   |
| 118243 | AV-SQL01-LOG | Log | 2026-04-21 08:10 | 2026-04-21 08:10 | Success | 0.54 | 0.16 | 1 | 2026-03-17 |   |
| 118246 | AV-SQL01-LOG | Log | 2026-04-21 12:10 | 2026-04-21 12:10 | Success | 0.65 | 0.19 | 1 | 2026-03-17 |   |
| 118249 | AV-SQL01-LOG | Log | 2026-04-21 16:10 | 2026-04-21 16:10 | Success | 0.49 | 0.14 | 1 | 2026-03-17 |   |
| 118252 | AV-SQL01-LOG | Log | 2026-04-21 20:10 | 2026-04-21 20:10 | Success | 0.07 | 0.02 | 1 | 2026-03-17 |   |
| 118255 | AV-VM-CORE | Incremental | 2026-04-21 21:00 | 2026-04-21 21:13 | Success | 18.4 | 9.7 | 4 | 2026-03-17 |   |
| 118258 | AV-FS01 | Incremental | 2026-04-21 22:30 | 2026-04-21 22:55 | Success | 18.1 | 14.8 | 9006 | 2026-03-17 |   |
| 118261 | AV-SQL01-LOG | Log | 2026-04-22 00:10 | 2026-04-22 00:10 | Success | 0.06 | 0.02 | 1 | 2026-03-18 |   |
| 118264 | AV-SQL01-IMG | Incremental | 2026-04-22 01:00 | 2026-04-22 01:13 | Success | 35.2 | 22.0 | 1 | 2026-03-17 |   |
| 118267 | AV-SQL01-LOG | Log | 2026-04-22 04:10 | 2026-04-22 04:10 | Success | 0.08 | 0.02 | 1 | 2026-03-18 |   |
| 118270 | AV-NAS | Incremental | 2026-04-22 04:15 | 2026-04-22 05:01 | Success | 14.9 | 14.5 | 1877 | 2026-03-17 |   |
| 118273 | AV-CLOUD-REPL | Replica | 2026-04-22 05:30 | 2026-04-22 07:07 | Success |   | 38.4 |   | 2026-03-17 |   |
| 118276 | AV-SQL01-LOG | Log | 2026-04-22 08:10 | 2026-04-22 08:10 | Success | 0.55 | 0.16 | 1 | 2026-03-18 |   |
| 118279 | AV-SQL01-LOG | Log | 2026-04-22 12:10 | 2026-04-22 12:10 | Success | 0.58 | 0.17 | 1 | 2026-03-18 |   |
| 118282 | AV-SQL01-LOG | Log | 2026-04-22 16:10 | 2026-04-22 16:10 | Success | 0.61 | 0.18 | 1 | 2026-03-18 |   |
| 118285 | AV-SQL01-LOG | Log | 2026-04-22 20:10 | 2026-04-22 20:10 | Success | 0.09 | 0.03 | 1 | 2026-03-18 |   |
| 118288 | AV-VM-CORE | Incremental | 2026-04-22 21:00 | 2026-04-22 21:09 | Success | 14.4 | 7.6 | 4 | 2026-03-18 |   |
| 118291 | AV-FS01 | Incremental | 2026-04-22 22:30 | 2026-04-22 23:01 | Success | 19.5 | 16.0 | 8155 | 2026-03-18 |   |
| 118294 | AV-SQL01-LOG | Log | 2026-04-23 00:10 | 2026-04-23 00:10 | Success | 0.07 | 0.02 | 1 | 2026-03-19 |   |
| 118297 | AV-SQL01-IMG | Incremental | 2026-04-23 01:00 | 2026-04-23 01:13 | Success | 35.2 | 22.0 | 1 | 2026-03-18 |   |
| 118300 | AV-SQL01-LOG | Log | 2026-04-23 04:10 | 2026-04-23 04:10 | Success | 0.07 | 0.02 | 1 | 2026-03-19 |   |
| 118303 | AV-NAS | Incremental | 2026-04-23 04:15 | 2026-04-23 04:53 | Success | 12.8 | 12.4 | 2381 | 2026-03-18 |   |
| 118306 | AV-CLOUD-REPL | Replica | 2026-04-23 05:30 | 2026-04-23 08:41 | Success |   | 33.6 |   | 2026-03-18 |   |
| 118309 | AV-SQL01-LOG | Log | 2026-04-23 08:10 | 2026-04-23 08:10 | Success | 0.61 | 0.18 | 1 | 2026-03-19 |   |
| 118312 | AV-SQL01-LOG | Log | 2026-04-23 12:10 | 2026-04-23 12:10 | Success | 0.54 | 0.16 | 1 | 2026-03-19 |   |
| 118315 | AV-SQL01-LOG | Log | 2026-04-23 16:10 | 2026-04-23 16:10 | Success | 0.63 | 0.19 | 1 | 2026-03-19 |   |
| 118318 | AV-SQL01-LOG | Log | 2026-04-23 20:10 | 2026-04-23 20:10 | Success | 0.09 | 0.03 | 1 | 2026-03-19 |   |
| 118321 | AV-VM-CORE | Incremental | 2026-04-23 21:00 | 2026-04-23 21:12 | Success | 18.4 | 9.7 | 4 | 2026-03-19 |   |
| 118324 | AV-FS01 | Incremental | 2026-04-23 22:30 | 2026-04-23 22:54 | Success | 18.9 | 15.5 | 3962 | 2026-03-19 |   |
| 118327 | AV-SQL01-LOG | Log | 2026-04-24 00:10 | 2026-04-24 00:10 | Success | 0.09 | 0.03 | 1 | 2026-03-20 |   |
| 118330 | AV-SQL01-IMG | Incremental | 2026-04-24 01:00 | 2026-04-24 01:13 | Success | 34.7 | 21.7 | 1 | 2026-03-19 |   |
| 118333 | AV-SQL01-LOG | Log | 2026-04-24 04:10 | 2026-04-24 04:10 | Success | 0.08 | 0.02 | 1 | 2026-03-20 |   |
| 118336 | AV-NAS | Incremental | 2026-04-24 04:15 | 2026-04-24 04:55 | Success | 14.7 | 14.3 | 2437 | 2026-03-19 |   |
| 118339 | AV-CLOUD-REPL | Replica | 2026-04-24 05:30 | 2026-04-24 07:50 | Success |   | 44.7 |   | 2026-03-19 |   |
| 118342 | AV-SQL01-LOG | Log | 2026-04-24 08:10 | 2026-04-24 08:10 | Success | 0.6 | 0.18 | 1 | 2026-03-20 |   |
| 118345 | AV-SQL01-LOG | Log | 2026-04-24 12:10 | 2026-04-24 12:10 | Success | 0.59 | 0.17 | 1 | 2026-03-20 |   |
| 118348 | AV-SQL01-LOG | Log | 2026-04-24 16:10 | 2026-04-24 16:10 | Success | 0.55 | 0.16 | 1 | 2026-03-20 |   |
| 118351 | AV-SQL01-LOG | Log | 2026-04-24 20:10 | 2026-04-24 20:10 | Success | 0.08 | 0.02 | 1 | 2026-03-20 |   |
| 118354 | AV-VM-CORE | Incremental | 2026-04-24 21:00 | 2026-04-24 21:13 | Success | 16.7 | 8.8 | 4 | 2026-03-20 |   |
| 118357 | AV-FS01 | Incremental | 2026-04-24 22:30 | 2026-04-24 23:00 | Success | 15.7 | 12.9 | 3762 | 2026-03-20 |   |
| 118360 | AV-SQL01-LOG | Log | 2026-04-25 00:10 | 2026-04-25 00:10 | Success | 0.02 | 0.01 | 1 | 2026-03-21 |   |
| 118363 | AV-SQL01-IMG | Incremental | 2026-04-25 01:00 | 2026-04-25 01:13 | Success | 37.3 | 23.3 | 1 | 2026-03-20 |   |
| 118366 | AV-SQL01-LOG | Log | 2026-04-25 04:10 | 2026-04-25 04:10 | Success | 0.02 | 0.01 | 1 | 2026-03-21 |   |
| 118369 | AV-NAS | Incremental | 2026-04-25 04:15 | 2026-04-25 05:00 | Success | 12.5 | 12.1 | 2634 | 2026-03-20 |   |
| 118372 | AV-CLOUD-REPL | Replica | 2026-04-25 05:30 | 2026-04-25 08:12 | Success |   | 27.3 |   | 2026-03-20 |   |
| 118375 | AV-SQL01-LOG | Log | 2026-04-25 08:10 | 2026-04-25 08:10 | Success | 0.3 | 0.09 | 1 | 2026-03-21 |   |
| 118378 | AV-SQL01-LOG | Log | 2026-04-25 12:10 | 2026-04-25 12:10 | Success | 0.3 | 0.09 | 1 | 2026-03-21 |   |

… (568 more rows in the original file)

## share\_tree\_report\_2026-06-14.csv

[Open the file](inputs/share_tree_report_2026-06-14.csv) · CSV table, 10 KB

| share | folder | size\_gb | files | newest\_modified | modified\_last\_30d\_gb | owner |
|---|---|---|---|---|---|---|
| \\\\NAS01\\RawData | 2019\\Q1\\DIM | 111.9 | 27043 | 2019-03-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q1\\ELEC | 14.3 | 2607 | 2019-03-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q1\\PRESS | 11.0 | 2695 | 2019-03-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q1\\TEMP | 17.6 | 3086 | 2019-03-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q2\\DIM | 108.4 | 16714 | 2019-06-30 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q2\\ELEC | 12.4 | 2265 | 2019-06-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q2\\PRESS | 10.7 | 2776 | 2019-06-30 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q2\\TEMP | 16.8 | 4146 | 2019-06-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q3\\DIM | 107.8 | 24335 | 2019-09-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q3\\ELEC | 15.4 | 3486 | 2019-09-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q3\\PRESS | 13.5 | 2453 | 2019-09-30 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q3\\TEMP | 17.1 | 3016 | 2019-09-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q4\\DIM | 105.5 | 26992 | 2019-12-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q4\\ELEC | 11.7 | 2205 | 2019-12-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q4\\PRESS | 12.0 | 2320 | 2019-12-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2019\\Q4\\TEMP | 17.9 | 3281 | 2019-12-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q1\\DIM | 116.8 | 17781 | 2020-03-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q1\\ELEC | 13.1 | 2569 | 2020-03-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q1\\PRESS | 11.9 | 1872 | 2020-03-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q1\\TEMP | 20.2 | 4149 | 2020-03-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q2\\DIM | 129.7 | 32345 | 2020-06-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q2\\ELEC | 15.9 | 3111 | 2020-06-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q2\\PRESS | 14.1 | 2434 | 2020-06-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q2\\TEMP | 22.9 | 3792 | 2020-06-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q3\\DIM | 115.6 | 24658 | 2020-09-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q3\\ELEC | 14.8 | 3442 | 2020-09-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q3\\PRESS | 14.7 | 3436 | 2020-09-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q3\\TEMP | 22.1 | 3866 | 2020-09-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q4\\DIM | 122.9 | 29572 | 2020-12-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q4\\ELEC | 16.5 | 2689 | 2020-12-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q4\\PRESS | 14.5 | 3077 | 2020-12-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2020\\Q4\\TEMP | 22.3 | 4296 | 2020-12-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q1\\DIM | 147.6 | 22280 | 2021-03-30 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q1\\ELEC | 19.2 | 4345 | 2021-03-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q1\\PRESS | 15.9 | 3306 | 2021-03-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q1\\TEMP | 24.8 | 6195 | 2021-03-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q2\\DIM | 149.6 | 31850 | 2021-06-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q2\\ELEC | 19.7 | 4479 | 2021-06-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q2\\PRESS | 18.2 | 2831 | 2021-06-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q2\\TEMP | 28.8 | 6428 | 2021-06-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q3\\DIM | 144.7 | 36289 | 2021-09-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q3\\ELEC | 19.4 | 4062 | 2021-09-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q3\\PRESS | 18.8 | 4675 | 2021-09-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q3\\TEMP | 27.3 | 5543 | 2021-09-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q4\\DIM | 167.5 | 42648 | 2021-12-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q4\\ELEC | 22.5 | 5396 | 2021-12-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q4\\PRESS | 19.7 | 5038 | 2021-12-28 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2021\\Q4\\TEMP | 29.3 | 5043 | 2021-12-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q1\\DIM | 171.5 | 40935 | 2022-03-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q1\\ELEC | 23.8 | 5692 | 2022-03-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q1\\PRESS | 20.9 | 3910 | 2022-03-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q1\\TEMP | 28.0 | 5789 | 2022-03-29 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q2\\DIM | 188.0 | 36221 | 2022-06-26 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q2\\ELEC | 22.2 | 3806 | 2022-06-27 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q2\\PRESS | 20.0 | 3357 | 2022-06-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q2\\TEMP | 30.5 | 5032 | 2022-06-30 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q3\\DIM | 192.8 | 40753 | 2022-09-24 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q3\\ELEC | 26.5 | 6158 | 2022-09-25 | 0.0 | Woods |
| \\\\NAS01\\RawData | 2022\\Q3\\PRESS | 20.9 | 5123 | 2022-09-24 | 0.0 | Woods |

… (109 more rows in the original file)
