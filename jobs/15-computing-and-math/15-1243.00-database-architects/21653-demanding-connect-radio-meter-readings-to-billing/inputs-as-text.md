# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-02-11\_Thompson\_hourly\_readings.eml

[Open the file](inputs/2026-02-11_Thompson_hourly_readings.eml) · email, 1 KB

```
From: Dana Thompson <dthompson@cypertbayouwater.org>
To: Rosemary Perry <rosemary@palarmcreekbilling.com>
Date: Wed, 11 Feb 2026 16:42:00 -0600
Subject: Hourly readings and first radio bills

Rosemary,

Board met last night. Two things for you.

1. Hourly readings. The board voted that we keep every hourly reading off every radio meter for 36 months. Half the fights we have are over leaks and people want to see the hours. I told them you would hold it for us. We need to be able to pull up one service for any month in that window while the member is on the phone. Daily totals will not do, the board asked me that straight out and I said hourly.

2. First bills off the radios. The January ones were keyed in by hand from the RegiLink screen and I had a couple of calls, nothing big. I would rather hold a bill than send a wrong one, but I do not want to see fifty held. We only have Ryan to go out and look at meters and he can do maybe a dozen a week on top of his regular work.

Tell me in plain terms which ones you need him to look at and what he is looking for.

Dana Thompson
Manager, Cypert Bayou Water Association
501-555-0148
```

## 2026-02-17\_Sims\_extracts.eml

[Open the file](inputs/2026-02-17_Sims_extracts.eml) · email, 2 KB

```
From: Keoni Sims <keoni@palarmcreekbilling.com>
To: Opal Luna <opal@palarmcreekbilling.com>
Cc: Rosemary Perry <rosemary@palarmcreekbilling.com>
Date: Tue, 17 Feb 2026 13:48:00 -0600
Subject: Extracts for CBWA

Opal,

Everything is in the folder. What you have:

- tapledger_extract: SVC_LOC, MTR and READ_HIST for CBWA, pulled about 1 pm today. Names and account numbers left out. READ_HIST runs January 2025 to January 2026.
- tapledger_schema_extract.sql: the reading tables and procs, straight from their release. Same on the test copy.
- rl_endpoint and rl_interval: from RL_EXCHANGE, columns as in the Sorrel dictionary. The full interval table was too big to mail, so I kept every row from 6 am on the 15th to 1 pm on the 16th our time, and before and after that one reading a day per radio. Where a radio has stopped reading I also kept its last real reading if it is still in the table. Nothing else is taken out.
- handheld_reads: Sean's hand reads, the meters Saline Fork has not got to. DIALS is the moving digits.
- changeout_log: Saline Fork's log through this morning. Second tab is the walk-behind Tyrone and Ryan did in January.

In-cycle meter changes have not been touched in TapLedger. The January changes and everything before are in. January radio readings were keyed off the RegiLink screen by us.

The test copy is on the same instance, TAPLEDGER_TEST. Same collation and everything as live. I will run your script with sqlcmd from the server, I do not have Management Studio on there.

Keoni
```

## CBWA\_Billing\_Rules\_Part\_C.pdf

[Open the file](inputs/CBWA_Billing_Rules_Part_C.pdf) · PDF, 3 KB

```
CBWA Rules for Metering and Billing  -  Part C  -  adopted 18 Nov 2025
1
Cypert Bayou Water Association
Rules for Metering and Billing
Adopted by the Board 18 November 2025. Effective with bills dated on or after 1 December 2025. Part C,
Readings and Bills (extract).
C-1. Billing period
The billing period closes at midnight, Central time, at the end of the 15th day of each month. All services are
billed for the same period.
C-2. Radio-read meters
The billing reading is the last reading taken by the meter at or before the close of the period. If the radio has no
reading at the close, the last actual reading may be used if it was taken no more than three days before the
close, and the bill shows the date it was taken. A value supplied by the reading system in place of a missing
reading is not an actual reading.
C-3. Hand-read meters
A reading taken by hand within three days either side of the 15th is the reading for the period. A reading made
by a contractor when removing a meter counts as a hand reading.
C-4. Meters changed during a period
Use for the period is the use on the old meter to the time it was removed plus the use on the new meter from
the time it was set. One bill is issued.
C-5. Estimated bills
(a) If there is no reading under C-2 or C-3, the bill may be estimated. The estimate is the average of the total
use of the service in its last three billing periods that closed on an actual reading.
(b) No service may be estimated for more than two periods running. After that the bill is held until the meter has
been read.
(c) An estimated bill is marked as estimated, and the next actual reading corrects it.
C-6. Readings in doubt
(a) A reading that is in doubt is not billed until it has been checked at the meter. The Association will make the
check within five working days. The bill is held meanwhile and no late charge applies.
(b) Use of more than five times the service's average for the previous 12 months is checked before billing.
Where the hourly record of a radio-read meter shows the water passed, that is a sufficient check. The bill goes
out as read and the member is told within two working days.
C-7. Correcting bills
A member billed on a wrong reading is rebilled for each period affected, whether the error was in favor of the
member or the Association. No interest is charged or paid.
C-8. Inactive services
An inactive service is not billed. Water passing at an inactive service is reported to the Manager.
Certified a true extract: Dana Thompson, Manager, 1 December 2025
```

## PCB-SQL01\_instance\_facts.txt

[Open the file](inputs/PCB-SQL01_instance_facts.txt) · text, 3 KB

```
PCB-SQL01  instance facts                         run by ksims  2026-02-17 13:22
==============================================================================

1> SELECT SERVERPROPERTY(...)
  ServerName          PCB-SQL01\SQLEXPRESS
  Edition             Express Edition (64-bit)
  EngineEdition       4
  ProductVersion      15.0.4430.1
  ProductLevel        RTM
  Collation           SQL_Latin1_General_CP1_CI_AS
  IsIntegratedSecOnly 1

2> sys.databases
  name          collation_name                  compat  recovery  rcsi  auto_close
  ------------  ------------------------------  ------  --------  ----  ----------
  master        SQL_Latin1_General_CP1_CI_AS    150     SIMPLE    0     0
  tempdb        SQL_Latin1_General_CP1_CI_AS    150     SIMPLE    0     0
  model         SQL_Latin1_General_CP1_CI_AS    150     SIMPLE    0     0
  msdb          SQL_Latin1_General_CP1_CI_AS    150     SIMPLE    0     0
  TAPLEDGER     Latin1_General_BIN              150     SIMPLE    0     0
  RL_EXCHANGE   Latin1_General_100_CS_AS        150     SIMPLE    1     0
  TAPLEDGER_TEST Latin1_General_BIN             150     SIMPLE    0     0

3> data files                        size_mb   used_mb   growth
  TAPLEDGER     TapLedger_Data       8714      8391      64 MB
  TAPLEDGER     TapLedger_Log        1024      37        64 MB
  RL_EXCHANGE   RLX_Data             128       71        64 MB
  RL_EXCHANGE   RLX_Log              256       12        64 MB
  TAPLEDGER_TEST TapLedger_Data      8714      8388      64 MB   (restored 2026-02-16)

   TAPLEDGER used_mb on 2025-02-17 was 7560   (from backup report)

4> sys.configurations (non-default)
  max server memory (MB)      4096
  xp_cmdshell                 0
  clr enabled                 0

5> host
  Windows Server 2022 Standard, 8 vCPU, 32 GB RAM
  D: (SQL data)    931 GB, 688 GB free
  E: (backups)     1.8 TB, 1.1 TB free
  Time zone        (UTC-06:00) Central Time (US & Canada), DST on

6> Task Scheduler, folder \PCB, local time
  Task                       Trigger                               Run as            Last run duration
  -------------------------  ------------------------------------  ----------------  -----------------
  RegiLink Agent             daily 00:20, repeat every 4 h         PCB\svc_rlagent   00:11:48
  TapLedger Nightly Maint    daily 01:00                           PCB\svc_tapl      01:36:10
  Backup - all databases     daily 03:00                           PCB\svc_backup    00:24:33
  Backup copy offsite        daily 05:30                           PCB\svc_backup    00:41:02

7> Windows accounts with SQL logins
  PCB\svc_rlagent    db_owner on RL_EXCHANGE
  PCB\svc_tapl       db_owner on TAPLEDGER, TAPLEDGER_TEST
  PCB\svc_backup     sysadmin
  PCB\rperry         sysadmin
  PCB\ksims          sysadmin
  PCB\svc_bridge     (new, no database access yet)
```

## RegiLink\_Exchange\_Data\_Dictionary.docx

[Open the file](inputs/RegiLink_Exchange_Data_Dictionary.docx) · Word document, 38 KB

#### RegiLink Exchange Database

Sorrel Metering \| Data dictionary for customer-side copy, agent version 5.3 \| October 2025

##### 1. What it is

The RegiLink agent copies your meters and readings from the hosted RegiLink head-end into a SQL Server database at your site named RL_EXCHANGE. The agent owns the database. Customer logins have read access. Objects added to RL_EXCHANGE are removed when the agent is updated.

All times in RL_EXCHANGE are UTC.

##### 2. RL_INTERVAL

One row per hourly reading per radio. Primary key SYNC_SEQ.

| **Column**  | **Type**     | **Meaning**                                                                                                                                                                    |
|-------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SYNC_SEQ    | bigint       | Number given to the row as it is written by the agent. Always increasing. Not continuous.                                                                                      |
| ENDPOINT_ID | varchar(10)  | Radio.                                                                                                                                                                         |
| READ_TS     | datetime2(0) | Time the radio read the register. Each radio keeps its own minute past the hour.                                                                                               |
| REG_COUNT   | bigint       | Register count, 0 to 999,999,999. Multiply by RL_MODEL.GAL_PER_COUNT for gallons.                                                                                              |
| REV         | tinyint      | 1 for the first value sent. If RegiLink corrects a reading it sends a further row with the same ENDPOINT_ID and READ_TS and the next REV. Earlier rows are left in place.      |
| QFLAG       | tinyint      | Bit field. 1 battery low. 2 tilt or tamper. 4 no reading received, value filled in by the head-end from recent flow. 8 clock corrected or value re-sent. Bits can be combined. |
| LANDED_TS   | datetime2(0) | Time the agent wrote the row.                                                                                                                                                  |

Radios store readings when out of contact and send them when contact returns, so readings can land up to 30 days after they were taken. When real readings arrive for hours already filled in, they come as the next REV. The agent deletes rows each night once READ_TS is more than 45 days old. Deleted rows are not re-sent.

##### 3. RL_ENDPOINT

Which radio is on which meter. One row per assignment. A replaced radio leaves its old row in place, closed off. The replacement radio reads the same register, so the count carries on.

| **Column**                  | **Type**     | **Meaning**                                          |
|-----------------------------|--------------|------------------------------------------------------|
| ENDPOINT_ID                 | varchar(10)  | Radio. Leading zero is significant.                  |
| METER_SERIAL                | varchar(10)  | Meter serial, digits only, from the installer scan.  |
| MODEL_CD                    | varchar(8)   | Meter model, set when the assignment is created.     |
| ASSIGNED_FROM / ASSIGNED_TO | datetime2(0) | UTC. ASSIGNED_TO is null for the current assignment. |
| STATUS                      | varchar(8)   | ACTIVE or RETIRED.                                   |

##### 4. RL_MODEL

| **MODEL_CD** | **Meter**    | **GAL_PER_COUNT** | **Display**                             |
|--------------|--------------|-------------------|-----------------------------------------|
| SR-058       | 5/8 x 3/4 in | 0.1               | 9 digits, last digit tenths of a gallon |
| SR-100       | 1 in         | 1                 | 9 digits, whole gallons                 |
| SR-200       | 2 in         | 10                | 9 digits plus one painted zero          |

