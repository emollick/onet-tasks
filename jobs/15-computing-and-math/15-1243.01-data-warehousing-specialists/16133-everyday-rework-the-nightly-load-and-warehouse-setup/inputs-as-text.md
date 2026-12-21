# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## current\_setup.sql

[Open the file](inputs/current_setup.sql) · SQL code, 7 KB

```
-- ============================================================================
-- Coyote Creek Route Data : warehouse and task setup as it stands
-- Pulled from the account 2026-10-12  RY
-- Snowflake Standard Edition, AWS US West (Oregon).  Database CCRD.
-- Account parameter TIMEZONE = 'America/Los_Angeles'
-- ============================================================================
--
-- How the tasks work
--   Every task calls ETL.SP_RUN('<job>').  SP_RUN
--     * works out the business date (yesterday, Pacific)
--     * looks up the job's real upstream jobs in CTL.JOB_DEP and stops with an
--       error if any of them has not finished OK for that business date.
--       It does not wait.  (Upstreams are the "Needs first" list in nightly_jobs.xlsx)
--     * LOAD_ jobs stop with an error if the feed file is not on the stage yet
--     * writes start, finish and row count to CTL.JOB_RUN
--   Every job can be run again for the same date without doubling anything.
-- All tasks live in schema CCRD.ETL and are owned by ETL_ROLE.

USE ROLE SYSADMIN;

CREATE WAREHOUSE IF NOT EXISTS COMPUTE_WH
  WAREHOUSE_SIZE      = 'MEDIUM'
  AUTO_SUSPEND        = 600
  AUTO_RESUME         = TRUE
  INITIALLY_SUSPENDED = TRUE
  COMMENT             = 'Everything: loads, dashboards, analysts';

GRANT USAGE, OPERATE ON WAREHOUSE COMPUTE_WH TO ROLE ETL_ROLE;
GRANT USAGE ON WAREHOUSE COMPUTE_WH TO ROLE DASH_ROLE;
GRANT USAGE ON WAREHOUSE COMPUTE_WH TO ROLE ANALYST_ROLE;

-- No resource monitors have been set up.

-- ---------------------------------------------------------------------------
-- Users.  The dashboard tool signs in with one service user per operator and
-- takes that user's default warehouse.  Same for the analysts' SQL tool.
-- ---------------------------------------------------------------------------
USE ROLE USERADMIN;

ALTER USER DASH_BASCOM      SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_HARBORPINE  SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_DELTASNACK  SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_REDWOOD     SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_TRIVALLEY   SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_PENFRESH    SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_SALINAS     SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_EASTSHORE   SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_CAPITOL     SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_NORTHBAY    SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_TRUCKEE     SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_MISSIONPK   SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_SOLANO      SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_PAJARO      SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER DASH_SJVM        SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';   -- new, live 11/2
ALTER USER DASH_KERNRIVER   SET DEFAULT_ROLE = 'DASH_ROLE'    DEFAULT_WAREHOUSE = 'COMPUTE_WH';   -- new, live 11/2
ALTER USER YKENNEDY         SET DEFAULT_ROLE = 'ANALYST_ROLE' DEFAULT_WAREHOUSE = 'COMPUTE_WH';
ALTER USER LPAYNE           SET DEFAULT_ROLE = 'ANALYST_ROLE' DEFAULT_WAREHOUSE = 'COMPUTE_WH';

-- ---------------------------------------------------------------------------
-- Nightly chain, one job after another from 2:15 am
-- ---------------------------------------------------------------------------
USE ROLE ETL_ROLE;
USE SCHEMA CCRD.ETL;

CREATE OR REPLACE TASK TSK_LOAD_MASTER
  WAREHOUSE = COMPUTE_WH
  SCHEDULE  = 'USING CRON 15 2 * * * America/Los_Angeles'
  USER_TASK_TIMEOUT_MS = 5400000
AS CALL ETL.SP_RUN('LOAD_MASTER');

CREATE OR REPLACE TASK TSK_LOAD_INVENTORY
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_MASTER
AS CALL ETL.SP_RUN('LOAD_INVENTORY');

CREATE OR REPLACE TASK TSK_LOAD_DEX
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_INVENTORY
AS CALL ETL.SP_RUN('LOAD_DEX');

CREATE OR REPLACE TASK TSK_LOAD_CASHLESS
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_DEX
AS CALL ETL.SP_RUN('LOAD_CASHLESS');

CREATE OR REPLACE TASK TSK_LOAD_KIOSK
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_CASHLESS
AS CALL ETL.SP_RUN('LOAD_KIOSK');

CREATE OR REPLACE TASK TSK_DIM_MACHINE_PRODUCT
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_KIOSK
AS CALL ETL.SP_RUN('DIM_MACHINE_PRODUCT');

CREATE OR REPLACE TASK TSK_FCT_VEND_SALES
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_DIM_MACHINE_PRODUCT
AS CALL ETL.SP_RUN('FCT_VEND_SALES');

CREATE OR REPLACE TASK TSK_FCT_CASHLESS
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_FCT_VEND_SALES
AS CALL ETL.SP_RUN('FCT_CASHLESS');

CREATE OR REPLACE TASK TSK_FCT_KIOSK_SALES
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_FCT_CASHLESS
AS CALL ETL.SP_RUN('FCT_KIOSK_SALES');

CREATE OR REPLACE TASK TSK_FCT_INVENTORY
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_FCT_KIOSK_SALES
AS CALL ETL.SP_RUN('FCT_INVENTORY');

CREATE OR REPLACE TASK TSK_MART_PREKIT
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_FCT_INVENTORY
AS CALL ETL.SP_RUN('MART_PREKIT');

CREATE OR REPLACE TASK TSK_MART_ROUTE_DAY
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_MART_PREKIT
AS CALL ETL.SP_RUN('MART_ROUTE_DAY');

CREATE OR REPLACE TASK TSK_MART_SALES_DAILY
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_MART_ROUTE_DAY
AS CALL ETL.SP_RUN('MART_SALES_DAILY');

CREATE OR REPLACE TASK TSK_OPERATOR_EXTRACTS
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_MART_SALES_DAILY
AS CALL ETL.SP_RUN('OPERATOR_EXTRACTS');

CREATE OR REPLACE TASK TSK_AGG_SALES_13WK
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_OPERATOR_EXTRACTS
AS CALL ETL.SP_RUN('AGG_SALES_13WK');

CREATE OR REPLACE TASK TSK_MART_SHRINK
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_AGG_SALES_13WK
AS CALL ETL.SP_RUN('MART_SHRINK');

CREATE OR REPLACE TASK TSK_LATE_DEX_REMERGE
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_MART_SHRINK
AS CALL ETL.SP_RUN('LATE_DEX_REMERGE');

CREATE OR REPLACE TASK TSK_PURGE_STAGE
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LATE_DEX_REMERGE
AS CALL ETL.SP_RUN('PURGE_STAGE');

-- Settlement, on its own because the file is so late

CREATE OR REPLACE TASK TSK_LOAD_SETTLEMENT
  WAREHOUSE = COMPUTE_WH
  SCHEDULE  = 'USING CRON 50 4 * * * America/Los_Angeles'
  USER_TASK_TIMEOUT_MS = 5400000
AS CALL ETL.SP_RUN('LOAD_SETTLEMENT');

CREATE OR REPLACE TASK TSK_MART_SETTLE_RECON
  WAREHOUSE = COMPUTE_WH
  USER_TASK_TIMEOUT_MS = 5400000
  AFTER TSK_LOAD_SETTLEMENT
AS CALL ETL.SP_RUN('MART_SETTLE_RECON');

-- Turn both chains on, children and all
SELECT SYSTEM$TASK_DEPENDENTS_ENABLE('CCRD.ETL.TSK_LOAD_MASTER');
SELECT SYSTEM$TASK_DEPENDENTS_ENABLE('CCRD.ETL.TSK_LOAD_SETTLEMENT');
```

## feed\_arrivals\_0914\_1011.csv

[Open the file](inputs/feed_arrivals_0914_1011.csv) · CSV table, 10 KB

