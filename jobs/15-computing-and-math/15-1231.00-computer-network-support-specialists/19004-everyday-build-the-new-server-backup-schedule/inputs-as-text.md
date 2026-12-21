# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Current\_Job\_Definitions\_2026-08-17.csv

[Open the file](inputs/Current_Job_Definitions_2026-08-17.csv) · CSV table, 1 KB

| Job | Enabled | Servers | Nightly\_Schedule | Full\_Schedule | Repository | Retention\_Days | Last\_Modified | Comment |
|---|---|---|---|---|---|---|---|---|
| CLB-ERP | Yes | RCW-ERPDB01;RCW-ERPAPP01;RCW-ERPAPP02 | Sun-Fri 23:00 | Sat 20:00 | RCW-REPO01 | 28 | 2022-04-02 |   |
| CLB-CORE | Yes | RCW-DC01;RCW-DC02;RCW-HRPAY01;RCW-EDI01;RCW-NMS01;RCW-VCTR01;RCW-VOIP01;RCW-LBL01 | Sun-Fri 22:00 | Sat 18:00 | RCW-REPO01 | 28 | 2024-11-04 | Added NMS01 |
| CLB-FILES | Yes | RCW-FS01;RCW-FS02;RCW-DOC01;RCW-FS03 | Sun-Fri 22:30 | Sat 12:00 | RCW-REPO01 | 21 | 2021-04-12 |   |
| CLB-CFG | Yes | RCW-CFG01 | Sun-Fri 23:30 | Sat 19:00 | RCW-REPO01 | 28 | 2023-06-26 |   |
| CLB-MISC | Yes | RCW-PRT01;RCW-RLY01;RCW-WSUS01;RCW-RDS01;RCW-RDS02 |   | Sun 08:00 | RCW-REPO01 | 14 | 2023-09-18 |   |
| P2-ALL | Yes | P2-DC01;P2-MESDB01;P2-FS01;P2-PRT01;P2-LEG01 | Sun-Fri 22:30 | Sat 08:00 | RCW-REPO01 | 21 | 2022-09-19 |   |
| P3-ALL | Yes | P3-DC01;P3-OVN01;P3-FS01;P3-PRT01 | Sun-Fri 23:00 | Sat 15:00 | RCW-REPO01 | 21 | 2022-02-07 |   |
| RS-ALL | Yes | RS-DC01;RS-WMS01 | Sun-Fri 23:30 | Sat 15:00 | RCW-REPO01 | 21 | 2023-04-24 |   |
| SQLLOG-ALL | Yes | RCW-ERPDB01;RCW-HRPAY01;RCW-CFG01;P2-MESDB01;P3-OVN01;RS-WMS01 | Every 4 hours, all days |   | RCW-REPO01 | 28 | 2023-06-26 | Transaction logs |
| TAPE-WEEKLY | Yes | All weekend fulls except CLB-MISC |   | Sun 20:00 | TAPE |   | 2023-11-13 | To tape library |
| FS03-MIGRATE | No | RCW-FS03 |   |   | RCW-REPO01 |   | 2026-06-05 | One-time copy before retirement |

## IT-014\_Server\_Backup\_Standard\_rev6.docx

[Open the file](inputs/IT-014_Server_Backup_Standard_rev6.docx) · Word document, 40 KB

| **Document** | **Revision** | **Effective** | **Prepared by** | **Approved by** |
|--------------|--------------|---------------|-----------------|-----------------|
| IT-014       | 6            | 1 July 2026   | James Petrov    | Kathryn Wilson  |

#### 1. Scope

This standard covers every server in service at Columbia, Plant 2, Plant 3 and the Russell Springs distribution center. Servers marked Exempt in the server inventory are not backed up by scheduled job: virtualization hosts and test systems are rebuilt, the camera recorder keeps its own 30 days, and the backup server exports its configuration to Plant 2 by a built-in task. Network device configurations are protected through RCW-NMS01, which collects them each night.

#### 2. Tiers

| **Tier** | **Systems**                                     | **Weekend** | **Weeknights**                                                                                    | **Kept on disk** | **To tape** |
|----------|-------------------------------------------------|-------------|---------------------------------------------------------------------------------------------------|------------------|-------------|
| 1        | Databases, ERP, domain controllers, order entry | Full        | Incremental. Databases also have transaction log backups at least every 60 minutes, day and night | 35 days          | Weekly      |
| 2        | File, imaging, reporting and supporting systems | Full        | Incremental                                                                                       | 28 days          | Weekly      |
| 3        | Systems that can be rebuilt                     | Full        | None                                                                                              | 14 days          | No          |

Weeknight runs are made Sunday night through Friday night. The weekend full takes the place of the Saturday night run. Transaction log backups apply to Tier 1 databases in the full recovery model.

#### 3. How jobs are built

- All servers in a job are at one site and in one tier.

- Each database server has a job of its own. So does any server with more than 2,000 GB used.

