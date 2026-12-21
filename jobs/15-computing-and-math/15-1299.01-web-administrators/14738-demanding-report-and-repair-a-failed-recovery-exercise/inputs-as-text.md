# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DR\_Plan\_BC-WEB-014\_v3.2.docx

[Open the file](inputs/DR_Plan_BC-WEB-014_v3.2.docx) · Word document, 40 KB

**Brasada Truck Centers**

**Disaster Recovery Plan: PartsCounter**

Plan BC-WEB-014, version 3.2, effective 16 February 2026

| **Role**          | **Name**                                            |
|-------------------|-----------------------------------------------------|
| Plan owner        | Maria Russell, Director, Digital Commerce Platforms |
| Infrastructure    | Leilani Graham, Manager, Infrastructure Operations  |
| Database          | Paul Moore, Database Administration                 |
| Web operations    | Bradley Little, Web Operations                      |
| Change control    | Pamela Ray, Change Management                       |
| Card payments     | Jacqueline Kim, Treasury, Payment Operations        |
| Customer contact  | Cheryl Hawkins, Parts Customer Care                 |
| Assurance         | Homer Rice, Internal Audit                          |
| Executive sponsor | Janice Armstrong, Vice President, Parts and Service |

#### 1. Purpose and scope

PartsCounter is the online parts store used by fleets, owner-operators and our 148 dealerships. It takes about 1,700 orders on a weekday. This plan covers loss of the San Antonio data center (SAT1) and recovery of PartsCounter at the Carrollton site (DFW2). It also covers recovery from damage to the data, such as a faulty release or a bad bulk update, where the sites themselves are healthy.

The dealer management system (DMS) has its own plan, BC-DMS-003. Orders taken while DMS is down are held by PartsCounter and sent when it returns.

#### 2. Recovery objectives

| **Ref** | **Objective**                                                                         | **Target**                                        |
|---------|---------------------------------------------------------------------------------------|---------------------------------------------------|
| R1      | Storefront recovery time. Search, sign-in, basket and checkout working for customers. | 4 hours                                           |
| R2      | Order data. Committed order data that may be lost.                                    | 15 minutes                                        |
| R3      | Media library (product images, core-return photographs, uploaded purchase orders).    | Restored within 24 hours; loss not above 24 hours |
| R4      | Point-in-time restore after damage to data.                                           | Any moment in the preceding 14 days               |
| R5      | Independence. Recovery possible with SAT1 wholly unavailable, at any hour of any day. | Yes                                               |
| R6      | Safe testing. An exercise does not alter production data or reach customers.          | Yes                                               |

#### 3. How the objectives are measured

3.1 The R1 clock starts when the loss is declared on the bridge. It runs without pause until a customer on the public internet can place an order, paid by card, at https://parts.brasadatruck.com.

3.2 R2 is measured on order data as a whole: orders, their status and their payment records.

3.3 Each objective is reported as Met, Not met or Not demonstrated. Exercises are held every quarter. The result is signed by the plan owner and filed with Internal Audit, which relies on it for the annual controls statement and the cyber insurance renewal.

#### 4. Recovery strategy

The database is dumped in full each night at 01:00 Central from the replica satdb02. The primary, satdb01, closes its binary log every 15 minutes and uploads the closed file. Dumps, binary logs and the media library are encrypted or access-controlled and held in a bucket at Pecanstor, an outside storage provider with no dependence on SAT1 or DFW2. At DFW2 the newest dump is loaded on dfwdb01 and the binary logs are applied to it. The web tier is then started from container images, the search index rebuilt and the public DNS record moved.

All servers needed for recovery are in place at DFW2 and powered on. Follow runbook RB-WEB-014.

#### 5. Exercise history

Table kept up to date by Change Management between versions. Last entry 14 September 2026.

| **Exercise** | **Date**    | **Result** | **Remark**                        |
|--------------|-------------|------------|-----------------------------------|
| EX-2025-01   | 15 Mar 2025 | Met        | 3 h 52 min                        |
| EX-2025-02   | 14 Jun 2025 | Met        | 3 h 40 min                        |
| EX-2025-03   | 13 Sep 2025 | Met        | 3 h 29 min, header read by script |
| EX-2025-04   | 6 Dec 2025  | Met        | 3 h 33 min                        |
| EX-2026-01   | 14 Mar 2026 | Met        | 3 h 31 min                        |
| EX-2026-02   | 13 Jun 2026 | Not held   | Deferred, season peak             |
| EX-2026-03   | 12 Sep 2026 |            | Report due                        |

#### Appendix A. Networks

| **Site**         | **Internal** | **Public**      | **Outbound address for servers** |
|------------------|--------------|-----------------|----------------------------------|
| SAT1 San Antonio | 10.20.0.0/16 | 203.0.113.0/24  | 203.0.113.17, 203.0.113.18       |
| DFW2 Carrollton  | 10.60.0.0/16 | 198.51.100.0/24 | 198.51.100.17                    |

| **Link**                     | **Capacity** | **Use**                                                        |
|------------------------------|--------------|----------------------------------------------------------------|
| SAT1 to DFW2 private circuit | 1 Gb/s       | 22 % average, 41 % weekday peak                                |
| DFW2 internet circuit        | 100 Mb/s     | Under 5 % when DFW2 is idle. Carries all traffic to Pecanstor. |

#### Appendix B. Equipment at DFW2

| **Server**         | **Specification**                                                                        | **Between exercises**                                                                            |
|--------------------|------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| dfwdb01            | 16 cores, 256 GB, 900 GB database volume, 400 GB /restore. MySQL 8.0, same build as SAT1 | Powered on, database stopped, no other use                                                       |
| dfwweb01, dfwweb02 | 8 cores, 64 GB, 1 TB data volume each                                                    | Powered on, containers stopped. A media copy from the last exercise is left in place on dfwweb01 |
| dfwes01            | 8 cores, 64 GB. OpenSearch                                                               | Running, empty                                                                                   |
| dfwrds01, dfwrds02 | 4 cores, 32 GB. Redis                                                                    | Running                                                                                          |
| dfwmon01           | 4 cores, 16 GB. Monitoring                                                               | Running, watches both sites                                                                      |

#### Appendix C. Database settings

| **Setting**                   | **satdb01** | **satdb02**        | **dfwdb01** |
|-------------------------------|-------------|--------------------|-------------|
| Version                       | 8.0.36      | 8.0.36             | 8.0.36      |
| Role                          | Primary     | Replica of satdb01 | None        |
| gtid_mode                     | OFF         | OFF                | OFF         |
| binlog_format / row image     | ROW / FULL  | ROW / FULL         | ROW / FULL  |
| log_replica_updates           | ON          | ON                 | ON          |
| replica_preserve_commit_order |             | ON                 | ON          |
| Data size                     | 94 GB       | 94 GB              |             |

## Runbook\_RB-WEB-014\_rev7.docx

[Open the file](inputs/Runbook_RB-WEB-014_rev7.docx) · Word document, 39 KB

**Brasada Truck Centers**

**Runbook: PartsCounter Recovery at DFW2**

RB-WEB-014, revision 7, 4 June 2026. Prepared by Bradley Little. Supports plan BC-WEB-014.

Kept at https://wiki.brasadatruck.com/webops/RB-WEB-014. Work through the steps in order. Steps marked \[real\] are skipped in an exercise. Steps marked \[test\] are skipped in a real event.

#### 1. Declare

| **Step** | **Action**                                                                    | **Who**      | **Min** |
|----------|-------------------------------------------------------------------------------|--------------|---------|
| 1.1      | Plan owner or deputy declares loss of SAT1 on the bridge line. Note the time. | Plan owner   | 5       |
| 1.2      | Call out infrastructure, database, web operations and change management.      | Service desk | 15      |
| 1.3      | Open an emergency change. One change covers the whole recovery.               | Change       | 5       |

#### 2. Get access

| **Step** | **Action**                                                                                               | **Who**  | **Min** |
|----------|----------------------------------------------------------------------------------------------------------|----------|---------|
| 2.1      | Log on to jump.brasadatruck.com, then to dfwdb01 and dfwweb01. Use your normal network account and sudo. | Web ops  | 5       |
| 2.2      | vault login -method=oidc role=webops                                                                     | Web ops  | 3       |
| 2.3      | Start MySQL on dfwdb01. Confirm it is version 8.0.36 and holds no partsdb schema.                        | Database | 3       |

#### 3. Database

[TABLE]

#### 4. Web tier

[TABLE]

#### 5. Move customers

| **Step** | **Action**                                                                                             | **Who**       | **Min** |
|----------|--------------------------------------------------------------------------------------------------------|---------------|---------|
| 5.1      | \[real\] On ns1 change the A record for parts to 198.51.100.40, raise the serial and run rndc reload.  | Web ops       | 5       |
| 5.2      | Place one order on a card and one on account. Use the department purchasing card and customer C000117. | Web ops       | 5       |
| 5.3      | Tell the bridge the site is up. Note the time.                                                         | Web ops       | 1       |
| 5.4      | \[real\] Customer Care posts the notice to dealers.                                                    | Customer Care | 10      |

#### 6. Close an exercise

| **Step** | **Action**                                                                   | **Who**  | **Min** |
|----------|------------------------------------------------------------------------------|----------|---------|
| 6.1      | \[test\] systemctl stop crond, then docker compose down on both web servers. | Web ops  | 3       |
| 6.2      | \[test\] Drop partsdb on dfwdb01 and stop MySQL. Empty /restore.             | Database | 5       |
| 6.3      | \[test\] Fill in the scorecard.                                              | Web ops  | 20      |

#### Revision record

| **Rev** | **Date**   | **By**    | **Change**                                                     |
|---------|------------|-----------|----------------------------------------------------------------|
| 5       | 9 Sep 2025 | P. Moore  | Start point now read by the script, typed by hand before       |
| 6       | 6 Mar 2026 | B. Little | Replay no longer stops on a single error                       |
| 7       | 4 Jun 2026 | B. Little | Dump now comes from satdb02, no change to the steps. Added 4.4 |

## backup\_catalog\_2026-09-12.csv

[Open the file](inputs/backup_catalog_2026-09-12.csv) · CSV table, 95 KB