Radios are switched on at the supply yard and report the standing count until the meter is in service. Meters leave the factory with a few gallons of test water on the register.

##### 5. Agent schedule

The agent runs every four hours and takes up to 15 minutes. The schedule is set in Windows Task Scheduler on the host.

## TapLedger\_9.2\_Interface\_Guide.pdf

[Open the file](inputs/TapLedger_9.2_Interface_Guide.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Corbett Municipal Systems  -  IG-92-04
1
TapLedger 9.2 Interface Guide
Corbett Municipal Systems, Inc.  |  Document IG-92-04, revised August 2025  |  For licensed sites and their
integrators
1. Scope
This guide covers loading meter readings from an outside product into TapLedger and the places where a site
may extend TapLedger. It applies to the SQL Server edition, releases 9.0 to 9.2. Table and procedure
definitions are in the schema extract shipped with your release.
2. Readings and registers
TapLedger keeps a reading as the whole number shown by the moving digits, not as gallons. MTR.MULT turns
it into gallons and MTR.DIALS is the number of moving digits. Any part of a reading smaller than MULT is
dropped, never rounded up; it will be picked up in the next period.
Use is the current reading less the previous reading, times MULT. If the current reading is lower than the
previous one, the register is taken to have turned over once.
Encoder meters are held in TapLedger with 7 dials and MULT 10 (5/8"), 100 (1") or 1000 (2"), so that the
TapLedger register turns over at the same volume as the 9-digit display.
3. The reading batch
A batch is one row in XREAD_HDR and one or more rows in XREAD_IN. One batch covers one cycle for one
client. The sender sets EXP_LINES and EXP_HASH in the header before any line is sent. EXP_HASH is the
plain sum of CUR_READ over every line, HD lines included.
Column
Sent by
Notes
BATCH_NO
Sender
Issued by TapLedger when the header is inserted. In a file prepared
before the header exists, leave as 0.
LINE_NO
Sender
From 1, no gaps, in the order the lines are to be taken.
LOC_NO
Sender
Service location, nnn-nnnn.
TRAN_CD
Sender
RD, CO or HD. See section 4.
SERIAL_NO
Sender
The meter the line refers to, as held in MTR. Encoder meters carry the
prefix SR.
READ_DT
Sender
Local date the reading was taken.
CUR_READ
Sender
Moving digits. Zero on HD lines.
READ_CD
Sender
A actual, E estimated. Blank on HD lines.
NEW_SERIAL, NEW_START
Sender
CO lines only: the meter set, and its moving digits when set.
SRC_REF
Sender
Free text, 40 characters. Printed on the batch listing.
PREV_READ, CALC_USAGE,
HILO_FLG, STATUS
TapLedger
Filled as lines are taken in. Do not send.

--- page 2 of 2 ---
Corbett Municipal Systems  -  IG-92-04
2
4. Line types
Code
Use
Rules
RD
Reading for billing
One per location. An actual reading must be dated within three days of the cycle date.
CO
Meter changed
Closes the old meter at CUR_READ and opens NEW_SERIAL at NEW_START. Must be
dated after the previous cycle date and no later than this cycle date. The new meter must
be in stock (MTR.STATUS S). Sent ahead of the RD line for the same location, which
then refers to the new meter.
HD
Hold
Keeps the location out of billing until it is released on the Batch Review screen. It must be
the only line for the location. The current meter in TapLedger may be given as
SERIAL_NO.
Every active location must have one RD or one HD line or the batch will not post. Inactive locations are not
accepted.
5. Taking in, posting and voiding
Lines are checked as they arrive. Errors are raised as E01 to E15 and are listed in the schema extract. A
loaded batch stays open (STATUS O) until a billing user reviews it and posts it from the Batch Review screen,
which calls XREAD_POST. Interfaces should not call XREAD_POST themselves.
There can be one open batch per cycle. A batch that has not been posted can be withdrawn with EXEC
dbo.XREAD_VOID @BATCH_NO. A posted batch can only be corrected with adjustments in the billing screens.
6. Extending TapLedger
Support covers sites that stay within these limits:
• Outside products may read any table and may insert into XREAD_HDR and XREAD_IN.
• MTR_UDF holds up to six site-defined values per meter (UDF01 to UDF06, 20 characters each). Sites may
insert and update rows in it.
• All other tables are written by TapLedger only.
• Tables, columns, indexes, triggers and procedures supplied by Corbett must not be altered, disabled or
dropped.
Each release rebuilds the TapLedger database from a release template and carries over the data in
documented tables only. Anything else found in the database is not carried over.
Sites that go outside these limits will be asked to restore a supported copy before support continues.
7. Nightly maintenance
TapLedger maintenance sets the database to restricted access while it runs. Interfaces that try to connect
during that time will fail to log in.
```

## changeout\_log\_job25-118.xlsx

[Open the file](inputs/changeout_log_job25-118.xlsx) · Excel workbook, 54 KB

**Sheet: Install log**

| Saline Fork Meter &amp; Utility Contractors - Benton, AR |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 25-118  Cypert Bayou Water Assn - meter change-out, 5/8" to 2" |   |   |   |   |   |   |   |   |   |   |   |   |
| Old final = moving digits only, painted zeros left off. New start = gallons off the new display before water on. Barcode scan for New meter and Radio ID. Removed meters tagged with ticket no., on pallets in our Benton yard to 30 April. |   |   |   |   |   |   |   |   |   |   |   |   |
| Ticket | Date | Time | Crew | Loc No | Service address | Old meter | Old final | New meter | Model | Radio ID | New start (gal) | Remarks |
| CB-3001 | 2025-12-01 | 08:08 | A | 101-0020 | 377 Sandhill Rd | N9524117 | 167046 | SR-81400222 | SR-058 | 0147440202 | 6.7 | water on at leaving |
| CB-3002 | 2025-12-01 | 08:51 | A | 101-0040 | 404 Sandhill Rd | H5212966 | 762250 | SR-81400227 | SR-058 | 0141618144 | 5.5 | box full of mud, dug out |
| CB-3003 | 2025-12-01 | 09:20 | A | 101-0050 | 414 Sandhill Rd | B3393571 | 401234 | SR-81400231 | SR-058 | 0146482451 | 5 | curb stop stiff |
| CB-3004 | 2025-12-01 | 10:06 | A | 101-0080 | 487 Sandhill Rd | B5797528 | 168171 | SR-81400236 | SR-058 | 0145121840 | 9.5 | replaced box |
| CB-3005 | 2025-12-01 | 10:43 | A | 101-0090 | 532 Sandhill Rd | B4925572 | 689661 | SR-81400238 | SR-058 | 0143659469 | 1 |   |
| CB-3006 | 2025-12-01 | 11:20 | A | 101-0100 | 542 Sandhill Rd | B4758229 | 562239 | SR-81400244 | SR-058 | 0141400567 | 2.7 |   |
| CB-3007 | 2025-12-01 | 11:50 | A | 101-0110 | 582 Sandhill Rd | B5762938 | 596721 | SR-81400248 | SR-058 | 0147891699 | 8.3 | water on at leaving |
| CB-3008 | 2025-12-01 | 12:32 | A | 101-0130 | 603 Sandhill Rd | H5344189 | 419251 | SR-81400254 | SR-058 | 0143807898 | 8.7 | water on at leaving |
| CB-3009 | 2025-12-01 | 13:05 | A | 101-0140 | 646 Sandhill Rd | N7355594 | 119447 | SR-81400255 | SR-058 | 0142453067 | 4.1 | dog in yard |
| CB-3010 | 2025-12-01 | 13:43 | A | 101-0150 | 676 Sandhill Rd | N8553888 | 501346 | SR-81400256 | SR-058 | 0147417049 | 5.7 | replaced box |
| CB-3011 | 2025-12-01 | 14:21 | A | 101-0160 | 714 Sandhill Rd | B4896031 | 479298 | SR-81400261 | SR-058 | 0149065972 | 0.5 | root in box, cut back |
| CB-3012 | 2025-12-01 | 14:59 | A | 101-0180 | 779 Sandhill Rd | N6086315 | 345379 | SR-81400263 | SR-058 | 0146743447 | 5.3 |   |
| CB-3013 | 2025-12-01 | 15:38 | A | 101-0190 | 796 Sandhill Rd | B4583998 | 312855 | SR-81400268 | SR-058 | 0148968281 | 1.2 | dog in yard |
| CB-3014 | 2025-12-02 | 08:08 | A | 101-0200 | 826 Sandhill Rd | H4252322 | 475242 | SR-81400275 | SR-058 | 0142780236 | 5.9 | lid broken before we got there |
| CB-3015 | 2025-12-02 | 08:48 | A | 101-0210 | 858 Sandhill Rd | N5125531 | 744897 | SR-81400283 | SR-058 | 0148320717 | 1.8 | replaced box |
| CB-3016 | 2025-12-02 | 09:27 | A | 101-0220 | 886 Sandhill Rd | H9085683 | 543384 | SR-81400285 | SR-058 | 0146613963 | 0.4 |   |
| CB-3017 | 2025-12-02 | 10:03 | A | 101-0230 | 921 Sandhill Rd | B4460639 | 270128 | SR-81400289 | SR-200 | 0143971085 | 50 | customer home, ok |
| CB-3018 | 2025-12-02 | 10:40 | A | 101-0240 | 975 Sandhill Rd | H4376166 | 117456 | SR-81400295 | SR-058 | 0147562453 | 3.3 |   |
| CB-3019 | 2025-12-02 | 11:14 | A | 101-0260 | 1061 Sandhill Rd | N4319133 | 106429 | SR-81400298 | SR-058 | 0140723037 | 6.1 |   |
| CB-3020 | 2025-12-02 | 11:53 | A | 101-0270 | 1089 Sandhill Rd | N4770108 | 242722 | SR-81400305 | SR-058 | 0148489382 | 9.7 |   |
| CB-3021 | 2025-12-02 | 12:35 | A | 101-0300 | 1219 Sandhill Rd | B6080896 | 419002 | SR-81400312 | SR-058 | 0144400556 | 7.6 |   |
| CB-3022 | 2025-12-02 | 13:07 | A | 101-0320 | 1283 Sandhill Rd | N6464064 | 276405 | SR-81400317 | SR-058 | 0146950512 | 6.1 |   |
| CB-3023 | 2025-12-02 | 13:45 | A | 101-0370 | 1477 Sandhill Rd | H8585772 | 642794 | SR-81400319 | SR-058 | 0148871804 | 2.8 |   |
| CB-3024 | 2025-12-02 | 14:19 | A | 101-0390 | 1585 Sandhill Rd | B8088221 | 155006 | SR-81400321 | SR-058 | 0147194737 | 8.8 |   |
| CB-3025 | 2025-12-02 | 14:58 | A | 101-0400 | 1602 Sandhill Rd | N9117486 | 217715 | SR-81400322 | SR-058 | 0140188446 | 6.3 | curb stop stiff |
| CB-3026 | 2025-12-02 | 15:35 | A | 101-0410 | 1624 Sandhill Rd | N6602830 | 395344 | SR-81400325 | SR-058 | 0143092294 | 8.9 |   |
| CB-3027 | 2025-12-03 | 08:13 | A | 101-0420 | 1655 Sandhill Rd | N8556281 | 194087 | SR-81400332 | SR-058 | 0149199633 | 5.9 | lid broken before we got there |
| CB-3028 | 2025-12-03 | 08:45 | A | 101-0430 | 1687 Sandhill Rd | H8768776 | 373666 | SR-81400338 | SR-058 | 0143337090 | 2.8 | curb stop stiff |
| CB-3029 | 2025-12-03 | 09:23 | A | 101-0440 | 1707 Sandhill Rd | B7385533 | 695765 | SR-81400344 | SR-100 | 0147496764 | 36 | curb stop stiff |
| CB-3030 | 2025-12-03 | 10:03 | A | 101-0450 | 1749 Sandhill Rd | N3973841 | 135114 | SR-81400352 | SR-058 | 0147044276 | 4.2 |   |
| CB-3031 | 2025-12-03 | 10:36 | A | 101-0470 | 1810 Sandhill Rd | B6280671 | 247542 | SR-81400353 | SR-058 | 0143665797 | 9.3 |   |
| CB-3032 | 2025-12-03 | 11:16 | A | 101-0480 | 1851 Sandhill Rd | H7435608 | 686828 | SR-81400358 | SR-058 | 0148274975 | 1.4 |   |
| CB-3033 | 2025-12-03 | 11:53 | A | 101-0490 | 1878 Sandhill Rd | H9647736 | 170943 | SR-81400359 | SR-058 | 0149678778 | 7.9 |   |
| CB-3034 | 2025-12-03 | 12:30 | A | 101-0500 | 1910 Sandhill Rd | N7287567 | 250502 | SR-81400361 | SR-200 | 0144210655 | 180 |   |
| CB-3035 | 2025-12-03 | 13:12 | A | 101-0520 | 1983 Sandhill Rd | H7930503 | 565312 | SR-81400363 | SR-058 | 0140574922 | 4.6 |   |
| CB-3036 | 2025-12-03 | 13:50 | A | 101-0530 | 2029 Sandhill Rd | N6071422 | 401099 | SR-81400369 | SR-058 | 0141970919 | 7.2 | dog in yard |
| CB-3037 | 2025-12-03 | 14:24 | A | 101-0570 | 2191 Sandhill Rd | B3278027 | 703759 | SR-81400375 | SR-058 | 0145429757 | 4.2 | root in box, cut back |
| CB-3038 | 2025-12-03 | 15:03 | A | 101-0590 | 2241 Sandhill Rd | N5169576 | 147367 | SR-81400380 | SR-058 | 0145009825 | 7.5 | new gasket set |
| CB-3039 | 2025-12-03 | 15:39 | B | 104-0240 | 1280 Hwy 236 N | B7295621 | 463858 | SR-81400382 | SR-058 | 0148749983 | 3.7 |   |
| CB-3040 | 2025-12-04 | 08:12 | A | 101-0600 | 2263 Sandhill Rd | N3417219 | 441235 | SR-81400386 | SR-058 | 0145750120 | 1.9 | box full of mud, dug out |
| CB-3041 | 2025-12-04 | 08:51 | A | 101-0630 | 2387 Sandhill Rd | B9094113 | 527800 | SR-81400391 | SR-058 | 0142105263 | 0.3 |   |
| CB-3042 | 2025-12-04 | 09:21 | A | 101-0640 | 2434 Sandhill Rd | B8412185 | 106284 | SR-81400396 | SR-058 | 0147977030 | 8.2 | dog in yard |
| CB-3043 | 2025-12-04 | 10:04 | A | 101-0680 | 2598 Sandhill Rd | N4870305 | 320966 | SR-81400399 | SR-058 | 0147715771 | 9 |   |
| CB-3044 | 2025-12-04 | 10:36 | A | 101-0700 | 2631 Sandhill Rd | N5281257 | 775176 | SR-81400404 | SR-058 | 0146469945 | 4.1 | new lid |
| CB-3045 | 2025-12-04 | 11:15 | A | 101-0710 | 2646 Sandhill Rd | H6693424 | 693400 | SR-81400405 | SR-058 | 0142238550 | 4.9 |   |
| CB-3046 | 2025-12-04 | 11:51 | A | 101-0730 | 2718 Sandhill Rd | B8119034 | 358023 | SR-81400409 | SR-058 | 0149662870 | 3.1 |   |
| CB-3047 | 2025-12-04 | 12:32 | A | 101-0740 | 2752 Sandhill Rd | N4732227 | 793513 | SR-81400413 | SR-058 | 0144917100 | 6.6 | box full of mud, dug out |
| CB-3048 | 2025-12-04 | 13:06 | A | 101-0750 | 2773 Sandhill Rd | H6356071 | 268712 | SR-81400420 | SR-058 | 0141027048 | 8.2 |   |
| CB-3049 | 2025-12-04 | 13:42 | A | 101-0780 | 2934 Sandhill Rd | H4269875 | 287767 | SR-81400423 | SR-058 | 0148555010 | 0.8 | replaced box |
| CB-3050 | 2025-12-04 | 14:19 | A | 101-0800 | 3005 Sandhill Rd | H8981260 | 382745 | SR-81400424 | SR-058 | 0149786021 | 7 | new lid |
| CB-3051 | 2025-12-04 | 15:02 | A | 101-0830 | 3094 Sandhill Rd | N7524705 | 241317 | SR-81400425 | SR-058 | 0145224983 | 6.8 | dog in yard |
| CB-3052 | 2025-12-04 | 15:35 | A | 101-0840 | 3136 Sandhill Rd | H6033965 | 119394 | SR-81400432 | SR-058 | 0140218724 | 8.9 | new lid |
| CB-3053 | 2025-12-05 | 08:14 | A | 101-0860 | 3224 Sandhill Rd | B3105129 | 83940 | SR-81400440 | SR-058 | 0143273778 | 7.4 |   |
| CB-3054 | 2025-12-05 | 08:47 | A | 101-0870 | 3257 Sandhill Rd | N7605238 | 260615 | SR-81400442 | SR-058 | 0145133590 | 4.9 | water on at leaving |
| CB-3055 | 2025-12-05 | 09:20 | A | 101-0880 | 3286 Sandhill Rd | N8097235 | 639013 | SR-81400445 | SR-058 | 0147180178 | 4 | new gasket set |
| CB-3056 | 2025-12-05 | 09:54 | A | 101-0890 | 3338 Sandhill Rd | H5658561 | 348989 | SR-81400449 | SR-058 | 0148943229 | 8.7 |   |

… (520 more rows in the original file)

**Sheet: Walk-behind Jan 29-30**

| 5% walk-behind of meters set 1 Dec - 15 Jan. Box condition, seal, display working. Punch list items closed 2 Feb. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| No | Date | Time | Loc No | Meter in box | Display (gal) | Box / lid | Checked by |
| 1 | 2026-01-29 | 08:40 | 101-0150 | SR-81400256 | 5086 | standing water | T. Fox / R. Morgan |
| 2 | 2026-01-29 | 09:04 | 101-0240 | SR-81400295 | 5360 | ok | T. Fox / R. Morgan |
| 3 | 2026-01-29 | 09:35 | 101-0410 | SR-81400325 | 4988.3 | standing water | T. Fox / R. Morgan |
| 4 | 2026-01-29 | 09:51 | 101-0480 | SR-81400358 | 14181 | lid loose | T. Fox / R. Morgan |
| 5 | 2026-01-29 | 10:15 | 101-0970 | SR-81400482 | 4438.5 | lid loose | T. Fox / R. Morgan |
| 6 | 2026-01-29 | 10:37 | 102-0280 | SR-81400556 | 5081.1 | ok | T. Fox / R. Morgan |
| 7 | 2026-01-29 | 10:51 | 102-0730 | SR-81400699 | 39965 | grass over box | T. Fox / R. Morgan |
| 8 | 2026-01-29 | 11:20 | 103-0050 | SR-81400739 | 4923.9 | lid loose | T. Fox / R. Morgan |
| 9 | 2026-01-29 | 11:35 | 103-0410 | SR-81400876 | 3566.5 | ok | T. Fox / R. Morgan |
| 10 | 2026-01-29 | 11:52 | 103-0790 | SR-81400923 | 6387.9 | ok | T. Fox / R. Morgan |
| 11 | 2026-01-29 | 12:22 | 103-0800 | SR-81400928 | 5031.3 | ok | T. Fox / R. Morgan |
| 12 | 2026-01-29 | 12:46 | 104-0590 | SR-81401118 | 1198.2 | ok | T. Fox / R. Morgan |
| 13 | 2026-01-29 | 13:11 | 104-0670 | SR-81401137 | 2705.7 | ok | T. Fox / R. Morgan |
| 14 | 2026-01-29 | 13:29 | 104-0770 | SR-81401162 | 3843.4 | lid loose | T. Fox / R. Morgan |
| 15 | 2026-01-29 | 13:58 | 104-0840 | SR-81401187 | 3121.9 | ok | T. Fox / R. Morgan |
| 16 | 2026-01-29 | 14:26 | 104-0930 | SR-81401201 | 6462.2 | ok | T. Fox / R. Morgan |
| 17 | 2026-01-29 | 14:54 | 104-0940 | SR-81401206 | 5639.5 | lid loose | T. Fox / R. Morgan |
| 18 | 2026-01-29 | 15:24 | 104-1030 | SR-81401228 | 7724.4 | lid loose | T. Fox / R. Morgan |
| 19 | 2026-01-29 | 15:44 | 104-1130 | SR-81401258 | 3251.9 | ok | T. Fox / R. Morgan |
| 20 | 2026-01-30 | 08:25 | 105-0260 | SR-81401359 | 4242.4 | lid loose | T. Fox / R. Morgan |
| 21 | 2026-01-30 | 08:43 | 105-0720 | SR-81401468 | 2597.7 | ok | T. Fox / R. Morgan |
| 22 | 2026-01-30 | 09:06 | 105-0980 | SR-81401524 | 1464.4 | ok | T. Fox / R. Morgan |
| 23 | 2026-01-30 | 09:25 | 105-1030 | SR-81401540 | 4198.2 | ok | T. Fox / R. Morgan |
| 24 | 2026-01-30 | 09:43 | 106-0080 | SR-81401576 | 2611.4 | ok | T. Fox / R. Morgan |
| 25 | 2026-01-30 | 09:57 | 106-0170 | SR-81401619 | 3373.5 | standing water | T. Fox / R. Morgan |
| 26 | 2026-01-30 | 10:14 | 106-0560 | SR-81401694 | 14440 | ok | T. Fox / R. Morgan |
| 27 | 2026-01-30 | 10:35 | 106-0970 | SR-81401812 | 809.8 | grass over box | T. Fox / R. Morgan |
| 28 | 2026-01-30 | 10:59 | 107-0230 | SR-81401884 | 1652.3 | ok | T. Fox / R. Morgan |

## handheld\_reads\_2026-02.csv

[Open the file](inputs/handheld_reads_2026-02.csv) · CSV table, 2 KB

| LOC\_NO | SERIAL\_NO | READ\_TIME | DIALS | SKIP\_REASON |
|---|---|---|---|---|
| 101-0030 | N5337003 | 2026-02-12 08:11 | 763167 |   |
| 101-0310 | B7228178 | 2026-02-12 08:19 | 482747 |   |
| 101-0550 | B9811524 | 2026-02-12 08:30 | 598300 |   |
| 101-0810 | H5044438 | 2026-02-12 08:42 | 318725 |   |
| 101-0820 | N5187956 | 2026-02-12 08:47 | 239377 |   |
| 101-1000 | N7721691 | 2026-02-12 08:59 | 171396 |   |
| 102-0290 | H4117625 | 2026-02-12 09:05 | 082955 |   |
| 102-0520 | B5867361 | 2026-02-12 09:19 | 117904 |   |
| 102-0550 | N7619265 | 2026-02-12 09:24 | 170310 |   |
| 102-0570 | H8655611 | 2026-02-12 09:37 | 144307 |   |
| 102-0620 | H7129910 | 2026-02-12 09:45 | 093899 |   |
| 102-0760 | B3588693 | 2026-02-12 09:50 | 333806 |   |
| 103-0090 | H3379886 | 2026-02-12 10:02 | 699172 |   |
| 103-0430 | B3703639 | 2026-02-12 10:12 | 377351 |   |
| 103-0510 | H7342386 | 2026-02-12 10:19 | 643256 |   |
| 103-0570 | H3262317 | 2026-02-12 10:27 | 366873 |   |
| 103-0700 | B8241532 | 2026-02-12 10:39 | 498486 |   |
| 103-0720 | N3488144 | 2026-02-12 10:46 | 410734 |   |
| 103-0900 | H7018854 | 2026-02-12 10:52 | 547573 |   |
| 104-0060 | N6949984 | 2026-02-12 11:03 | 149083 |   |
| 104-0070 | H5321337 | 2026-02-12 11:14 | 134203 |   |
| 104-0360 | N5916656 | 2026-02-12 11:24 | 288203 |   |
| 104-0410 | B5552572 | 2026-02-12 11:28 | 726830 |   |
| 104-0470 | H3928354 | 2026-02-12 11:40 |   | GATE LOCKED |
| 104-0780 | B5414134 | 2026-02-12 11:46 | 193158 |   |
| 104-1040 | H3939694 | 2026-02-12 12:01 | 320472 |   |
| 105-0020 | B7579347 | 2026-02-13 08:15 | 366413 |   |
| 105-0060 | B9781771 | 2026-02-13 08:20 | 650892 |   |
| 105-0130 | N7342968 | 2026-02-13 08:34 | 212077 |   |
| 105-0230 | B8607694 | 2026-02-13 08:43 | 441951 |   |
| 105-0310 | H3339821 | 2026-02-13 08:47 | 667486 |   |
| 105-0340 | N9714434 | 2026-02-13 08:57 | 497346 |   |
| 105-0630 | H9062004 | 2026-02-13 09:09 | 269172 |   |
| 105-0840 | B8857471 | 2026-02-13 09:13 | 265897 |   |
| 105-0890 | N5750647 | 2026-02-13 09:27 | 566465 |   |
| 105-0970 | N4331150 | 2026-02-13 09:34 | 714023 |   |
| 106-0140 | B4880776 | 2026-02-13 09:43 | 195759 |   |
| 106-0210 | N6186675 | 2026-02-13 09:51 |   | CAR OVER BOX |
| 106-0290 | H5726367 | 2026-02-13 10:02 | 661818 |   |
| 106-0410 | H5950497 | 2026-02-13 10:10 | 260351 |   |
| 106-0750 | N4336632 | 2026-02-13 10:19 | 685646 |   |
| 106-0850 | B6417091 | 2026-02-13 10:30 | 245417 |   |
| 106-1000 | N8571945 | 2026-02-13 10:39 | 441035 |   |
| 106-1020 | N5337453 | 2026-02-13 10:46 | 583910 |   |

## rl\_endpoint\_CBWA\_2026-02-17.csv

[Open the file](inputs/rl_endpoint_CBWA_2026-02-17.csv) · CSV table, 31 KB

| ENDPOINT\_ID | METER\_SERIAL | MODEL\_CD | ASSIGNED\_FROM | ASSIGNED\_TO | STATUS |
|---|---|---|---|---|---|
| 0140001533 | 81401644 | SR-058 | 2026-01-09 18:31:00 |   | ACTIVE |
| 0140005383 | 81401285 | SR-058 | 2025-12-31 15:31:00 |   | ACTIVE |
| 0140024692 | 81401054 | SR-058 | 2025-12-22 15:54:00 |   | ACTIVE |
| 0140030005 | 81401510 | SR-100 | 2026-01-07 17:35:00 |   | ACTIVE |
| 0140035213 | 81400506 | SR-058 | 2025-12-08 14:46:00 |   | ACTIVE |
| 0140039435 | 81401561 | SR-058 | 2026-01-08 16:09:00 |   | ACTIVE |
| 0140063756 | 81401468 | SR-058 | 2026-01-06 19:26:00 |   | ACTIVE |
| 0140065849 | 81402573 | SR-058 | 2026-02-10 19:32:00 |   | ACTIVE |
| 0140066326 | 81401161 | SR-058 | 2025-12-29 14:09:00 |   | ACTIVE |
| 0140102993 | 81401008 | SR-058 | 2025-12-19 17:57:00 |   | ACTIVE |
| 0140156213 | 81401774 | SR-058 | 2026-01-14 14:13:00 |   | ACTIVE |
| 0140158823 | 81400876 | SR-058 | 2025-12-17 14:09:00 |   | ACTIVE |
| 0140160855 | 81400728 | SR-058 | 2025-12-12 14:43:00 |   | ACTIVE |
| 0140176219 | 81401114 | SR-058 | 2025-12-23 14:49:00 |   | ACTIVE |
| 0140177378 | 81401920 | SR-058 | 2026-01-16 19:30:00 |   | ACTIVE |
| 0140188446 | 81400322 | SR-058 | 2025-12-02 20:58:00 |   | ACTIVE |
| 0140197029 | 81401432 | SR-058 | 2026-01-05 21:31:00 |   | ACTIVE |
| 0140218724 | 81400432 | SR-058 | 2025-12-04 21:35:00 |   | ACTIVE |
| 0140239746 | 81401849 | SR-058 | 2026-01-15 14:54:00 |   | ACTIVE |
| 0140248613 | 81402201 | SR-200 | 2026-01-29 14:07:00 |   | ACTIVE |
| 0140253885 | 81400565 | SR-058 | 2025-12-09 15:28:00 |   | ACTIVE |
| 0140278101 | 81402787 | SR-058 | 2026-02-17 16:38:00 |   | ACTIVE |
| 0140290539 | 81401000 | SR-058 | 2025-12-19 16:41:00 |   | ACTIVE |
| 0140302258 | 81402497 | SR-058 | 2026-02-06 20:25:00 |   | ACTIVE |
| 0140310266 | 81402416 | SR-058 | 2026-02-04 20:10:00 |   | ACTIVE |
| 0140327813 | 81402719 | SR-058 | 2026-02-13 21:22:00 |   | ACTIVE |
| 0140346413 | 81400541 | SR-058 | 2025-12-08 19:37:00 |   | ACTIVE |
| 0140442155 | 81402040 | SR-058 | 2026-01-21 17:46:00 |   | ACTIVE |
| 0140473127 | 81400937 | SR-058 | 2025-12-18 14:08:00 |   | ACTIVE |
| 0140486304 | 81402066 | SR-058 | 2026-01-21 21:30:00 |   | ACTIVE |
| 0140490216 | 81401279 | SR-058 | 2025-12-31 14:07:00 |   | ACTIVE |
| 0140563499 | 81401125 | SR-058 | 2025-12-23 16:51:00 |   | ACTIVE |
| 0140574922 | 81400363 | SR-058 | 2025-12-03 19:12:00 |   | ACTIVE |
| 0140585992 | 81402774 | SR-058 | 2026-02-17 15:11:00 |   | ACTIVE |
| 0140593584 | 81402661 | SR-058 | 2026-02-12 19:01:00 |   | ACTIVE |
| 0140598038 | 81402407 | SR-058 | 2026-02-04 18:09:00 |   | ACTIVE |
| 0140647362 | 81400517 | SR-058 | 2025-12-08 16:09:00 |   | ACTIVE |
| 0140647409 | 81402126 | SR-100 | 2026-01-23 17:49:00 |   | ACTIVE |
| 0140673954 | 81401290 | SR-058 | 2025-12-31 16:13:00 |   | ACTIVE |
| 0140675106 | 81400906 | SR-058 | 2025-12-17 17:58:00 |   | ACTIVE |
| 0140679552 | 81401945 | SR-100 | 2026-01-19 18:14:00 |   | ACTIVE |
| 0140719355 | 81402553 | SR-058 | 2026-02-10 14:14:00 |   | ACTIVE |
| 0140723037 | 81400298 | SR-058 | 2025-12-02 17:14:00 |   | ACTIVE |
| 0140761421 | 81401467 | SR-058 | 2026-01-06 18:47:00 |   | ACTIVE |
| 0140773406 | 81402172 | SR-058 | 2026-01-28 18:14:00 |   | ACTIVE |
| 0140780660 | 81401493 | SR-058 | 2026-01-07 14:50:00 |   | ACTIVE |
| 0140789591 | 81400981 | SR-058 | 2025-12-19 14:06:00 |   | ACTIVE |
| 0140895550 | 81401898 | SR-058 | 2026-01-16 14:10:00 |   | ACTIVE |
| 0140906088 | 81401942 | SR-058 | 2026-01-19 17:22:00 |   | ACTIVE |
| 0140935047 | 81400847 | SR-058 | 2025-12-16 17:10:00 |   | ACTIVE |
| 0140958698 | 81401576 | SR-058 | 2026-01-08 18:08:00 |   | ACTIVE |
| 0141027048 | 81400420 | SR-058 | 2025-12-04 19:06:00 |   | ACTIVE |
| 0141035199 | 81400669 | SR-058 | 2025-12-11 14:08:00 |   | ACTIVE |
| 0141046383 | 81401214 | SR-200 | 2025-12-29 21:36:00 |   | ACTIVE |
| 0141057070 | 81402619 | SR-058 | 2026-02-11 20:25:00 |   | ACTIVE |
| 0141074749 | 81400893 | SR-100 | 2025-12-17 15:44:00 |   | ACTIVE |
| 0141090967 | 81400991 | SR-058 | 2025-12-19 15:23:00 |   | ACTIVE |
| 0141091160 | 81400542 | SR-058 | 2025-12-08 20:17:00 |   | ACTIVE |
| 0141125638 | 81401857 | SR-058 | 2026-01-15 16:54:00 |   | ACTIVE |

… (522 more rows in the original file)

## rl\_interval\_CBWA\_2026-02-17.csv

[Open the file](inputs/rl_interval_CBWA_2026-02-17.csv) · CSV table, 2.4 MB

| SYNC\_SEQ | ENDPOINT\_ID | READ\_TS | REG\_COUNT | REV | QFLAG | LANDED\_TS |
|---|---|---|---|---|---|---|
| 20418840 | 0143274304 | 2026-01-16 00:02:00 | 79092 | 1 | 0 | 2026-01-16 02:20:16 |
| 20418856 | 0145450359 | 2026-01-16 00:02:00 | 7243 | 1 | 0 | 2026-01-16 02:20:16 |
| 20418876 | 0146008742 | 2026-01-16 00:34:00 | 13408 | 1 | 0 | 2026-01-16 02:20:17 |
| 20418886 | 0147595037 | 2026-01-16 00:05:00 | 55 | 1 | 0 | 2026-01-16 02:20:19 |
| 20418908 | 0149474430 | 2026-01-16 00:10:00 | 41841 | 1 | 0 | 2026-01-16 02:20:19 |
| 20418924 | 0141192048 | 2026-01-16 00:06:00 | 40680 | 1 | 0 | 2026-01-16 02:20:21 |
| 20418937 | 0143715478 | 2026-01-16 00:56:00 | 7445 | 1 | 0 | 2026-01-16 02:20:25 |
| 20418943 | 0145540274 | 2026-01-16 00:27:00 | 22572 | 1 | 0 | 2026-01-16 02:20:25 |
| 20418945 | 0141222805 | 2026-01-16 00:36:00 | 80 | 1 | 0 | 2026-01-16 02:20:26 |
| 20418968 | 0149457259 | 2026-01-16 00:48:00 | 65129 | 1 | 0 | 2026-01-16 02:20:26 |
| 20418970 | 0141612083 | 2026-01-16 00:36:00 | 14 | 1 | 0 | 2026-01-16 02:20:27 |
| 20418972 | 0144649741 | 2026-01-16 00:20:00 | 18385 | 1 | 0 | 2026-01-16 02:20:28 |
| 20418990 | 0147715771 | 2026-01-16 00:51:00 | 26723 | 1 | 0 | 2026-01-16 02:20:28 |
| 20419013 | 0148970266 | 2026-01-16 00:44:00 | 1125 | 1 | 0 | 2026-01-16 02:20:29 |
| 20419026 | 0141582189 | 2026-01-16 00:55:00 | 76 | 1 | 0 | 2026-01-16 02:20:31 |
| 20419031 | 0141379813 | 2026-01-16 00:18:00 | 7000 | 1 | 0 | 2026-01-16 02:20:32 |
| 20419034 | 0147609383 | 2026-01-16 00:48:00 | 28 | 1 | 0 | 2026-01-16 02:20:32 |
| 20419048 | 0143174940 | 2026-01-16 00:04:00 | 11 | 1 | 0 | 2026-01-16 02:20:35 |
| 20419055 | 0141780596 | 2026-01-16 00:25:00 | 14378 | 1 | 0 | 2026-01-16 02:20:36 |
| 20419078 | 0149065972 | 2026-01-16 00:04:00 | 88833 | 1 | 0 | 2026-01-16 02:20:36 |
| 20419086 | 0144210655 | 2026-01-16 00:23:00 | 13076 | 1 | 0 | 2026-01-16 02:20:39 |
| 20419101 | 0142992081 | 2026-01-16 00:36:00 | 33 | 1 | 0 | 2026-01-16 02:20:40 |
| 20419106 | 0148221982 | 2026-01-16 00:57:00 | 72448 | 1 | 0 | 2026-01-16 02:20:41 |
| 20419108 | 0147381966 | 2026-01-16 00:13:00 | 14 | 1 | 1 | 2026-01-16 02:20:42 |
| 20419124 | 0147653779 | 2026-01-16 00:01:00 | 18395 | 1 | 0 | 2026-01-16 02:20:44 |
| 20419131 | 0145668150 | 2026-01-16 00:33:00 | 73 | 1 | 0 | 2026-01-16 02:20:46 |
| 20419146 | 0144892982 | 2026-01-16 00:29:00 | 19699 | 1 | 0 | 2026-01-16 02:20:47 |
| 20419147 | 0140761421 | 2026-01-16 00:22:00 | 22047 | 1 | 1 | 2026-01-16 02:20:48 |
| 20419159 | 0145829124 | 2026-01-16 00:13:00 | 5885 | 1 | 0 | 2026-01-16 02:20:49 |
| 20419177 | 0144400556 | 2026-01-16 00:50:00 | 83897 | 1 | 0 | 2026-01-16 02:20:53 |
| 20419194 | 0148186704 | 2026-01-16 00:50:00 | 11321 | 1 | 0 | 2026-01-16 02:20:54 |
| 20419201 | 0149368214 | 2026-01-16 00:14:00 | 92 | 1 | 0 | 2026-01-16 02:20:56 |
| 20419216 | 0145991538 | 2026-01-16 00:04:00 | 55 | 1 | 0 | 2026-01-16 02:21:01 |
| 20419234 | 0146285123 | 2026-01-16 00:04:00 | 890 | 1 | 0 | 2026-01-16 02:21:01 |
| 20419257 | 0140647409 | 2026-01-16 00:01:00 | 59 | 1 | 0 | 2026-01-16 02:21:03 |
| 20419264 | 0144323688 | 2026-01-16 00:51:00 | 10217 | 1 | 0 | 2026-01-16 02:21:03 |
| 20419277 | 0142377981 | 2026-01-16 00:43:00 | 84 | 1 | 0 | 2026-01-16 02:21:05 |
| 20419288 | 0142758266 | 2026-01-16 00:34:00 | 61 | 1 | 1 | 2026-01-16 02:21:05 |
| 20419291 | 0147244705 | 2026-01-16 00:55:00 | 10004 | 1 | 0 | 2026-01-16 02:21:06 |
| 20419305 | 0147710196 | 2026-01-16 00:31:00 | 23636 | 1 | 0 | 2026-01-16 02:21:06 |
| 20419313 | 0145489295 | 2026-01-16 00:02:00 | 31178 | 1 | 0 | 2026-01-16 02:21:07 |
| 20419326 | 0143807898 | 2026-01-16 00:31:00 | 63998 | 1 | 0 | 2026-01-16 02:21:10 |
| 20419331 | 0147891699 | 2026-01-16 00:09:00 | 43718 | 1 | 0 | 2026-01-16 02:21:10 |
| 20419335 | 0141923137 | 2026-01-16 00:02:00 | 71 | 1 | 0 | 2026-01-16 02:21:12 |
| 20419344 | 0145429757 | 2026-01-16 00:11:00 | 42378 | 1 | 0 | 2026-01-16 02:21:12 |
| 20419355 | 0143649914 | 2026-01-16 00:27:00 | 25076 | 1 | 0 | 2026-01-16 02:21:13 |
| 20419374 | 0143827555 | 2026-01-16 00:45:00 | 35466 | 1 | 0 | 2026-01-16 02:21:14 |
| 20419375 | 0148333560 | 2026-01-16 00:26:00 | 102823 | 1 | 0 | 2026-01-16 02:21:14 |
| 20419389 | 0145595250 | 2026-01-16 00:10:00 | 1700 | 1 | 0 | 2026-01-16 02:21:15 |
| 20419409 | 0145598438 | 2026-01-16 00:09:00 | 47632 | 1 | 0 | 2026-01-16 02:21:16 |
| 20419413 | 0145927789 | 2026-01-16 00:02:00 | 1515 | 1 | 0 | 2026-01-16 02:21:17 |
| 20419423 | 0147781537 | 2026-01-16 00:30:00 | 92 | 1 | 0 | 2026-01-16 02:21:17 |
| 20419438 | 0140177378 | 2026-01-16 00:19:00 | 57 | 1 | 0 | 2026-01-16 02:21:19 |
| 20419439 | 0149382233 | 2026-01-16 00:38:00 | 342 | 1 | 0 | 2026-01-16 02:21:20 |
| 20419451 | 0140789591 | 2026-01-16 00:31:00 | 24828 | 1 | 1 | 2026-01-16 02:21:23 |
| 20419457 | 0143886460 | 2026-01-16 00:19:00 | 72 | 1 | 0 | 2026-01-16 02:21:23 |
| 20419468 | 0145668215 | 2026-01-16 00:21:00 | 52 | 1 | 0 | 2026-01-16 02:21:23 |
| 20419488 | 0148337179 | 2026-01-16 00:11:00 | 9865 | 1 | 0 | 2026-01-16 02:21:23 |
| 20419508 | 0142331059 | 2026-01-16 00:24:00 | 36593 | 1 | 0 | 2026-01-16 02:21:25 |

… (36,308 more rows in the original file)

## tapledger\_extract\_CBWA\_2026-02-17.xlsx

[Open the file](inputs/tapledger_extract_CBWA_2026-02-17.xlsx) · Excel workbook, 558 KB

**Sheet: SVC\_LOC**

| LOC\_NO | ROUTE | SEQ | SVC\_ADDR | STATUS | STATUS\_DT | RATE\_CD |
|---|---|---|---|---|---|---|
| 101-0010 | 101 | 10 | 363 Sandhill Rd | A | 2011-08-10 | R2 |
| 101-0020 | 101 | 20 | 377 Sandhill Rd | A | 2015-08-16 | R1 |
| 101-0030 | 101 | 30 | 383 Sandhill Rd | A | 2006-09-11 | R1 |
| 101-0040 | 101 | 40 | 404 Sandhill Rd | A | 2019-09-20 | R1 |
| 101-0050 | 101 | 50 | 414 Sandhill Rd | A | 2019-07-25 | R1 |
| 101-0060 | 101 | 60 | 420 Sandhill Rd | A | 2013-09-04 | R1 |
| 101-0070 | 101 | 70 | 478 Sandhill Rd | A | 2007-11-04 | R1 |
| 101-0080 | 101 | 80 | 487 Sandhill Rd | A | 2022-05-26 | R1 |
| 101-0090 | 101 | 90 | 532 Sandhill Rd | A | 2016-11-20 | R1 |
| 101-0100 | 101 | 100 | 542 Sandhill Rd | A | 2015-03-02 | R1 |
| 101-0110 | 101 | 110 | 582 Sandhill Rd | A | 2017-10-04 | R1 |
| 101-0120 | 101 | 120 | 594 Sandhill Rd | A | 2006-03-17 | R1 |
| 101-0130 | 101 | 130 | 603 Sandhill Rd | A | 2024-01-09 | R1 |
| 101-0140 | 101 | 140 | 646 Sandhill Rd | I | 2025-07-24 | R1 |
| 101-0150 | 101 | 150 | 676 Sandhill Rd | A | 2014-12-17 | R1 |
| 101-0160 | 101 | 160 | 714 Sandhill Rd | A | 2015-12-05 | R1 |
| 101-0170 | 101 | 170 | 731 Sandhill Rd | A | 2005-01-24 | R1 |
| 101-0180 | 101 | 180 | 779 Sandhill Rd | A | 2016-11-13 | R1 |
| 101-0190 | 101 | 190 | 796 Sandhill Rd | A | 2017-09-20 | R1 |
| 101-0200 | 101 | 200 | 826 Sandhill Rd | A | 2019-03-05 | R1 |
| 101-0210 | 101 | 210 | 858 Sandhill Rd | A | 2013-07-15 | R1 |
| 101-0220 | 101 | 220 | 886 Sandhill Rd | A | 2004-11-08 | R1 |
| 101-0230 | 101 | 230 | 921 Sandhill Rd | A | 2007-06-05 | C1 |
| 101-0240 | 101 | 240 | 975 Sandhill Rd | A | 2009-04-08 | R1 |
| 101-0250 | 101 | 250 | 1015 Sandhill Rd | A | 2007-01-21 | R1 |
| 101-0260 | 101 | 260 | 1061 Sandhill Rd | A | 2023-12-13 | R1 |
| 101-0270 | 101 | 270 | 1089 Sandhill Rd | A | 2013-04-08 | R1 |
| 101-0280 | 101 | 280 | 1145 Sandhill Rd | A | 2022-11-23 | R1 |
| 101-0290 | 101 | 290 | 1179 Sandhill Rd | A | 2022-04-08 | R1 |
| 101-0300 | 101 | 300 | 1219 Sandhill Rd | A | 2007-06-06 | R1 |
| 101-0310 | 101 | 310 | 1268 Sandhill Rd | A | 2017-10-17 | R1 |
| 101-0320 | 101 | 320 | 1283 Sandhill Rd | A | 2011-11-15 | R1 |
| 101-0330 | 101 | 330 | 1328 Sandhill Rd | A | 2011-04-09 | R1 |
| 101-0340 | 101 | 340 | 1343 Sandhill Rd | A | 2018-02-11 | R1 |
| 101-0350 | 101 | 350 | 1393 Sandhill Rd | A | 2018-12-26 | R1 |
| 101-0360 | 101 | 360 | 1447 Sandhill Rd | A | 2004-03-18 | R1 |
| 101-0370 | 101 | 370 | 1477 Sandhill Rd | A | 2018-01-04 | R1 |
| 101-0380 | 101 | 380 | 1526 Sandhill Rd | A | 2018-04-26 | R1 |
| 101-0390 | 101 | 390 | 1585 Sandhill Rd | A | 2017-07-01 | R1 |
| 101-0400 | 101 | 400 | 1602 Sandhill Rd | A | 2009-12-14 | R1 |
| 101-0410 | 101 | 410 | 1624 Sandhill Rd | A | 2024-04-09 | R1 |
| 101-0420 | 101 | 420 | 1655 Sandhill Rd | A | 2019-10-26 | R1 |
| 101-0430 | 101 | 430 | 1687 Sandhill Rd | A | 2016-01-17 | R1 |
| 101-0440 | 101 | 440 | 1707 Sandhill Rd | A | 2023-11-09 | R2 |
| 101-0450 | 101 | 450 | 1749 Sandhill Rd | A | 2023-04-17 | R1 |
| 101-0460 | 101 | 460 | 1795 Sandhill Rd | A | 2016-08-20 | R1 |
| 101-0470 | 101 | 470 | 1810 Sandhill Rd | A | 2010-11-15 | R1 |
| 101-0480 | 101 | 480 | 1851 Sandhill Rd | A | 2009-05-12 | R1 |
| 101-0490 | 101 | 490 | 1878 Sandhill Rd | A | 2019-01-12 | R1 |
| 101-0500 | 101 | 500 | 1910 Sandhill Rd | A | 2019-08-23 | C1 |
| 101-0510 | 101 | 510 | 1939 Sandhill Rd | A | 2018-10-18 | R2 |
| 101-0520 | 101 | 520 | 1983 Sandhill Rd | A | 2024-01-20 | R1 |
| 101-0530 | 101 | 530 | 2029 Sandhill Rd | A | 2010-01-22 | R1 |
| 101-0540 | 101 | 540 | 2069 Sandhill Rd | A | 2014-01-16 | R1 |
| 101-0550 | 101 | 550 | 2112 Sandhill Rd | A | 2006-07-22 | R1 |
| 101-0560 | 101 | 560 | 2140 Sandhill Rd | A | 2019-04-02 | R2 |
| 101-0570 | 101 | 570 | 2191 Sandhill Rd | A | 2010-03-15 | R1 |
| 101-0580 | 101 | 580 | 2231 Sandhill Rd | A | 2014-09-27 | R1 |
| 101-0590 | 101 | 590 | 2241 Sandhill Rd | A | 2022-08-24 | R1 |

… (578 more rows in the original file)

**Sheet: MTR**

| MTR\_ID | SERIAL\_NO | LOC\_NO | SIZE\_CD | DIALS | MULT | STATUS | INST\_DT | REMV\_DT |
|---|---|---|---|---|---|---|---|---|
| 2201 | H4424151 | 104-0300 | 5/8 | 6 | 10 | A | 2003-02-05 |   |
| 2202 | B8931822 | 104-1220 | 5/8 | 6 | 10 | A | 2003-02-05 |   |
| 2203 | H4480869 | 104-0960 | 5/8 | 6 | 10 | A | 2003-02-19 |   |
| 2204 | B5959068 | 104-0020 | 5/8 | 6 | 10 | R | 2003-02-22 | 2025-12-18 |
| 2205 | B8530898 | 106-0050 | 2 | 6 | 1000 | A | 2003-02-23 |   |
| 2206 | B6486531 | 102-0590 | 5/8 | 6 | 10 | R | 2003-02-24 | 2025-12-10 |
| 2207 | H3262317 | 103-0570 | 5/8 | 6 | 10 | A | 2003-02-27 |   |
| 2208 | N9223368 | 106-0460 | 5/8 | 6 | 10 | R | 2003-03-22 | 2026-01-12 |
| 2209 | H4374204 | 102-0170 | 5/8 | 6 | 10 | A | 2003-04-24 |   |
| 2210 | H5147608 | 106-0250 | 5/8 | 6 | 10 | A | 2003-05-05 |   |
| 2211 | H8844307 | 103-0390 | 5/8 | 6 | 10 | R | 2003-05-15 | 2025-12-16 |
| 2212 | N3974537 | 102-0390 | 5/8 | 6 | 10 | R | 2003-06-11 | 2025-12-09 |
| 2213 | N3973841 | 101-0450 | 5/8 | 6 | 10 | R | 2003-07-10 | 2025-12-03 |
| 2214 | H6925665 | 105-0170 | 5/8 | 6 | 10 | A | 2003-08-05 |   |
| 2215 | H6816998 | 105-0430 | 5/8 | 6 | 10 | A | 2003-08-08 |   |
| 2216 | N5670377 | 106-0870 | 5/8 | 6 | 10 | R | 2003-08-19 | 2026-01-14 |
| 2217 | N3618513 | 102-0650 | 1 | 6 | 100 | A | 2003-10-09 |   |
| 2218 | H4843759 | 104-0230 | 5/8 | 6 | 10 | R | 2003-10-18 | 2025-12-19 |
| 2219 | H9693550 | 104-0870 | 5/8 | 6 | 10 | A | 2003-11-23 |   |
| 2220 | B7362870 | 101-0120 | 5/8 | 6 | 10 | A | 2003-12-02 |   |
| 2221 | B8412185 | 101-0640 | 5/8 | 6 | 10 | R | 2003-12-03 | 2025-12-04 |
| 2222 | B6948117 | 104-1110 | 5/8 | 6 | 10 | A | 2003-12-04 |   |
| 2223 | H6762283 | 101-0540 | 5/8 | 6 | 10 | A | 2003-12-09 |   |
| 2224 | N9740521 | 107-0070 | 5/8 | 6 | 10 | R | 2003-12-18 | 2026-01-15 |
| 2225 | B6672189 | 102-0150 | 5/8 | 6 | 10 | R | 2003-12-25 | 2025-12-08 |
| 2226 | N6853366 | 105-0920 | 5/8 | 6 | 10 | A | 2004-01-07 |   |
| 2227 | N5277055 | 103-0870 | 1 | 6 | 100 | A | 2004-01-12 |   |
| 2228 | B3179084 | 106-0800 | 5/8 | 6 | 10 | A | 2004-01-20 |   |
| 2229 | N3459126 | 102-0490 | 5/8 | 6 | 10 | R | 2004-01-25 | 2025-12-10 |
| 2230 | N4680572 | 104-0220 | 5/8 | 6 | 10 | A | 2004-02-02 |   |
| 2231 | N6515210 | 101-0560 | 1 | 6 | 100 | A | 2004-02-11 |   |
| 2232 | N7524705 | 101-0830 | 5/8 | 6 | 10 | R | 2004-02-11 | 2025-12-04 |
| 2233 | N6499957 | 103-0600 | 5/8 | 6 | 10 | A | 2004-03-02 |   |
| 2234 | B3278027 | 101-0570 | 5/8 | 6 | 10 | R | 2004-03-07 | 2025-12-03 |
| 2235 | H7435608 | 101-0480 | 5/8 | 6 | 10 | R | 2004-03-14 | 2025-12-03 |
| 2236 | B6411612 | 101-0720 | 5/8 | 6 | 10 | A | 2004-03-26 |   |
| 2237 | H5762863 | 103-0790 | 5/8 | 6 | 10 | R | 2004-03-27 | 2025-12-17 |
| 2238 | B9614891 | 104-0970 | 2 | 6 | 1000 | R | 2004-04-10 | 2025-12-29 |
| 2239 | N8467677 | 103-0650 | 5/8 | 6 | 10 | A | 2004-05-01 |   |
| 2240 | H3349359 | 104-0440 | 5/8 | 6 | 10 | R | 2004-05-10 | 2025-12-22 |
| 2241 | N7752208 | 104-0790 | 5/8 | 6 | 10 | A | 2004-05-13 |   |
| 2242 | N8807474 | 103-0120 | 5/8 | 6 | 10 | R | 2004-05-19 | 2025-12-12 |
| 2243 | B5414134 | 104-0780 | 5/8 | 6 | 10 | A | 2004-05-21 |   |
| 2244 | B7370515 | 103-0630 | 5/8 | 6 | 10 | R | 2004-05-26 | 2025-12-17 |
| 2245 | B6023362 | 103-0210 | 5/8 | 6 | 10 | R | 2004-05-27 | 2025-12-15 |
| 2246 | B6618577 | 104-1170 | 5/8 | 6 | 10 | A | 2004-07-23 |   |
| 2247 | N7053253 | 103-0750 | 5/8 | 6 | 10 | A | 2004-07-24 |   |
| 2248 | H9752243 | 106-0520 | 5/8 | 6 | 10 | A | 2004-07-25 |   |
| 2249 | N6470951 | 102-0540 | 5/8 | 6 | 10 | R | 2004-07-27 | 2025-12-10 |
| 2250 | B7638593 | 104-0160 | 5/8 | 6 | 10 | R | 2004-07-27 | 2025-12-19 |
| 2251 | H4271303 | 102-0310 | 5/8 | 6 | 10 | R | 2004-09-04 | 2025-12-09 |
| 2252 | H8794600 | 105-0660 | 5/8 | 6 | 10 | R | 2004-09-16 | 2026-01-06 |
| 2253 | H5113816 | 105-1090 | 5/8 | 6 | 10 | A | 2004-09-18 |   |
| 2254 | N9133565 | 105-0670 | 5/8 | 6 | 10 | A | 2004-10-01 |   |
| 2255 | B6255059 | 105-0780 | 5/8 | 6 | 10 | A | 2004-10-02 |   |
| 2256 | B5333149 | 107-0080 | 5/8 | 6 | 10 | A | 2004-10-13 |   |
| 2257 | N6892488 | 104-0770 | 5/8 | 6 | 10 | R | 2004-11-02 | 2025-12-29 |
| 2258 | B4666355 | 106-0350 | 5/8 | 6 | 10 | R | 2004-11-09 | 2026-01-09 |
| 2259 | N3958860 | 104-1200 | 5/8 | 6 | 10 | A | 2004-11-14 |   |

… (1,211 more rows in the original file)

**Sheet: READ\_HIST**

| HIST\_ID | LOC\_NO | CYCLE | TRAN\_CD | SERIAL\_NO | READ\_DT | PREV\_READ | CUR\_READ | USAGE\_GAL | READ\_CD | BATCH\_NO |
|---|---|---|---|---|---|---|---|---|---|---|
| 418210 | 101-0010 | 2025-01 | RD | B6265776 | 2025-01-14 | 161131 | 161313 | 18200 | A | 1188 |
| 418211 | 101-0020 | 2025-01 | RD | N9524117 | 2025-01-13 | 161780 | 162105 | 3250 | A | 1188 |
| 418212 | 101-0030 | 2025-01 | RD | N5337003 | 2025-01-14 | 758311 | 758724 | 4130 | A | 1188 |
| 418213 | 101-0040 | 2025-01 | RD | H5212966 | 2025-01-14 | 755605 | 756074 | 4690 | A | 1188 |
| 418214 | 101-0050 | 2025-01 | RD | B3393571 | 2025-01-13 | 395320 | 395931 | 6110 | A | 1188 |
| 418215 | 101-0060 | 2025-01 | RD | B9790627 | 2025-01-15 | 641210 | 641405 | 1950 | A | 1188 |
| 418216 | 101-0070 | 2025-01 | RD | H7340041 | 2025-01-15 | 451301 | 451910 | 6090 | A | 1188 |
| 418217 | 101-0080 | 2025-01 | RD | B5797528 | 2025-01-14 | 164068 | 164358 | 2900 | A | 1188 |
| 418218 | 101-0090 | 2025-01 | RD | B4925572 | 2025-01-13 | 685551 | 685834 | 2830 | A | 1188 |
| 418219 | 101-0100 | 2025-01 | RD | B4758229 | 2025-01-13 | 557199 | 557491 | 2920 | A | 1188 |
| 418220 | 101-0110 | 2025-01 | RD | B5762938 | 2025-01-15 | 592507 | 592819 | 3120 | A | 1188 |
| 418221 | 101-0120 | 2025-01 | RD | B7362870 | 2025-01-13 | 600353 | 600713 | 3600 | A | 1188 |
| 418222 | 101-0130 | 2025-01 | RD | H5344189 | 2025-01-15 | 413344 | 413739 | 3950 | A | 1188 |
| 418223 | 101-0140 | 2025-01 | RD | N7355594 | 2025-01-13 | 117627 | 117879 | 2520 | A | 1188 |
| 418224 | 101-0150 | 2025-01 | RD | N8553888 | 2025-01-13 | 498484 | 498755 | 2710 | A | 1188 |
| 418225 | 101-0160 | 2025-01 | RD | B4896031 | 2025-01-14 | 472090 | 472641 | 5510 | A | 1188 |
| 418226 | 101-0170 | 2025-01 | RD | B4026474 | 2025-01-15 | 435523 | 435937 | 4140 | A | 1188 |
| 418227 | 101-0180 | 2025-01 | RD | N6086315 | 2025-01-13 | 341322 | 341589 | 2670 | A | 1188 |
| 418228 | 101-0190 | 2025-01 | RD | B4583998 | 2025-01-13 | 305955 | 306537 | 5820 | A | 1188 |
| 418229 | 101-0200 | 2025-01 | RD | H4252322 | 2025-01-15 | 469345 | 469876 | 5310 | A | 1188 |
| 418230 | 101-0210 | 2025-01 | RD | N5125531 | 2025-01-13 | 736616 | 737273 | 6570 | A | 1188 |
| 418231 | 101-0220 | 2025-01 | RD | H9085683 | 2025-01-14 | 533879 | 534744 | 8650 | A | 1188 |
| 418232 | 101-0230 | 2025-01 | RD | B4460639 | 2025-01-13 | 268227 | 268370 | 143000 | A | 1188 |
| 418233 | 101-0240 | 2025-01 | RD | H4376166 | 2025-01-14 | 114011 | 114432 | 4210 | A | 1188 |
| 418234 | 101-0250 | 2025-01 | RD | B5904185 | 2025-01-14 | 333080 | 333344 | 2640 | A | 1188 |
| 418235 | 101-0260 | 2025-01 | RD | N4319133 | 2025-01-13 | 101554 | 101838 | 2840 | A | 1188 |
| 418236 | 101-0270 | 2025-01 | RD | N4770108 | 2025-01-13 | 237780 | 238262 | 4820 | A | 1188 |
| 418237 | 101-0280 | 2025-01 | RD | H7193033 | 2025-01-15 | 690186 | 690484 | 2980 | A | 1188 |
| 418238 | 101-0290 | 2025-01 | RD | B6282835 | 2025-01-14 | 245556 | 245947 | 3910 | A | 1188 |
| 418239 | 101-0300 | 2025-01 | RD | B6080896 | 2025-01-15 | 411918 | 412295 | 3770 | A | 1188 |
| 418240 | 101-0310 | 2025-01 | RD | B7228178 | 2025-01-15 | 474845 | 475622 | 7770 | A | 1188 |
| 418241 | 101-0320 | 2025-01 | RD | N6464064 | 2025-01-14 | 273094 | 273303 | 2090 | A | 1188 |
| 418242 | 101-0330 | 2025-01 | RD | B9149452 | 2025-01-15 | 162546 | 162635 | 890 | A | 1188 |
| 418243 | 101-0340 | 2025-01 | RD | N9562513 | 2025-01-15 | 92573 | 92836 | 2630 | A | 1188 |
| 418244 | 101-0350 | 2025-01 | RD | B7189995 | 2025-01-13 | 688789 | 689275 | 4860 | A | 1188 |
| 418245 | 101-0360 | 2025-01 | RD | B7799062 | 2025-01-15 | 273268 | 273828 | 5600 | A | 1188 |
| 418246 | 101-0370 | 2025-01 | RD | H8585772 | 2025-01-14 | 637879 | 638338 | 4590 | A | 1188 |
| 418247 | 101-0380 | 2025-01 | RD | B3262760 | 2025-01-14 | 127482 | 127709 | 2270 | A | 1188 |
| 418248 | 101-0390 | 2025-01 | RD | B8088221 | 2025-01-14 | 144475 | 145398 | 9230 | A | 1188 |
| 418249 | 101-0400 | 2025-01 | RD | N9117486 | 2025-01-15 | 213905 | 214191 | 2860 | A | 1188 |
| 418250 | 101-0410 | 2025-01 | RD | N6602830 | 2025-01-15 | 392283 | 392478 | 1950 | A | 1188 |
| 418251 | 101-0420 | 2025-01 | RD | N8556281 | 2025-01-15 | 191091 | 191377 | 2860 | A | 1188 |
| 418252 | 101-0430 | 2025-01 | RD | H8768776 | 2025-01-14 | 365766 | 366366 | 6000 | A | 1188 |
| 418253 | 101-0440 | 2025-01 | RD | B7385533 | 2025-01-13 | 693698 | 693882 | 18400 | A | 1188 |
| 418254 | 101-0450 | 2025-01 | RD | N3973841 | 2025-01-14 | 131652 | 131901 | 2490 | A | 1188 |
| 418255 | 101-0460 | 2025-01 | RD | H9542051 | 2025-01-14 | 131457 | 131719 | 2620 | A | 1188 |
| 418256 | 101-0470 | 2025-01 | RD | B6280671 | 2025-01-13 | 245796 | 245947 | 1510 | A | 1188 |
| 418257 | 101-0480 | 2025-01 | RD | H7435608 | 2025-01-13 | 677474 | 678263 | 7890 | A | 1188 |
| 418258 | 101-0490 | 2025-01 | RD | H9647736 | 2025-01-14 | 167530 | 167762 | 2320 | A | 1188 |
| 418259 | 101-0500 | 2025-01 | RD | N7287567 | 2025-01-13 | 249451 | 249529 | 78000 | A | 1188 |
| 418260 | 101-0510 | 2025-01 | RD | B8967759 | 2025-01-14 | 189777 | 190012 | 23500 | A | 1188 |
| 418261 | 101-0520 | 2025-01 | RD | H7930503 | 2025-01-15 | 560661 | 560991 | 3300 | A | 1188 |
| 418262 | 101-0530 | 2025-01 | RD | N6071422 | 2025-01-13 | 394977 | 395347 | 3700 | A | 1188 |
| 418263 | 101-0540 | 2025-01 | RD | H6762283 | 2025-01-15 | 768627 | 768881 | 2540 | A | 1188 |
| 418264 | 101-0550 | 2025-01 | RD | B9811524 | 2025-01-14 | 590703 | 591300 | 5970 | A | 1188 |
| 418265 | 101-0560 | 2025-01 | RD | N6515210 | 2025-01-15 | 539408 | 539548 | 14000 | A | 1188 |
| 418266 | 101-0570 | 2025-01 | RD | B3278027 | 2025-01-13 | 699086 | 699331 | 2450 | A | 1188 |
| 418267 | 101-0580 | 2025-01 | RD | B8589640 | 2025-01-15 | 230161 | 230653 | 4920 | A | 1188 |
| 418268 | 101-0590 | 2025-01 | RD | N5169576 | 2025-01-13 | 143654 | 143985 | 3310 | A | 1188 |

… (8,430 more rows in the original file)

## tapledger\_schema\_extract.sql

[Open the file](inputs/tapledger_schema_extract.sql) · SQL code, 12 KB

```
/* ==========================================================================
   TapLedger 9.2   Schema extract: meters, readings and reading interface
   (c) Corbett Municipal Systems, Inc.      release 9.2.0.417   2025-08-11
   Database collation Latin1_General_BIN
   For reference. Do not run against a live database.
   ========================================================================== */
SET ANSI_NULLS ON
SET QUOTED_IDENTIFIER ON
GO

CREATE TABLE dbo.SVC_LOC (
    LOC_NO        char(8)        NOT NULL,
    ROUTE         char(3)        NOT NULL,
    SEQ           smallint       NOT NULL,
    SVC_ADDR      varchar(40)    NOT NULL,
    STATUS        char(1)        NOT NULL,      -- A active, I inactive
    STATUS_DT     date           NOT NULL,
    RATE_CD       char(2)        NOT NULL,
    CLIENT_CD     char(4)        NOT NULL,      -- CBWA for Cypert Bayou
    CONSTRAINT PK_SVC_LOC PRIMARY KEY CLUSTERED (CLIENT_CD, LOC_NO)
);
GO
CREATE TABLE dbo.MTR (
    MTR_ID        int IDENTITY   NOT NULL CONSTRAINT PK_MTR PRIMARY KEY CLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    SERIAL_NO     varchar(12)    NOT NULL,
    LOC_NO        char(8)        NULL,          -- null while in stock
    SIZE_CD       varchar(4)     NOT NULL,
    DIALS         tinyint        NOT NULL,
    MULT          int            NOT NULL CONSTRAINT CK_MTR_MULT CHECK (MULT IN (1,10,100,1000)),
    STATUS        char(1)        NOT NULL,      -- A in service, S stock, R removed
    INST_DT       date           NULL,
    REMV_DT       date           NULL,
    CONSTRAINT UQ_MTR_SERIAL UNIQUE (CLIENT_CD, SERIAL_NO)
);
GO
CREATE TABLE dbo.MTR_UDF (
    MTR_ID        int            NOT NULL CONSTRAINT PK_MTR_UDF PRIMARY KEY CLUSTERED
                                 CONSTRAINT FK_MTR_UDF REFERENCES dbo.MTR (MTR_ID),
    UDF01 varchar(20) NULL, UDF02 varchar(20) NULL, UDF03 varchar(20) NULL,
    UDF04 varchar(20) NULL, UDF05 varchar(20) NULL, UDF06 varchar(20) NULL
);
GO
CREATE TABLE dbo.READ_HIST (
    HIST_ID       int IDENTITY   NOT NULL CONSTRAINT PK_READ_HIST PRIMARY KEY NONCLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    LOC_NO        char(8)        NOT NULL,
    CYCLE         char(7)        NOT NULL,      -- yyyy-mm
    TRAN_CD       char(2)        NOT NULL,
    SERIAL_NO     varchar(12)    NOT NULL,
    READ_DT       date           NOT NULL,
    PREV_READ     numeric(7,0)   NOT NULL,
    CUR_READ      numeric(7,0)   NOT NULL,
    USAGE_GAL     int            NOT NULL,
    READ_CD       char(1)        NOT NULL,
    BATCH_NO      int            NOT NULL
);
CREATE CLUSTERED INDEX CX_READ_HIST ON dbo.READ_HIST (CLIENT_CD, LOC_NO, CYCLE, HIST_ID);
GO

/* ---------------------------  reading interface  ------------------------- */
CREATE TABLE dbo.XREAD_HDR (
    BATCH_NO      int IDENTITY   NOT NULL CONSTRAINT PK_XREAD_HDR PRIMARY KEY CLUSTERED,
    CLIENT_CD     char(4)        NOT NULL,
    CYCLE         char(7)        NOT NULL,
    CYCLE_DT      date           NOT NULL,      -- the 15th for CBWA
    SOURCE_CD     varchar(10)    NOT NULL,
    EXP_LINES     int            NOT NULL,
    EXP_HASH      numeric(14,0)  NOT NULL,
    ACT_LINES     int            NOT NULL CONSTRAINT DF_XHDR_AL DEFAULT (0),
    ACT_HASH      numeric(14,0)  NOT NULL CONSTRAINT DF_XHDR_AH DEFAULT (0),
    STATUS        char(1)        NOT NULL CONSTRAINT DF_XHDR_ST DEFAULT ('O'),  -- O open, P posted, X void
    CREATED_BY    sysname        NOT NULL CONSTRAINT DF_XHDR_CB DEFAULT (SUSER_SNAME()),
    CREATED_AT    datetime       NOT NULL CONSTRAINT DF_XHDR_CA DEFAULT (GETDATE())
);
CREATE UNIQUE NONCLUSTERED INDEX UX_XREAD_HDR_OPEN
    ON dbo.XREAD_HDR (CLIENT_CD, CYCLE) WHERE STATUS = 'O';
GO
CREATE TABLE dbo.XREAD_IN (
    BATCH_NO      int            NOT NULL CONSTRAINT FK_XREAD_IN_HDR REFERENCES dbo.XREAD_HDR (BATCH_NO),
    LINE_NO       int            NOT NULL,
    LOC_NO        char(8)        NOT NULL,
    TRAN_CD       char(2)        NOT NULL CONSTRAINT CK_XIN_TC CHECK (TRAN_CD IN ('RD','CO','HD')),
    SERIAL_NO     varchar(12)    NOT NULL,
    READ_DT       date           NOT NULL,
    CUR_READ      numeric(7,0)   NOT NULL,
    READ_CD       char(1)        NOT NULL,
    NEW_SERIAL    varchar(12)    NULL,
    NEW_START     numeric(7,0)   NULL,
    SRC_REF       varchar(40)    NULL,
    PREV_READ     numeric(7,0)   NULL,
    CALC_USAGE    int            NULL,
    HILO_FLG      char(1)        NULL,
    STATUS        char(1)        NOT NULL CONSTRAINT DF_XIN_ST DEFAULT ('N'),   -- N new, V valid, X void
    CONSTRAINT PK_XREAD_IN PRIMARY KEY CLUSTERED (BATCH_NO, LINE_NO)
);
CREATE UNIQUE NONCLUSTERED INDEX UX_XREAD_IN_LOC
    ON dbo.XREAD_IN (BATCH_NO, LOC_NO, TRAN_CD) WHERE STATUS <> 'X';
GO
CREATE TABLE dbo.XREAD_AUDIT (
    AUDIT_ID      int IDENTITY   NOT NULL CONSTRAINT PK_XREAD_AUDIT PRIMARY KEY CLUSTERED,
    BATCH_NO      int            NOT NULL,
    LINE_NO       int            NULL,
    EVENT_CD      char(3)        NOT NULL,
    EVENT_AT      datetime       NOT NULL CONSTRAINT DF_XAUD_AT DEFAULT (GETDATE()),
    EVENT_BY      sysname        NOT NULL CONSTRAINT DF_XAUD_BY DEFAULT (SUSER_SNAME())
);
GO

/* Errors raised by the reading interface
   E07 location not on file or not active        E12 reading outside 3 days of cycle date
   E08 meter not found                           E13 batch has lines not validated
   E09 change-out date outside the cycle         E14 batch does not agree with header
   E10 new meter not in stock                    E15 active location missing from batch
   E11 meter is not the meter at this location   E01-E06 reserved                        */

CREATE TRIGGER dbo.TR_XREAD_HDR_I ON dbo.XREAD_HDR AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) SELECT BATCH_NO, 'OPN' FROM inserted;
END
GO

CREATE TRIGGER dbo.TR_XREAD_IN_I ON dbo.XREAD_IN AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @BATCH_NO int, @LINE_NO int, @LOC_NO char(8), @TRAN_CD char(2), @SERIAL_NO varchar(12),
            @READ_DT date, @CUR numeric(7,0), @READ_CD char(1), @NEW_SERIAL varchar(12), @NEW_START numeric(7,0),
            @CLIENT char(4), @CYCLE_DT date, @PREV numeric(7,0), @DIALS tinyint, @MULT int,
            @USAGE int, @AVG numeric(12,2), @HILO char(1), @MSG varchar(120);

    SELECT @BATCH_NO = BATCH_NO, @LINE_NO = LINE_NO, @LOC_NO = LOC_NO, @TRAN_CD = TRAN_CD,
           @SERIAL_NO = SERIAL_NO, @READ_DT = READ_DT, @CUR = CUR_READ, @READ_CD = READ_CD,
           @NEW_SERIAL = NEW_SERIAL, @NEW_START = NEW_START
      FROM inserted;

    SELECT @CLIENT = CLIENT_CD, @CYCLE_DT = CYCLE_DT FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO;

    IF NOT EXISTS (SELECT 1 FROM dbo.SVC_LOC WHERE CLIENT_CD = @CLIENT AND LOC_NO = @LOC_NO AND STATUS = 'A')
    BEGIN SET @MSG = 'E07 location ' + @LOC_NO; GOTO REJECT; END

    IF @TRAN_CD <> 'HD'
    BEGIN
        SELECT @DIALS = DIALS, @MULT = MULT FROM dbo.MTR WHERE CLIENT_CD = @CLIENT AND SERIAL_NO = @SERIAL_NO;
        IF @DIALS IS NULL BEGIN SET @MSG = 'E08 meter ' + @SERIAL_NO; GOTO REJECT; END

        IF @TRAN_CD = 'CO'
        BEGIN
            IF @READ_DT > @CYCLE_DT OR @READ_DT <= DATEADD(MONTH, -1, @CYCLE_DT)
            BEGIN SET @MSG = 'E09 change-out ' + @LOC_NO; GOTO REJECT; END
            IF NOT EXISTS (SELECT 1 FROM dbo.MTR WHERE CLIENT_CD = @CLIENT AND SERIAL_NO = @NEW_SERIAL AND STATUS = 'S')
            BEGIN SET @MSG = 'E10 new meter ' + ISNULL(@NEW_SERIAL, '(none)'); GOTO REJECT; END
        END

        IF @TRAN_CD = 'RD'
        BEGIN
            IF @READ_CD = 'A' AND ABS(DATEDIFF(DAY, @CYCLE_DT, @READ_DT)) > 3
            BEGIN SET @MSG = 'E12 reading date ' + @LOC_NO; GOTO REJECT; END
            -- meter set in this batch
            SELECT @PREV = NEW_START FROM dbo.XREAD_IN
             WHERE BATCH_NO = @BATCH_NO AND LOC_NO = @LOC_NO AND TRAN_CD = 'CO'
               AND NEW_SERIAL = @SERIAL_NO AND STATUS = 'V';
        END

        IF @PREV IS NULL
            SELECT TOP (1) @PREV = H.CUR_READ
              FROM dbo.READ_HIST H
              JOIN dbo.MTR M ON M.CLIENT_CD = H.CLIENT_CD AND M.SERIAL_NO = H.SERIAL_NO
             WHERE H.CLIENT_CD = @CLIENT AND H.LOC_NO = @LOC_NO AND H.SERIAL_NO = @SERIAL_NO
               AND H.TRAN_CD = 'RD' AND M.LOC_NO = @LOC_NO AND M.STATUS = 'A'
             ORDER BY H.CYCLE DESC, H.HIST_ID DESC;
        IF @PREV IS NULL BEGIN SET @MSG = 'E11 meter ' + @SERIAL_NO + ' at ' + @LOC_NO; GOTO REJECT; END

        SET @USAGE = CASE WHEN @CUR >= @PREV THEN (@CUR - @PREV) * @MULT
                          ELSE (@CUR + POWER(CAST(10 AS bigint), @DIALS) - @PREV) * @MULT END;

        SELECT @AVG = SUM(USAGE_GAL) / NULLIF(COUNT(DISTINCT CYCLE), 0)
          FROM dbo.READ_HIST
         WHERE CLIENT_CD = @CLIENT AND LOC_NO = @LOC_NO
           AND CYCLE >= CONVERT(char(7), DATEADD(MONTH, -12, @CYCLE_DT), 126);
        SET @HILO = CASE WHEN @USAGE > 3 * @AVG THEN 'H'
                         WHEN @TRAN_CD = 'RD' AND @USAGE < 0.25 * @AVG THEN 'L' END;
    END

    UPDATE dbo.XREAD_IN
       SET PREV_READ = @PREV, CALC_USAGE = @USAGE, HILO_FLG = @HILO, STATUS = 'V'
     WHERE BATCH_NO = @BATCH_NO AND LINE_NO = @LINE_NO;

    UPDATE dbo.XREAD_HDR
       SET ACT_LINES = ACT_LINES + 1, ACT_HASH = ACT_HASH + @CUR
     WHERE BATCH_NO = @BATCH_NO;

    INSERT dbo.XREAD_AUDIT (BATCH_NO, LINE_NO, EVENT_CD) VALUES (@BATCH_NO, @LINE_NO, 'VAL');
    RETURN;

REJECT:
    ROLLBACK TRANSACTION;
    RAISERROR (@MSG, 16, 1);
END
GO

CREATE PROCEDURE dbo.XREAD_VOID @BATCH_NO int
AS
BEGIN
    SET NOCOUNT ON;
    IF NOT EXISTS (SELECT 1 FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND STATUS = 'O')
    BEGIN RAISERROR ('Batch %d is not open', 16, 1, @BATCH_NO); RETURN 1; END
    BEGIN TRANSACTION;
    UPDATE dbo.XREAD_IN  SET STATUS = 'X' WHERE BATCH_NO = @BATCH_NO;
    UPDATE dbo.XREAD_HDR SET STATUS = 'X' WHERE BATCH_NO = @BATCH_NO;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) VALUES (@BATCH_NO, 'VOI');
    COMMIT TRANSACTION;
    RETURN 0;