- A server's full and incremental runs belong to the same job. Servers in a job are processed one after another.

- Jobs are named site, tier, content: for example CLB-T2-IMAGING. Site codes are CLB, P2, P3 and RS. Transaction log jobs use LOG in place of the tier.

- All jobs are encrypted with the site key.

#### 4. Timing

- Jobs start on the quarter hour and must finish inside the site's window and clear of the reserved periods in the operating calendar.

- Not more than four streams run at once on the backup server. Each running job is one stream, and so is the copy to tape. Transaction log backups are small, do not count, and may run at any time.

- Plant 2, Plant 3 and Russell Springs each run one full or incremental job at a time, because the traffic allowance is for the whole site.

#### 5. Planning figures

- Size of a run: the largest completed run (Success or Warning) of that type for that server in the last four weeks. Use GB read for duration and GB written for space.

- New servers with no history: used GB for the full, used GB times the daily change for the incremental. Take written as 60 percent of read.

- Duration: GB read divided by the planning rate on the acceptance sheet, plus 15 percent. 1 GB is 1,000 MB.

#### 6. Disk space

A full and the incrementals that follow it are one chain. A chain is removed only when its last incremental has passed the retention period. Space is therefore planned at the weekly peak, when the new full has been written and the expired chain is still present:

| **Tier**    | **Fulls on disk at peak** | **Incrementals on disk at peak** |
|-------------|---------------------------|----------------------------------|
| 1 (35 days) | 7                         | 36                               |
| 2 (28 days) | 6                         | 30                               |
| 3 (14 days) | 4                         | None                             |

Allow a further 2.0 TB for all transaction logs. Planned use is to stay at or below 80 percent of usable capacity.

#### 7. Tape

- The Tier 1 and Tier 2 fulls are copied to tape each weekend, once the last of them has finished. The copy must finish by 08:00 Monday so that the tapes can be packed for the courier. It is planned at the tape drive rate, plus 15 percent. The copy reads only from the repository, so the site windows do not apply to it.

- A set is named for the Saturday on which its fulls start. The set of the first Saturday in a month is the monthly set. All others are weekly sets.

- Weekly sets are held offsite for four weeks from collection. Monthly sets are held offsite for twelve months from collection. Tapes come back on the first courier run on or after that date and are scratch when they arrive.

- Use the scratch tapes on hand with the oldest last-written date first. A full set is taken from one date where possible. Withdrawn tapes are not used.

#### 8. Revision history

| **Rev.** | **Date**         | **Change**                                                                                                                |
|----------|------------------|---------------------------------------------------------------------------------------------------------------------------|
| 4        | 12 February 2024 | Tape library moved to RCW-BKP01                                                                                           |
| 5        | 3 March 2025     | Tier 3 retention set at 14 days                                                                                           |
| 6        | 1 July 2026      | Tier 1 retention raised from 28 to 35 days. Log interval reduced from 4 hours to 60 minutes. Job construction rules added |

## Job\_History\_Full\_and\_Incremental\_2026-07-20\_to\_2026-08-16.csv

[Open the file](inputs/Job_History_Full_and_Incremental_2026-07-20_to_2026-08-16.csv) · CSV table, 69 KB