| object\_key | kind | source\_host | opened\_utc | closed\_utc | uploaded\_utc | bytes | objects | sha256\_16 |
|---|---|---|---|---|---|---|---|---|
| dump/partsdb\_20260829T0600Z.sql.zst.gpg | dump | satdb02 | 2026-08-29T06:00:09Z | 2026-08-29T07:06:09Z | 2026-08-29T07:43:21Z | 20923899444 | 1 | a335ff0e11a16372 |
| dump/partsdb\_20260830T0600Z.sql.zst.gpg | dump | satdb02 | 2026-08-30T06:00:09Z | 2026-08-30T07:11:52Z | 2026-08-30T07:52:27Z | 20962961550 | 1 | 134facdd3477d651 |
| dump/partsdb\_20260831T0600Z.sql.zst.gpg | dump | satdb02 | 2026-08-31T06:00:09Z | 2026-08-31T07:13:56Z | 2026-08-31T07:53:07Z | 20980388328 | 1 | d6ed4eea39a0166e |
| dump/partsdb\_20260901T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-01T06:00:09Z | 2026-09-01T07:12:04Z | 2026-09-01T07:48:15Z | 21021756242 | 1 | f771ea87431900e7 |
| dump/partsdb\_20260902T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-02T06:00:09Z | 2026-09-02T07:06:58Z | 2026-09-02T07:42:50Z | 21053767035 | 1 | 04b0822281ceb02e |
| dump/partsdb\_20260903T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-03T06:00:09Z | 2026-09-03T07:10:30Z | 2026-09-03T07:48:54Z | 21094851107 | 1 | 18ce0b7a82869767 |
| dump/partsdb\_20260904T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-04T06:00:09Z | 2026-09-04T07:07:45Z | 2026-09-04T07:43:38Z | 21119065433 | 1 | e3af62fead339d43 |
| dump/partsdb\_20260905T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-05T06:00:09Z | 2026-09-05T07:11:12Z | 2026-09-05T07:51:36Z | 21165975474 | 1 | a4b2c21a4707d071 |
| dump/partsdb\_20260906T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-06T06:00:09Z | 2026-09-06T07:11:28Z | 2026-09-06T07:51:25Z | 21198534543 | 1 | 55a0baa59bada7fd |
| dump/partsdb\_20260907T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-07T06:00:09Z | 2026-09-07T07:14:46Z | 2026-09-07T07:53:10Z | 21220870367 | 1 | 0a19f592f348969a |
| dump/partsdb\_20260908T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-08T06:00:09Z | 2026-09-08T07:07:50Z | 2026-09-08T07:48:34Z | 21261583327 | 1 | dce08027edcae1bd |
| dump/partsdb\_20260909T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-09T06:00:09Z | 2026-09-09T07:08:29Z | 2026-09-09T07:43:36Z | 21298815911 | 1 | 04d3c461d58fe06b |
| dump/partsdb\_20260910T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-10T06:00:09Z | 2026-09-10T07:08:22Z | 2026-09-10T07:48:27Z | 21332828488 | 1 | 4f96b245dc28e028 |
| dump/partsdb\_20260911T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-11T06:00:09Z | 2026-09-11T07:07:56Z | 2026-09-11T07:43:18Z | 21367666132 | 1 | 5195cd4fe00afed1 |
| dump/partsdb\_20260912T0600Z.sql.zst.gpg | dump | satdb02 | 2026-09-12T06:00:09Z | 2026-09-12T07:07:24Z | 2026-09-12T07:45:51Z | 21398670857 | 1 | 3f547f0093c5a8fc |
| binlog/binlog.006406.gpg | binlog | satdb01 | 2026-09-04T23:48:01Z | 2026-09-05T00:03:01Z | 2026-09-05T00:04:09Z | 83609095 | 1 | c8bc820063b74e9a |
| binlog/binlog.006407.gpg | binlog | satdb01 | 2026-09-05T00:03:01Z | 2026-09-05T00:18:01Z | 2026-09-05T00:19:02Z | 71345714 | 1 | 9e01167279af85a3 |
| binlog/binlog.006408.gpg | binlog | satdb01 | 2026-09-05T00:18:01Z | 2026-09-05T00:33:01Z | 2026-09-05T00:34:02Z | 64349719 | 1 | e5a8f1044350d809 |
| binlog/binlog.006409.gpg | binlog | satdb01 | 2026-09-05T00:33:01Z | 2026-09-05T00:48:02Z | 2026-09-05T00:48:57Z | 60881392 | 1 | 37e123f471263d74 |
| binlog/binlog.006410.gpg | binlog | satdb01 | 2026-09-05T00:48:02Z | 2026-09-05T01:03:02Z | 2026-09-05T01:03:55Z | 64132610 | 1 | 0f36689ca1100d7c |
| binlog/binlog.006411.gpg | binlog | satdb01 | 2026-09-05T01:03:02Z | 2026-09-05T01:18:01Z | 2026-09-05T01:19:05Z | 63692987 | 1 | 2db3a256d8a33adc |
| binlog/binlog.006412.gpg | binlog | satdb01 | 2026-09-05T01:18:01Z | 2026-09-05T01:33:01Z | 2026-09-05T01:34:09Z | 64566449 | 1 | 0efc79d7788df0ba |
| binlog/binlog.006413.gpg | binlog | satdb01 | 2026-09-05T01:33:01Z | 2026-09-05T01:48:01Z | 2026-09-05T01:49:04Z | 58965591 | 1 | 265b86a2f869f6f1 |
| binlog/binlog.006414.gpg | binlog | satdb01 | 2026-09-05T01:48:01Z | 2026-09-05T02:03:01Z | 2026-09-05T02:03:57Z | 54705881 | 1 | cd3864ff09989949 |
| binlog/binlog.006415.gpg | binlog | satdb01 | 2026-09-05T02:03:01Z | 2026-09-05T02:18:01Z | 2026-09-05T02:19:07Z | 47221273 | 1 | e5d705ea8e25d002 |
| binlog/binlog.006416.gpg | binlog | satdb01 | 2026-09-05T02:18:01Z | 2026-09-05T02:33:01Z | 2026-09-05T02:34:00Z | 47558894 | 1 | c56f28ecf08dc1e3 |
| binlog/binlog.006417.gpg | binlog | satdb01 | 2026-09-05T02:33:01Z | 2026-09-05T02:48:01Z | 2026-09-05T02:49:05Z | 54923275 | 1 | 8a9cddcb01ddd11c |
| binlog/binlog.006418.gpg | binlog | satdb01 | 2026-09-05T02:48:01Z | 2026-09-05T03:03:01Z | 2026-09-05T03:04:06Z | 48248248 | 1 | 7bb0cab5fb920b40 |
| binlog/binlog.006419.gpg | binlog | satdb01 | 2026-09-05T03:03:01Z | 2026-09-05T03:18:02Z | 2026-09-05T03:18:51Z | 41720290 | 1 | 3afc59ca1f22b41f |
| binlog/binlog.006420.gpg | binlog | satdb01 | 2026-09-05T03:18:02Z | 2026-09-05T03:33:01Z | 2026-09-05T03:33:59Z | 40080328 | 1 | 578d9835fa49d278 |
| binlog/binlog.006421.gpg | binlog | satdb01 | 2026-09-05T03:33:01Z | 2026-09-05T03:48:01Z | 2026-09-05T03:48:50Z | 41679379 | 1 | 24af9e7957cac8f7 |
| binlog/binlog.006422.gpg | binlog | satdb01 | 2026-09-05T03:48:01Z | 2026-09-05T04:03:01Z | 2026-09-05T04:03:45Z | 46207946 | 1 | 2f4d15e1e49e3ba0 |
| binlog/binlog.006423.gpg | binlog | satdb01 | 2026-09-05T04:03:01Z | 2026-09-05T04:18:01Z | 2026-09-05T04:19:03Z | 37112114 | 1 | ada1ef48c1c07f95 |
| binlog/binlog.006424.gpg | binlog | satdb01 | 2026-09-05T04:18:01Z | 2026-09-05T04:33:02Z | 2026-09-05T04:33:48Z | 35873071 | 1 | ba765dccf4f28cdf |
| binlog/binlog.006425.gpg | binlog | satdb01 | 2026-09-05T04:33:02Z | 2026-09-05T04:48:01Z | 2026-09-05T04:48:45Z | 37256166 | 1 | 8d50c1f90e774026 |
| binlog/binlog.006426.gpg | binlog | satdb01 | 2026-09-05T04:48:01Z | 2026-09-05T05:03:01Z | 2026-09-05T05:03:46Z | 43237576 | 1 | 06a9ca4ce0394726 |
| binlog/binlog.006427.gpg | binlog | satdb01 | 2026-09-05T05:03:01Z | 2026-09-05T05:18:01Z | 2026-09-05T05:18:49Z | 39914284 | 1 | bd49ccfc5d09e526 |
| binlog/binlog.006428.gpg | binlog | satdb01 | 2026-09-05T05:18:01Z | 2026-09-05T05:33:01Z | 2026-09-05T05:34:00Z | 35070426 | 1 | 08632bd8bbb045d5 |
| binlog/binlog.006429.gpg | binlog | satdb01 | 2026-09-05T05:33:01Z | 2026-09-05T05:48:02Z | 2026-09-05T05:48:41Z | 34881692 | 1 | f394c2f979220af3 |
| binlog/binlog.006430.gpg | binlog | satdb01 | 2026-09-05T05:48:02Z | 2026-09-05T06:03:01Z | 2026-09-05T06:04:46Z | 208893767 | 1 | f588f80c630c08a1 |
| binlog/binlog.006431.gpg | binlog | satdb01 | 2026-09-05T06:03:01Z | 2026-09-05T06:18:01Z | 2026-09-05T06:20:24Z | 303654215 | 1 | 3ec84536eedc1d3c |
| binlog/binlog.006432.gpg | binlog | satdb01 | 2026-09-05T06:18:01Z | 2026-09-05T06:33:01Z | 2026-09-05T06:35:30Z | 286058225 | 1 | bece2411b0ce8fd6 |
| binlog/binlog.006433.gpg | binlog | satdb01 | 2026-09-05T06:33:01Z | 2026-09-05T06:48:01Z | 2026-09-05T06:49:31Z | 158358489 | 1 | 5ead72fc03fce665 |
| binlog/binlog.006434.gpg | binlog | satdb01 | 2026-09-05T06:48:01Z | 2026-09-05T07:03:01Z | 2026-09-05T07:04:03Z | 38725160 | 1 | a02fde3cea4d6b18 |
| binlog/binlog.006435.gpg | binlog | satdb01 | 2026-09-05T07:03:01Z | 2026-09-05T07:18:01Z | 2026-09-05T07:18:56Z | 33184018 | 1 | e4ecd5604776a2f4 |
| binlog/binlog.006436.gpg | binlog | satdb01 | 2026-09-05T07:18:01Z | 2026-09-05T07:33:01Z | 2026-09-05T07:33:43Z | 35336168 | 1 | 13c16f34ae5904bd |
| binlog/binlog.006437.gpg | binlog | satdb01 | 2026-09-05T07:33:01Z | 2026-09-05T07:48:01Z | 2026-09-05T07:48:54Z | 33456180 | 1 | d07b37316d1df7bb |
| binlog/binlog.006438.gpg | binlog | satdb01 | 2026-09-05T07:48:01Z | 2026-09-05T08:03:01Z | 2026-09-05T08:04:03Z | 35680748 | 1 | 4c4ddafcd79bc401 |
| binlog/binlog.006439.gpg | binlog | satdb01 | 2026-09-05T08:03:01Z | 2026-09-05T08:18:01Z | 2026-09-05T08:18:53Z | 36524524 | 1 | cd101c1d6d81ad6b |
| binlog/binlog.006440.gpg | binlog | satdb01 | 2026-09-05T08:18:01Z | 2026-09-05T08:33:02Z | 2026-09-05T08:33:49Z | 38150490 | 1 | 91364fc4f5cb5ddb |
| binlog/binlog.006441.gpg | binlog | satdb01 | 2026-09-05T08:33:02Z | 2026-09-05T08:48:01Z | 2026-09-05T08:48:47Z | 38611705 | 1 | a3d4b3c566f293c7 |
| binlog/binlog.006442.gpg | binlog | satdb01 | 2026-09-05T08:48:01Z | 2026-09-05T09:03:01Z | 2026-09-05T09:03:45Z | 38106794 | 1 | 41301510f30aed26 |
| binlog/binlog.006443.gpg | binlog | satdb01 | 2026-09-05T09:03:01Z | 2026-09-05T09:18:02Z | 2026-09-05T09:19:04Z | 35349311 | 1 | ecb370a4ee2e06a7 |
| binlog/binlog.006444.gpg | binlog | satdb01 | 2026-09-05T09:18:02Z | 2026-09-05T09:33:02Z | 2026-09-05T09:33:55Z | 38381082 | 1 | 2a8149e9988f2061 |
| binlog/binlog.006445.gpg | binlog | satdb01 | 2026-09-05T09:33:02Z | 2026-09-05T09:48:01Z | 2026-09-05T09:48:52Z | 39892120 | 1 | 6a223a11d2b9a41c |
| binlog/binlog.006446.gpg | binlog | satdb01 | 2026-09-05T09:48:01Z | 2026-09-05T10:03:01Z | 2026-09-05T10:03:51Z | 38948538 | 1 | ed1e767cdd1d46ad |
| binlog/binlog.006447.gpg | binlog | satdb01 | 2026-09-05T10:03:01Z | 2026-09-05T10:18:01Z | 2026-09-05T10:18:42Z | 41703806 | 1 | 480d548dfed242fd |
| binlog/binlog.006448.gpg | binlog | satdb01 | 2026-09-05T10:18:01Z | 2026-09-05T10:33:01Z | 2026-09-05T10:33:49Z | 40980216 | 1 | 7e439f593e115fca |
| binlog/binlog.006449.gpg | binlog | satdb01 | 2026-09-05T10:33:01Z | 2026-09-05T10:48:02Z | 2026-09-05T10:48:56Z | 39219690 | 1 | 19328626ddd8bb51 |

… (677 more rows in the original file)

## brasadatruck.com.zone

[Open the file](inputs/brasadatruck.com.zone) · ZONE file, 2 KB

```
; brasadatruck.com - exported from ns1 2026-09-12 17:55 UTC
$ORIGIN brasadatruck.com.
$TTL 3600
@               IN SOA  ns1.brasadatruck.com. hostmaster.brasadatruck.com. (
                        2026090901 ; serial
                        7200       ; refresh
                        900        ; retry
                        1209600    ; expire
                        900 )      ; negative
@               IN NS   ns1.brasadatruck.com.
@               IN NS   ns2.brasadatruck.com.
@               IN MX   10 mx1.brasadatruck.com.
@               IN MX   20 mx2.brasadatruck.com.
@               IN A    203.0.113.30
@               IN TXT  "v=spf1 ip4:203.0.113.0/24 ip4:198.51.100.0/24 -all"
ns1             IN A    203.0.113.10
ns2             IN A    203.0.113.11
mx1             IN A    203.0.113.25
mx2             IN A    198.51.100.25
www             IN A    203.0.113.30
parts           IN A    203.0.113.40
parts-dr        IN A    198.51.100.40
api             IN A    203.0.113.42
fleet           IN A    203.0.113.44
careers         IN CNAME www
img             IN CNAME parts

; --- San Antonio, internal names
satweb01        IN A    10.20.4.11
satweb02        IN A    10.20.4.12
satweb03        IN A    10.20.4.13
satweb04        IN A    10.20.4.14
satdb01         IN A    10.20.6.21
satdb02         IN A    10.20.6.22
sates01         IN A    10.20.6.31
satrds01        IN A    10.20.6.41
satbst01        IN A    10.20.1.5
satvlt01        IN A    10.20.5.11
sathbr01        IN A    10.20.5.20
satdc01         IN A    10.20.5.31
satdc02         IN A    10.20.5.32
satwik01        IN A    10.20.5.60
satdms01        IN A    10.20.7.15
satnas01        IN A    10.20.8.30

; --- Carrollton, internal names
dfwweb01        IN A    10.60.4.11
dfwweb02        IN A    10.60.4.12
dfwmon01        IN A    10.60.5.50
dfwdb01         IN A    10.60.6.21
dfwes01         IN A    10.60.6.31
dfwrds01        IN A    10.60.6.41
dfwrds02        IN A    10.60.6.42

; --- service names
jump            IN CNAME satbst01
secrets         IN CNAME satvlt01
registry        IN CNAME sathbr01
ldap            IN CNAME satdc01
ldap-dr         IN CNAME satdc02
media-origin    IN CNAME satnas01
wiki            IN CNAME satwik01
dms             IN CNAME satdms01
search          IN CNAME sates01
search-dr       IN CNAME dfwes01
cache           IN CNAME satrds01
cache-dr        IN CNAME dfwrds01
monitor         IN CNAME dfwmon01
```