| BUSINESS\_DATE | FEED | FILE\_NAME | LANDED\_AT\_PACIFIC | FILE\_ROWS |
|---|---|---|---|---|
| 2026-09-13 | VMS\_EXPORT | vms\_export\_20260913.zip | 2026-09-13 23:51:28 | 71836 |
| 2026-09-13 | DEX\_READS | dex\_20260913.csv.gz | 2026-09-14 01:04:36 | 1886011 |
| 2026-09-13 | CASHLESS | cashless\_20260913.csv.gz | 2026-09-14 00:57:54 | 806053 |
| 2026-09-13 | KIOSK\_SALES | kiosk\_20260913.json.gz | 2026-09-14 01:48:22 | 253662 |
| 2026-09-13 | SETTLEMENT | settle\_20260913.csv | 2026-09-14 04:17:19 | 15012 |
| 2026-09-14 | VMS\_EXPORT | vms\_export\_20260914.zip | 2026-09-14 23:43:19 | 70072 |
| 2026-09-14 | DEX\_READS | dex\_20260914.csv.gz | 2026-09-15 00:40:56 | 1443214 |
| 2026-09-14 | CASHLESS | cashless\_20260914.csv.gz | 2026-09-15 01:06:19 | 611504 |
| 2026-09-14 | KIOSK\_SALES | kiosk\_20260914.json.gz | 2026-09-15 01:28:38 | 208191 |
| 2026-09-14 | SETTLEMENT | settle\_20260914.csv | 2026-09-15 04:42:17 | 14682 |
| 2026-09-15 | VMS\_EXPORT | vms\_export\_20260915.zip | 2026-09-15 23:58:15 | 73613 |
| 2026-09-15 | DEX\_READS | dex\_20260915.csv.gz | 2026-09-16 00:58:03 | 1524052 |
| 2026-09-15 | CASHLESS | cashless\_20260915.csv.gz | 2026-09-16 01:05:36 | 642200 |
| 2026-09-15 | KIOSK\_SALES | kiosk\_20260915.json.gz | 2026-09-16 01:45:05 | 212649 |
| 2026-09-15 | SETTLEMENT | settle\_20260915.csv | 2026-09-16 04:12:58 | 15962 |
| 2026-09-16 | VMS\_EXPORT | vms\_export\_20260916.zip | 2026-09-17 00:00:16 | 74050 |
| 2026-09-16 | DEX\_READS | dex\_20260916.csv.gz | 2026-09-17 00:56:27 | 1531103 |
| 2026-09-16 | CASHLESS | cashless\_20260916.csv.gz | 2026-09-17 00:58:55 | 609395 |
| 2026-09-16 | KIOSK\_SALES | kiosk\_20260916.json.gz | 2026-09-17 01:29:26 | 217841 |
| 2026-09-16 | SETTLEMENT | settle\_20260916.csv | 2026-09-17 04:01:33 | 15625 |
| 2026-09-17 | VMS\_EXPORT | vms\_export\_20260917.zip | 2026-09-17 23:51:54 | 72910 |
| 2026-09-17 | DEX\_READS | dex\_20260917.csv.gz | 2026-09-18 00:51:08 | 1466392 |
| 2026-09-17 | CASHLESS | cashless\_20260917.csv.gz | 2026-09-18 01:07:55 | 609031 |
| 2026-09-17 | KIOSK\_SALES | kiosk\_20260917.json.gz | 2026-09-18 01:27:28 | 213166 |
| 2026-09-17 | SETTLEMENT | settle\_20260917.csv | 2026-09-18 04:30:35 | 16009 |
| 2026-09-18 | VMS\_EXPORT | vms\_export\_20260918.zip | 2026-09-18 23:55:31 | 67562 |
| 2026-09-18 | DEX\_READS | dex\_20260918.csv.gz | 2026-09-19 00:45:33 | 1433616 |
| 2026-09-18 | CASHLESS | cashless\_20260918.csv.gz | 2026-09-19 01:08:46 | 638974 |
| 2026-09-18 | KIOSK\_SALES | kiosk\_20260918.json.gz | 2026-09-19 01:35:23 | 207668 |
| 2026-09-18 | SETTLEMENT | settle\_20260918.csv | 2026-09-19 04:15:27 | 15005 |
| 2026-09-19 | VMS\_EXPORT | vms\_export\_20260919.zip | 2026-09-19 23:59:17 | 68141 |
| 2026-09-19 | DEX\_READS | dex\_20260919.csv.gz | 2026-09-20 00:57:05 | 1511210 |
| 2026-09-19 | CASHLESS | cashless\_20260919.csv.gz | 2026-09-20 01:21:32 | 643535 |
| 2026-09-19 | KIOSK\_SALES | kiosk\_20260919.json.gz | 2026-09-20 01:32:51 | 217113 |
| 2026-09-19 | SETTLEMENT | settle\_20260919.csv | 2026-09-20 04:15:17 | 15700 |
| 2026-09-20 | VMS\_EXPORT | vms\_export\_20260920.zip | 2026-09-21 00:10:31 | 70279 |
| 2026-09-20 | DEX\_READS | dex\_20260920.csv.gz | 2026-09-21 01:00:28 | 1888304 |
| 2026-09-20 | CASHLESS | cashless\_20260920.csv.gz | 2026-09-21 01:31:17 | 851727 |
| 2026-09-20 | KIOSK\_SALES | kiosk\_20260920.json.gz | 2026-09-21 01:37:59 | 265098 |
| 2026-09-20 | SETTLEMENT | settle\_20260920.csv | 2026-09-21 04:17:37 | 16069 |
| 2026-09-21 | VMS\_EXPORT | vms\_export\_20260921.zip | 2026-09-22 00:03:17 | 69179 |
| 2026-09-21 | DEX\_READS | dex\_20260921.csv.gz | 2026-09-22 00:52:45 | 1475409 |
| 2026-09-21 | CASHLESS | cashless\_20260921.csv.gz | 2026-09-22 01:18:05 | 661819 |
| 2026-09-21 | KIOSK\_SALES | kiosk\_20260921.json.gz | 2026-09-22 01:28:40 | 209181 |
| 2026-09-21 | SETTLEMENT | settle\_20260921.csv | 2026-09-22 03:58:18 | 15807 |
| 2026-09-22 | VMS\_EXPORT | vms\_export\_20260922.zip | 2026-09-22 23:49:08 | 72785 |
| 2026-09-22 | DEX\_READS | dex\_20260922.csv.gz | 2026-09-23 00:57:40 | 1442898 |
| 2026-09-22 | CASHLESS | cashless\_20260922.csv.gz | 2026-09-23 01:10:21 | 626370 |
| 2026-09-22 | KIOSK\_SALES | kiosk\_20260922.json.gz | 2026-09-23 01:52:42 | 217846 |
| 2026-09-22 | SETTLEMENT | settle\_20260922.csv | 2026-09-23 04:04:08 | 15843 |
| 2026-09-23 | VMS\_EXPORT | vms\_export\_20260923.zip | 2026-09-23 23:58:16 | 72116 |
| 2026-09-23 | DEX\_READS | dex\_20260923.csv.gz | 2026-09-24 00:47:35 | 1450485 |
| 2026-09-23 | CASHLESS | cashless\_20260923.csv.gz | 2026-09-24 00:59:07 | 663780 |
| 2026-09-23 | KIOSK\_SALES | kiosk\_20260923.json.gz | 2026-09-24 01:47:43 | 200947 |
| 2026-09-23 | SETTLEMENT | settle\_20260923.csv | 2026-09-24 04:04:40 | 15757 |
| 2026-09-24 | VMS\_EXPORT | vms\_export\_20260924.zip | 2026-09-25 00:00:55 | 70894 |
| 2026-09-24 | DEX\_READS | dex\_20260924.csv.gz | 2026-09-25 01:11:38 | 1510778 |
| 2026-09-24 | CASHLESS | cashless\_20260924.csv.gz | 2026-09-25 01:14:06 | 630800 |
| 2026-09-24 | KIOSK\_SALES | kiosk\_20260924.json.gz | 2026-09-25 01:26:20 | 199833 |

… (81 more rows in the original file)