| Session | Job | Server | Type | Start | End | Read\_GB | Written\_GB | Result | Message |
|---|---|---|---|---|---|---|---|---|---|
| 48211 | CLB-CORE | RCW-DC01 | Incremental | 2026-07-20 22:00:00 | 2026-07-20 22:01:33 | 5.8 | 2.8 | Success |   |
| 48212 | CLB-CORE | RCW-DC02 | Incremental | 2026-07-20 22:01:33 | 2026-07-20 22:03:55 | 4.6 | 2.2 | Success |   |
| 48213 | CLB-CORE | RCW-HRPAY01 | Incremental | 2026-07-20 22:03:55 | 2026-07-20 22:08:13 | 22.3 | 9.3 | Success |   |
| 48214 | CLB-CORE | RCW-EDI01 | Incremental | 2026-07-20 22:08:13 | 2026-07-20 22:10:34 | 11.5 | 6.0 | Success |   |
| 48215 | CLB-CORE | RCW-NMS01 | Incremental | 2026-07-20 22:10:34 | 2026-07-20 22:14:58 | 17.2 | 8.6 | Success |   |
| 48216 | CLB-CORE | RCW-VCTR01 | Incremental | 2026-07-20 22:14:58 | 2026-07-20 22:18:22 | 12.5 | 6.3 | Success |   |
| 48217 | CLB-CORE | RCW-VOIP01 | Incremental | 2026-07-20 22:18:22 | 2026-07-20 22:21:10 | 7.1 | 3.9 | Success |   |
| 48218 | CLB-CORE | RCW-LBL01 | Incremental | 2026-07-20 22:21:10 | 2026-07-20 22:23:52 | 4.8 | 2.4 | Success |   |
| 48219 | CLB-FILES | RCW-FS01 | Incremental | 2026-07-20 22:30:00 | 2026-07-20 23:17:36 | 331.1 | 201.2 | Success |   |
| 48223 | P2-ALL | P2-DC01 | Incremental | 2026-07-20 22:30:00 | 2026-07-20 22:34:05 | 4.5 | 2.1 | Success |   |
| 48224 | P2-ALL | P2-MESDB01 | Incremental | 2026-07-20 22:34:05 | 2026-07-20 22:52:09 | 40.8 | 17.3 | Success |   |
| 48225 | P2-ALL | P2-FS01 | Incremental | 2026-07-20 22:52:09 | 2026-07-20 23:18:53 | 57.6 | 33.3 | Success |   |
| 48227 | CLB-ERP | RCW-ERPDB01 | Incremental | 2026-07-20 23:00:00 | 2026-07-20 23:55:40 | 403.8 | 152.5 | Success |   |
| 48230 | P3-ALL | P3-DC01 | Incremental | 2026-07-20 23:00:00 | 2026-07-20 23:04:25 | 3.4 | 1.6 | Success |   |
| 48231 | P3-ALL | P3-OVN01 | Incremental | 2026-07-20 23:04:25 | 2026-07-20 23:20:33 | 13.9 | 5.6 | Success |   |
| 48220 | CLB-FILES | RCW-FS02 | Incremental | 2026-07-20 23:17:36 | 2026-07-20 23:40:34 | 125.6 | 85.1 | Success |   |
| 48226 | P2-ALL | P2-LEG01 | Incremental | 2026-07-20 23:18:53 | 2026-07-20 23:24:53 | 0 | 0 | Failed | Host not reachable after 3 attempts |
| 48232 | P3-ALL | P3-FS01 | Incremental | 2026-07-20 23:20:33 | 2026-07-20 23:44:14 | 19.6 | 11.2 | Success |   |
| 48233 | CLB-CFG | RCW-CFG01 | Incremental | 2026-07-20 23:30:00 | 2026-07-20 23:41:49 | 85.0 | 35.2 | Success |   |
| 48234 | RS-ALL | RS-DC01 | Incremental | 2026-07-20 23:30:00 | 2026-07-20 23:37:51 | 3.7 | 1.8 | Success |   |
| 48235 | RS-ALL | RS-WMS01 | Incremental | 2026-07-20 23:37:51 | 2026-07-21 00:09:50 | 18.1 | 7.6 | Success |   |
| 48221 | CLB-FILES | RCW-DOC01 | Incremental | 2026-07-20 23:40:34 | 2026-07-20 23:50:27 | 58.0 | 53.4 | Success |   |
| 48222 | CLB-FILES | RCW-FS03 | Incremental | 2026-07-20 23:50:27 | 2026-07-20 23:56:27 | 0 | 0 | Failed | Host not reachable after 3 attempts |
| 48228 | CLB-ERP | RCW-ERPAPP01 | Incremental | 2026-07-20 23:55:40 | 2026-07-20 23:59:08 | 13.2 | 6.6 | Success |   |
| 48229 | CLB-ERP | RCW-ERPAPP02 | Incremental | 2026-07-20 23:59:08 | 2026-07-21 00:03:23 | 14.5 | 7.2 | Success |   |
| 48236 | CLB-CORE | RCW-DC01 | Incremental | 2026-07-21 22:00:00 | 2026-07-21 22:02:41 | 5.2 | 2.5 | Success |   |
| 48237 | CLB-CORE | RCW-DC02 | Incremental | 2026-07-21 22:02:41 | 2026-07-21 22:04:31 | 5.1 | 2.4 | Success |   |
| 48238 | CLB-CORE | RCW-HRPAY01 | Incremental | 2026-07-21 22:04:31 | 2026-07-21 22:09:38 | 22.5 | 9.2 | Success |   |
| 48239 | CLB-CORE | RCW-EDI01 | Incremental | 2026-07-21 22:09:38 | 2026-07-21 22:12:39 | 10.5 | 5.5 | Success |   |
| 48240 | CLB-CORE | RCW-NMS01 | Incremental | 2026-07-21 22:12:39 | 2026-07-21 22:17:05 | 19.9 | 10.0 | Success |   |
| 48241 | CLB-CORE | RCW-VCTR01 | Incremental | 2026-07-21 22:17:05 | 2026-07-21 22:19:47 | 11.1 | 5.6 | Success |   |
| 48242 | CLB-CORE | RCW-VOIP01 | Incremental | 2026-07-21 22:19:47 | 2026-07-21 22:21:55 | 7.0 | 3.8 | Success |   |
| 48243 | CLB-CORE | RCW-LBL01 | Incremental | 2026-07-21 22:21:55 | 2026-07-21 22:24:10 | 4.7 | 2.4 | Success |   |
| 48244 | CLB-FILES | RCW-FS01 | Incremental | 2026-07-21 22:30:00 | 2026-07-21 23:17:09 | 333.7 | 199.4 | Success |   |
| 48248 | P2-ALL | P2-DC01 | Incremental | 2026-07-21 22:30:00 | 2026-07-21 22:33:24 | 4.7 | 2.2 | Success |   |
| 48249 | P2-ALL | P2-MESDB01 | Incremental | 2026-07-21 22:33:24 | 2026-07-21 22:54:36 | 49.7 | 20.7 | Success |   |
| 48250 | P2-ALL | P2-FS01 | Incremental | 2026-07-21 22:54:36 | 2026-07-21 23:17:47 | 52.3 | 30.3 | Success |   |
| 48252 | CLB-ERP | RCW-ERPDB01 | Incremental | 2026-07-21 23:00:00 | 2026-07-21 23:49:09 | 355.8 | 135.1 | Success |   |
| 48255 | P3-ALL | P3-DC01 | Incremental | 2026-07-21 23:00:00 | 2026-07-21 23:05:23 | 3.9 | 1.9 | Success |   |
| 48256 | P3-ALL | P3-OVN01 | Incremental | 2026-07-21 23:05:23 | 2026-07-21 23:23:47 | 16.1 | 6.4 | Success |   |
| 48245 | CLB-FILES | RCW-FS02 | Incremental | 2026-07-21 23:17:09 | 2026-07-21 23:40:03 | 140.5 | 94.8 | Success |   |
| 48251 | P2-ALL | P2-LEG01 | Incremental | 2026-07-21 23:17:47 | 2026-07-21 23:23:47 | 0 | 0 | Failed | Host not reachable after 3 attempts |
| 48257 | P3-ALL | P3-FS01 | Incremental | 2026-07-21 23:23:47 | 2026-07-21 23:46:12 | 20.3 | 11.7 | Success |   |
| 48258 | CLB-CFG | RCW-CFG01 | Incremental | 2026-07-21 23:30:00 | 2026-07-21 23:43:17 | 91.6 | 38.7 | Success |   |
| 48259 | RS-ALL | RS-DC01 | Incremental | 2026-07-21 23:30:00 | 2026-07-21 23:38:23 | 4.3 | 2.0 | Success |   |
| 48260 | RS-ALL | RS-WMS01 | Incremental | 2026-07-21 23:38:23 | 2026-07-22 00:11:18 | 19.2 | 8.0 | Success |   |
| 48246 | CLB-FILES | RCW-DOC01 | Incremental | 2026-07-21 23:40:03 | 2026-07-21 23:49:28 | 66.0 | 60.1 | Success |   |
| 48253 | CLB-ERP | RCW-ERPAPP01 | Incremental | 2026-07-21 23:49:09 | 2026-07-21 23:52:08 | 13.0 | 6.4 | Success |   |
| 48247 | CLB-FILES | RCW-FS03 | Incremental | 2026-07-21 23:49:28 | 2026-07-21 23:55:28 | 0 | 0 | Failed | Host not reachable after 3 attempts |
| 48254 | CLB-ERP | RCW-ERPAPP02 | Incremental | 2026-07-21 23:52:08 | 2026-07-21 23:55:41 | 17.0 | 8.6 | Success |   |
| 48261 | CLB-CORE | RCW-DC01 | Incremental | 2026-07-22 22:00:00 | 2026-07-22 22:02:12 | 5.5 | 2.6 | Success |   |
| 48262 | CLB-CORE | RCW-DC02 | Incremental | 2026-07-22 22:02:12 | 2026-07-22 22:03:53 | 4.7 | 2.2 | Success |   |
| 48263 | CLB-CORE | RCW-HRPAY01 | Incremental | 2026-07-22 22:03:53 | 2026-07-22 22:09:03 | 23.7 | 9.6 | Success |   |
| 48264 | CLB-CORE | RCW-EDI01 | Incremental | 2026-07-22 22:09:03 | 2026-07-22 22:11:44 | 11.1 | 5.8 | Success |   |
| 48265 | CLB-CORE | RCW-NMS01 | Incremental | 2026-07-22 22:11:44 | 2026-07-22 22:16:23 | 18.7 | 9.4 | Success |   |
| 48266 | CLB-CORE | RCW-VCTR01 | Incremental | 2026-07-22 22:16:23 | 2026-07-22 22:19:49 | 10.1 | 5.0 | Success |   |
| 48267 | CLB-CORE | RCW-VOIP01 | Incremental | 2026-07-22 22:19:49 | 2026-07-22 22:22:02 | 6.8 | 3.8 | Success |   |
| 48268 | CLB-CORE | RCW-LBL01 | Incremental | 2026-07-22 22:22:02 | 2026-07-22 22:23:32 | 4.9 | 2.4 | Success |   |
| 48269 | CLB-FILES | RCW-FS01 | Incremental | 2026-07-22 22:30:00 | 2026-07-22 23:12:09 | 318.1 | 190.4 | Success |   |