## bucket\_lifecycle.json

[Open the file](inputs/bucket_lifecycle.json) · JSON data, 1 KB

```
{
  "Bucket": "brs-dr-partscounter",
  "RetrievedUtc": "2026-09-12T18:02:11Z",
  "Versioning": { "Status": "Suspended" },
  "ObjectLockConfiguration": null,
  "Rules": [
    {
      "ID": "dump-expiry",
      "Filter": { "Prefix": "dump/" },
      "Status": "Enabled",
      "Expiration": { "Days": 14 }
    },
    {
      "ID": "binlog-expiry",
      "Filter": { "Prefix": "binlog/" },
      "Status": "Enabled",
      "Expiration": { "Days": 7 }
    },
    {
      "ID": "abort-multipart",
      "Filter": { "Prefix": "" },
      "Status": "Enabled",
      "AbortIncompleteMultipartUpload": { "DaysAfterInitiation": 3 }
    }
  ]
}
```

## exercise\_scorecard\_EX-2026-03.xlsx

[Open the file](inputs/exercise_scorecard_EX-2026-03.xlsx) · Excel workbook, 12 KB

**Sheet: Summary**

| Recovery exercise scorecard EX-2026-03 |   |   |   |   |
|---|---|---|---|---|
| System | PartsCounter, parts.brasadatruck.com (plan BC-WEB-014 v3.2) |   |   |   |
| Exercise date | Saturday 12 September 2026 |   |   |   |
| Scenario | Loss of SAT1 data center, declared 06:00 Central |   |   |   |
| Run by | Bradley Little |   |   |   |
| Status | PRELIMINARY, for the formal report |   |   |   |
| Times | Central (CDT) |   |   |   |
| Objective | Target | Measured | Result | Basis |
| R1 Storefront recovery time | 4 h | 3 h 24 min | PASS | Restore started 06:41, site answering on /healthz 10:05 |
| R2 Order data loss | 15 min | 14 min 28 s | PASS | Newest order on dfwdb01 is 05:45:32, loss declared 06:00:00 |
| R3 Media library | 24 h / 24 h | 21 min | PASS | Media copied to dfwweb01 09:05 to 09:26, images show on all pages sampled |
| R4 Point-in-time restore | 14 days | 14 days | PASS | 15 nightly dumps in the bucket, 29 Aug to 12 Sep |
| R5 Independent of SAT1 | Yes | Yes | PASS | Every server used is at DFW2 |
| R6 Safe test | No effect on live customers | None | PASS | Mail set to log, DMS address blanked, production ran all morning |
| Overall | PASS |   |   |   |

**Sheet: Timeline**

| Step | Runbook | Start | End | Minutes | Note |
|---|---|---|---|---|---|
| Restore script started | 3.2 | 06:41 | 06:47 | 6 | key, decrypt |
| Database import | 3.2 | 06:47 | 08:19 | 92 | 94.3 GiB |
| Binlog roll-forward | 3.2 | 08:20 | 08:44 | 24 | 15 files, 10 lines in replay.err |
| Database checks | 3.3 | 08:44 | 08:50 | 6 |   |
| Application images and settings | 4.1-4.4 | 08:50 | 09:04 | 14 |   |
| Media | 4.5 | 09:05 | 09:26 | 21 |   |
| Search reindex | 4.6 | 09:26 | 10:02 | 36 |   |
| Start site and scheduled jobs | 4.8-4.9 | 10:02 | 10:05 | 3 | healthz 200 |
| Elapsed |   | 06:41 | 10:05 | 204 | 3 h 24 min |

**Sheet: Row counts**

| Table | satdb01 | dfwdb01 | Difference | Difference % | Result |
|---|---|---|---|---|---|
| sales\_order | 4396127 | 4396094 | 33 | 0 | OK |
| sales\_order\_item | 13874206 | 13874105 | 101 | 0 | OK |
| customer | 78722 | 78722 | 0 | 0 | OK |
| price\_list | 1284220 | 1284220 | 0 | 0 | OK |
| inventory\_level | 512904 | 512904 | 0 | 0 | OK |
| branch | 148 | 148 | 0 | 0 | OK |
| Tolerance 0.01 % (runbook 3.3). Differences are orders placed after the last binlog was shipped. |   |   |   |   |   |

**Sheet: Notes**

| # | Note | State |
|---|---|---|
| 1 | Checkout timed out after the site came up. DFW2 edge had no rule to the card gateway. CHG-45102 applied 10:21. | Fixed on the day |
| 2 | Sessions failed on cache-dr, it is a cluster and the setting said false. Changed CACHE\_CLUSTER to true. | Fixed on the day |
| 3 | Two test orders placed, one card, one account. Both went through (10:38, 10:44). | Done |
| 4 | First sudo at DFW2 was slow. | Not looked at |
| 5 | Bucket listing for media was slow, used rsync from media-origin. | Done |

## exercise\_session\_2026-09-12.log

[Open the file](inputs/exercise_session_2026-09-12.log) · log, 18 KB