END
GO

CREATE PROCEDURE dbo.XREAD_POST @BATCH_NO int
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    DECLARE @CLIENT char(4), @CYCLE char(7);
    SELECT @CLIENT = CLIENT_CD, @CYCLE = CYCLE FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND STATUS = 'O';
    IF @CLIENT IS NULL BEGIN RAISERROR ('Batch %d is not open', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.XREAD_IN WHERE BATCH_NO = @BATCH_NO AND STATUS <> 'V')
    BEGIN RAISERROR ('E13 batch %d has lines not validated', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.XREAD_HDR WHERE BATCH_NO = @BATCH_NO AND (ACT_LINES <> EXP_LINES OR ACT_HASH <> EXP_HASH))
    BEGIN RAISERROR ('E14 batch %d does not agree with header', 16, 1, @BATCH_NO); RETURN 1; END

    IF EXISTS (SELECT 1 FROM dbo.SVC_LOC L
                WHERE L.CLIENT_CD = @CLIENT AND L.STATUS = 'A'
                  AND NOT EXISTS (SELECT 1 FROM dbo.XREAD_IN I
                                   WHERE I.BATCH_NO = @BATCH_NO AND I.LOC_NO = L.LOC_NO AND I.TRAN_CD IN ('RD','HD')))
    BEGIN RAISERROR ('E15 batch %d is missing active locations', 16, 1, @BATCH_NO); RETURN 1; END

    BEGIN TRANSACTION;
    UPDATE M SET STATUS = 'R', REMV_DT = I.READ_DT
      FROM dbo.MTR M JOIN dbo.XREAD_IN I ON I.SERIAL_NO = M.SERIAL_NO
     WHERE I.BATCH_NO = @BATCH_NO AND I.TRAN_CD = 'CO' AND M.CLIENT_CD = @CLIENT;
    UPDATE M SET STATUS = 'A', LOC_NO = I.LOC_NO, INST_DT = I.READ_DT
      FROM dbo.MTR M JOIN dbo.XREAD_IN I ON I.NEW_SERIAL = M.SERIAL_NO
     WHERE I.BATCH_NO = @BATCH_NO AND I.TRAN_CD = 'CO' AND M.CLIENT_CD = @CLIENT;
    INSERT dbo.READ_HIST (CLIENT_CD, LOC_NO, CYCLE, TRAN_CD, SERIAL_NO, READ_DT, PREV_READ, CUR_READ, USAGE_GAL, READ_CD, BATCH_NO)
    SELECT @CLIENT, LOC_NO, @CYCLE, TRAN_CD, SERIAL_NO, READ_DT, PREV_READ, CUR_READ, CALC_USAGE, READ_CD, BATCH_NO
      FROM dbo.XREAD_IN WHERE BATCH_NO = @BATCH_NO AND TRAN_CD <> 'HD' ORDER BY LINE_NO;
    UPDATE dbo.XREAD_HDR SET STATUS = 'P' WHERE BATCH_NO = @BATCH_NO;
    INSERT dbo.XREAD_AUDIT (BATCH_NO, EVENT_CD) VALUES (@BATCH_NO, 'PST');
    COMMIT TRANSACTION;
    RETURN 0;
END
GO
/* end of extract */
```