## nightly\_jobs.xlsx

[Open the file](inputs/nightly_jobs.xlsx) · Excel workbook, 8 KB

**Sheet: Jobs**

| Nightly jobs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Updated 10/12/2026 RY. Runs today as one chain in this order from 2:15 am, every night, except the two settlement jobs (4:50 am). "Needs first" is what each job really reads, not the chain order. |   |   |   |   |   |   |   |
| # | Job | What it does | Needs first | Reads feed | Writes | Runs now | Notes |
| 1 | LOAD\_MASTER | Machine, location and product master from the operators' VMS exports | — | VMS\_EXPORT | STG.MACHINE\_MASTER | Nightly |   |
| 2 | LOAD\_INVENTORY | Warehouse stock and open purchase orders, same zip as the master | — | VMS\_EXPORT | STG.INVENTORY | Nightly |   |
| 3 | LOAD\_DEX | DEX audit reads: vends and cash by machine and column | — | DEX\_READS | STG.DEX\_READ | Nightly | Monday mornings are the big ones, weekend reads come in a lump |
| 4 | LOAD\_CASHLESS | Card and app transactions | — | CASHLESS | STG.CASHLESS\_TXN | Nightly |   |
| 5 | LOAD\_KIOSK | Micro-market kiosk baskets | — | KIOSK\_SALES | STG.KIOSK\_SALE | Nightly | Failed 9/22 on a text price. Parser fixed the same day (RY) |
| 6 | DIM\_MACHINE\_PRODUCT | Machine, location, planogram and product dimensions | LOAD\_MASTER | — | DW.DIM\_MACHINE, DW.DIM\_PRODUCT | Nightly |   |
| 7 | FCT\_VEND\_SALES | Turns DEX reads into vends per column and merges them in | LOAD\_DEX, DIM\_MACHINE\_PRODUCT | — | DW.FCT\_VEND\_SALES | Nightly | Biggest merge of the night |
| 8 | FCT\_CASHLESS | Card and app sales matched to machines | LOAD\_CASHLESS, DIM\_MACHINE\_PRODUCT | — | DW.FCT\_CASHLESS | Nightly |   |
| 9 | FCT\_KIOSK\_SALES | Kiosk sales lines | LOAD\_KIOSK, DIM\_MACHINE\_PRODUCT | — | DW.FCT\_KIOSK\_SALES | Nightly |   |
| 10 | FCT\_INVENTORY | Stock on hand by warehouse, truck and market | LOAD\_INVENTORY, DIM\_MACHINE\_PRODUCT | — | DW.FCT\_INVENTORY | Nightly |   |
| 11 | MART\_PREKIT | Pick lists for the operators' warehouse crews | FCT\_VEND\_SALES, FCT\_INVENTORY | — | MART.PREKIT\_LIST | Nightly | Crews print it as soon as they clock in |
| 12 | MART\_ROUTE\_DAY | Driver route sheets with stops, tote numbers and cash to collect | MART\_PREKIT, FCT\_CASHLESS | — | MART.ROUTE\_DAY | Nightly |   |
| 13 | MART\_SALES\_DAILY | Daily sales by machine, product and channel | FCT\_VEND\_SALES, FCT\_CASHLESS, FCT\_KIOSK\_SALES | — | MART.SALES\_DAILY | Nightly | Behind the Sales Daily and Machine Detail pages |
| 14 | OPERATOR\_EXTRACTS | CSV extract files dropped to the operators' SFTP folders | MART\_SALES\_DAILY | — | (files) | Nightly | One file at a time, so a bigger warehouse barely helps |
| 15 | AGG\_SALES\_13WK | 13-week trend summary, full rebuild | MART\_SALES\_DAILY | — | MART.SALES\_13WK | Nightly |   |
| 16 | MART\_SHRINK | Micro-market shrink: kiosk sales against stock movement | FCT\_KIOSK\_SALES, FCT\_INVENTORY | — | MART.MARKET\_SHRINK | Nightly |   |
| 17 | LATE\_DEX\_REMERGE | Re-merges the last 35 days of DEX reads to pick up late machines | FCT\_VEND\_SALES | — | DW.FCT\_VEND\_SALES | Nightly | Late reads only matter for the monthly statements. Yasmin is happy with once a week, finished before customers log in |
| 18 | PURGE\_STAGE | Deletes stage rows older than 14 days | — | — | STG.\* | Nightly | Once a week is plenty. Keep it clear of the LOAD\_ jobs |
| 19 | LOAD\_SETTLEMENT | Card processor settlement file | — | SETTLEMENT | STG.SETTLEMENT | Nightly | Arrives long after everything else |
| 20 | MART\_SETTLE\_RECON | Card sales against what the processor paid out | LOAD\_SETTLEMENT, FCT\_CASHLESS | — | MART.SETTLEMENT\_RECON | Nightly |   |

**Sheet: Feeds**

| Overnight feeds |   |   |   |   |   |
|---|---|---|---|---|---|
| All times Pacific. The vendors follow Pacific clock time through the year. Landing times for each night are in the feed arrivals file. |   |   |   |   |   |
| Feed | From | File | Sent from about | Used by | Notes |
| VMS\_EXPORT | Operators' vending management systems, via our SFTP | vms\_export\_YYYYMMDD.zip | 11:20 pm | LOAD\_MASTER, LOAD\_INVENTORY | One zip for all operators |
| DEX\_READS | Telemetry provider | dex\_YYYYMMDD.csv.gz | 12:30 am | LOAD\_DEX | San Joaquin and Kern River will be in the same file |
| CASHLESS | Card and app processor | cashless\_YYYYMMDD.csv.gz | 12:45 am | LOAD\_CASHLESS | Same |
| KIOSK\_SALES | Kiosk software host | kiosk\_YYYYMMDD.json.gz | 1:15 am | LOAD\_KIOSK | Same |
| SETTLEMENT | Card and app processor | settle\_YYYYMMDD.csv | 3:45 am | LOAD\_SETTLEMENT | After the processor's own close |

## ready\_by\_times\_nov2026.docx

[Open the file](inputs/ready_by_times_nov2026.docx) · Word document, 38 KB

#### Ready-by times by operator

Coyote Creek Route Data, San Jose. Effective Monday, November 2, 2026. Prepared by Leilani Henry, October 13, 2026.

These are the times in the signed service schedules. All are am, Pacific, seven days a week. A dash means the operator does not take that item. Two late mornings on the same item in a calendar month earn the operator a 10% credit on that month's fee.

| **Operator**                        | **Location** | **Machines** | **Markets** | **Logins** | **Pick lists** | **Route sheets** | **Sales Daily** | **Extract file** | **Market shrink** | **13-week trend** | **Settlement** |
|-------------------------------------|--------------|--------------|-------------|------------|----------------|------------------|-----------------|------------------|-------------------|-------------------|----------------|
| Bascom Vending Co.                  | San Jose     | 742          | 18          | 6          | 4:00           | 5:00             | 6:00            | —                | 7:00              | 7:30              | 8:00           |
| Harbor & Pine Refreshment           | Santa Cruz   | 318          | 9           | 3          | 4:30           | 5:30             | 6:00            | —                | 7:00              | —                 | 8:00           |
| Delta Snack Service                 | Stockton     | 604          | —           | 4          | 4:00           | 5:00             | 6:00            | 6:30             | —                 | —                 | 8:00           |
| Redwood Break Room Co.              | Redwood City | 471          | 38          | 5          | 4:30           | 5:15             | 6:00            | —                | 6:30              | 7:30              | 8:00           |
| Tri-Valley Vend                     | Livermore    | 389          | 12          | 3          | 4:30           | 5:30             | 6:30            | —                | 7:00              | —                 | 9:00           |
| Peninsula Fresh Markets             | San Mateo    | 96           | 61          | 5          | 4:00           | 5:00             | 5:30            | 6:00             | 6:00              | 7:30              | 8:00           |
| Salinas Valley Vending              | Salinas      | 528          | 7           | 4          | 4:00           | 5:00             | 6:00            | —                | 7:30              | —                 | 8:00           |
| Eastshore Refreshments              | Hayward      | 655          | 24          | 5          | 4:15           | 5:00             | 6:00            | —                | 7:00              | 7:30              | 8:00           |
| Capitol Snack & Coffee              | Sacramento   | 812          | 27          | 7          | 4:00           | 4:45             | 5:30            | 6:00             | 6:30              | 7:00              | 7:30           |
| North Bay Vending                   | Petaluma     | 346          | —           | 2          | 5:00           | 5:45             | 6:30            | —                | —                 | —                 | 9:00           |
| Truckee Meadows Vending             | Reno, NV     | 437          | 11          | 3          | 4:30           | 5:15             | 6:00            | —                | 7:00              | —                 | 8:00           |
| Mission Peak Micro Markets          | Fremont      | 58           | 74          | 4          | 4:00           | 5:00             | 5:30            | 6:30             | 6:00              | 7:30              | 8:00           |
| Solano Vend Service                 | Vacaville    | 292          | —           | 2          | 5:00           | 6:00             | 6:30            | —                | —                 | —                 | 9:00           |
| Pajaro Coffee & Vending             | Watsonville  | 264          | 5           | 2          | 4:30           | 5:30             | 6:00            | —                | 7:30              | —                 | 8:00           |
| San Joaquin Vending & Markets (new) | Fresno       | 1,385        | 66          | 7          | 3:30           | 4:30             | 5:00            | 5:30             | 6:00              | 7:00              | 7:00           |
| Kern River Refreshment (new)        | Bakersfield  | 728          | 29          | 4          | 4:00           | 5:00             | 5:30            | —                | 6:30              | 7:30              | 8:00           |