```
# Session recording - PartsCounter recovery exercise 2026-Q3 (EX-2026-03)
# Recorder: tlog on dfwdb01 and dfwweb01; operator blittle; all times UTC
# Merged by time from 2 hosts; password prompts and binary output removed

2026-09-12T09:18:22Z dfwdb01  Last login: Thu Sep 10 20:11:07 2026 from 10.20.1.5
2026-09-12T09:18:22Z dfwdb01  Brasada Truck Centers - authorized use only
2026-09-12T09:18:40Z dfwdb01  [root@dfwdb01 ~]# df -h /restore /var/lib/mysql
2026-09-12T09:18:40Z dfwdb01  Filesystem              Size  Used Avail Use% Mounted on
2026-09-12T09:18:40Z dfwdb01  /dev/mapper/vg1-restore 400G  2.1G  398G   1% /restore
2026-09-12T09:18:40Z dfwdb01  /dev/mapper/vg1-mysql   900G   11G  889G   2% /var/lib/mysql
2026-09-12T09:20:51Z dfwdb01  [root@dfwdb01 ~]# aws --endpoint-url https://objects.pecanstor.net s3 ls s3://brs-dr-partscounter/dump/ | tail -3
2026-09-12T09:20:51Z dfwdb01  2026-09-10 07:48:27 21332828488 partsdb_20260910T0600Z.sql.zst.gpg
2026-09-12T09:20:51Z dfwdb01  2026-09-11 07:43:18 21367666132 partsdb_20260911T0600Z.sql.zst.gpg
2026-09-12T09:20:51Z dfwdb01  2026-09-12 07:45:51 21398670857 partsdb_20260912T0600Z.sql.zst.gpg
2026-09-12T09:21:33Z dfwdb01  [root@dfwdb01 ~]# aws --endpoint-url https://objects.pecanstor.net s3 cp s3://brs-dr-partscounter/dump/partsdb_20260912T0600Z.sql.zst.gpg /restore/
2026-09-12T09:26:03Z dfwdb01  Completed 2.5 GiB/19.9 GiB (9.5 MiB/s) with 1 file(s) remaining
2026-09-12T09:30:33Z dfwdb01  Completed 5.0 GiB/19.9 GiB (9.4 MiB/s) with 1 file(s) remaining
2026-09-12T09:35:03Z dfwdb01  Completed 7.5 GiB/19.9 GiB (9.7 MiB/s) with 1 file(s) remaining
2026-09-12T09:39:33Z dfwdb01  Completed 10.0 GiB/19.9 GiB (9.2 MiB/s) with 1 file(s) remaining
2026-09-12T09:44:03Z dfwdb01  Completed 12.5 GiB/19.9 GiB (9.7 MiB/s) with 1 file(s) remaining
2026-09-12T09:48:33Z dfwdb01  Completed 14.9 GiB/19.9 GiB (9.3 MiB/s) with 1 file(s) remaining
2026-09-12T09:53:03Z dfwdb01  Completed 17.4 GiB/19.9 GiB (9.2 MiB/s) with 1 file(s) remaining
2026-09-12T09:57:35Z dfwdb01  download: s3://brs-dr-partscounter/dump/partsdb_20260912T0600Z.sql.zst.gpg to ../restore/partsdb_20260912T0600Z.sql.zst.gpg
2026-09-12T09:58:12Z dfwdb01  [root@dfwdb01 ~]# ls -l /restore
2026-09-12T09:58:12Z dfwdb01  -rw-r--r-- 1 root root 21398670857 Sep 12 09:57 partsdb_20260912T0600Z.sql.zst.gpg
2026-09-12T09:58:30Z dfwdb01  [root@dfwdb01 ~]# # staged, back at 11
2026-09-12T09:58:34Z dfwdb01  [root@dfwdb01 ~]# exit
2026-09-12T11:00:00Z dfwdb01  -- recorder note: exercise start, loss of SAT1 declared on bridge 11:00:00 (M. Russell)
2026-09-12T11:22:40Z dfwdb01  -- recorder note: call-out complete, bridge has L. Graham, P. Moore, B. Little, P. Ray
2026-09-12T11:24:03Z dfwdb01  Last login: Sat Sep 12 09:18:22 2026 from 10.20.1.5
2026-09-12T11:24:03Z dfwdb01  Brasada Truck Centers - authorized use only
2026-09-12T11:24:31Z dfwdb01  [blittle@dfwdb01 ~]$ sudo -i
2026-09-12T11:26:14Z dfwdb01  [root@dfwdb01 ~]# sssctl domain-status brasada | head -5
2026-09-12T11:26:14Z dfwdb01  Online status: Online
2026-09-12T11:26:14Z dfwdb01  
2026-09-12T11:26:14Z dfwdb01  Active servers:
2026-09-12T11:26:14Z dfwdb01  LDAP: ldap-dr.brasadatruck.com
2026-09-12T11:26:14Z dfwdb01  KERBEROS: ldap-dr.brasadatruck.com
2026-09-12T11:28:47Z dfwdb01  [root@dfwdb01 ~]# curl -s https://secrets.brasadatruck.com:8200/v1/sys/health
2026-09-12T11:28:47Z dfwdb01  {"initialized":true,"sealed":false,"standby":false,"version":"1.15.6","cluster_name":"brasada-vault"}
2026-09-12T11:31:20Z dfwdb01  [root@dfwdb01 ~]# vault login -method=oidc role=webops
2026-09-12T11:31:20Z dfwdb01  Success! You are now authenticated.   token_duration 4h   policies ["default" "webops-backup-read" "webops-app-read"]
2026-09-12T11:34:55Z dfwdb01  [root@dfwdb01 ~]# systemctl start mysqld; mysql -NBe "select version(), @@hostname, @@gtid_mode, @@binlog_format, @@binlog_row_image"
2026-09-12T11:34:55Z dfwdb01  8.0.36	dfwdb01	OFF	ROW	FULL
2026-09-12T11:37:02Z dfwdb01  [root@dfwdb01 ~]# mysql -NBe "show databases"
2026-09-12T11:37:02Z dfwdb01  information_schema
2026-09-12T11:37:02Z dfwdb01  mysql
2026-09-12T11:37:02Z dfwdb01  performance_schema
2026-09-12T11:37:02Z dfwdb01  sys
2026-09-12T11:41:07Z dfwdb01  [root@dfwdb01 ~]# /opt/webops/bin/partsdb_restore.sh /restore/partsdb_20260912T0600Z.sql.zst.gpg
2026-09-12T11:41:07Z dfwdb01  11:41:07 fetching backup key
2026-09-12T11:41:07Z dfwdb01  gpg: key 7B1E40C29A66D0F3: secret key imported
2026-09-12T11:41:07Z dfwdb01  11:41:09 decrypting /restore/partsdb_20260912T0600Z.sql.zst.gpg
2026-09-12T11:41:07Z dfwdb01  gpg: encrypted with 4096-bit RSA key, ID 7B1E40C29A66D0F3, created 2024-03-08
2026-09-12T11:41:07Z dfwdb01        "WebOps Backup <webops-backup@brasadatruck.com>"
2026-09-12T11:47:02Z dfwdb01  11:47:02 roll-forward will start at binlog.007107:157
2026-09-12T11:47:02Z dfwdb01  11:47:02 importing
2026-09-12T11:57:02Z dfwdb01   10.0GiB 0:10:00 [16.8MiB/s] [   <=>   ]
2026-09-12T12:07:02Z dfwdb01   20.7GiB 0:20:00 [16.4MiB/s] [   <=>   ]
2026-09-12T12:17:02Z dfwdb01   30.7GiB 0:30:00 [17.8MiB/s] [   <=>   ]
2026-09-12T12:27:02Z dfwdb01   40.6GiB 0:40:00 [17.5MiB/s] [   <=>   ]
2026-09-12T12:37:02Z dfwdb01   50.1GiB 0:50:00 [16.0MiB/s] [   <=>   ]
2026-09-12T12:47:02Z dfwdb01   60.5GiB 1:00:00 [17.9MiB/s] [   <=>   ]
2026-09-12T12:57:02Z dfwdb01   71.2GiB 1:10:00 [16.8MiB/s] [   <=>   ]
2026-09-12T13:07:02Z dfwdb01   81.9GiB 1:20:00 [17.2MiB/s] [   <=>   ]
2026-09-12T13:17:02Z dfwdb01   91.1GiB 1:30:00 [18.3MiB/s] [   <=>   ]
2026-09-12T13:19:26Z dfwdb01  94.3GiB 1:32:24 [17.4MiB/s] [   <=>   ]
2026-09-12T13:19:26Z dfwdb01  13:19:26 import finished
2026-09-12T13:20:02Z dfwdb01  13:20:02 replaying binlog.007107
2026-09-12T13:21:45Z dfwdb01  13:21:45 replaying binlog.007108
2026-09-12T13:23:18Z dfwdb01  13:23:18 replaying binlog.007109
2026-09-12T13:24:47Z dfwdb01  13:24:47 replaying binlog.007110
2026-09-12T13:26:36Z dfwdb01  13:26:36 replaying binlog.007111
2026-09-12T13:28:04Z dfwdb01  13:28:04 replaying binlog.007112
2026-09-12T13:29:44Z dfwdb01  13:29:44 replaying binlog.007113
2026-09-12T13:31:19Z dfwdb01  13:31:19 replaying binlog.007114
2026-09-12T13:33:00Z dfwdb01  13:33:00 replaying binlog.007115
2026-09-12T13:34:42Z dfwdb01  13:34:42 replaying binlog.007116
2026-09-12T13:36:12Z dfwdb01  13:36:12 replaying binlog.007117
2026-09-12T13:37:47Z dfwdb01  13:37:47 replaying binlog.007118
2026-09-12T13:39:15Z dfwdb01  13:39:15 replaying binlog.007119
2026-09-12T13:40:58Z dfwdb01  13:40:58 replaying binlog.007120
2026-09-12T13:42:31Z dfwdb01  13:42:31 replaying binlog.007121
2026-09-12T13:44:02Z dfwdb01  13:44:02 restore complete
2026-09-12T13:44:40Z dfwdb01  [root@dfwdb01 ~]# wc -l /var/tmp/replay.err
2026-09-12T13:44:40Z dfwdb01  10 /var/tmp/replay.err
2026-09-12T13:44:58Z dfwdb01  [root@dfwdb01 ~]# tail -3 /var/tmp/replay.err
2026-09-12T13:44:58Z dfwdb01  ERROR 1032 (HY000) at line 20417: Can't find record in 'sales_order'
2026-09-12T13:44:58Z dfwdb01  ERROR 1032 (HY000) at line 21166: Can't find record in 'sales_order'
2026-09-12T13:44:58Z dfwdb01  ERROR 1032 (HY000) at line 24903: Can't find record in 'sales_order'
2026-09-12T13:45:20Z dfwdb01  [root@dfwdb01 ~]# # 10 lines out of 540 MB of binlog, carry on
2026-09-12T13:46:11Z dfwdb01  [root@dfwdb01 ~]# mysql partsdb -e "select count(*), max(order_id), max(created_at) from sales_order"
2026-09-12T13:46:11Z dfwdb01  +----------+---------------+---------------------+
2026-09-12T13:46:11Z dfwdb01  | count(*) | max(order_id) | max(created_at)     |
2026-09-12T13:46:11Z dfwdb01  +----------+---------------+---------------------+
2026-09-12T13:46:11Z dfwdb01  |  4396094 |       4416603 | 2026-09-12 10:45:32 |
2026-09-12T13:46:11Z dfwdb01  +----------+---------------+---------------------+
2026-09-12T13:47:30Z dfwdb01  [root@dfwdb01 ~]# mysql partsdb -e "select feed_batch, count(*), max(updated_at) from price_list group by 1 order by 1 desc limit 3"
2026-09-12T13:47:30Z dfwdb01  +------------+----------+---------------------+
2026-09-12T13:47:30Z dfwdb01  | feed_batch | count(*) | max(updated_at)     |
2026-09-12T13:47:30Z dfwdb01  +------------+----------+---------------------+
2026-09-12T13:47:30Z dfwdb01  |   20260912 |   262812 | 2026-09-12 05:56:26 |
2026-09-12T13:47:30Z dfwdb01  |   20260911 |  1021379 | 2026-09-11 06:41:09 |
2026-09-12T13:47:30Z dfwdb01  |   20260910 |       29 | 2026-09-10 06:40:52 |
2026-09-12T13:47:30Z dfwdb01  +------------+----------+---------------------+
2026-09-12T13:48:44Z dfwdb01  [root@dfwdb01 ~]# mysqlcheck --databases partsdb --silent && echo clean
2026-09-12T13:48:44Z dfwdb01  clean
2026-09-12T13:49:30Z dfwdb01  [root@dfwdb01 ~]# mysql partsdb -e "select auto_increment from information_schema.tables where table_schema='partsdb' and table_name='sales_order'"
2026-09-12T13:49:30Z dfwdb01  +----------------+
2026-09-12T13:49:30Z dfwdb01  | AUTO_INCREMENT |
2026-09-12T13:49:30Z dfwdb01  +----------------+
2026-09-12T13:49:30Z dfwdb01  |        4416604 |
2026-09-12T13:49:30Z dfwdb01  +----------------+
2026-09-12T13:50:21Z dfwweb01 Last login: Sat Mar 14 15:02:44 2026 from 10.20.1.5
2026-09-12T13:50:21Z dfwweb01 Brasada Truck Centers - authorized use only
2026-09-12T13:51:02Z dfwweb01 [root@dfwweb01 ~]# docker login registry.brasadatruck.com
2026-09-12T13:51:02Z dfwweb01 Authenticating with existing credentials...
2026-09-12T13:51:02Z dfwweb01 Login Succeeded
2026-09-12T13:51:40Z dfwweb01 [root@dfwweb01 ~]# docker compose -f /srv/partscounter/compose.yml pull
2026-09-12T13:53:10Z dfwweb01  partscounter-web Pulled   registry.brasadatruck.com/web/partscounter-web:2026.8.3  412.6MB
2026-09-12T13:55:08Z dfwweb01  partscounter-php Pulled   registry.brasadatruck.com/web/partscounter-php:2026.8.3  688.1MB
2026-09-12T13:57:06Z dfwweb01  partscounter-worker Pulled   registry.brasadatruck.com/web/partscounter-worker:2026.8.3  688.1MB
2026-09-12T13:59:04Z dfwweb01  nginx-brasada Pulled   registry.brasadatruck.com/web/nginx-brasada:1.26.1  71.4MB
2026-09-12T13:59:20Z dfwdb01  [root@dfwdb01 ~]# mysql partsdb -B -e "select * from v_order_compare where created_at >= '2026-09-10 05:00:00' order by order_id" > /root/sales_order_dfwdb01.tsv   # for the comparison
2026-09-12T14:00:33Z dfwweb01 [root@dfwweb01 ~]# vault kv get -field=env secret/webops/partscounter-prod > /srv/partscounter/.env
2026-09-12T14:00:33Z dfwweb01 [root@dfwweb01 ~]# sed -i -e 's/satdb01/dfwdb01/' -e 's/cache\.brasada/cache-dr.brasada/' -e 's/search\.brasada/search-dr.brasada/' /srv/partscounter/.env
2026-09-12T14:01:15Z dfwweb01 [root@dfwweb01 ~]# grep -E '^(APP_|DB_HOST|CACHE_|SEARCH_|MAIL_|PAY_|DMS_)' /srv/partscounter/.env | grep -v SECRET
2026-09-12T14:01:15Z dfwweb01 APP_ENV=production
2026-09-12T14:01:15Z dfwweb01 APP_URL=https://parts.brasadatruck.com
2026-09-12T14:01:15Z dfwweb01 DB_HOST=dfwdb01.brasadatruck.com
2026-09-12T14:01:15Z dfwweb01 CACHE_HOST=cache-dr.brasadatruck.com
2026-09-12T14:01:15Z dfwweb01 CACHE_CLUSTER=false
2026-09-12T14:01:15Z dfwweb01 SEARCH_HOST=search-dr.brasadatruck.com
2026-09-12T14:01:15Z dfwweb01 MAIL_MAILER=smtp
2026-09-12T14:01:15Z dfwweb01 PAY_GATEWAY=https://api.corvalentpay.net/v2
2026-09-12T14:01:15Z dfwweb01 PAY_MODE=live
2026-09-12T14:01:15Z dfwweb01 PAY_MERCHANT=BRS-PARTS-01
2026-09-12T14:01:15Z dfwweb01 DMS_URL=https://dms.brasadatruck.com/api
2026-09-12T14:02:20Z dfwweb01 [root@dfwweb01 ~]# sed -i -e 's/^MAIL_MAILER=.*/MAIL_MAILER=log/' -e 's#^DMS_URL=.*#DMS_URL=#' /srv/partscounter/.env   # runbook 4.4, no mail or DMS traffic in a test
2026-09-12T14:03:41Z dfwweb01 [root@dfwweb01 ~]# docker compose -f /srv/partscounter/compose.yml create
2026-09-12T14:03:41Z dfwweb01  Container partscounter-web-1 Created
2026-09-12T14:03:41Z dfwweb01  Container partscounter-php-1 Created
2026-09-12T14:03:41Z dfwweb01  Container partscounter-worker-1 Created
2026-09-12T14:04:10Z dfwweb01 [root@dfwweb01 ~]# aws --endpoint-url https://objects.pecanstor.net s3 ls s3://brs-dr-partscounter/media/product/ --recursive | sort | tail -2

… (the rest is in the original file)
```

## gateway\_transactions\_2026-09-12\_to\_14.csv

[Open the file](inputs/gateway_transactions_2026-09-12_to_14.csv) · CSV table, 109 KB