… (671 more rows in the original file)

## Operating\_Calendar\_and\_Backup\_Windows.xlsx

[Open the file](inputs/Operating_Calendar_and_Backup_Windows.xlsx) · Excel workbook, 8 KB

**Sheet: Backup windows**

| Backup windows by site |   |   |   |   |
|---|---|---|---|---|
| Effective 29 August 2026. All times Central. A job must start and finish inside the window. |   |   |   |   |
| Site | Weeknight window (Sunday night to Friday night) | Weekend window | Basis | Agreed by |
| Columbia (offices, Plant 1, data room) | 21:00 to 05:00 | Saturday 16:00 to Sunday 20:00 | Plant 1 second shift closes out by 21:00; Saturday overtime ends 14:30 | K. Wilson |
| Plant 2, Greensburg | 01:00 to 04:30 (Monday to Saturday mornings) | Saturday 08:00 to Sunday 20:00 | Third shift begins Monday 31 August. The link is kept clear from 22:30 to 00:30 for cut files and labels | T. Graham |
| Plant 3, Burkesville | 21:30 to 04:30 | Saturday 12:00 to Sunday 20:00 | Furnaces run around the clock Monday to Saturday morning | C. Foster |
| Russell Springs distribution center | 23:30 to 04:30 | Saturday 14:00 to Sunday 20:00 | Evening truck loading ends 23:00 | S. Holmes |