##### For every operator

- Dashboard pages open within 8 seconds at least 19 times out of 20, between 5:00 am and 6:00 pm.

- "Ready" means the data is in the dashboards, or the file is in the operator's SFTP folder, at the time shown.

##### New operators

San Joaquin Vending & Markets: Thomas Porter, warehouse manager. His crew clocks in at 3:30 and loads 19 trucks from the pick lists. Kern River Refreshment: Brittany Carroll, operations. Both go live Monday, November 2. Their history is already loaded, and their overnight files join the regular feeds that morning.

## sizing\_tests\_oct2026.xlsx

[Open the file](inputs/sizing_tests_oct2026.xlsx) · Excel workbook, 9 KB

**Sheet: Job times**

| Job times by warehouse size |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Minutes, each job on its own on a clone with San Joaquin and Kern River loaded (16 operators). Typical = Wed 10/7. Heavy = Mon 10/5, the biggest night in the last four weeks. Spill = GB to local disk, heavy night. |   |   |   |   |   |   |   |   |   |   |   |   |
| Job | Typical XS | Typical S | Typical M | Typical L | Heavy XS | Heavy S | Heavy M | Heavy L | Spill XS | Spill S | Spill M | Spill L |
| LOAD\_MASTER | 5.6 | 4 | 3.6 | 3.5 | 5.9 | 4.2 | 3.8 | 3.7 | 0 | 0 | 0 | 0 |
| LOAD\_INVENTORY | 13.9 | 8 | 6.3 | 6 | 15.8 | 9.1 | 7.2 | 6.8 | 0 | 0 | 0 | 0 |
| LOAD\_DEX | 57.2 | 30.1 | 15.9 | 9.9 | 71.5 | 37.6 | 19.9 | 12.4 | 2.2 | 0 | 0 | 0 |
| LOAD\_CASHLESS | 29.9 | 15.8 | 9.4 | 7.2 | 35.6 | 18.8 | 11.2 | 8.6 | 0 | 0 | 0 | 0 |
| LOAD\_KIOSK | 21.6 | 12 | 7.8 | 6.9 | 25.1 | 13.9 | 9.1 | 8 | 0 | 0 | 0 | 0 |
| DIM\_MACHINE\_PRODUCT | 13.2 | 7.5 | 5.1 | 4.4 | 13.7 | 7.8 | 5.3 | 4.6 | 0 | 0 | 0 | 0 |
| FCT\_VEND\_SALES | 135.1 | 65.1 | 28.3 | 16.3 | 171 | 82.4 | 35.8 | 20.6 | 61.4 | 24.8 | 0 | 0 |
| FCT\_CASHLESS | 45.6 | 23.4 | 12.7 | 8.3 | 54.3 | 27.9 | 15.1 | 9.9 | 0 | 0 | 0 | 0 |
| FCT\_KIOSK\_SALES | 36 | 18.7 | 9.8 | 7.1 | 41.9 | 21.7 | 11.4 | 8.2 | 0 | 0 | 0 | 0 |
| FCT\_INVENTORY | 23.8 | 12.8 | 7.5 | 5.8 | 26.4 | 14.2 | 8.3 | 6.4 | 0 | 0 | 0 | 0 |
| MART\_PREKIT | 47.4 | 24.3 | 12.9 | 8.4 | 57.8 | 29.6 | 15.7 | 10.3 | 5.1 | 0 | 0 | 0 |
| MART\_ROUTE\_DAY | 26.3 | 13.8 | 8 | 6 | 30.9 | 16.2 | 9.4 | 7.1 | 0 | 0 | 0 | 0 |
| MART\_SALES\_DAILY | 64.1 | 32.8 | 16.8 | 11.3 | 77.2 | 39.5 | 20.3 | 13.6 | 4.3 | 0 | 0 | 0 |
| OPERATOR\_EXTRACTS | 25.1 | 21 | 18.8 | 18.5 | 27.3 | 22.8 | 20.4 | 20.1 | 0 | 0 | 0 | 0 |
| AGG\_SALES\_13WK | 81.3 | 41.1 | 21.1 | 14 | 86.5 | 43.7 | 22.4 | 14.9 | 9.7 | 0.6 | 0 | 0 |
| MART\_SHRINK | 25.8 | 13.7 | 8 | 6.4 | 29.6 | 15.8 | 9.2 | 7.3 | 0 | 0 | 0 | 0 |
| LATE\_DEX\_REMERGE | 150.1 | 72.3 | 31.5 | 19.8 | 158 | 76.1 | 33.2 | 20.8 | 48.9 | 13.2 | 0 | 0 |
| PURGE\_STAGE | 4.4 | 4.1 | 4 | 4 | 4.4 | 4.1 | 4 | 4 | 0 | 0 | 0 | 0 |
| LOAD\_SETTLEMENT | 11 | 6.6 | 5.5 | 5.3 | 12.2 | 7.3 | 6.1 | 5.9 | 0 | 0 | 0 | 0 |
| MART\_SETTLE\_RECON | 25 | 13.1 | 8 | 6.9 | 27.8 | 14.6 | 8.9 | 7.7 | 0 | 0 | 0 | 0 |

**Sheet: Side by side**

| Running jobs together on one warehouse |   |   |   |   |
|---|---|---|---|---|
| Heavy night, 10/5 clone. Two at once is fine on S, M and L, any pair I tried. Three at once is not. |   |   |   |   |
| Size | Jobs at once | Jobs | Each on its own, min | Together, min |
| S | 2 | LOAD\_CASHLESS + LOAD\_KIOSK | 18.8 / 13.9 | 18.8 / 13.8 |
| S | 2 | MART\_SALES\_DAILY + MART\_SHRINK | 39.5 / 15.8 | 39.9 / 15.7 |
| M | 2 | LOAD\_DEX + LOAD\_CASHLESS | 19.9 / 11.2 | 20.0 / 11.2 |
| M | 2 | FCT\_VEND\_SALES + FCT\_CASHLESS | 35.8 / 15.1 | 35.5 / 15.2 |
| M | 2 | OPERATOR\_EXTRACTS + AGG\_SALES\_13WK | 20.4 / 22.4 | 20.2 / 22.5 |
| L | 2 | FCT\_VEND\_SALES + LOAD\_KIOSK | 20.6 / 8.0 | 20.4 / 7.9 |
| S | 3 | LOAD\_CASHLESS + LOAD\_KIOSK + FCT\_INVENTORY | 18.8 / 13.9 / 14.2 | 27.5 / 20.6 / 20.6 |
| M | 3 | FCT\_VEND\_SALES + FCT\_CASHLESS + LOAD\_KIOSK | 35.8 / 15.1 / 9.1 | 54.2 / 23.2 / 14.1 |
| M | 3 | MART\_SALES\_DAILY + MART\_PREKIT + FCT\_KIOSK\_SALES | 20.3 / 15.7 / 11.4 | 28.8 / 22.2 / 16.4 |
| L | 3 | FCT\_VEND\_SALES + FCT\_CASHLESS + LOAD\_KIOSK | 20.6 / 9.9 / 8.0 | 28.0 / 13.8 / 10.9 |