| txn\_id | created\_utc | type | status | response | order\_ref | amount\_usd | card\_brand | card\_last4 | source\_ip | idempotency\_key | orig\_txn\_id | settlement\_batch | settled\_utc |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CVT88120444 | 2026-09-12T06:00:04Z | SALE | APPROVED | 00 APPROVED | 4416395 | 860.16 | VISA | 8116 | 203.0.113.18 | satweb01:4416395 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120449 | 2026-09-12T06:00:05Z | SALE | APPROVED | 00 APPROVED | 4416160 | 115.70 | VISA | 1456 | 203.0.113.17 | satweb01:4416160 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120452 | 2026-09-12T06:00:06Z | SALE | DECLINED | 51 INSUFFICIENT FUNDS | 4416336 | 380.24 | VISA | 6168 | 203.0.113.18 | satweb01:4416336 |   |   |   |
| CVT88120456 | 2026-09-12T06:00:06Z | SALE | APPROVED | 00 APPROVED | 4416365 | 1017.74 | AMEX | 3392 | 203.0.113.17 | satweb01:4416365 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120460 | 2026-09-12T06:00:07Z | SALE | APPROVED | 00 APPROVED | 4416146 | 102.03 | AMEX | 2154 | 203.0.113.18 | satweb01:4416146 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120466 | 2026-09-12T06:00:07Z | SALE | APPROVED | 00 APPROVED | 4416466 | 426.38 | AMEX | 6142 | 203.0.113.18 | satweb01:4416466 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120467 | 2026-09-12T06:00:08Z | SALE | APPROVED | 00 APPROVED | 4416292 | 157.64 | AMEX | 9676 | 203.0.113.17 | satweb01:4416292 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120469 | 2026-09-12T06:00:09Z | SALE | APPROVED | 00 APPROVED | 4416311 | 70.80 | VISA | 6610 | 203.0.113.18 | satweb01:4416311 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120477 | 2026-09-12T06:00:11Z | SALE | APPROVED | 00 APPROVED | 4416139 | 1166.51 | DISC | 3563 | 203.0.113.17 | satweb01:4416139 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120485 | 2026-09-12T06:00:12Z | SALE | APPROVED | 00 APPROVED | 4416303 | 75.18 | VISA | 9822 | 203.0.113.17 | satweb01:4416303 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120488 | 2026-09-12T06:00:13Z | SALE | APPROVED | 00 APPROVED | 4416312 | 208.67 | VISA | 8416 | 203.0.113.18 | satweb01:4416312 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120497 | 2026-09-12T06:00:13Z | SALE | APPROVED | 00 APPROVED | 4416349 | 146.59 | MC | 6879 | 203.0.113.17 | satweb01:4416349 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120506 | 2026-09-12T06:00:13Z | SALE | APPROVED | 00 APPROVED | 4416383 | 47.27 | VISA | 2115 | 203.0.113.17 | satweb01:4416383 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120508 | 2026-09-12T06:00:14Z | SALE | APPROVED | 00 APPROVED | 4416223 | 165.92 | VISA | 6381 | 203.0.113.17 | satweb01:4416223 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120515 | 2026-09-12T06:00:14Z | SALE | APPROVED | 00 APPROVED | 4416392 | 549.27 | VISA | 8721 | 203.0.113.18 | satweb01:4416392 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120519 | 2026-09-12T06:00:16Z | SALE | APPROVED | 00 APPROVED | 4416332 | 320.68 | DISC | 4255 | 203.0.113.17 | satweb01:4416332 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120525 | 2026-09-12T06:00:17Z | SALE | APPROVED | 00 APPROVED | 4416450 | 247.31 | VISA | 6171 | 203.0.113.17 | satweb01:4416450 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120529 | 2026-09-12T06:00:18Z | SALE | APPROVED | 00 APPROVED | 4416443 | 734.98 | DISC | 7007 | 203.0.113.17 | satweb01:4416443 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120535 | 2026-09-12T06:00:19Z | SALE | APPROVED | 00 APPROVED | 4416224 | 18.40 | MC | 3776 | 203.0.113.18 | satweb01:4416224 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120541 | 2026-09-12T06:00:20Z | SALE | APPROVED | 00 APPROVED | 4416163 | 289.48 | VISA | 1504 | 203.0.113.17 | satweb01:4416163 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120549 | 2026-09-12T06:00:21Z | SALE | APPROVED | 00 APPROVED | 4416406 | 350.40 | AMEX | 1848 | 203.0.113.18 | satweb01:4416406 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120555 | 2026-09-12T06:00:23Z | SALE | APPROVED | 00 APPROVED | 4416235 | 273.07 | MC | 0435 | 203.0.113.17 | satweb01:4416235 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120556 | 2026-09-12T06:00:25Z | SALE | APPROVED | 00 APPROVED | 4416124 | 154.44 | AMEX | 4653 | 203.0.113.17 | satweb01:4416124 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120560 | 2026-09-12T06:00:26Z | SALE | APPROVED | 00 APPROVED | 4416477 | 177.68 | MC | 2471 | 203.0.113.18 | satweb01:4416477 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120569 | 2026-09-12T06:00:27Z | SALE | APPROVED | 00 APPROVED | 4416238 | 53.13 | MC | 9225 | 203.0.113.18 | satweb01:4416238 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120578 | 2026-09-12T06:00:27Z | SALE | APPROVED | 00 APPROVED | 4416385 | 285.91 | DISC | 9471 | 203.0.113.17 | satweb01:4416385 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120584 | 2026-09-12T06:00:28Z | SALE | APPROVED | 00 APPROVED | 4416112 | 116.58 | VISA | 8192 | 203.0.113.18 | satweb01:4416112 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120588 | 2026-09-12T06:00:29Z | SALE | APPROVED | 00 APPROVED | 4416248 | 357.23 | VISA | 8748 | 203.0.113.18 | satweb01:4416248 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120597 | 2026-09-12T06:00:29Z | SALE | APPROVED | 00 APPROVED | 4416367 | 99.77 | MC | 0607 | 203.0.113.18 | satweb01:4416367 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120600 | 2026-09-12T06:00:30Z | SALE | APPROVED | 00 APPROVED | 4416190 | 571.91 | VISA | 4593 | 203.0.113.17 | satweb01:4416190 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120607 | 2026-09-12T06:00:31Z | SALE | APPROVED | 00 APPROVED | 4416352 | 345.28 | VISA | 4894 | 203.0.113.17 | satweb01:4416352 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120610 | 2026-09-12T06:00:32Z | SALE | APPROVED | 00 APPROVED | 4416402 | 440.94 | AMEX | 8160 | 203.0.113.17 | satweb01:4416402 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120613 | 2026-09-12T06:00:34Z | SALE | APPROVED | 00 APPROVED | 4416398 | 197.52 | VISA | 5951 | 203.0.113.18 | satweb01:4416398 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120619 | 2026-09-12T06:00:36Z | SALE | APPROVED | 00 APPROVED | 4416288 | 108.31 | DISC | 4852 | 203.0.113.18 | satweb01:4416288 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120621 | 2026-09-12T06:00:38Z | SALE | APPROVED | 00 APPROVED | 4416348 | 488.63 | DISC | 5495 | 203.0.113.18 | satweb01:4416348 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120628 | 2026-09-12T06:00:39Z | SALE | APPROVED | 00 APPROVED | 4416151 | 1124.61 | MC | 4626 | 203.0.113.17 | satweb01:4416151 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120630 | 2026-09-12T06:00:40Z | SALE | APPROVED | 00 APPROVED | 4416203 | 902.14 | VISA | 5264 | 203.0.113.18 | satweb01:4416203 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120639 | 2026-09-12T06:00:41Z | SALE | APPROVED | 00 APPROVED | 4416357 | 458.60 | AMEX | 3603 | 203.0.113.17 | satweb01:4416357 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120641 | 2026-09-12T06:00:41Z | SALE | APPROVED | 00 APPROVED | 4416404 | 1020.35 | MC | 3866 | 203.0.113.17 | satweb01:4416404 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120643 | 2026-09-12T06:00:42Z | SALE | APPROVED | 00 APPROVED | 4416403 | 565.71 | DISC | 6577 | 203.0.113.18 | satweb01:4416403 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120645 | 2026-09-12T06:00:43Z | SALE | APPROVED | 00 APPROVED | 4416407 | 96.45 | MC | 7789 | 203.0.113.17 | satweb01:4416407 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120652 | 2026-09-12T06:00:44Z | SALE | APPROVED | 00 APPROVED | 4416324 | 367.18 | VISA | 8232 | 203.0.113.18 | satweb01:4416324 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120659 | 2026-09-12T06:00:45Z | SALE | APPROVED | 00 APPROVED | 4416282 | 479.80 | VISA | 3629 | 203.0.113.17 | satweb01:4416282 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120665 | 2026-09-12T06:00:45Z | SALE | APPROVED | 00 APPROVED | 4416453 | 334.67 | AMEX | 4455 | 203.0.113.18 | satweb01:4416453 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120668 | 2026-09-12T06:00:46Z | SALE | APPROVED | 00 APPROVED | 4416268 | 556.17 | MC | 0905 | 203.0.113.17 | satweb01:4416268 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120676 | 2026-09-12T06:00:46Z | SALE | APPROVED | 00 APPROVED | 4416277 | 135.90 | MC | 5830 | 203.0.113.18 | satweb01:4416277 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120679 | 2026-09-12T06:00:48Z | SALE | DECLINED | 05 DO NOT HONOR | 4416327 | 417.02 | VISA | 9194 | 203.0.113.17 | satweb01:4416327 |   |   |   |
| CVT88120688 | 2026-09-12T06:00:50Z | SALE | APPROVED | 00 APPROVED | 4416400 | 1557.13 | VISA | 2392 | 203.0.113.18 | satweb01:4416400 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120689 | 2026-09-12T06:00:51Z | SALE | APPROVED | 00 APPROVED | 4416283 | 1530.26 | DISC | 8174 | 203.0.113.18 | satweb01:4416283 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120690 | 2026-09-12T06:00:52Z | SALE | APPROVED | 00 APPROVED | 4416363 | 376.30 | DISC | 0104 | 203.0.113.18 | satweb01:4416363 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120697 | 2026-09-12T06:00:53Z | SALE | APPROVED | 00 APPROVED | 4416138 | 229.31 | MC | 5899 | 203.0.113.18 | satweb01:4416138 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120698 | 2026-09-12T06:00:54Z | SALE | APPROVED | 00 APPROVED | 4416380 | 90.67 | VISA | 7455 | 203.0.113.17 | satweb01:4416380 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120706 | 2026-09-12T06:00:55Z | SALE | APPROVED | 00 APPROVED | 4416159 | 1764.30 | VISA | 6588 | 203.0.113.18 | satweb01:4416159 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120709 | 2026-09-12T06:00:57Z | SALE | APPROVED | 00 APPROVED | 4416178 | 344.09 | MC | 3109 | 203.0.113.17 | satweb01:4416178 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120714 | 2026-09-12T06:00:57Z | SALE | DECLINED | 05 DO NOT HONOR | 4416280 | 182.97 | VISA | 7551 | 203.0.113.18 | satweb01:4416280 |   |   |   |
| CVT88120716 | 2026-09-12T06:00:59Z | SALE | APPROVED | 00 APPROVED | 4416454 | 151.02 | DISC | 5850 | 203.0.113.18 | satweb01:4416454 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120720 | 2026-09-12T06:01:00Z | SALE | APPROVED | 00 APPROVED | 4416438 | 113.27 | AMEX | 2407 | 203.0.113.18 | satweb01:4416438 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120725 | 2026-09-12T06:01:01Z | SALE | APPROVED | 00 APPROVED | 4416221 | 1540.23 | VISA | 6708 | 203.0.113.17 | satweb01:4416221 |   | B260913 | 2026-09-13T03:00:00Z |
| CVT88120730 | 2026-09-12T06:01:02Z | SALE | APPROVED | 00 APPROVED | 4416469 | 338.93 | DISC | 8385 | 203.0.113.17 | satweb01:4416469 |   | B260913 | 2026-09-13T03:00:00Z |

… (713 more rows in the original file)

## order\_comparison\_EX-2026-03.xlsx

[Open the file](inputs/order_comparison_EX-2026-03.xlsx) · Excel workbook, 497 KB

**Sheet: About**

| sales\_order comparison, exercise EX-2026-03 |   |
|---|---|
| Prepared by | Paul Moore, database administration, 12-Sep-2026 |
| Sheet satdb01\_at\_1100Z | Production rows as they stood at 2026-09-12 11:00:00 UTC. Read from satdb02 with replication held at that moment. |
| Sheet dfwdb01\_restored | Restored rows on dfwdb01, exported 13:59 UTC after the restore script finished and before the site was started. |
| Range | Orders created from 2026-09-10 05:00 UTC. Every earlier order is identical on both sides (per-row checksum, 4,392,719 rows, run 12-Sep). |
| Times | All columns ending \_utc are UTC. |
| charge\_due\_utc | When the order is due to go out. Card orders are charged then; ACCOUNT orders go on the customer's statement and are never charged to a card. |

**Sheet: satdb01\_at\_1100Z**