**Sheet: Reserved periods**

| Reserved periods inside the windows |   |   |   |   |
|---|---|---|---|---|
| No full or incremental backup of the systems named may be running during these times. |   |   |   |   |
| Time | Days | Systems | Reason | Contact |
| 20:00 to 22:00 | Thursday | RCW-HRPAY01 | Payroll calculation and bank file | N. Crawford |
| 21:00 to 21:40 | Every day | RCW-NMS01 | Nightly collection of switch, router and firewall configurations. The server is to be backed up after the collection, not before | J. Jimenez |
| 22:00 to 22:30 | Every day | RCW-CFG01 | Dealer price file publication | S. Tesfaye |
| 00:30 to 03:00 | Monday to Saturday mornings | RCW-ERPDB01, RCW-ERPAPP01, RCW-ERPAPP02 | Material requirements planning (MRP). The night's RCW-ERPDB01 backup is to be finished before MRP starts | S. Tesfaye |
| 03:15 to 04:15 | Every day | RCW-BI01 | Warehouse load from ERP | S. Tesfaye |
| 05:00 to 08:00 | Sunday | All servers, backup server and tape library | Weekly maintenance and restarts | J. Petrov |

**Sheet: Courier and holidays**

| Offsite courier and holidays |   |   |   |
|---|---|---|---|
| Courier: Lake Cumberland Records Storage, Somerset. Account RCW-2207. Collects and returns tapes on Mondays at 10:00, Columbia receiving desk. |   |   |   |
| Date | Day | Company | Courier |
| 2026-09-07 | Monday | Closed, Labor Day | No run. Runs Tuesday 8 September at 10:00 |
| 2026-11-26 | Thursday | Closed, Thanksgiving | Not a courier day |
| 2026-11-27 | Friday | Closed | Not a courier day |
| 2026-12-24 | Thursday | Closed | Not a courier day |
| 2026-12-25 | Friday | Closed, Christmas | Not a courier day |

## RCW-REPO02\_Acceptance\_Sheet.pdf

[Open the file](inputs/RCW-REPO02_Acceptance_Sheet.pdf) · PDF, 3 KB

```
RCW-REPO02 acceptance sheet
Russell Creek Window & Door Company, Columbia data room. Tested 11 to 13 August 2026 by Joseph
Jimenez. Accepted 14 August 2026 by James Petrov. Purchase order 26-04417.
1. Equipment
Item
Detail
Disk repository
RCW-REPO02, 12 x 16 TB in RAID 6 plus one hot spare. 160 TB usable.
Empty at acceptance
Connection
2 x 10 GbE to core switch, backup VLAN 60
Backup server
RCW-BKP01, four streams at once
Tape library
One LTO-8 drive, eight slots. Cartridges 12 TB native. Drive compression is
off, since backup files are already compressed
Replaces
RCW-REPO01. Read only from 29 August 2026 and erased once its last
restore points expire
2. Planning rates
Rates were held with four streams running. They are the rate for each stream, in megabytes read from
the source per second.
Source
Test
Planning rate
Columbia servers, except RCW-FS02
4 streams, 2 hours
200 MB/s
RCW-FS02 (physical, 1 GbE)
1 stream, 1 hour
110 MB/s
Disk to tape
1 stream, 1 hour
300 MB/s
3. Backup traffic allowance from remote sites
Enforced on the backup server, for each site as a whole. The planning rate for a remote site is the full
allowance. Figures are in megabits per second (8 Mbps = 1 MB/s).
Site
Link to Columbia
Weeknight
allowance
Weekend allowance
Plant 2, Greensburg
1 Gbps fiber
200 Mbps
400 Mbps
Plant 3, Burkesville
250 Mbps fiber
100 Mbps
150 Mbps
Russell Springs distribution
center
200 Mbps fiber
50 Mbps
100 Mbps
4. Checks
Check
Result
Test restore, RCW-LBL01 full, 109 GB
Passed 13 August
One disk pulled under load, rebuild to spare
Passed 12 August
Encryption with site key
Passed 11 August
Alert mail to network support
Passed 11 August
```