**Sheet: Dashboard replay**

| Dashboard replay |   |   |   |   |
|---|---|---|---|---|
| Replayed Mon 10/5, 5 am to 6 pm, scaled up to 16 operators, on a warehouse with nothing else running. Page load time in seconds, 95th percentile, by size and auto-suspend setting. |   |   |   |   |
| Size | 60 sec | 120 sec | 300 sec | 600 sec |
| XS | 14.8 | 12.3 | 10.9 | 10.4 |
| S | 8.9 | 6.8 | 5.4 | 5.1 |
| M | 7.1 | 5.2 | 4.3 | 4.1 |
| Short auto-suspend is slower because the warehouse loses its local cache each time it stops. |   |   |   |   |
| Analysts' queries |   |   |   |   |
| Yasmin and Lars's 20 usual queries back to back, total minutes. They say XS is fine as long as they aren't in the customers' way. |   |   |   |   |
| Size | XS | S | M |   |
| Total minutes | 29.6 | 16.1 | 10.2 |   |

## task\_history\_0914\_1011.csv

[Open the file](inputs/task_history_0914_1011.csv) · CSV table, 75 KB

| JOB | QUERY\_ID | SCHEDULED\_TIME | START\_TIME | COMPLETED\_TIME | STATE | WAREHOUSE\_SIZE | ROWS\_WRITTEN | ERROR\_MESSAGE |
|---|---|---|---|---|---|---|---|---|
| LOAD\_MASTER | 01bb1d3a-5d9b-40af-0000-3c9d9f9fe30b | 2026-09-14 02:15:00 | 2026-09-14 02:15:04 | 2026-09-14 02:18:02 | SUCCEEDED | MEDIUM | 9697 |   |
| LOAD\_INVENTORY | 01b73ba4-72de-8248-0000-3c9d2b0d5cd1 | 2026-09-14 02:15:00 | 2026-09-14 02:18:07 | 2026-09-14 02:23:26 | SUCCEEDED | MEDIUM | 62139 |   |
| LOAD\_DEX | 01b89b19-fb7c-ac30-0000-3c9dcaccc06b | 2026-09-14 02:15:00 | 2026-09-14 02:23:33 | 2026-09-14 02:37:20 | SUCCEEDED | MEDIUM | 1886011 |   |
| LOAD\_CASHLESS | 01bf0c4c-660b-1310-0000-3c9d6c9f067f | 2026-09-14 02:15:00 | 2026-09-14 02:37:23 | 2026-09-14 02:45:38 | SUCCEEDED | MEDIUM | 806053 |   |
| LOAD\_KIOSK | 01bfeee4-e625-356b-0000-3c9d07be0e0b | 2026-09-14 02:15:00 | 2026-09-14 02:45:43 | 2026-09-14 02:52:05 | SUCCEEDED | MEDIUM | 253662 |   |
| DIM\_MACHINE\_PRODUCT | 01bf2ec4-ae2e-c73e-0000-3c9daaefe1c5 | 2026-09-14 02:15:00 | 2026-09-14 02:52:08 | 2026-09-14 02:56:20 | SUCCEEDED | MEDIUM | 11567 |   |
| FCT\_VEND\_SALES | 01b652fc-dd6f-a780-0000-3c9db2fc1c18 | 2026-09-14 02:15:00 | 2026-09-14 02:56:28 | 2026-09-14 03:20:40 | SUCCEEDED | MEDIUM | 1839609 |   |
| FCT\_CASHLESS | 01bc4dde-cc1f-9a71-0000-3c9df48c2de7 | 2026-09-14 02:15:00 | 2026-09-14 03:20:48 | 2026-09-14 03:32:12 | SUCCEEDED | MEDIUM | 761814 |   |
| FCT\_KIOSK\_SALES | 01b8b7c5-5eb2-a69f-0000-3c9d447de417 | 2026-09-14 02:15:00 | 2026-09-14 03:32:16 | 2026-09-14 03:40:39 | SUCCEEDED | MEDIUM | 245849 |   |
| FCT\_INVENTORY | 01b8bccc-c9b9-d259-0000-3c9d715abf2d | 2026-09-14 02:15:00 | 2026-09-14 03:40:47 | 2026-09-14 03:46:58 | SUCCEEDED | MEDIUM | 72797 |   |
| MART\_PREKIT | 01bdd6cf-4611-9e11-0000-3c9dea0dce57 | 2026-09-14 02:15:00 | 2026-09-14 03:47:04 | 2026-09-14 03:58:14 | SUCCEEDED | MEDIUM | 45471 |   |
| MART\_ROUTE\_DAY | 01bbc805-6e11-c94b-0000-3c9d187ab0cc | 2026-09-14 02:15:00 | 2026-09-14 03:58:23 | 2026-09-14 04:05:16 | SUCCEEDED | MEDIUM | 7043 |   |
| MART\_SALES\_DAILY | 01bc9954-544f-2996-0000-3c9dc5553a3c | 2026-09-14 02:15:00 | 2026-09-14 04:05:22 | 2026-09-14 04:19:57 | SUCCEEDED | MEDIUM | 484283 |   |
| OPERATOR\_EXTRACTS | 01bf8a11-85d4-dcad-0000-3c9d80c5d85c | 2026-09-14 02:15:00 | 2026-09-14 04:20:01 | 2026-09-14 04:36:44 | SUCCEEDED | MEDIUM | 144427 |   |
| AGG\_SALES\_13WK | 01b1505b-909c-0fb5-0000-3c9d1d67ad3a | 2026-09-14 02:15:00 | 2026-09-14 04:36:52 | 2026-09-14 04:53:23 | SUCCEEDED | MEDIUM | 2110239 |   |
| LOAD\_SETTLEMENT | 01b6d9cf-6ed6-dbf1-0000-3c9d112a9d5a | 2026-09-14 04:50:00 | 2026-09-14 04:50:03 | 2026-09-14 04:54:44 | SUCCEEDED | MEDIUM | 15012 |   |
| MART\_SHRINK | 01b4387b-2e31-c953-0000-3c9ddc663fbc | 2026-09-14 02:15:00 | 2026-09-14 04:53:31 | 2026-09-14 05:00:11 | SUCCEEDED | MEDIUM | 11402 |   |
| MART\_SETTLE\_RECON | 01ba1926-31c8-c897-0000-3c9dbf4d1e9a | 2026-09-14 04:50:00 | 2026-09-14 04:54:52 | 2026-09-14 05:01:30 | SUCCEEDED | MEDIUM | 18311 |   |
| LATE\_DEX\_REMERGE | 01bbe568-8efb-615a-0000-3c9d9f495eb2 | 2026-09-14 02:15:00 | 2026-09-14 05:00:18 | 2026-09-14 05:25:06 | SUCCEEDED | MEDIUM | 32733 |   |
| PURGE\_STAGE | 01b0320f-62d1-a312-0000-3c9d77edf283 | 2026-09-14 02:15:00 | 2026-09-14 05:25:09 | 2026-09-14 05:28:33 | SUCCEEDED | MEDIUM | 3097010 |   |
| LOAD\_MASTER | 01bc3927-58c2-f944-0000-3c9d5bd09571 | 2026-09-15 02:15:00 | 2026-09-15 02:15:06 | 2026-09-15 02:18:00 | SUCCEEDED | MEDIUM | 9459 |   |
| LOAD\_INVENTORY | 01bab3a4-9c85-967d-0000-3c9dc5f8afad | 2026-09-15 02:15:00 | 2026-09-15 02:18:09 | 2026-09-15 02:22:52 | SUCCEEDED | MEDIUM | 60613 |   |
| LOAD\_DEX | 01ba2e8b-172a-0f64-0000-3c9dee4eba63 | 2026-09-15 02:15:00 | 2026-09-15 02:23:01 | 2026-09-15 02:34:17 | SUCCEEDED | MEDIUM | 1443214 |   |
| LOAD\_CASHLESS | 01ba2422-729f-549e-0000-3c9ddd6b50ca | 2026-09-15 02:15:00 | 2026-09-15 02:34:22 | 2026-09-15 02:41:40 | SUCCEEDED | MEDIUM | 611504 |   |
| LOAD\_KIOSK | 01bcf34e-a82c-c4f9-0000-3c9db1f3cb51 | 2026-09-15 02:15:00 | 2026-09-15 02:41:45 | 2026-09-15 02:47:42 | SUCCEEDED | MEDIUM | 208191 |   |
| DIM\_MACHINE\_PRODUCT | 01b51e70-0ca1-9a6f-0000-3c9d1cc49725 | 2026-09-15 02:15:00 | 2026-09-15 02:47:51 | 2026-09-15 02:51:42 | SUCCEEDED | MEDIUM | 9635 |   |
| FCT\_VEND\_SALES | 01b48911-ce48-c035-0000-3c9d87d18eb3 | 2026-09-15 02:15:00 | 2026-09-15 02:51:47 | 2026-09-15 03:12:29 | SUCCEEDED | MEDIUM | 1439176 |   |
| FCT\_CASHLESS | 01bd579b-cb74-018e-0000-3c9d6bd7fa1e | 2026-09-15 02:15:00 | 2026-09-15 03:12:33 | 2026-09-15 03:21:45 | SUCCEEDED | MEDIUM | 628597 |   |
| FCT\_KIOSK\_SALES | 01b82d9d-7142-7c80-0000-3c9d60d05720 | 2026-09-15 02:15:00 | 2026-09-15 03:21:47 | 2026-09-15 03:28:42 | SUCCEEDED | MEDIUM | 202002 |   |
| FCT\_INVENTORY | 01bc8969-2291-4364-0000-3c9d665c2dd8 | 2026-09-15 02:15:00 | 2026-09-15 03:28:45 | 2026-09-15 03:34:32 | SUCCEEDED | MEDIUM | 61525 |   |
| MART\_PREKIT | 01bb3a23-2cb1-f9ee-0000-3c9ddf1a12bc | 2026-09-15 02:15:00 | 2026-09-15 03:34:39 | 2026-09-15 03:44:35 | SUCCEEDED | MEDIUM | 39221 |   |
| MART\_ROUTE\_DAY | 01bd22b3-f1cd-767e-0000-3c9db8f460ca | 2026-09-15 02:15:00 | 2026-09-15 03:44:38 | 2026-09-15 03:50:38 | SUCCEEDED | MEDIUM | 5810 |   |
| MART\_SALES\_DAILY | 01b4806c-e83f-1aa5-0000-3c9d705c339c | 2026-09-15 02:15:00 | 2026-09-15 03:50:44 | 2026-09-15 04:03:02 | SUCCEEDED | MEDIUM | 427324 |   |
| OPERATOR\_EXTRACTS | 01bad249-c8fb-c9cd-0000-3c9d74bf0188 | 2026-09-15 02:15:00 | 2026-09-15 04:03:08 | 2026-09-15 04:18:52 | SUCCEEDED | MEDIUM | 123222 |   |
| AGG\_SALES\_13WK | 01bd0fb8-660b-3c24-0000-3c9d4ff6fc2f | 2026-09-15 02:15:00 | 2026-09-15 04:18:56 | 2026-09-15 04:34:43 | SUCCEEDED | MEDIUM | 1748526 |   |
| MART\_SHRINK | 01bc1397-c6de-8c5f-0000-3c9dc196925b | 2026-09-15 02:15:00 | 2026-09-15 04:34:52 | 2026-09-15 04:40:35 | SUCCEEDED | MEDIUM | 9787 |   |
| LATE\_DEX\_REMERGE | 01b93939-6aee-7bca-0000-3c9d29d19425 | 2026-09-15 02:15:00 | 2026-09-15 04:40:39 | 2026-09-15 05:03:16 | SUCCEEDED | MEDIUM | 25744 |   |
| LOAD\_SETTLEMENT | 01b2b881-cee8-18a1-0000-3c9da79ec33c | 2026-09-15 04:50:00 | 2026-09-15 04:50:05 | 2026-09-15 04:54:22 | SUCCEEDED | MEDIUM | 14682 |   |
| MART\_SETTLE\_RECON | 01bfdfe9-5cfa-e499-0000-3c9d29435d3f | 2026-09-15 04:50:00 | 2026-09-15 04:54:27 | 2026-09-15 05:00:50 | SUCCEEDED | MEDIUM | 14687 |   |
| PURGE\_STAGE | 01bf5101-3cbb-7e97-0000-3c9d800d01a1 | 2026-09-15 02:15:00 | 2026-09-15 05:03:18 | 2026-09-15 05:06:49 | SUCCEEDED | MEDIUM | 2581153 |   |
| LOAD\_MASTER | 01b9defa-aef1-b3a8-0000-3c9d859cc275 | 2026-09-16 02:15:00 | 2026-09-16 02:15:02 | 2026-09-16 02:17:52 | SUCCEEDED | MEDIUM | 9937 |   |
| LOAD\_INVENTORY | 01b95332-30ef-f747-0000-3c9da21eb419 | 2026-09-16 02:15:00 | 2026-09-16 02:18:01 | 2026-09-16 02:22:58 | SUCCEEDED | MEDIUM | 63676 |   |
| LOAD\_DEX | 01b34a79-6f3c-b838-0000-3c9d194a045a | 2026-09-16 02:15:00 | 2026-09-16 02:23:03 | 2026-09-16 02:34:27 | SUCCEEDED | MEDIUM | 1524052 |   |
| LOAD\_CASHLESS | 01bba50b-b09c-91cb-0000-3c9d586e547b | 2026-09-16 02:15:00 | 2026-09-16 02:34:31 | 2026-09-16 02:41:39 | SUCCEEDED | MEDIUM | 642200 |   |
| LOAD\_KIOSK | 01bb28f0-1c66-6d0f-0000-3c9de78b0419 | 2026-09-16 02:15:00 | 2026-09-16 02:41:45 | 2026-09-16 02:47:46 | SUCCEEDED | MEDIUM | 212649 |   |
| DIM\_MACHINE\_PRODUCT | 01bebb21-ec86-9ac4-0000-3c9dff1a1d71 | 2026-09-16 02:15:00 | 2026-09-16 02:47:53 | 2026-09-16 02:51:53 | SUCCEEDED | MEDIUM | 9564 |   |
| FCT\_VEND\_SALES | 01b35dcb-2b78-fbc1-0000-3c9da1a53a75 | 2026-09-16 02:15:00 | 2026-09-16 02:51:56 | 2026-09-16 03:12:53 | SUCCEEDED | MEDIUM | 1527151 |   |
| FCT\_CASHLESS | 01b35c9f-0479-61ce-0000-3c9da00d0f5e | 2026-09-16 02:15:00 | 2026-09-16 03:12:59 | 2026-09-16 03:22:44 | SUCCEEDED | MEDIUM | 651240 |   |
| FCT\_KIOSK\_SALES | 01b8bee8-27a3-1282-0000-3c9d5e2b608b | 2026-09-16 02:15:00 | 2026-09-16 03:22:47 | 2026-09-16 03:29:47 | SUCCEEDED | MEDIUM | 210699 |   |
| FCT\_INVENTORY | 01b397e4-3293-c830-0000-3c9d2dd2cdd1 | 2026-09-16 02:15:00 | 2026-09-16 03:29:54 | 2026-09-16 03:35:19 | SUCCEEDED | MEDIUM | 59084 |   |
| MART\_PREKIT | 01b62692-de3c-15d0-0000-3c9d5a05280c | 2026-09-16 02:15:00 | 2026-09-16 03:35:22 | 2026-09-16 03:45:00 | SUCCEEDED | MEDIUM | 37311 |   |
| MART\_ROUTE\_DAY | 01bac72b-8de9-96ba-0000-3c9d0bcb54f0 | 2026-09-16 02:15:00 | 2026-09-16 03:45:04 | 2026-09-16 03:50:48 | SUCCEEDED | MEDIUM | 6107 |   |
| MART\_SALES\_DAILY | 01b3ec91-ce61-af96-0000-3c9dcf624c8e | 2026-09-16 02:15:00 | 2026-09-16 03:50:54 | 2026-09-16 04:02:57 | SUCCEEDED | MEDIUM | 403837 |   |
| OPERATOR\_EXTRACTS | 01b973db-2af5-247b-0000-3c9df68ba64d | 2026-09-16 02:15:00 | 2026-09-16 04:03:04 | 2026-09-16 04:18:25 | SUCCEEDED | MEDIUM | 123472 |   |
| AGG\_SALES\_13WK | 01ba3570-96c5-196c-0000-3c9d16cda7f9 | 2026-09-16 02:15:00 | 2026-09-16 04:18:30 | 2026-09-16 04:33:59 | SUCCEEDED | MEDIUM | 1671549 |   |
| MART\_SHRINK | 01b3f032-a8ad-1e39-0000-3c9d68f1ffae | 2026-09-16 02:15:00 | 2026-09-16 04:34:07 | 2026-09-16 04:40:11 | SUCCEEDED | MEDIUM | 9710 |   |
| LATE\_DEX\_REMERGE | 01be4cdf-9dba-34de-0000-3c9d53fb28af | 2026-09-16 02:15:00 | 2026-09-16 04:40:20 | 2026-09-16 05:03:55 | SUCCEEDED | MEDIUM | 25558 |   |
| LOAD\_SETTLEMENT | 01bf6aad-b8b7-0d02-0000-3c9dc6cead38 | 2026-09-16 04:50:00 | 2026-09-16 04:50:09 | 2026-09-16 04:54:28 | SUCCEEDED | MEDIUM | 15962 |   |
| MART\_SETTLE\_RECON | 01b45f78-40b2-fd87-0000-3c9d54472ba9 | 2026-09-16 04:50:00 | 2026-09-16 04:54:30 | 2026-09-16 05:00:42 | SUCCEEDED | MEDIUM | 15274 |   |