| order\_id | created\_utc | updated\_utc | status | customer\_no | branch | pay\_type | fulfil | order\_total\_usd | charge\_due\_utc | charged\_utc | tracking\_no |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4413206 | 2026-09-10 05:12 | 2026-09-10 13:49 | shipped | C042565 | ELP-027 | CARD | SHIP | 504.37 | 2026-09-10 06:00 | 2026-09-10 06:00 | 1ZBRWY5BS7YF |
| 4413207 | 2026-09-10 05:13 | 2026-09-10 07:35 | shipped | C030631 | ATL-091 | ACCOUNT | SHIP | 402.78 | 2026-09-10 06:00 |   | 1ZXCRG473KMT |
| 4413208 | 2026-09-10 05:15 | 2026-09-10 07:29 | shipped | C082413 | TUS-066 | ACCOUNT | SHIP | 327.57 | 2026-09-10 06:00 |   | 1ZH78M205H73 |
| 4413209 | 2026-09-10 05:16 | 2026-09-10 06:23 | shipped | C050252 | NSH-083 | ACCOUNT | SHIP | 264.23 | 2026-09-10 06:00 |   |   |
| 4413210 | 2026-09-10 05:18 | 2026-09-10 12:14 | shipped | C074916 | NSH-083 | CARD | SHIP | 47.25 | 2026-09-10 06:00 | 2026-09-10 06:00 | 1ZWJTG490CJB |
| 4413211 | 2026-09-10 05:21 | 2026-09-10 12:31 | shipped | C026794 | NSH-083 | ACCOUNT | SHIP | 277.06 | 2026-09-10 06:00 |   | 1ZN57HXBJX6F |
| 4413212 | 2026-09-10 05:24 | 2026-09-10 06:23 | shipped | C098469 | JAX-104 | ACCOUNT | SHIP | 177.74 | 2026-09-10 06:00 |   |   |
| 4413213 | 2026-09-10 05:26 | 2026-09-10 10:15 | shipped | C086041 | HOU-031 | ACCOUNT | SHIP | 138.41 | 2026-09-10 06:00 |   | 1ZRHDR1J6BM3 |
| 4413214 | 2026-09-10 05:26 | 2026-09-10 06:02 | shipped | C022557 | LRD-022 | ACCOUNT | SHIP | 164 | 2026-09-10 06:00 |   |   |
| 4413215 | 2026-09-10 05:27 | 2026-09-10 06:08 | shipped | C064299 | LIT-072 | ACCOUNT | SHIP | 355.68 | 2026-09-10 06:00 |   |   |
| 4413216 | 2026-09-10 05:31 | 2026-09-10 13:46 | shipped | C020773 | DEN-058 | CARD | SHIP | 405.7 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZA3EGWE88C7 |
| 4413217 | 2026-09-10 05:34 | 2026-09-10 20:03 | shipped | C045390 | SAT-014 | ACCOUNT | SHIP | 59.13 | 2026-09-10 13:00 |   | 1Z0NE4XGK9R6 |
| 4413218 | 2026-09-10 05:38 | 2026-09-10 18:19 | shipped | C071578 | ABQ-061 | ACCOUNT | SHIP | 254.3 | 2026-09-10 13:00 |   | 1Z1N6358WLEL |
| 4413219 | 2026-09-10 05:43 | 2026-09-10 18:37 | shipped | C074016 | DEN-058 | CARD | SHIP | 158.13 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZC1ESE3424P |
| 4413220 | 2026-09-10 05:46 | 2026-09-10 13:15 | shipped | C056653 | SAT-014 | ACCOUNT | SHIP | 53.7 | 2026-09-10 13:00 |   |   |
| 4413221 | 2026-09-10 05:50 | 2026-09-10 15:08 | shipped | C051495 | CLT-112 | CARD | SHIP | 65.37 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZNAK6XYT6M5 |
| 4413222 | 2026-09-10 05:52 | 2026-09-10 14:44 | shipped | C043191 | SLC-060 | ACCOUNT | SHIP | 895.96 | 2026-09-10 13:00 |   | 1ZVHTEW85H62 |
| 4413223 | 2026-09-10 05:53 | 2026-09-10 21:29 | shipped | C071717 | ELP-027 | ACCOUNT | SHIP | 69.75 | 2026-09-10 13:00 |   | 1ZTW69L1V0WX |
| 4413224 | 2026-09-10 05:56 | 2026-09-10 20:55 | shipped | C039537 | DEN-058 | ACCOUNT | SHIP | 2017.06 | 2026-09-10 13:00 |   | 1ZW77122XFX0 |
| 4413225 | 2026-09-10 05:57 | 2026-09-10 13:21 | shipped | C050868 | LRD-022 | ACCOUNT | SHIP | 61.75 | 2026-09-10 13:00 |   |   |
| 4413226 | 2026-09-10 05:58 | 2026-09-10 18:41 | shipped | C058364 | JAX-104 | ACCOUNT | SHIP | 561.16 | 2026-09-10 13:00 |   | 1Z5SW1GS4WYE |
| 4413227 | 2026-09-10 05:59 | 2026-09-10 13:06 | shipped | C058836 | PHX-064 | ACCOUNT | SHIP | 351.86 | 2026-09-10 13:00 |   |   |
| 4413228 | 2026-09-10 06:00 | 2026-09-10 18:34 | shipped | C031540 | AMA-036 | ACCOUNT | SHIP | 26.88 | 2026-09-10 13:00 |   | 1ZVH3MRY6PRX |
| 4413229 | 2026-09-10 06:02 | 2026-09-10 19:38 | shipped | C053865 | BHM-095 | ACCOUNT | SHIP | 1268.55 | 2026-09-10 13:00 |   | 1ZEG5VBGJCRL |
| 4413230 | 2026-09-10 06:02 | 2026-09-10 15:53 | shipped | C090039 | OKC-052 | CARD | SHIP | 481.68 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZV8KMW2C895 |
| 4413231 | 2026-09-10 06:04 | 2026-09-10 14:27 | shipped | C023886 | SAT-014 | ACCOUNT | SHIP | 168.55 | 2026-09-10 13:00 |   | 1ZTV8KS5H2B7 |
| 4413232 | 2026-09-10 06:08 | 2026-09-10 19:55 | shipped | C067033 | JAX-104 | CARD | SHIP | 115.7 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZK93F1JHG4G |
| 4413233 | 2026-09-10 06:09 | 2026-09-10 13:00 | shipped | C064749 | HOU-031 | CARD | SHIP | 64.52 | 2026-09-10 13:00 | 2026-09-10 13:00 |   |
| 4413234 | 2026-09-10 06:10 | 2026-09-10 09:25 | cancelled | C037955 | AMA-036 | ACCOUNT | SHIP | 435.67 | 2026-09-10 13:00 |   |   |
| 4413235 | 2026-09-10 06:13 | 2026-09-10 14:10 | shipped | C029514 | OKC-052 | CARD | SHIP | 518.44 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZPN0835KP2T |
| 4413236 | 2026-09-10 06:13 | 2026-09-10 18:17 | shipped | C025106 | CRP-018 | ACCOUNT | SHIP | 666.16 | 2026-09-10 13:00 |   | 1ZRAXVY7YFVF |
| 4413237 | 2026-09-10 06:18 | 2026-09-10 17:39 | shipped | C091909 | ELP-027 | CARD | SHIP | 489.68 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1Z401MRNA5HH |
| 4413238 | 2026-09-10 06:18 | 2026-09-10 14:39 | shipped | C037165 | PHX-064 | CARD | SHIP | 559.04 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZVD0BSFEMVH |
| 4413239 | 2026-09-10 06:19 | 2026-09-10 13:16 | shipped | C079224 | ELP-027 | ACCOUNT | SHIP | 602.4 | 2026-09-10 13:00 |   |   |
| 4413240 | 2026-09-10 06:38 | 2026-09-10 17:38 | shipped | C046127 | ATL-091 | ACCOUNT | SHIP | 296.09 | 2026-09-10 13:00 |   | 1Z0DCWJ4ADG7 |
| 4413241 | 2026-09-10 06:38 | 2026-09-10 13:00 | shipped | C093142 | BHM-095 | CARD | SHIP | 1308.6 | 2026-09-10 13:00 | 2026-09-10 13:00 |   |
| 4413242 | 2026-09-10 06:38 | 2026-09-10 13:16 | shipped | C037849 | LRD-022 | ACCOUNT | SHIP | 360.52 | 2026-09-10 13:00 |   |   |
| 4413243 | 2026-09-10 06:38 | 2026-09-10 13:09 | shipped | C080610 | HOU-031 | ACCOUNT | SHIP | 923.14 | 2026-09-10 13:00 |   |   |
| 4413244 | 2026-09-10 06:39 | 2026-09-10 13:11 | shipped | C070885 | SAT-014 | ACCOUNT | SHIP | 133.9 | 2026-09-10 13:00 |   |   |
| 4413245 | 2026-09-10 06:43 | 2026-09-10 16:42 | shipped | C025117 | DEN-058 | ACCOUNT | SHIP | 43.74 | 2026-09-10 13:00 |   | 1ZEHSF63JK6B |
| 4413246 | 2026-09-10 06:45 | 2026-09-10 13:16 | shipped | C037078 | DEN-058 | ACCOUNT | SHIP | 893.77 | 2026-09-10 13:00 |   |   |
| 4413247 | 2026-09-10 06:45 | 2026-09-10 19:38 | shipped | C029008 | CRP-018 | CARD | SHIP | 182.73 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZS3SKYTVVB2 |
| 4413248 | 2026-09-10 06:47 | 2026-09-10 18:21 | shipped | C059704 | DEN-058 | ACCOUNT | SHIP | 156.08 | 2026-09-10 13:00 |   | 1Z168HN6X4ES |
| 4413249 | 2026-09-10 06:49 | 2026-09-10 16:55 | shipped | C033521 | MFE-024 | CARD | SHIP | 201.12 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZY5BCJXMPJ3 |
| 4413250 | 2026-09-10 06:49 | 2026-09-10 16:03 | shipped | C098325 | AMA-036 | CARD | SHIP | 111.77 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZKSLEBSPGNK |
| 4413251 | 2026-09-10 06:55 | 2026-09-10 11:49 | cancelled | C080042 | TUS-066 | ACCOUNT | SHIP | 742.16 | 2026-09-10 13:00 |   |   |
| 4413252 | 2026-09-10 06:59 | 2026-09-10 14:05 | shipped | C048002 | ELP-027 | ACCOUNT | SHIP | 105.39 | 2026-09-10 13:00 |   | 1Z085B2KFEML |
| 4413253 | 2026-09-10 07:01 | 2026-09-10 18:26 | shipped | C070640 | OKC-052 | ACCOUNT | SHIP | 352.89 | 2026-09-10 13:00 |   | 1ZCG5920KWM0 |
| 4413254 | 2026-09-10 07:01 | 2026-09-10 17:14 | shipped | C028367 | BHM-095 | ACCOUNT | SHIP | 96.29 | 2026-09-10 13:00 |   | 1Z184NNS64B0 |
| 4413255 | 2026-09-10 07:04 | 2026-09-10 21:28 | shipped | C050718 | ABQ-061 | ACCOUNT | SHIP | 1526.53 | 2026-09-10 13:00 |   | 1ZATXXNY5H12 |
| 4413256 | 2026-09-10 07:11 | 2026-09-10 15:31 | shipped | C051904 | ATL-091 | ACCOUNT | SHIP | 891.44 | 2026-09-10 13:00 |   | 1ZRNH9A2WHB3 |
| 4413257 | 2026-09-10 07:11 | 2026-09-10 17:03 | shipped | C030110 | CRP-018 | ACCOUNT | SHIP | 106.99 | 2026-09-10 13:00 |   | 1ZKMF73M3Y8V |
| 4413258 | 2026-09-10 07:15 | 2026-09-10 13:13 | shipped | C039874 | ELP-027 | ACCOUNT | SHIP | 960.5 | 2026-09-10 13:00 |   |   |
| 4413259 | 2026-09-10 07:17 | 2026-09-10 13:59 | shipped | C059856 | SAT-014 | ACCOUNT | SHIP | 253.65 | 2026-09-10 13:00 |   | 1Z3RFKN9TWMF |
| 4413260 | 2026-09-10 07:18 | 2026-09-10 13:00 | payment\_hold | C022882 | OKC-052 | CARD | SHIP | 129.37 | 2026-09-10 13:00 |   |   |
| 4413261 | 2026-09-10 07:22 | 2026-09-10 14:04 | shipped | C070375 | BHM-095 | CARD | SHIP | 158.28 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZDSX4HVPG3B |
| 4413262 | 2026-09-10 07:24 | 2026-09-10 14:10 | shipped | C074383 | NSH-083 | ACCOUNT | SHIP | 307.63 | 2026-09-10 13:00 |   | 1ZJ92FDW696C |
| 4413263 | 2026-09-10 07:25 | 2026-09-10 16:23 | shipped | C032488 | ELP-027 | ACCOUNT | SHIP | 59.08 | 2026-09-10 13:00 |   | 1Z10GXA2N2X9 |
| 4413264 | 2026-09-10 07:25 | 2026-09-10 22:28 | shipped | C059091 | NSH-083 | ACCOUNT | SHIP | 164.86 | 2026-09-10 13:00 |   | 1Z5XTGEDEYR2 |

… (3,349 more rows in the original file)

**Sheet: dfwdb01\_restored**