## Server\_Inventory\_2026-08-17.xlsx

[Open the file](inputs/Server_Inventory_2026-08-17.xlsx) · Excel workbook, 9 KB

**Sheet: Servers**

| Server inventory |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Russell Creek Window &amp; Door Company, IT Department. As of 17 August 2026 |   |   |   |   |   |   |   |   |   |   |
| Server | Site | Role | Physical or VM | Backup tier (IT-014) | Used GB | Daily change %, new servers | Operating system | Status | In service date | Notes |
| RCW-ERPDB01 | Columbia | ERP database (SQL Server) | VM | 1 | 2850 |   | Windows Server 2022 | In service | 2022-03-14 | Full recovery model |
| RCW-ERPAPP01 | Columbia | ERP application server | VM | 1 | 312 |   | Windows Server 2022 | In service | 2022-03-14 |   |
| RCW-ERPAPP02 | Columbia | ERP application server, EDI and print queues | VM | 1 | 298 |   | Windows Server 2022 | In service | 2022-03-14 |   |
| RCW-HRPAY01 | Columbia | HR and payroll database (SQL Server) | VM | 1 | 264 |   | Windows Server 2019 | In service | 2020-11-02 | Full recovery model |
| RCW-CFG01 | Columbia | Dealer configurator and quote database (SQL Server) | VM | 1 | 884 |   | Windows Server 2022 | In service | 2023-06-19 | Dealer portal back end. Full recovery model |
| RCW-DC01 | Columbia | Domain controller, DNS, DHCP | VM | 1 | 121 |   | Windows Server 2022 | In service | 2022-01-10 | FSMO roles |
| RCW-DC02 | Columbia | Domain controller, DNS | VM | 1 | 117 |   | Windows Server 2022 | In service | 2022-01-10 |   |
| RCW-EDI01 | Columbia | EDI gateway | VM | 1 | 146 |   | Windows Server 2019 | In service | 2021-08-23 |   |
| RCW-FS01 | Columbia | Corporate file server | VM | 2 | 6020 |   | Windows Server 2019 | In service | 2020-02-17 | Home, department and shared drives |
| RCW-FS02 | Columbia | Engineering file server: CAD, CNC programs | Physical | 2 | 4080 |   | Windows Server 2019 | In service | 2019-09-09 | 1 GbE. Virtualization planned FY27 |
| RCW-DOC01 | Columbia | Document imaging: orders, AP, HR files | VM | 2 | 3310 |   | Windows Server 2019 | In service | 2021-04-05 | Scanned TIFF and PDF |
| RCW-BI01 | Columbia | Reporting warehouse (SQL Server) | VM | 2 | 1150 | 12 | Windows Server 2025 | In service | 2026-07-09 | Simple recovery model. Not yet in a backup job |
| RCW-NMS01 | Columbia | Network management; switch, router and firewall configuration archive | VM | 2 | 238 |   | Ubuntu 24.04 LTS | In service | 2024-10-21 | Collects from 71 devices nightly |
| RCW-VOIP01 | Columbia | Telephone system call control | VM | 2 | 162 |   | Vendor appliance | In service | 2021-12-06 |   |
| RCW-LBL01 | Columbia | Label and barcode print server | VM | 2 | 109 |   | Windows Server 2019 | In service | 2020-06-15 | NFRC and shipping labels |
| RCW-VCTR01 | Columbia | Virtualization manager | VM | 2 | 214 |   | Vendor appliance | In service | 2023-02-13 |   |
| RCW-PRT01 | Columbia | Office print server | VM | 3 | 94 |   | Windows Server 2019 | In service | 2020-06-15 |   |
| RCW-RLY01 | Columbia | SMTP relay (scan to email) | VM | 3 | 58 |   | Windows Server 2019 | In service | 2021-03-01 |   |
| RCW-WSUS01 | Columbia | Windows update server | VM | 3 | 776 |   | Windows Server 2022 | In service | 2023-09-11 |   |
| RCW-RDS01 | Columbia | Remote desktop host | VM | 3 | 241 |   | Windows Server 2022 | In service | 2023-01-23 |   |
| RCW-RDS02 | Columbia | Remote desktop host | VM | 3 | 236 |   | Windows Server 2022 | In service | 2023-01-23 |   |
| RCW-TST01 | Columbia | ERP test and training copy | VM | Exempt | 1510 |   | Windows Server 2022 | In service | 2022-03-14 | Refreshed from production quarterly |
| RCW-CAM01 | Columbia | Camera recorder | Physical | Exempt | 18400 |   | Vendor appliance | In service | 2022-07-18 | 30 days held on the recorder |
| RCW-BKP01 | Columbia | Backup server | Physical | Exempt | 410 |   | Windows Server 2022 | In service | 2023-11-06 | Attached to RCW-REPO02 and tape library |
| RCW-VH01 | Columbia | Virtualization host | Physical | Exempt | 90 |   | Hypervisor | In service | 2023-02-13 |   |
| RCW-VH02 | Columbia | Virtualization host | Physical | Exempt | 90 |   | Hypervisor | In service | 2023-02-13 |   |
| RCW-VH03 | Columbia | Virtualization host | Physical | Exempt | 90 |   | Hypervisor | In service | 2023-02-13 |   |
| RCW-FS03 | Columbia | Former marketing file server | VM | 2 |   |   | Windows Server 2012 R2 | Retired 2026-06-12 | 2014-05-05 | Data moved to RCW-FS01 |
| P2-DC01 | Plant 2 | Domain controller, DNS, DHCP | VM | 1 | 104 |   | Windows Server 2022 | In service | 2022-01-24 |   |
| P2-MESDB01 | Plant 2 | Shop floor tracking database (SQL Server) | VM | 1 | 418 |   | Windows Server 2022 | In service | 2022-09-12 | Full recovery model |
| P2-FS01 | Plant 2 | Plant file server | VM | 2 | 1245 |   | Windows Server 2019 | In service | 2020-03-09 |   |
| P2-CUT01 | Plant 2 | Cut optimization and saw file server | VM | 2 | 190 | 8 | Windows Server 2025 | In service | 2026-07-13 | Replaced P2-LEG01. Not yet in a backup job |
| P2-PRT01 | Plant 2 | Print server | VM | 3 | 71 |   | Windows Server 2019 | In service | 2020-06-15 |   |
| P2-LEG01 | Plant 2 | Former cut optimization server | Physical | 2 |   |   | Windows Server 2012 R2 | Retired 2026-07-17 | 2013-08-19 | Replaced by P2-CUT01 |
| P3-DC01 | Plant 3 | Domain controller, DNS, DHCP | VM | 1 | 98 |   | Windows Server 2022 | In service | 2022-01-31 |   |
| P3-OVN01 | Plant 3 | Tempering furnace historian (SQL Server) | VM | 1 | 131 |   | Windows Server 2019 | In service | 2021-05-17 | Full recovery model |
| P3-FS01 | Plant 3 | Plant file server | VM | 2 | 362 |   | Windows Server 2019 | In service | 2020-03-16 |   |
| P3-PRT01 | Plant 3 | Print server | VM | 3 | 42 |   | Windows Server 2019 | In service | 2020-06-15 |   |
| RS-DC01 | Russell Springs DC | Domain controller, DNS, DHCP | VM | 1 | 91 |   | Windows Server 2022 | In service | 2022-02-07 |   |
| RS-WMS01 | Russell Springs DC | Warehouse management database (SQL Server) | VM | 1 | 158 |   | Windows Server 2022 | In service | 2023-04-17 | Full recovery model |
| RS-FS01 | Russell Springs DC | Distribution file server: load sheets, proof of delivery | VM | 2 | 140 | 5 | Windows Server 2025 | In service | 2026-08-03 | Not yet in a backup job |