… (502 more rows in the original file)

## user\_query\_log\_0914\_1011.csv

[Open the file](inputs/user_query_log_0914_1011.csv) · CSV table, 1.0 MB

| QUERY\_ID | START\_TIME | USER\_NAME | ROLE\_NAME | WAREHOUSE | DASHBOARD\_PAGE | QUEUED\_SEC | EXEC\_SEC | MB\_SCANNED |
|---|---|---|---|---|---|---|---|---|
| 01b51f27-05c5-59ba-0000-3c9d2fa58567 | 2026-09-14 05:06:04 | DASH\_DELTASNACK | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.9 | 79.5 |
| 01bc8ef2-8f00-e838-0000-3c9d67e6c224 | 2026-09-14 05:06:04 | DASH\_DELTASNACK | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 3.0 | 7.9 | 50.5 |
| 01ba425f-41f6-4412-0000-3c9dc499a985 | 2026-09-14 05:06:05 | DASH\_DELTASNACK | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 4.8 | 1.3 | 620.7 |
| 01b6d030-21cd-c339-0000-3c9d73d19bdc | 2026-09-14 05:06:05 | DASH\_DELTASNACK | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 5.6 | 22.1 |
| 01b5059f-8bc9-63d1-0000-3c9dd1344d0e | 2026-09-14 05:06:05 | DASH\_DELTASNACK | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 1.8 | 12.1 | 113.0 |
| 01b99f22-a6b4-696d-0000-3c9d7a789a3e | 2026-09-14 05:06:22 | DASH\_TRIVALLEY | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 3.5 | 52.0 |
| 01bc0b3d-b359-6270-0000-3c9d5d0c80bd | 2026-09-14 05:06:22 | DASH\_TRIVALLEY | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 7.1 | 3.2 | 33.1 |
| 01b6885d-2ac4-d14e-0000-3c9dedfc18a7 | 2026-09-14 05:06:23 | DASH\_TRIVALLEY | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 1.2 | 3.0 | 120.2 |
| 01bf4f3b-3144-2bb3-0000-3c9de41cd3ce | 2026-09-14 05:06:23 | DASH\_TRIVALLEY | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 5.7 | 1.9 | 81.6 |
| 01b46e16-7a10-e6ea-0000-3c9dd3620a21 | 2026-09-14 05:08:39 | DASH\_PAJARO | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 0.0 | 1.9 | 55.6 |
| 01bdb271-5783-4667-0000-3c9df1bfceb5 | 2026-09-14 05:08:39 | DASH\_PAJARO | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 2.1 | 1.2 | 77.4 |
| 01beb11a-8545-068b-0000-3c9d1469732e | 2026-09-14 05:08:39 | DASH\_PAJARO | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 22.1 | 2.9 | 46.5 |
| 01b3c54e-17ba-43f6-0000-3c9db307daf7 | 2026-09-14 05:12:08 | DASH\_CAPITOL | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 3.3 | 158.0 |
| 01b58110-b0ae-47e3-0000-3c9d3275e137 | 2026-09-14 05:12:08 | DASH\_CAPITOL | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 11.2 | 1.5 | 33.6 |
| 01ba43cc-f87b-7d26-0000-3c9d82723050 | 2026-09-14 05:12:09 | DASH\_CAPITOL | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 1.3 | 10.2 | 70.1 |
| 01b70841-e238-2ab2-0000-3c9d91498e33 | 2026-09-14 05:12:09 | DASH\_CAPITOL | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 1.1 | 1.9 | 54.2 |
| 01b5f4de-e6d5-2410-0000-3c9d342f0b05 | 2026-09-14 05:12:09 | DASH\_CAPITOL | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 3.2 | 53.4 |
| 01b105e6-f9ab-ccf1-0000-3c9d4b22a7ac | 2026-09-14 05:14:44 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 7.4 | 51.0 |
| 01bfe7ca-071a-0348-0000-3c9d65316125 | 2026-09-14 05:14:44 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 17.4 | 2.5 | 49.0 |
| 01bcdfa6-44aa-fa4c-0000-3c9d430f37bd | 2026-09-14 05:14:45 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 2.2 | 9.2 | 48.2 |
| 01b60256-ea47-1da4-0000-3c9d9646f1a3 | 2026-09-14 05:14:45 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 8.1 | 3.3 | 110.0 |
| 01bf77dc-101b-7566-0000-3c9dfebaf20a | 2026-09-14 05:15:25 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 23.7 | 4.3 | 63.0 |
| 01bd79c9-6752-019d-0000-3c9d8bcf6b52 | 2026-09-14 05:15:25 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 10.3 | 5.7 | 54.3 |
| 01b42de3-a818-d4a5-0000-3c9d5d087c26 | 2026-09-14 05:15:25 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.5 | 25.8 |
| 01b4dcb6-30cb-178c-0000-3c9dc6e75df2 | 2026-09-14 05:15:25 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 8.9 | 5.1 | 105.6 |
| 01b676c8-f0a0-6e32-0000-3c9d4e1cf417 | 2026-09-14 05:15:26 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 3.1 | 4.4 | 123.0 |
| 01bec086-0e66-c4e8-0000-3c9d4af20a53 | 2026-09-14 05:25:06 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 2.6 | 4.1 | 120.5 |
| 01b5d377-7329-4b95-0000-3c9d4a5985a1 | 2026-09-14 05:25:07 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 12.8 | 1.3 | 58.2 |
| 01bef906-5cd2-72ef-0000-3c9dfbde394c | 2026-09-14 05:25:07 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 6.2 | 2.0 | 68.6 |
| 01b40014-7376-7e55-0000-3c9dbe7a9586 | 2026-09-14 05:25:07 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 10.7 | 4.9 | 77.0 |
| 01bd0184-cb63-e235-0000-3c9d284acfaa | 2026-09-14 05:25:07 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.9 | 45.6 |
| 01b34ddc-f676-0513-0000-3c9df6a7d1d7 | 2026-09-14 05:28:55 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 1.2 | 60.6 |
| 01b873ce-5a67-3a68-0000-3c9d7aaf97bf | 2026-09-14 05:28:55 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 1.1 | 25.1 |
| 01b0c866-6658-5f21-0000-3c9d4d40fe9c | 2026-09-14 05:28:56 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 2.0 | 86.1 |
| 01beb3da-0561-200e-0000-3c9d7211fcde | 2026-09-14 05:28:56 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | machine\_detail | 0.0 | 2.4 | 157.1 |
| 01bd3516-7fcc-bd07-0000-3c9dc466d513 | 2026-09-14 05:31:01 | DASH\_HARBORPINE | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 0.0 | 2.9 | 68.4 |
| 01b672c9-fd69-2221-0000-3c9d1b264d37 | 2026-09-14 05:31:01 | DASH\_HARBORPINE | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 0.0 | 2.5 | 144.0 |
| 01bdf49a-3b71-08eb-0000-3c9d8c342c26 | 2026-09-14 05:31:02 | DASH\_HARBORPINE | DASH\_ROLE | COMPUTE\_WH | market\_shrink | 0.0 | 1.3 | 34.1 |
| 01bd1aa9-ae89-d827-0000-3c9d91caf43c | 2026-09-14 05:31:25 | DASH\_MISSIONPK | DASH\_ROLE | COMPUTE\_WH | route\_day | 0.0 | 1.9 | 51.2 |
| 01b0c2cf-fc6f-b5cd-0000-3c9d71a231db | 2026-09-14 05:31:26 | DASH\_MISSIONPK | DASH\_ROLE | COMPUTE\_WH | route\_day | 0.0 | 2.7 | 92.7 |
| 01bb9ce1-e9e7-b5c2-0000-3c9d6287b319 | 2026-09-14 05:31:26 | DASH\_MISSIONPK | DASH\_ROLE | COMPUTE\_WH | route\_day | 0.0 | 1.9 | 134.7 |
| 01b7d45e-de93-b0ed-0000-3c9d7dcd3fc4 | 2026-09-14 05:34:31 | DASH\_TRUCKEE | DASH\_ROLE | COMPUTE\_WH | trend\_13wk | 0.0 | 0.9 | 31.9 |
| 01bc4ed1-1c36-9e9f-0000-3c9df36de20a | 2026-09-14 05:34:31 | DASH\_TRUCKEE | DASH\_ROLE | COMPUTE\_WH | trend\_13wk | 0.0 | 0.5 | 69.3 |
| 01bbd5ad-62d5-48b7-0000-3c9d29677ad9 | 2026-09-14 05:34:31 | DASH\_TRUCKEE | DASH\_ROLE | COMPUTE\_WH | trend\_13wk | 0.0 | 2.1 | 33.4 |
| 01b0979b-8007-a884-0000-3c9d87686337 | 2026-09-14 05:34:31 | DASH\_TRUCKEE | DASH\_ROLE | COMPUTE\_WH | trend\_13wk | 0.0 | 3.2 | 275.8 |
| 01bbeb82-32ec-3073-0000-3c9df9a1cae9 | 2026-09-14 05:39:47 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.1 | 110.0 |
| 01b49b0c-7ba9-459c-0000-3c9d041a82db | 2026-09-14 05:39:48 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.2 | 41.1 |
| 01b25c75-087a-c591-0000-3c9d5bf427c5 | 2026-09-14 05:39:48 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.7 | 37.3 |
| 01b7f545-1ebd-23a1-0000-3c9d7833f8da | 2026-09-14 05:39:48 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.2 | 56.3 |
| 01b0d70a-59c5-c728-0000-3c9dfdabc9b3 | 2026-09-14 05:39:48 | DASH\_PENFRESH | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.8 | 138.3 |
| 01b2dabf-d8a2-3656-0000-3c9df723aa90 | 2026-09-14 05:40:43 | DASH\_SALINAS | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.0 | 111.8 |
| 01bc777f-9a6c-3c56-0000-3c9d5467756c | 2026-09-14 05:40:43 | DASH\_SALINAS | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.7 | 100.2 |
| 01b24d59-6bd8-4db4-0000-3c9d7bbf158a | 2026-09-14 05:40:43 | DASH\_SALINAS | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.5 | 52.8 |
| 01be26f2-4a1f-e759-0000-3c9d97bc374c | 2026-09-14 05:40:44 | DASH\_SALINAS | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.5 | 117.1 |
| 01b1e1e5-0a46-7563-0000-3c9d3630ba24 | 2026-09-14 05:40:44 | DASH\_SALINAS | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.2 | 31.7 |
| 01b13258-381c-795c-0000-3c9df9b602ac | 2026-09-14 05:43:22 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.8 | 207.1 |
| 01bfa680-9b64-0f45-0000-3c9dfd57e6cc | 2026-09-14 05:43:22 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 1.7 | 40.5 |
| 01b4f306-f366-a9e5-0000-3c9da6cf9cac | 2026-09-14 05:43:23 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.4 | 21.0 |
| 01b364bf-f9d7-9e86-0000-3c9d28b6671b | 2026-09-14 05:43:23 | DASH\_REDWOOD | DASH\_ROLE | COMPUTE\_WH | sales\_daily | 0.0 | 2.6 | 120.0 |