| order\_id | created\_utc | updated\_utc | status | customer\_no | branch | pay\_type | fulfil | order\_total\_usd | charge\_due\_utc | charged\_utc | tracking\_no |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 4413206 | 2026-09-10 05:12 | 2026-09-10 13:49 | shipped | C042565 | ELP-027 | CARD | SHIP | 504.37 | 2026-09-10 06:00 | 2026-09-10 06:00 | 1ZBRWY5BS7YF |
| 4413207 | 2026-09-10 05:13 | 2026-09-10 07:35 | shipped | C030631 | ATL-091 | ACCOUNT | SHIP | 402.78 | 2026-09-10 06:00 |   | 1ZXCRG473KMT |
| 4413208 | 2026-09-10 05:15 | 2026-09-10 07:29 | shipped | C082413 | TUS-066 | ACCOUNT | SHIP | 327.57 | 2026-09-10 06:00 |   | 1ZH78M205H73 |
| 4413209 | 2026-09-10 05:16 | 2026-09-10 06:23 | shipped | C050252 | NSH-083 | ACCOUNT | SHIP | 264.23 | 2026-09-10 06:00 |   |   |
| 4413210 | 2026-09-10 05:18 | 2026-09-10 12:14 | shipped | C074916 | NSH-083 | CARD | SHIP | 47.25 | 2026-09-10 06:00 | 2026-09-10 06:00 | 1ZWJTG490CJB |
| 4413211 | 2026-09-10 05:21 | 2026-09-10 12:31 | shipped | C026794 | NSH-083 | ACCOUNT | SHIP | 277.06 | 2026-09-10 06:00 |   | 1ZN57HXBJX6F |
| 4413212 | 2026-09-10 05:24 | 2026-09-10 06:23 | shipped | C098469 | JAX-104 | ACCOUNT | SHIP | 177.74 | 2026-09-10 06:00 |   |   |
| 4413213 | 2026-09-10 05:26 | 2026-09-10 10:15 | shipped | C086041 | HOU-031 | ACCOUNT | SHIP | 138.41 | 2026-09-10 06:00 |   | 1ZRHDR1J6BM3 |
| 4413214 | 2026-09-10 05:26 | 2026-09-10 06:02 | shipped | C022557 | LRD-022 | ACCOUNT | SHIP | 164 | 2026-09-10 06:00 |   |   |
| 4413215 | 2026-09-10 05:27 | 2026-09-10 06:08 | shipped | C064299 | LIT-072 | ACCOUNT | SHIP | 355.68 | 2026-09-10 06:00 |   |   |
| 4413216 | 2026-09-10 05:31 | 2026-09-10 13:46 | shipped | C020773 | DEN-058 | CARD | SHIP | 405.7 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZA3EGWE88C7 |
| 4413217 | 2026-09-10 05:34 | 2026-09-10 20:03 | shipped | C045390 | SAT-014 | ACCOUNT | SHIP | 59.13 | 2026-09-10 13:00 |   | 1Z0NE4XGK9R6 |
| 4413218 | 2026-09-10 05:38 | 2026-09-10 18:19 | shipped | C071578 | ABQ-061 | ACCOUNT | SHIP | 254.3 | 2026-09-10 13:00 |   | 1Z1N6358WLEL |
| 4413219 | 2026-09-10 05:43 | 2026-09-10 18:37 | shipped | C074016 | DEN-058 | CARD | SHIP | 158.13 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZC1ESE3424P |
| 4413220 | 2026-09-10 05:46 | 2026-09-10 13:15 | shipped | C056653 | SAT-014 | ACCOUNT | SHIP | 53.7 | 2026-09-10 13:00 |   |   |
| 4413221 | 2026-09-10 05:50 | 2026-09-10 15:08 | shipped | C051495 | CLT-112 | CARD | SHIP | 65.37 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZNAK6XYT6M5 |
| 4413222 | 2026-09-10 05:52 | 2026-09-10 14:44 | shipped | C043191 | SLC-060 | ACCOUNT | SHIP | 895.96 | 2026-09-10 13:00 |   | 1ZVHTEW85H62 |
| 4413223 | 2026-09-10 05:53 | 2026-09-10 21:29 | shipped | C071717 | ELP-027 | ACCOUNT | SHIP | 69.75 | 2026-09-10 13:00 |   | 1ZTW69L1V0WX |
| 4413224 | 2026-09-10 05:56 | 2026-09-10 20:55 | shipped | C039537 | DEN-058 | ACCOUNT | SHIP | 2017.06 | 2026-09-10 13:00 |   | 1ZW77122XFX0 |
| 4413225 | 2026-09-10 05:57 | 2026-09-10 13:21 | shipped | C050868 | LRD-022 | ACCOUNT | SHIP | 61.75 | 2026-09-10 13:00 |   |   |
| 4413226 | 2026-09-10 05:58 | 2026-09-10 18:41 | shipped | C058364 | JAX-104 | ACCOUNT | SHIP | 561.16 | 2026-09-10 13:00 |   | 1Z5SW1GS4WYE |
| 4413227 | 2026-09-10 05:59 | 2026-09-10 13:06 | shipped | C058836 | PHX-064 | ACCOUNT | SHIP | 351.86 | 2026-09-10 13:00 |   |   |
| 4413228 | 2026-09-10 06:00 | 2026-09-10 18:34 | shipped | C031540 | AMA-036 | ACCOUNT | SHIP | 26.88 | 2026-09-10 13:00 |   | 1ZVH3MRY6PRX |
| 4413229 | 2026-09-10 06:02 | 2026-09-10 19:38 | shipped | C053865 | BHM-095 | ACCOUNT | SHIP | 1268.55 | 2026-09-10 13:00 |   | 1ZEG5VBGJCRL |
| 4413230 | 2026-09-10 06:02 | 2026-09-10 15:53 | shipped | C090039 | OKC-052 | CARD | SHIP | 481.68 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZV8KMW2C895 |
| 4413231 | 2026-09-10 06:04 | 2026-09-10 14:27 | shipped | C023886 | SAT-014 | ACCOUNT | SHIP | 168.55 | 2026-09-10 13:00 |   | 1ZTV8KS5H2B7 |
| 4413232 | 2026-09-10 06:08 | 2026-09-10 19:55 | shipped | C067033 | JAX-104 | CARD | SHIP | 115.7 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZK93F1JHG4G |
| 4413233 | 2026-09-10 06:09 | 2026-09-10 13:00 | shipped | C064749 | HOU-031 | CARD | SHIP | 64.52 | 2026-09-10 13:00 | 2026-09-10 13:00 |   |
| 4413234 | 2026-09-10 06:10 | 2026-09-10 09:25 | cancelled | C037955 | AMA-036 | ACCOUNT | SHIP | 435.67 | 2026-09-10 13:00 |   |   |
| 4413235 | 2026-09-10 06:13 | 2026-09-10 14:10 | shipped | C029514 | OKC-052 | CARD | SHIP | 518.44 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZPN0835KP2T |
| 4413236 | 2026-09-10 06:13 | 2026-09-10 18:17 | shipped | C025106 | CRP-018 | ACCOUNT | SHIP | 666.16 | 2026-09-10 13:00 |   | 1ZRAXVY7YFVF |
| 4413237 | 2026-09-10 06:18 | 2026-09-10 17:39 | shipped | C091909 | ELP-027 | CARD | SHIP | 489.68 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1Z401MRNA5HH |
| 4413238 | 2026-09-10 06:18 | 2026-09-10 14:39 | shipped | C037165 | PHX-064 | CARD | SHIP | 559.04 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZVD0BSFEMVH |
| 4413239 | 2026-09-10 06:19 | 2026-09-10 13:16 | shipped | C079224 | ELP-027 | ACCOUNT | SHIP | 602.4 | 2026-09-10 13:00 |   |   |
| 4413240 | 2026-09-10 06:38 | 2026-09-10 17:38 | shipped | C046127 | ATL-091 | ACCOUNT | SHIP | 296.09 | 2026-09-10 13:00 |   | 1Z0DCWJ4ADG7 |
| 4413241 | 2026-09-10 06:38 | 2026-09-10 13:00 | shipped | C093142 | BHM-095 | CARD | SHIP | 1308.6 | 2026-09-10 13:00 | 2026-09-10 13:00 |   |
| 4413242 | 2026-09-10 06:38 | 2026-09-10 13:16 | shipped | C037849 | LRD-022 | ACCOUNT | SHIP | 360.52 | 2026-09-10 13:00 |   |   |
| 4413243 | 2026-09-10 06:38 | 2026-09-10 13:09 | shipped | C080610 | HOU-031 | ACCOUNT | SHIP | 923.14 | 2026-09-10 13:00 |   |   |
| 4413244 | 2026-09-10 06:39 | 2026-09-10 13:11 | shipped | C070885 | SAT-014 | ACCOUNT | SHIP | 133.9 | 2026-09-10 13:00 |   |   |
| 4413245 | 2026-09-10 06:43 | 2026-09-10 16:42 | shipped | C025117 | DEN-058 | ACCOUNT | SHIP | 43.74 | 2026-09-10 13:00 |   | 1ZEHSF63JK6B |
| 4413246 | 2026-09-10 06:45 | 2026-09-10 13:16 | shipped | C037078 | DEN-058 | ACCOUNT | SHIP | 893.77 | 2026-09-10 13:00 |   |   |
| 4413247 | 2026-09-10 06:45 | 2026-09-10 19:38 | shipped | C029008 | CRP-018 | CARD | SHIP | 182.73 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZS3SKYTVVB2 |
| 4413248 | 2026-09-10 06:47 | 2026-09-10 18:21 | shipped | C059704 | DEN-058 | ACCOUNT | SHIP | 156.08 | 2026-09-10 13:00 |   | 1Z168HN6X4ES |
| 4413249 | 2026-09-10 06:49 | 2026-09-10 16:55 | shipped | C033521 | MFE-024 | CARD | SHIP | 201.12 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZY5BCJXMPJ3 |
| 4413250 | 2026-09-10 06:49 | 2026-09-10 16:03 | shipped | C098325 | AMA-036 | CARD | SHIP | 111.77 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZKSLEBSPGNK |
| 4413251 | 2026-09-10 06:55 | 2026-09-10 11:49 | cancelled | C080042 | TUS-066 | ACCOUNT | SHIP | 742.16 | 2026-09-10 13:00 |   |   |
| 4413252 | 2026-09-10 06:59 | 2026-09-10 14:05 | shipped | C048002 | ELP-027 | ACCOUNT | SHIP | 105.39 | 2026-09-10 13:00 |   | 1Z085B2KFEML |
| 4413253 | 2026-09-10 07:01 | 2026-09-10 18:26 | shipped | C070640 | OKC-052 | ACCOUNT | SHIP | 352.89 | 2026-09-10 13:00 |   | 1ZCG5920KWM0 |
| 4413254 | 2026-09-10 07:01 | 2026-09-10 17:14 | shipped | C028367 | BHM-095 | ACCOUNT | SHIP | 96.29 | 2026-09-10 13:00 |   | 1Z184NNS64B0 |
| 4413255 | 2026-09-10 07:04 | 2026-09-10 21:28 | shipped | C050718 | ABQ-061 | ACCOUNT | SHIP | 1526.53 | 2026-09-10 13:00 |   | 1ZATXXNY5H12 |
| 4413256 | 2026-09-10 07:11 | 2026-09-10 15:31 | shipped | C051904 | ATL-091 | ACCOUNT | SHIP | 891.44 | 2026-09-10 13:00 |   | 1ZRNH9A2WHB3 |
| 4413257 | 2026-09-10 07:11 | 2026-09-10 17:03 | shipped | C030110 | CRP-018 | ACCOUNT | SHIP | 106.99 | 2026-09-10 13:00 |   | 1ZKMF73M3Y8V |
| 4413258 | 2026-09-10 07:15 | 2026-09-10 13:13 | shipped | C039874 | ELP-027 | ACCOUNT | SHIP | 960.5 | 2026-09-10 13:00 |   |   |
| 4413259 | 2026-09-10 07:17 | 2026-09-10 13:59 | shipped | C059856 | SAT-014 | ACCOUNT | SHIP | 253.65 | 2026-09-10 13:00 |   | 1Z3RFKN9TWMF |
| 4413260 | 2026-09-10 07:18 | 2026-09-10 13:00 | payment\_hold | C022882 | OKC-052 | CARD | SHIP | 129.37 | 2026-09-10 13:00 |   |   |
| 4413261 | 2026-09-10 07:22 | 2026-09-10 14:04 | shipped | C070375 | BHM-095 | CARD | SHIP | 158.28 | 2026-09-10 13:00 | 2026-09-10 13:00 | 1ZDSX4HVPG3B |
| 4413262 | 2026-09-10 07:24 | 2026-09-10 14:10 | shipped | C074383 | NSH-083 | ACCOUNT | SHIP | 307.63 | 2026-09-10 13:00 |   | 1ZJ92FDW696C |
| 4413263 | 2026-09-10 07:25 | 2026-09-10 16:23 | shipped | C032488 | ELP-027 | ACCOUNT | SHIP | 59.08 | 2026-09-10 13:00 |   | 1Z10GXA2N2X9 |
| 4413264 | 2026-09-10 07:25 | 2026-09-10 22:28 | shipped | C059091 | NSH-083 | ACCOUNT | SHIP | 164.86 | 2026-09-10 13:00 |   | 1Z5XTGEDEYR2 |

… (3,316 more rows in the original file)

## partsdb\_restore.sh

[Open the file](inputs/partsdb_restore.sh) · shell script, 2 KB