## Tape\_Inventory\_2026-08-17.xlsx

[Open the file](inputs/Tape_Inventory_2026-08-17.xlsx) · Excel workbook, 7 KB

**Sheet: Tapes**

| Tape inventory |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| As of 17 August 2026, after the courier run. Sets are named for the Saturday on which the fulls start. |   |   |   |   |   |   |   |
| Barcode | Media | Status | Set | Last written (set date) | Collected by courier | Due back | Notes |
| RCW001L8 | LTO-8 | Offsite | Weekly, 8 August 2026 | 2026-08-08 | 2026-08-10 | 2026-09-08 |   |
| RCW002L8 | LTO-8 | Offsite | Weekly, 8 August 2026 | 2026-08-08 | 2026-08-10 | 2026-09-08 |   |
| RCW003L8 | LTO-8 | Scratch, on hand |   | 2026-07-18 |   |   | Returned 17 August |
| RCW004L8 | LTO-8 | Scratch, on hand |   | 2026-07-18 |   |   | Returned 17 August |
| RCW005L8 | LTO-8 | Offsite | Weekly, 15 August 2026 | 2026-08-15 | 2026-08-17 | 2026-09-14 |   |
| RCW006L8 | LTO-8 | Offsite | Weekly, 15 August 2026 | 2026-08-15 | 2026-08-17 | 2026-09-14 |   |
| RCW007L8 | LTO-8 | Offsite | Monthly, September 2025 | 2025-09-06 | 2025-09-08 | 2026-09-08 |   |
| RCW008L8 | LTO-8 | Offsite | Monthly, September 2025 | 2025-09-06 | 2025-09-08 | 2026-09-08 |   |
| RCW009L8 | LTO-8 | Offsite | Monthly, October 2025 | 2025-10-04 | 2025-10-06 | 2026-10-12 |   |
| RCW010L8 | LTO-8 | Offsite | Monthly, October 2025 | 2025-10-04 | 2025-10-06 | 2026-10-12 |   |
| RCW011L8 | LTO-8 | Offsite | Monthly, November 2025 | 2025-11-01 | 2025-11-03 | 2026-11-09 |   |
| RCW012L8 | LTO-8 | Offsite | Monthly, November 2025 | 2025-11-01 | 2025-11-03 | 2026-11-09 |   |
| RCW013L8 | LTO-8 | Offsite | Monthly, December 2025 | 2025-12-06 | 2025-12-08 | 2026-12-14 |   |
| RCW014L8 | LTO-8 | Offsite | Monthly, December 2025 | 2025-12-06 | 2025-12-08 | 2026-12-14 |   |
| RCW015L8 | LTO-8 | Offsite | Monthly, January 2026 | 2026-01-03 | 2026-01-05 | 2027-01-11 |   |
| RCW016L8 | LTO-8 | Offsite | Monthly, January 2026 | 2026-01-03 | 2026-01-05 | 2027-01-11 |   |
| RCW017L8 | LTO-8 | Withdrawn |   | 2026-02-14 |   |   | Write errors 14 February. Do not use |
| RCW018L8 | LTO-8 | Withdrawn |   | 2026-03-21 |   |   | Case damaged in transit. Do not use |
| RCW019L8 | LTO-8 | Offsite | Monthly, February 2026 | 2026-02-07 | 2026-02-09 | 2027-02-15 |   |
| RCW020L8 | LTO-8 | Offsite | Monthly, February 2026 | 2026-02-07 | 2026-02-09 | 2027-02-15 |   |
| RCW021L8 | LTO-8 | Offsite | Monthly, March 2026 | 2026-03-07 | 2026-03-09 | 2027-03-15 |   |
| RCW022L8 | LTO-8 | Offsite | Monthly, March 2026 | 2026-03-07 | 2026-03-09 | 2027-03-15 |   |
| RCW023L8 | LTO-8 | Offsite | Monthly, April 2026 | 2026-04-04 | 2026-04-06 | 2027-04-12 |   |
| RCW024L8 | LTO-8 | Offsite | Monthly, April 2026 | 2026-04-04 | 2026-04-06 | 2027-04-12 |   |
| RCW025L8 | LTO-8 | Offsite | Monthly, May 2026 | 2026-05-02 | 2026-05-04 | 2027-05-10 |   |
| RCW026L8 | LTO-8 | Offsite | Monthly, May 2026 | 2026-05-02 | 2026-05-04 | 2027-05-10 |   |
| RCW027L8 | LTO-8 | Assigned | Weekly, 22 August 2026 | 2026-06-27 |   |   | Labelled for the set of 22 August. Courier 24 August |
| RCW028L8 | LTO-8 | Assigned | Weekly, 22 August 2026 | 2026-06-27 |   |   | Labelled for the set of 22 August. Courier 24 August |
| RCW029L8 | LTO-8 | Offsite | Monthly, June 2026 | 2026-06-06 | 2026-06-08 | 2027-06-14 |   |
| RCW030L8 | LTO-8 | Offsite | Monthly, June 2026 | 2026-06-06 | 2026-06-08 | 2027-06-14 |   |
| RCW031L8 | LTO-8 | Scratch, on hand |   | 2026-07-11 |   |   | Returned 10 August |
| RCW032L8 | LTO-8 | Scratch, on hand |   | 2026-07-11 |   |   | Returned 10 August |
| RCW033L8 | LTO-8 | Offsite | Monthly, July 2026 | 2026-07-04 | 2026-07-06 | 2027-07-12 |   |
| RCW034L8 | LTO-8 | Offsite | Monthly, July 2026 | 2026-07-04 | 2026-07-06 | 2027-07-12 |   |
| RCW035L8 | LTO-8 | Offsite | Weekly, 25 July 2026 | 2026-07-25 | 2026-07-27 | 2026-08-24 |   |
| RCW036L8 | LTO-8 | Offsite | Weekly, 25 July 2026 | 2026-07-25 | 2026-07-27 | 2026-08-24 |   |
| RCW037L8 | LTO-8 | Offsite | Monthly, August 2026 | 2026-08-01 | 2026-08-03 | 2027-08-09 |   |
| RCW038L8 | LTO-8 | Offsite | Monthly, August 2026 | 2026-08-01 | 2026-08-03 | 2027-08-09 |   |
| CLNU01L1 | Cleaning | On hand |   |   |   |   | 21 uses left |