… (8,999 more rows in the original file)

## warehouse\_metering\_0914\_1011.csv

[Open the file](inputs/warehouse_metering_0914_1011.csv) · CSV table, 1 KB

| USAGE\_DATE | WAREHOUSE\_NAME | CREDITS\_USED\_COMPUTE | CREDITS\_USED\_CLOUD\_SERVICES |
|---|---|---|---|
| 2026-09-14 | COMPUTE\_WH | 52.45 | 1.23 |
| 2026-09-15 | COMPUTE\_WH | 49.18 | 1.47 |
| 2026-09-16 | COMPUTE\_WH | 49.11 | 1.31 |
| 2026-09-17 | COMPUTE\_WH | 48.42 | 1.49 |
| 2026-09-18 | COMPUTE\_WH | 51.24 | 1.14 |
| 2026-09-19 | COMPUTE\_WH | 30.01 | 0.93 |
| 2026-09-20 | COMPUTE\_WH | 19.21 | 0.41 |
| 2026-09-21 | COMPUTE\_WH | 52.90 | 1.42 |
| 2026-09-22 | COMPUTE\_WH | 48.60 | 1.09 |
| 2026-09-23 | COMPUTE\_WH | 48.47 | 1.61 |
| 2026-09-24 | COMPUTE\_WH | 50.61 | 1.77 |
| 2026-09-25 | COMPUTE\_WH | 49.74 | 1.41 |
| 2026-09-26 | COMPUTE\_WH | 29.13 | 1.09 |
| 2026-09-27 | COMPUTE\_WH | 20.30 | 0.54 |
| 2026-09-28 | COMPUTE\_WH | 50.83 | 1.83 |
| 2026-09-29 | COMPUTE\_WH | 49.47 | 1.59 |
| 2026-09-30 | COMPUTE\_WH | 51.04 | 1.80 |
| 2026-10-01 | COMPUTE\_WH | 48.28 | 1.21 |
| 2026-10-02 | COMPUTE\_WH | 44.57 | 1.28 |
| 2026-10-03 | COMPUTE\_WH | 28.56 | 0.89 |
| 2026-10-04 | COMPUTE\_WH | 20.68 | 0.50 |
| 2026-10-05 | COMPUTE\_WH | 51.30 | 1.75 |
| 2026-10-06 | COMPUTE\_WH | 48.78 | 1.23 |
| 2026-10-07 | COMPUTE\_WH | 49.88 | 1.06 |
| 2026-10-08 | COMPUTE\_WH | 51.33 | 1.17 |
| 2026-10-09 | COMPUTE\_WH | 50.25 | 1.55 |
| 2026-10-10 | COMPUTE\_WH | 30.62 | 0.96 |
| 2026-10-11 | COMPUTE\_WH | 20.02 | 0.59 |