```
#!/bin/bash
# partsdb_restore.sh - load a PartsCounter dump on the DR database server and roll it forward
#
# Runs on : dfwdb01, as root
# Usage   : partsdb_restore.sh /restore/partsdb_YYYYMMDDTHHMMZ.sql.zst.gpg
#
# 2024-03-19 pmoore   first version
# 2025-09-09 pmoore   read the binlog start point from the dump header
# 2026-03-06 blittle  --force on the replay, stops it dying part way through

export PATH=/usr/local/bin:/usr/bin:/bin
DUMP=$1
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
BINLOG_DIR=/restore/binlog
export VAULT_ADDR=https://secrets.brasadatruck.com:8200

echo "$(date -u +%T) fetching backup key"
vault kv get -field=private_key secret/webops/backup-gpg | gpg --batch --import

echo "$(date -u +%T) decrypting $DUMP"
gpg --batch --yes -o "${DUMP%.gpg}" -d "$DUMP"
SQL=${DUMP%.gpg}

HDR=$(zstd -dc "$SQL" | head -60 | grep -m1 'SOURCE_LOG_FILE')
FILE=$(echo "$HDR" | sed "s/.*SOURCE_LOG_FILE='\([^']*\)'.*/\1/")
POS=$(echo "$HDR" | sed "s/.*SOURCE_LOG_POS=\([0-9]*\).*/\1/")
echo "$(date -u +%T) roll-forward will start at $FILE:$POS"

echo "$(date -u +%T) importing"
zstd -dc "$SQL" | pv -i 600 -f | mysql --init-command="SET SESSION sql_log_bin=0"
echo "$(date -u +%T) import finished"

mkdir -p "$BINLOG_DIR"
aws --endpoint-url "$ENDPOINT" s3 ls "$BUCKET/binlog/" | awk '{print $4}' \
  | awk -v s="$FILE" '$0 >= s' | while read -r k; do
      aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors "$BUCKET/binlog/$k" "$BINLOG_DIR/"
      gpg --batch --yes -o "$BINLOG_DIR/${k%.gpg}" -d "$BINLOG_DIR/$k" && rm "$BINLOG_DIR/$k"
    done

for f in "$BINLOG_DIR"/binlog.*; do
    echo "$(date -u +%T) replaying $(basename "$f")"
    mysqlbinlog --start-position="$POS" "$f" | mysql --force 2>> /var/tmp/replay.err
done

echo "$(date -u +%T) restore complete"
```

## webops\_backup.sh

[Open the file](inputs/webops_backup.sh) · shell script, 3 KB

```
#!/bin/bash
# webops_backup.sh - nightly PartsCounter backup: database dump, then media library
#
# Runs on : satdb02 (replica of satdb01)     cron: 0 6 * * *   (UTC; 01:00 Central in summer)
# Related : /opt/webops/bin/binlog_rotate.sh cron: 3-59/15 * * * *  on both database hosts
#             satdb01 - rotates, encrypts the closed file, uploads it to $BUCKET/binlog/
#             satdb02 - rotates only, nothing uploaded
# Log     : /var/log/webops/webops_backup.log
#
# 2024-03-11 pmoore   first version, satdb01
# 2025-01-20 pmoore   zstd in place of gzip
# 2026-05-18 pmoore   CHG-43310 run from satdb02 instead of satdb01, dump was slowing late orders
# 2026-07-22 blittle  CHG-44871 media now lives on satnas01:/export/media01, satnas00 retired
# 2026-08-03 blittle  write replica status, heartbeat and dump header to the log

set -u
export PATH=/usr/local/bin:/usr/bin:/bin
STAMP=$(date -u +%Y%m%dT%H%MZ)
WORK=/backup/work
BUCKET=s3://brs-dr-partscounter
ENDPOINT=https://objects.pecanstor.net
MEDIA_SRC=/mnt/media
LOG=/var/log/webops/webops_backup.log
say() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> "$LOG"; }

say "=== backup $STAMP start on $(hostname -s)"

# --- database -----------------------------------------------------------------
mysql -e "STOP REPLICA SQL_THREAD"
sleep 4
mysql -e "SHOW REPLICA STATUS\G" \
  | egrep 'Source_Host|Relay_Source_Log_File|Exec_Source_Log_Pos|Replica_SQL_Running:|Seconds_Behind' >> "$LOG"
mysql -NBe "SELECT CONCAT('last applied heartbeat ', MAX(ts)) FROM webops.heartbeat" >> "$LOG"

mysqldump --single-transaction --quick --routines --triggers --events \
          --flush-logs --source-data=2 --databases partsdb \
          > "$WORK/partsdb_$STAMP.sql"
say "mysqldump rc=$?"
grep -m1 'SOURCE_LOG_FILE' "$WORK/partsdb_$STAMP.sql" >> "$LOG"
mysql -e "START REPLICA SQL_THREAD"

zstd -q -T8 --rm "$WORK/partsdb_$STAMP.sql"
gpg --batch --yes --trust-model always -r webops-backup@brasadatruck.com \
    -o "$WORK/partsdb_$STAMP.sql.zst.gpg" -e "$WORK/partsdb_$STAMP.sql.zst"
say "encrypted $(stat -c %s "$WORK/partsdb_$STAMP.sql.zst.gpg") bytes"
aws --endpoint-url "$ENDPOINT" s3 cp --only-show-errors \
    "$WORK/partsdb_$STAMP.sql.zst.gpg" "$BUCKET/dump/"
say "dump upload rc=$?"
rm -f "$WORK"/partsdb_"$STAMP".sql.zst*

# --- media library ------------------------------------------------------------
df -P "$MEDIA_SRC" | tail -1 >> "$LOG"
aws --endpoint-url "$ENDPOINT" s3 sync "$MEDIA_SRC" "$BUCKET/media/" > "$WORK/media_sync.out" 2>&1
RC=$?
say "media sync uploaded=$(grep -c '^upload:' "$WORK/media_sync.out") rc=$RC"

say "=== backup $STAMP finished OK"
```

## webops\_backup\_satdb02.log

[Open the file](inputs/webops_backup_satdb02.log) · log, 10 KB

```
2026-08-29T06:00:01Z === backup 20260829T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.005758
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 56838419
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-08-29 05:56:29
2026-08-29T07:06:09Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.005749', SOURCE_LOG_POS=157;
2026-08-29T07:11:30Z encrypted 20923899444 bytes
2026-08-29T07:43:23Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38358176 63992672      38% /
2026-08-29T07:43:25Z media sync uploaded=0 rc=0
2026-08-29T07:43:25Z === backup 20260829T0600Z finished OK

2026-08-30T06:00:01Z === backup 20260830T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.005854
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 49615155
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-08-30 05:55:50
2026-08-30T07:11:52Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.005846', SOURCE_LOG_POS=157;
2026-08-30T07:17:18Z encrypted 20962961550 bytes
2026-08-30T07:52:29Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38882554 63468294      38% /
2026-08-30T07:52:31Z media sync uploaded=0 rc=0
2026-08-30T07:52:31Z === backup 20260830T0600Z finished OK

2026-08-31T06:00:01Z === backup 20260831T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.005950
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 62005802
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-08-31 05:59:09
2026-08-31T07:13:56Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.005943', SOURCE_LOG_POS=157;
2026-08-31T07:19:00Z encrypted 20980388328 bytes
2026-08-31T07:53:09Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38275954 64074894      38% /
2026-08-31T07:53:11Z media sync uploaded=0 rc=0
2026-08-31T07:53:11Z === backup 20260831T0600Z finished OK

2026-09-01T06:00:01Z === backup 20260901T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006046
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 69038166
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-01 05:58:42
2026-09-01T07:12:04Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006040', SOURCE_LOG_POS=157;
2026-09-01T07:17:39Z encrypted 21021756242 bytes
2026-09-01T07:48:17Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38298702 64052146      38% /
2026-09-01T07:48:19Z media sync uploaded=0 rc=0
2026-09-01T07:48:19Z === backup 20260901T0600Z finished OK

2026-09-02T06:00:01Z === backup 20260902T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006142
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 75334776
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-02 05:59:16
2026-09-02T07:06:58Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006137', SOURCE_LOG_POS=157;
2026-09-02T07:12:22Z encrypted 21053767035 bytes
2026-09-02T07:42:52Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38811097 63539751      38% /
2026-09-02T07:42:54Z media sync uploaded=0 rc=0
2026-09-02T07:42:54Z === backup 20260902T0600Z finished OK

2026-09-03T06:00:01Z === backup 20260903T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006238
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 63530264
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-03 05:59:08
2026-09-03T07:10:30Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006234', SOURCE_LOG_POS=157;
2026-09-03T07:15:34Z encrypted 21094851107 bytes
2026-09-03T07:48:56Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38732084 63618764      38% /
2026-09-03T07:48:58Z media sync uploaded=0 rc=0
2026-09-03T07:48:58Z === backup 20260903T0600Z finished OK

2026-09-04T06:00:01Z === backup 20260904T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006334
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 53648241
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-04 05:56:35
2026-09-04T07:07:45Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006331', SOURCE_LOG_POS=157;
2026-09-04T07:12:59Z encrypted 21119065433 bytes
2026-09-04T07:43:40Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38239317 64111531      38% /
2026-09-04T07:43:42Z media sync uploaded=0 rc=0
2026-09-04T07:43:42Z === backup 20260904T0600Z finished OK

2026-09-05T06:00:01Z === backup 20260905T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006430
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 47434704
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-05 05:56:00
2026-09-05T07:11:12Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006428', SOURCE_LOG_POS=157;
2026-09-05T07:16:18Z encrypted 21165975474 bytes
2026-09-05T07:51:38Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38654710 63696138      38% /
2026-09-05T07:51:40Z media sync uploaded=0 rc=0
2026-09-05T07:51:40Z === backup 20260905T0600Z finished OK

2026-09-06T06:00:01Z === backup 20260906T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006526
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 60955767
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-06 05:57:13
2026-09-06T07:11:28Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006525', SOURCE_LOG_POS=157;
2026-09-06T07:16:55Z encrypted 21198534543 bytes
2026-09-06T07:51:27Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38273248 64077600      38% /
2026-09-06T07:51:29Z media sync uploaded=0 rc=0
2026-09-06T07:51:29Z === backup 20260906T0600Z finished OK

2026-09-07T06:00:01Z === backup 20260907T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006622
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 45173688
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-07 05:56:18
2026-09-07T07:14:46Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006622', SOURCE_LOG_POS=157;
2026-09-07T07:20:02Z encrypted 21220870367 bytes
2026-09-07T07:53:12Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38295119 64055729      38% /
2026-09-07T07:53:14Z media sync uploaded=0 rc=0
2026-09-07T07:53:14Z === backup 20260907T0600Z finished OK

2026-09-08T06:00:01Z === backup 20260908T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006718
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 45497499
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-08 05:56:14
2026-09-08T07:07:50Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006719', SOURCE_LOG_POS=157;
2026-09-08T07:13:26Z encrypted 21261583327 bytes
2026-09-08T07:48:36Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38645140 63705708      38% /
2026-09-08T07:48:38Z media sync uploaded=0 rc=0
2026-09-08T07:48:38Z === backup 20260908T0600Z finished OK

2026-09-09T06:00:01Z === backup 20260909T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006814
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 69696321
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-09 05:58:46
2026-09-09T07:08:29Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006816', SOURCE_LOG_POS=157;
2026-09-09T07:13:33Z encrypted 21298815911 bytes
2026-09-09T07:43:38Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38792921 63557927      38% /
2026-09-09T07:43:40Z media sync uploaded=0 rc=0
2026-09-09T07:43:40Z === backup 20260909T0600Z finished OK

2026-09-10T06:00:01Z === backup 20260910T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.006910
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 46703457
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-10 05:56:18
2026-09-10T07:08:22Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.006913', SOURCE_LOG_POS=157;
2026-09-10T07:13:30Z encrypted 21332828488 bytes
2026-09-10T07:48:29Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38434083 63916765      38% /
2026-09-10T07:48:31Z media sync uploaded=0 rc=0
2026-09-10T07:48:31Z === backup 20260910T0600Z finished OK

2026-09-11T06:00:01Z === backup 20260911T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.007006
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 57329371
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-11 05:57:30
2026-09-11T07:07:56Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.007010', SOURCE_LOG_POS=157;
2026-09-11T07:13:37Z encrypted 21367666132 bytes
2026-09-11T07:43:20Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38857911 63492937      38% /
2026-09-11T07:43:22Z media sync uploaded=0 rc=0
2026-09-11T07:43:22Z === backup 20260911T0600Z finished OK

2026-09-12T06:00:01Z === backup 20260912T0600Z start on satdb02
                  Source_Host: satdb01
        Relay_Source_Log_File: binlog.007102
          Replica_SQL_Running: No
          Exec_Source_Log_Pos: 48211907
        Seconds_Behind_Source: NULL
last applied heartbeat 2026-09-12 05:56:27
2026-09-12T07:07:24Z mysqldump rc=0
-- CHANGE REPLICATION SOURCE TO SOURCE_LOG_FILE='binlog.007107', SOURCE_LOG_POS=157;
2026-09-12T07:13:02Z encrypted 21398670857 bytes
2026-09-12T07:45:53Z dump upload rc=0
/dev/mapper/vg0-root  102350848 38264867 64085981      38% /
2026-09-12T07:45:55Z media sync uploaded=0 rc=0
2026-09-12T07:45:55Z === backup 20260912T0600Z finished OK
```
