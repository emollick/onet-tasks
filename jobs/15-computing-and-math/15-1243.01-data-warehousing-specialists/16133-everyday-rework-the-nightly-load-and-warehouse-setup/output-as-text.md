# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## new\_setup\_nov2.sql

[Open the file](output/new_setup_nov2.sql) · SQL code, 18 KB

```
-- ============================================================================
-- Coyote Creek Route Data : new warehouse and task setup, live Mon Nov 2, 2026
-- Goes from current_setup.sql (pulled 2026-10-12) to the new setup.
-- Snowflake Standard Edition.  Database CCRD.  TIMEZONE = 'America/Los_Angeles'
-- ============================================================================
--
-- WHEN    Sunday Nov 1, 2026, after noon and done by 4:00 pm Pacific.
--         4 pm is midnight UTC. The monthly spending limits start counting on
--         the UTC date, so after 4 pm they would reset on the 2nd of each month
--         instead of the 1st.
-- WHO     One person who can use SYSADMIN, ACCOUNTADMIN, USERADMIN and ETL_ROLE.
--         ACCOUNTADMIN is new: only it can create spending limits.
-- BEFORE  Limit emails go only to account admins who have turned notifications
--         on in their own Snowsight profile, with a verified email. Do that first.
-- HOW     Run it top to bottom and stop at the first error. Nothing old changes
--         until step 5, so an error in steps 1 to 4 leaves the night run as it was.
--         It is safe to run again from the top. The spending limits then start
--         counting again from zero.
-- AFTER   Sign the dashboard tool and the analysts' SQL tool out and in again.
--         They pick up the new default warehouse only when they sign in.
--
-- What ends up where
--   NIGHT_WH    Medium   off after  60 s   all 20 jobs        ETL_ROLE
--   DASH_WH     Small    off after 120 s   16 operators       DASH_ROLE
--   ANALYST_WH  X-Small  off after  60 s   Yasmin and Lars    ANALYST_ROLE
--   COMPUTE_WH  retired, dropped a week later (step 9)
--
-- SP_RUN and CTL.JOB_DEP are not touched. SP_RUN still checks each job's real
-- upstream jobs. The AFTER lists below cover all of them.

-- ---------------------------------------------------------------------------
-- 1. Stop here if it's too early
-- ---------------------------------------------------------------------------
USE ROLE SYSADMIN;
USE WAREHOUSE COMPUTE_WH;
ALTER SESSION SET TIMEZONE = 'America/Los_Angeles';

EXECUTE IMMEDIATE $$
DECLARE
  too_early EXCEPTION (-20001, 'Too early. Run this on Sunday Nov 1, 2026, once the old night run has finished.');
BEGIN
  IF (CURRENT_TIMESTAMP() < '2026-11-01 08:00:00'::TIMESTAMP_LTZ) THEN
    RAISE too_early;
  END IF;
  RETURN 'OK to go on';
END;
$$;

-- ---------------------------------------------------------------------------
-- 2. New warehouses
--    Standard Edition, so one cluster each. Nothing here needs Enterprise.
-- ---------------------------------------------------------------------------
CREATE WAREHOUSE IF NOT EXISTS NIGHT_WH
  WAREHOUSE_SIZE               = 'MEDIUM'
  AUTO_SUSPEND                 = 60
  AUTO_RESUME                  = TRUE
  INITIALLY_SUSPENDED          = TRUE
  STATEMENT_TIMEOUT_IN_SECONDS = 3600
  COMMENT                      = 'Night run only. Two jobs at a time at most';

-- 120 seconds is deliberate. At 60 the pages take 8.9 s and miss the 8 s promise.
CREATE WAREHOUSE IF NOT EXISTS DASH_WH
  WAREHOUSE_SIZE               = 'SMALL'
  AUTO_SUSPEND                 = 120
  AUTO_RESUME                  = TRUE
  INITIALLY_SUSPENDED          = TRUE
  STATEMENT_TIMEOUT_IN_SECONDS = 300
  COMMENT                      = 'Customer dashboards only';

CREATE WAREHOUSE IF NOT EXISTS ANALYST_WH
  WAREHOUSE_SIZE               = 'XSMALL'
  AUTO_SUSPEND                 = 60
  AUTO_RESUME                  = TRUE
  INITIALLY_SUSPENDED          = TRUE
  STATEMENT_TIMEOUT_IN_SECONDS = 3600
  COMMENT                      = 'Analysts only';

-- ---------------------------------------------------------------------------
-- 3. Who can use which
-- ---------------------------------------------------------------------------
GRANT USAGE, OPERATE, MONITOR ON WAREHOUSE NIGHT_WH TO ROLE ETL_ROLE;
GRANT USAGE ON WAREHOUSE DASH_WH    TO ROLE DASH_ROLE;
GRANT USAGE ON WAREHOUSE ANALYST_WH TO ROLE ANALYST_ROLE;

-- ---------------------------------------------------------------------------
-- 4. Spending limits, in credits a month
--    The estimate for November is 243 night, 161 dashboards, 20 analysts.
--    Night run and dashboards only send emails. Stopping them would break the
--    promised times. The analysts' warehouse stops at its limit.
--    For a hard stop on another one, add a line such as
--        ON 120 PERCENT DO SUSPEND
--    Limits count all cloud services credits, including the part that is free
--    on the bill, so they read a little high.
-- ---------------------------------------------------------------------------
USE ROLE ACCOUNTADMIN;

CREATE OR REPLACE RESOURCE MONITOR RM_NIGHT WITH
  CREDIT_QUOTA    = 290
  FREQUENCY       = MONTHLY
  START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 80  PERCENT DO NOTIFY
           ON 100 PERCENT DO NOTIFY
           ON 120 PERCENT DO NOTIFY;

CREATE OR REPLACE RESOURCE MONITOR RM_DASH WITH
  CREDIT_QUOTA    = 200
  FREQUENCY       = MONTHLY
  START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 80  PERCENT DO NOTIFY
           ON 100 PERCENT DO NOTIFY
           ON 120 PERCENT DO NOTIFY;

CREATE OR REPLACE RESOURCE MONITOR RM_ANALYST WITH
  CREDIT_QUOTA    = 35
  FREQUENCY       = MONTHLY
  START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 80  PERCENT DO NOTIFY
           ON 100 PERCENT DO SUSPEND
           ON 110 PERCENT DO SUSPEND_IMMEDIATE;

-- The whole account. 530, not 550, because the 20 or so credits the old setup
-- uses on the morning of Nov 1 are spent before this starts counting.
CREATE OR REPLACE RESOURCE MONITOR RM_ACCOUNT WITH
  CREDIT_QUOTA    = 530
  FREQUENCY       = MONTHLY
  START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 50  PERCENT DO NOTIFY
           ON 75  PERCENT DO NOTIFY
           ON 90  PERCENT DO NOTIFY
           ON 100 PERCENT DO NOTIFY;

ALTER WAREHOUSE NIGHT_WH   SET RESOURCE_MONITOR = RM_NIGHT;
ALTER WAREHOUSE DASH_WH    SET RESOURCE_MONITOR = RM_DASH;
ALTER WAREHOUSE ANALYST_WH SET RESOURCE_MONITOR = RM_ANALYST;
ALTER ACCOUNT SET RESOURCE_MONITOR = RM_ACCOUNT;

-- ---------------------------------------------------------------------------
-- 5. Move the users
-- ---------------------------------------------------------------------------
USE ROLE USERADMIN;

ALTER USER DASH_BASCOM      SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_HARBORPINE  SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_DELTASNACK  SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_REDWOOD     SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_TRIVALLEY   SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_PENFRESH    SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_SALINAS     SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_EASTSHORE   SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_CAPITOL     SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_NORTHBAY    SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_TRUCKEE     SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_MISSIONPK   SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_SOLANO      SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_PAJARO      SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_SJVM        SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER DASH_KERNRIVER   SET DEFAULT_WAREHOUSE = 'DASH_WH';
ALTER USER YKENNEDY         SET DEFAULT_WAREHOUSE = 'ANALYST_WH';
ALTER USER LPAYNE           SET DEFAULT_WAREHOUSE = 'ANALYST_WH';

-- ---------------------------------------------------------------------------
-- 6. Take the old chains down
--    Stop the top tasks first, then drop from the bottom up.
-- ---------------------------------------------------------------------------
USE ROLE ETL_ROLE;
USE WAREHOUSE NIGHT_WH;
USE SCHEMA CCRD.ETL;

ALTER TASK IF EXISTS TSK_LOAD_MASTER      SUSPEND;
ALTER TASK IF EXISTS TSK_LOAD_SETTLEMENT  SUSPEND;
ALTER TASK IF EXISTS TSK_LATE_DEX_REMERGE SUSPEND;

DROP TASK IF EXISTS TSK_MART_SETTLE_RECON;
DROP TASK IF EXISTS TSK_LOAD_SETTLEMENT;
DROP TASK IF EXISTS TSK_PURGE_STAGE;
DROP TASK IF EXISTS TSK_LATE_DEX_REMERGE;
DROP TASK IF EXISTS TSK_MART_SHRINK;
DROP TASK IF EXISTS TSK_AGG_SALES_13WK;
DROP TASK IF EXISTS TSK_OPERATOR_EXTRACTS;
DROP TASK IF EXISTS TSK_MART_SALES_DAILY;
DROP TASK IF EXISTS TSK_MART_ROUTE_DAY;
DROP TASK IF EXISTS TSK_MART_PREKIT;
DROP TASK IF EXISTS TSK_FCT_INVENTORY;
DROP TASK IF EXISTS TSK_FCT_KIOSK_SALES;
DROP TASK IF EXISTS TSK_FCT_CASHLESS;
DROP TASK IF EXISTS TSK_FCT_VEND_SALES;
DROP TASK IF EXISTS TSK_DIM_MACHINE_PRODUCT;
DROP TASK IF EXISTS TSK_LOAD_KIOSK;
DROP TASK IF EXISTS TSK_LOAD_CASHLESS;
DROP TASK IF EXISTS TSK_LOAD_DEX;
DROP TASK IF EXISTS TSK_LOAD_INVENTORY;
DROP TASK IF EXISTS TSK_LOAD_MASTER;

-- ---------------------------------------------------------------------------
-- 7. The new chains
--    "turn" = waits only so that no more than two jobs run together. The job
--    reads nothing from the one it waits for. If you change NIGHT_WH's size or
--    this order, check LOAD_KIOSK: it has to start after the kiosk file lands
--    (latest 2:06 am in four weeks, and it starts about 2:20).
-- ---------------------------------------------------------------------------

-- 7a. Main chain, every night, 1:35 am
--     The top task's timeout is 4 hours because it can apply to the whole chain.
--     The chain retries failed jobs once by itself, after everything that can
--     still run has finished.

CREATE OR REPLACE TASK TSK_LOAD_MASTER
  WAREHOUSE = NIGHT_WH
  SCHEDULE  = 'USING CRON 35 1 * * * America/Los_Angeles'
  USER_TASK_TIMEOUT_MS = 14400000
  TASK_AUTO_RETRY_ATTEMPTS = 1
AS CALL ETL.SP_RUN('LOAD_MASTER');

CREATE OR REPLACE TASK TSK_LOAD_DEX
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_MASTER   -- TSK_LOAD_MASTER: turn
AS CALL ETL.SP_RUN('LOAD_DEX');

CREATE OR REPLACE TASK TSK_DIM_MACHINE_PRODUCT
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_MASTER
AS CALL ETL.SP_RUN('DIM_MACHINE_PRODUCT');

CREATE OR REPLACE TASK TSK_LOAD_INVENTORY
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_DIM_MACHINE_PRODUCT   -- TSK_DIM_MACHINE_PRODUCT: turn
AS CALL ETL.SP_RUN('LOAD_INVENTORY');

CREATE OR REPLACE TASK TSK_FCT_INVENTORY
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_INVENTORY, TSK_DIM_MACHINE_PRODUCT
AS CALL ETL.SP_RUN('FCT_INVENTORY');

CREATE OR REPLACE TASK TSK_FCT_VEND_SALES
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_DEX, TSK_DIM_MACHINE_PRODUCT
AS CALL ETL.SP_RUN('FCT_VEND_SALES');

CREATE OR REPLACE TASK TSK_LOAD_CASHLESS
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_FCT_INVENTORY   -- TSK_FCT_INVENTORY: turn
AS CALL ETL.SP_RUN('LOAD_CASHLESS');

CREATE OR REPLACE TASK TSK_FCT_CASHLESS
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_CASHLESS, TSK_DIM_MACHINE_PRODUCT
AS CALL ETL.SP_RUN('FCT_CASHLESS');

CREATE OR REPLACE TASK TSK_LOAD_KIOSK
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_FCT_CASHLESS   -- TSK_FCT_CASHLESS: turn
AS CALL ETL.SP_RUN('LOAD_KIOSK');

CREATE OR REPLACE TASK TSK_MART_PREKIT
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_FCT_VEND_SALES, TSK_FCT_INVENTORY
AS CALL ETL.SP_RUN('MART_PREKIT');

CREATE OR REPLACE TASK TSK_FCT_KIOSK_SALES
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_KIOSK, TSK_DIM_MACHINE_PRODUCT
AS CALL ETL.SP_RUN('FCT_KIOSK_SALES');

CREATE OR REPLACE TASK TSK_MART_ROUTE_DAY
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_MART_PREKIT, TSK_FCT_CASHLESS
AS CALL ETL.SP_RUN('MART_ROUTE_DAY');

CREATE OR REPLACE TASK TSK_MART_SALES_DAILY
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_FCT_VEND_SALES, TSK_FCT_CASHLESS, TSK_FCT_KIOSK_SALES
AS CALL ETL.SP_RUN('MART_SALES_DAILY');

CREATE OR REPLACE TASK TSK_MART_SHRINK
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_MART_ROUTE_DAY, TSK_FCT_KIOSK_SALES, TSK_FCT_INVENTORY   -- TSK_MART_ROUTE_DAY: turn
AS CALL ETL.SP_RUN('MART_SHRINK');

CREATE OR REPLACE TASK TSK_OPERATOR_EXTRACTS
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_MART_SALES_DAILY
AS CALL ETL.SP_RUN('OPERATOR_EXTRACTS');

CREATE OR REPLACE TASK TSK_AGG_SALES_13WK
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_MART_SALES_DAILY, TSK_MART_SHRINK   -- TSK_MART_SHRINK: turn
AS CALL ETL.SP_RUN('AGG_SALES_13WK');

-- 7b. Settlement, every night, 5:00 am (latest file in four weeks 4:42)

CREATE OR REPLACE TASK TSK_LOAD_SETTLEMENT
  WAREHOUSE = NIGHT_WH
  SCHEDULE  = 'USING CRON 0 5 * * * America/Los_Angeles'
  USER_TASK_TIMEOUT_MS = 3600000
AS CALL ETL.SP_RUN('LOAD_SETTLEMENT');

CREATE OR REPLACE TASK TSK_MART_SETTLE_RECON
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LOAD_SETTLEMENT
AS CALL ETL.SP_RUN('MART_SETTLE_RECON');

-- 7c. Sundays only, 3:45 am, done about 4:20, before customers log in at 5:00.
--     Clean-up runs after the re-merge, and only if it worked, so late reads are
--     never deleted before they have been merged. First run Sunday Nov 8.

CREATE OR REPLACE TASK TSK_LATE_DEX_REMERGE
  WAREHOUSE = NIGHT_WH
  SCHEDULE  = 'USING CRON 45 3 * * 0 America/Los_Angeles'
  USER_TASK_TIMEOUT_MS = 3600000
AS CALL ETL.SP_RUN('LATE_DEX_REMERGE');

CREATE OR REPLACE TASK TSK_PURGE_STAGE
  WAREHOUSE = NIGHT_WH
  USER_TASK_TIMEOUT_MS = 3600000
  AFTER TSK_LATE_DEX_REMERGE
AS CALL ETL.SP_RUN('PURGE_STAGE');

-- Turn all three on, children and all
SELECT SYSTEM$TASK_DEPENDENTS_ENABLE('CCRD.ETL.TSK_LOAD_MASTER');
SELECT SYSTEM$TASK_DEPENDENTS_ENABLE('CCRD.ETL.TSK_LOAD_SETTLEMENT');
SELECT SYSTEM$TASK_DEPENDENTS_ENABLE('CCRD.ETL.TSK_LATE_DEX_REMERGE');

-- The old warehouse. Analysts lose it now. Dashboards keep it for a week, in case
-- a login is still holding it, but at the same size and cost as DASH_WH.
USE ROLE SYSADMIN;
REVOKE USAGE ON WAREHOUSE COMPUTE_WH FROM ROLE ANALYST_ROLE;
ALTER WAREHOUSE COMPUTE_WH SET
  WAREHOUSE_SIZE = 'SMALL'
  AUTO_SUSPEND   = 120
  COMMENT        = 'Retired 11/1/2026. Drop after 11/9 if nothing has used it';

-- ---------------------------------------------------------------------------
-- 8. Check it
-- ---------------------------------------------------------------------------
-- NIGHT_WH Medium 60, DASH_WH Small 120, ANALYST_WH X-Small 60, each with its
-- monitor. If a generation column shows Gen 2 for the new ones and not for
-- COMPUTE_WH, tell Kavita: Gen 2 costs about a third more per hour.
USE ROLE ACCOUNTADMIN;
SHOW WAREHOUSES;
SHOW RESOURCE MONITORS;

-- 20 tasks, every one "started", every one on NIGHT_WH. Only TSK_LOAD_MASTER,
-- TSK_LOAD_SETTLEMENT and TSK_LATE_DEX_REMERGE have a schedule.
USE ROLE ETL_ROLE;
USE WAREHOUSE NIGHT_WH;
SHOW TASKS IN SCHEMA CCRD.ETL;

-- Next start times: Nov 2 1:35 am, Nov 2 5:00 am, Nov 8 3:45 am
SELECT NAME, STATE, SCHEDULED_TIME
  FROM TABLE(CCRD.INFORMATION_SCHEMA.TASK_HISTORY(
         SCHEDULED_TIME_RANGE_START => CURRENT_TIMESTAMP()))
 WHERE DATABASE_NAME = 'CCRD' AND STATE = 'SCHEDULED'
 ORDER BY SCHEDULED_TIME;

-- Dress rehearsal, recommended. Runs the whole new main chain on Saturday's data,
-- which is safe to load again if Saturday's files are still on the stage. It also
-- puts Saturday's extract files in the operators' SFTP folders a second time.
-- About 1 hour 45 minutes and 7 credits. Start it by 9 pm so it finishes before
-- midnight, when "yesterday" changes. Take the dashes off to run it.
-- EXECUTE TASK CCRD.ETL.TSK_LOAD_MASTER;

-- ===========================================================================
-- STOP HERE ON SUNDAY. The rest is for later, or for going back.
-- ===========================================================================

-- ---------------------------------------------------------------------------
-- 9. From Mon Nov 9: see whether anything still uses the old warehouse
--    (these figures run a few hours behind). If nothing has since Nov 2, drop it.
-- ---------------------------------------------------------------------------
-- USE ROLE ACCOUNTADMIN;
-- SELECT USER_NAME, COUNT(*) FROM SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY
--  WHERE WAREHOUSE_NAME = 'COMPUTE_WH' AND START_TIME >= '2026-11-02'
--  GROUP BY USER_NAME;
-- USE ROLE SYSADMIN;
-- DROP WAREHOUSE IF EXISTS COMPUTE_WH;

-- ---------------------------------------------------------------------------
-- Going back to the old setup
--    Run these, then run current_setup.sql from the top. It puts back the users,
--    the grants and both old chains. The old chain is too slow for San Joaquin's
--    3:30 pick lists and runs over 550 credits, so only go back if you have to.
-- ---------------------------------------------------------------------------
-- USE ROLE ETL_ROLE;
-- USE SCHEMA CCRD.ETL;
-- ALTER TASK IF EXISTS TSK_LOAD_MASTER      SUSPEND;
-- ALTER TASK IF EXISTS TSK_LOAD_SETTLEMENT  SUSPEND;
-- ALTER TASK IF EXISTS TSK_LATE_DEX_REMERGE SUSPEND;
-- DROP TASK IF EXISTS TSK_PURGE_STAGE;
-- DROP TASK IF EXISTS TSK_LATE_DEX_REMERGE;
-- DROP TASK IF EXISTS TSK_MART_SETTLE_RECON;
-- DROP TASK IF EXISTS TSK_LOAD_SETTLEMENT;
-- DROP TASK IF EXISTS TSK_AGG_SALES_13WK;
-- DROP TASK IF EXISTS TSK_OPERATOR_EXTRACTS;
-- DROP TASK IF EXISTS TSK_MART_SHRINK;
-- DROP TASK IF EXISTS TSK_MART_SALES_DAILY;
-- DROP TASK IF EXISTS TSK_MART_ROUTE_DAY;
-- DROP TASK IF EXISTS TSK_FCT_KIOSK_SALES;
-- DROP TASK IF EXISTS TSK_MART_PREKIT;
-- DROP TASK IF EXISTS TSK_LOAD_KIOSK;
-- DROP TASK IF EXISTS TSK_FCT_CASHLESS;
-- DROP TASK IF EXISTS TSK_LOAD_CASHLESS;
-- DROP TASK IF EXISTS TSK_FCT_VEND_SALES;
-- DROP TASK IF EXISTS TSK_FCT_INVENTORY;
-- DROP TASK IF EXISTS TSK_LOAD_INVENTORY;
-- DROP TASK IF EXISTS TSK_DIM_MACHINE_PRODUCT;
-- DROP TASK IF EXISTS TSK_LOAD_DEX;
-- DROP TASK IF EXISTS TSK_LOAD_MASTER;
-- USE ROLE SYSADMIN;
-- ALTER WAREHOUSE COMPUTE_WH SET WAREHOUSE_SIZE = 'MEDIUM' AUTO_SUSPEND = 600;
```

## night\_schedule\_nov2.xlsx

[Open the file](output/night_schedule_nov2.xlsx) · Excel workbook, 28 KB

**Sheet: Schedule**

| Night schedule, from Monday Nov 2, 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All times am, Pacific.  Heavy = a Monday-size night.  Both columns already allow for every file landing as late as it has in the last four weeks.<br>Bold rows are what operators are promised. Everything runs on NIGHT\_WH, two jobs at a time at most. |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | TYPICAL NIGHT |   | HEAVY NIGHT |   |   |   |   |
| # | Job | Makes | Runs on | Waits for | Starts | Done | Starts | Done | Promised (earliest operator) | Minutes to spare, heavy | Trouble if not done by |
| EVERY NIGHT: main chain |   |   |   |   |   |   |   |   |   |   |   |
| 1 | LOAD\_MASTER | Machine and product master | NIGHT\_WH | Clock, 1:35<br>VMS\_EXPORT file (latest 12:13) | 01:35 | 01:39 | 01:35 | 01:39 | – | – | 02:18 |
| 2 | LOAD\_DEX | DEX reads | NIGHT\_WH | LOAD\_MASTER (turn)<br>DEX\_READS file (latest 1:15) | 01:38 | 01:55 | 01:39 | 02:00 | – | – | 02:38 |
| 3 | DIM\_MACHINE\_PRODUCT | Machine, product tables | NIGHT\_WH | LOAD\_MASTER | 01:38 | 01:45 | 01:39 | 01:45 | – | – | 02:38 |
| 4 | LOAD\_INVENTORY | Warehouse stock | NIGHT\_WH | DIM\_MACHINE\_PRODUCT (turn)<br>VMS\_EXPORT file (latest 12:13) | 01:44 | 01:51 | 01:44 | 01:52 | – | – | 03:05 |
| 5 | FCT\_INVENTORY | Stock on hand | NIGHT\_WH | LOAD\_INVENTORY<br>DIM\_MACHINE\_PRODUCT | 01:50 | 01:59 | 01:51 | 02:01 | – | – | 03:14 |
| 6 | FCT\_VEND\_SALES | Vends merge (the biggest) | NIGHT\_WH | LOAD\_DEX<br>DIM\_MACHINE\_PRODUCT | 01:55 | 02:24 | 01:59 | 02:35 | – | – | 03:14 |
| 7 | LOAD\_CASHLESS | Card and app transactions | NIGHT\_WH | FCT\_INVENTORY (turn)<br>CASHLESS file (latest 1:32) | 01:58 | 02:08 | 02:00 | 02:12 | – | – | 04:03 |
| 8 | FCT\_CASHLESS | Card and app sales | NIGHT\_WH | LOAD\_CASHLESS<br>DIM\_MACHINE\_PRODUCT | 02:07 | 02:21 | 02:11 | 02:27 | – | – | 04:18 |
| 9 | LOAD\_KIOSK | Kiosk baskets | NIGHT\_WH | FCT\_CASHLESS (turn)<br>KIOSK\_SALES file (latest 2:06) | 02:20 | 02:29 | 02:27 | 02:37 | – | – | 04:27 |
| 10 | MART\_PREKIT | Pick lists | NIGHT\_WH | FCT\_VEND\_SALES<br>FCT\_INVENTORY | 02:23 | 02:37 | 02:35 | 02:51 | 03:30 | 39 | 03:30 |
| 11 | FCT\_KIOSK\_SALES | Kiosk sales | NIGHT\_WH | LOAD\_KIOSK<br>DIM\_MACHINE\_PRODUCT | 02:28 | 02:39 | 02:36 | 02:48 | – | – | 04:39 |
| 12 | MART\_ROUTE\_DAY | Route sheets | NIGHT\_WH | MART\_PREKIT<br>FCT\_CASHLESS | 02:36 | 02:45 | 02:51 | 03:01 | 04:30 | 89 | 04:30 |
| 13 | MART\_SALES\_DAILY | Sales Daily | NIGHT\_WH | FCT\_VEND\_SALES<br>FCT\_CASHLESS<br>FCT\_KIOSK\_SALES | 02:38 | 02:56 | 02:47 | 03:09 | 05:00 | 111 | 05:00 |
| 14 | MART\_SHRINK | Market shrink | NIGHT\_WH | MART\_ROUTE\_DAY (turn)<br>FCT\_KIOSK\_SALES<br>FCT\_INVENTORY | 02:44 | 02:53 | 03:00 | 03:10 | 06:00 | 170 | 06:00 |
| 15 | OPERATOR\_EXTRACTS | Extract files | NIGHT\_WH | MART\_SALES\_DAILY | 02:55 | 03:15 | 03:08 | 03:29 | 05:30 | 121 | 05:30 |
| 16 | AGG\_SALES\_13WK | 13-week trend | NIGHT\_WH | MART\_SALES\_DAILY<br>MART\_SHRINK (turn) | 02:55 | 03:17 | 03:09 | 03:33 | 07:00 | 207 | 07:00 |
| EVERY NIGHT: settlement, on its own clock |   |   |   |   |   |   |   |   |   |   |   |
| 17 | LOAD\_SETTLEMENT | Settlement file | NIGHT\_WH | Clock, 5:00<br>SETTLEMENT file (latest 4:43) | 05:00 | 05:06 | 05:00 | 05:07 | – | – | 06:50 |
| 18 | MART\_SETTLE\_RECON | Settlement | NIGHT\_WH | LOAD\_SETTLEMENT | 05:05 | 05:14 | 05:06 | 05:16 | 07:00 | 104 | 07:00 |
| SUNDAY MORNINGS ONLY, first one Nov 8. Re-merge has to be finished before customers log in at 5:00 |   |   |   |   |   |   |   |   |   |   |   |
| 19 | LATE\_DEX\_REMERGE | Late DEX re-merge | NIGHT\_WH | Clock, 3:45 Sunday | 03:45 | 04:17 | 03:45 | 04:19 | 05:00 | 41 | 04:55 |
| 20 | PURGE\_STAGE | Stage clean-up | NIGHT\_WH | LATE\_DEX\_REMERGE | 04:16 | 04:21 | 04:18 | 04:23 | – | – | 05:00 |
| (turn) = waits only so that no more than two jobs run together. It doesn't read anything from that job. |   |   |   |   |   |   |   |   |   |   |   |
| Trouble if not done by = the latest this job can finish on a heavy night with every promise behind it still met on the dot. Past that, go to the sheet "If it's stuck". |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: If it's stuck**

| If it's stuck |   |   |   |   |
|---|---|---|---|---|
| Use role ETL\_ROLE and warehouse NIGHT\_WH. Every job is safe to run again for the same night. Run by hand, a job does "yesterday", so do it before midnight. |   |   |   |   |
| 1  See what failed and what is still running. |   |   |   |   |
| USE ROLE ETL\_ROLE;  USE WAREHOUSE NIGHT\_WH;<br>SELECT NAME, STATE, QUERY\_START\_TIME, COMPLETED\_TIME, ERROR\_MESSAGE<br>FROM TABLE(CCRD.INFORMATION\_SCHEMA.TASK\_HISTORY(<br>SCHEDULED\_TIME\_RANGE\_START =&gt; DATEADD('hour', -6, CURRENT\_TIMESTAMP()), RESULT\_LIMIT =&gt; 1000))<br>WHERE DATABASE\_NAME = … |   |   |   |   |
| 2  Something still EXECUTING? Find the failed job in the table below. Most of the time the answer is WAIT: the main chain retries it once by itself. |   |   |   |   |
| 3  Nothing EXECUTING? Fix the cause (often a file that has only now landed), then run the right line. It carries on from the failed job and does everything behind it. |   |   |   |   |
| EXECUTE TASK CCRD.ETL.TSK\_LOAD\_MASTER RETRY LAST;        -- main chain<br>EXECUTE TASK CCRD.ETL.TSK\_LOAD\_SETTLEMENT RETRY LAST;    -- settlement<br>EXECUTE TASK CCRD.ETL.TSK\_LATE\_DEX\_REMERGE RETRY LAST;   -- Sunday jobs |   |   |   |   |
| 4  PICK LISTS AT RISK. Stop the chain, check with step 1 that nothing is EXECUTING, then run jobs by hand, one at a time. Pick list jobs first (1 to 6 and 10 on the Schedule), then the rest in Schedule order. Skip any that already SUCCEEDED. |   |   |   |   |
| SELECT SYSTEM\$USER\_TASK\_CANCEL\_ONGOING\_EXECUTIONS('CCRD.ETL.TSK\_LOAD\_MASTER');<br>CALL CCRD.ETL.SP\_RUN('LOAD\_DEX');     -- then the next job's name, and so on |   |   |   |   |
| If this failed | Do this | First promise it holds up | Promised | Start it again by |
| LOAD\_MASTER | It retries straight away. Failed again? Step 3 | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 02:14 |
| LOAD\_DEX | STEP 4, NOW. The retry would come too late | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 02:18 |
| DIM\_MACHINE\_PRODUCT | WAIT. It retries by about 2:00, in time. Failed again? Step 3 | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 02:32 |
| LOAD\_INVENTORY | WAIT. It retries by about 2:35, in time. Failed again? Step 3 | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 02:58 |
| FCT\_INVENTORY | WAIT. It retries by about 2:35, in time. Failed again? Step 3 | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 03:05 |
| FCT\_VEND\_SALES | STEP 4, NOW. The retry would come too late | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 02:38 |
| LOAD\_CASHLESS | WAIT. It retries by about 2:50, in time. Failed again? Step 3 | Route sheets, San Joaquin Vending &amp; Markets | 04:30 | 03:52 |
| FCT\_CASHLESS | WAIT. It retries by about 2:50, in time. Failed again? Step 3 | Route sheets, San Joaquin Vending &amp; Markets | 04:30 | 04:03 |
| LOAD\_KIOSK | WAIT. It retries by about 3:00, in time. Failed again? Step 3 | Sales Daily, San Joaquin Vending &amp; Markets | 05:00 | 04:18 |
| MART\_PREKIT | STEP 4, NOW. The retry would come too late | Pick lists, San Joaquin Vending &amp; Markets | 03:30 | 03:14 |
| FCT\_KIOSK\_SALES | WAIT. It retries by about 3:00, in time. Failed again? Step 3 | Sales Daily, San Joaquin Vending &amp; Markets | 05:00 | 04:28 |
| MART\_ROUTE\_DAY | WAIT. It retries by about 3:30, in time. Failed again? Step 3 | Route sheets, San Joaquin Vending &amp; Markets | 04:30 | 04:20 |
| MART\_SALES\_DAILY | WAIT. It retries by about 3:10, in time. Failed again? Step 3 | Sales Daily, San Joaquin Vending &amp; Markets | 05:00 | 04:39 |
| MART\_SHRINK | WAIT. It retries by about 3:30, in time. Failed again? Step 3 | Market shrink, Peninsula Fresh Markets | 06:00 | 05:50 |
| OPERATOR\_EXTRACTS | WAIT. It retries by about 3:30, in time. Failed again? Step 3 | Extract file, San Joaquin Vending &amp; Markets | 05:30 | 05:09 |
| AGG\_SALES\_13WK | WAIT. It retries by about 3:30, in time. Failed again? Step 3 | 13-week trend, Capitol Snack &amp; Coffee | 07:00 | 06:37 |
| LOAD\_SETTLEMENT | Step 3. This one does not retry by itself | Settlement, San Joaquin Vending &amp; Markets | 07:00 | 06:44 |
| MART\_SETTLE\_RECON | Step 3. This one does not retry by itself | Settlement, San Joaquin Vending &amp; Markets | 07:00 | 06:51 |
| LATE\_DEX\_REMERGE | Step 3. Too late for that? Leave it for next Sunday | Done before customers log in (Sunday) | 05:00 | 04:22 |
| PURGE\_STAGE | Leave it for next Sunday | None | – | – |
| Start it again by = the last moment on a heavy night, landing exactly on the promise with nothing to spare. |   |   |   |   |
| A job that stops because something before it isn't finished is not broken. Run it again once the one before has SUCCEEDED. |   |   |   |   |
| Skipping one Sunday re-merge loses nothing. It looks back 35 days. |   |   |   |   |

**Sheet: Promises**

| Promised times, operator by operator |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| From Leilani's table of Oct 13, unchanged. The jobs run for all operators at once, so the earliest promise in each column is the one to beat. |   |   |   |   |   |   |   |   |   |   |
| Operator | Location | Machines | Logins | Pick lists | Route sheets | Sales Daily | Extract file | Market shrink | 13-week trend | Settlement |
| Bascom Vending Co. | San Jose | 742 | 6 | 04:00 | 05:00 | 06:00 | – | 07:00 | 07:30 | 08:00 |
| Harbor &amp; Pine Refreshment | Santa Cruz | 318 | 3 | 04:30 | 05:30 | 06:00 | – | 07:00 | – | 08:00 |
| Delta Snack Service | Stockton | 604 | 4 | 04:00 | 05:00 | 06:00 | 06:30 | – | – | 08:00 |
| Redwood Break Room Co. | Redwood City | 471 | 5 | 04:30 | 05:15 | 06:00 | – | 06:30 | 07:30 | 08:00 |
| Tri-Valley Vend | Livermore | 389 | 3 | 04:30 | 05:30 | 06:30 | – | 07:00 | – | 09:00 |
| Peninsula Fresh Markets | San Mateo | 96 | 5 | 04:00 | 05:00 | 05:30 | 06:00 | 06:00 | 07:30 | 08:00 |
| Salinas Valley Vending | Salinas | 528 | 4 | 04:00 | 05:00 | 06:00 | – | 07:30 | – | 08:00 |
| Eastshore Refreshments | Hayward | 655 | 5 | 04:15 | 05:00 | 06:00 | – | 07:00 | 07:30 | 08:00 |
| Capitol Snack &amp; Coffee | Sacramento | 812 | 7 | 04:00 | 04:45 | 05:30 | 06:00 | 06:30 | 07:00 | 07:30 |
| North Bay Vending | Petaluma | 346 | 2 | 05:00 | 05:45 | 06:30 | – | – | – | 09:00 |
| Truckee Meadows Vending | Reno, NV | 437 | 3 | 04:30 | 05:15 | 06:00 | – | 07:00 | – | 08:00 |
| Mission Peak Micro Markets | Fremont | 58 | 4 | 04:00 | 05:00 | 05:30 | 06:30 | 06:00 | 07:30 | 08:00 |
| Solano Vend Service | Vacaville | 292 | 2 | 05:00 | 06:00 | 06:30 | – | – | – | 09:00 |
| Pajaro Coffee &amp; Vending | Watsonville | 264 | 2 | 04:30 | 05:30 | 06:00 | – | 07:30 | – | 08:00 |
| San Joaquin Vending &amp; Markets (new) | Fresno | 1385 | 7 | 03:30 | 04:30 | 05:00 | 05:30 | 06:00 | 07:00 | 07:00 |
| Kern River Refreshment (new) | Bakersfield | 728 | 4 | 04:00 | 05:00 | 05:30 | – | 06:30 | 07:30 | 08:00 |
| Earliest promise |   |   |   | 03:30 | 04:30 | 05:00 | 05:30 | 06:00 | 07:00 | 07:00 |
| Done, typical night |   |   |   | 02:37 | 02:45 | 02:56 | 03:15 | 02:53 | 03:17 | 05:14 |
| Done, heavy night |   |   |   | 02:51 | 03:01 | 03:09 | 03:29 | 03:10 | 03:33 | 05:16 |
| Minutes to spare, heavy |   |   |   | 39 | 89 | 111 | 121 | 170 | 207 | 104 |
| At least 20 to spare? |   |   |   | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Shaded = the earliest promise in that column. Dashboard pages: within 8 seconds 19 times in 20, 5:00 am to 6:00 pm. DASH\_WH measured 6.8 seconds in Randy's replay. |   |   |   |   |   |   |   |   |   |   |

**Sheet: November credits**

| November credits |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All of Snowflake, Nov 1 to 30. The old setup runs the morning of Sunday Nov 1; the new one takes over from Nov 2. |   |   |   |   |   |   |   |
| Warehouse | For | Size, credits an hour | Hours running in November | November credits | Monitor limit | When the limit is reached |   |
| NIGHT\_WH | Night run | 4 | 60.7206 | 243 | 290 | Emails go out. Night run keeps going |   |
| DASH\_WH | Customer dashboards | 2 | 80.37 | 161 | 200 | Emails go out. Dashboards stay up |   |
| ANALYST\_WH | Yasmin and Lars | 1 | 19.57 | 20 | 35 | Stops until the 1st, or until raised |   |
| COMPUTE\_WH | Old setup, Nov 1 only | 4 | 5.0125 | 20 | – | Retired |   |
| Cloud services | The part over the free 10% | – | – | 4 | – |   |   |
| November total |   |   |   | 448 | 530 | Whole account: emails at 50, 75, 90, 100% |   |
| Kavita's limit |   |   |   | 550 |   |   |   |
| Room left |   |   |   | 102 |   |   |   |
| Rough month | Every night as heavy as a Monday, and dashboards and analysts a quarter busier than expected |   |   | 520.492 |   |   |   |
| How it adds up, day by day |   |   |   |   |   |   |   |
| Blue = replayed or measured from Sep 14 to Oct 11 |   |   |   |   |   |   |   |
| Day | How many, Nov 2 to 30 | NIGHT\_WH minutes a night | DASH\_WH hours a day | ANALYST\_WH hours a day | All credits a day | Cloud services a day | Over the free 10% |
| Monday (heavy) | 5 | 134.7 | 3.89 | 1.01 | 17.77 | 1.9 | 0.123 |
| Tuesday | 4 | 117.6 | 3.48 | 0.82 | 15.62 | 1.65 | 0.088 |
| Wednesday | 4 | 117.6 | 3.28 | 0.91 | 15.31 | 1.76 | 0.229 |
| Thursday | 4 | 117.6 | 3.3 | 1.08 | 15.52 | 1.72 | 0.168 |
| Friday | 4 | 117.6 | 3.26 | 0.82 | 15.18 | 1.63 | 0.112 |
| Saturday | 4 | 117.6 | 1.35 | 0 | 10.54 | 1.18 | 0.126 |
| Sunday | 4 | 154.433 | 0.56 | 0 | 11.4156 | 0.62 | 0 |
| Where the savings come from, 30 days |   |   |   |   |   |   |   |
|   | Now | From November | What changes |   |   |   |   |
| Night run | 353 | 243 | Two jobs at a time, so the warehouse is on for half as long. Re-merge and clean-up go weekly |   |   |   |   |
| Dashboards and analysts, idle time included | 928 | 181 | Medium becomes Small and X-Small, off after 2 minutes and 1 minute instead of 10 |   |   |   |   |
| Total | 1281 | 424 | November also has the old setup on Nov 1 and a little cloud services, in the table at the top |   |   |   |   |
| How the estimate was made |   |   |   |   |   |   |   |
| Replaying the last four weeks' job history and query log with the current settings gives 1,195.0 credits. The bill was also 1,195.0, so the same method was used on the new settings. |   |   |   |   |   |   |   |
| San Joaquin and Kern River have no history, so their dashboard use is copied from operators with the same number of logins (Capitol for San Joaquin; Delta, Salinas and Mission Peak averaged for Kern River). |   |   |   |   |   |   |   |
| The monitors count all cloud services, including the free part, so they will read up to about 40 credits higher than the bill. The account limit is 530 because it can't see the roughly 20 credits used before the script is run on Nov 1. |   |   |   |   |   |   |   |
| Expect the 75% email around Nov 25. If the 50% email comes before about Nov 14, spending is ahead of plan. |   |   |   |   |   |   |   |

**Sheet: Working**

| Working |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Exact times behind the Schedule. Blue numbers are inputs; everything else is a formula, so a change here moves the Schedule, Promises and credits. The tasks themselves only change when the .sql does. |   |   |   |   |   |   |   |   |   |
| Night chain starts | 01:35 | Pacific. After midnight, because SP\_RUN works on "yesterday". |   |   |   |   |   |   |   |
| Settlement starts | 05:00 | Pacific, every night. |   |   |   |   |   |   |   |
| Sunday jobs start | 03:45 | Pacific, Sundays only. |   |   |   |   |   |   |   |
| Gap between jobs, seconds | 10 | The last four weeks ran 2 to 9 seconds. |   |   |   |   |   |   |   |
| Minutes to spare we need | 20 | Deepa, Oct 14. |   |   |   |   |   |   |   |
| Auto-suspend on NIGHT\_WH, minutes | 1 | Billed after each block of work. |   |   |   |   |   |   |   |
| Job | Typical min (Medium) | Heavy min (Medium) | Starts after | Start, typical | Done, typical | Start, heavy | Done, heavy | Latest finish | Latest start |
| LOAD\_MASTER | 3.6 | 3.8 | the clock | 01:35 | 01:38 | 01:35 | 01:38 | 02:18 | 02:14 |
| LOAD\_DEX | 15.9 | 19.9 | LOAD\_MASTER | 01:38 | 01:54 | 01:39 | 01:59 | 02:38 | 02:18 |
| DIM\_MACHINE\_PRODUCT | 5.1 | 5.3 | LOAD\_MASTER | 01:38 | 01:44 | 01:39 | 01:44 | 02:38 | 02:32 |
| LOAD\_INVENTORY | 6.3 | 7.2 | DIM\_MACHINE\_PRODUCT | 01:44 | 01:50 | 01:44 | 01:51 | 03:05 | 02:58 |
| FCT\_INVENTORY | 7.5 | 8.3 | LOAD\_INVENTORY, DIM\_MACHINE\_PRODUCT | 01:50 | 01:58 | 01:51 | 02:00 | 03:14 | 03:05 |
| FCT\_VEND\_SALES | 28.3 | 35.8 | LOAD\_DEX, DIM\_MACHINE\_PRODUCT | 01:55 | 02:23 | 01:59 | 02:35 | 03:14 | 02:38 |
| LOAD\_CASHLESS | 9.4 | 11.2 | FCT\_INVENTORY | 01:58 | 02:07 | 02:00 | 02:11 | 04:03 | 03:52 |
| FCT\_CASHLESS | 12.7 | 15.1 | LOAD\_CASHLESS, DIM\_MACHINE\_PRODUCT | 02:07 | 02:20 | 02:11 | 02:26 | 04:18 | 04:03 |
| LOAD\_KIOSK | 7.8 | 9.1 | FCT\_CASHLESS | 02:20 | 02:28 | 02:27 | 02:36 | 04:27 | 04:18 |
| MART\_PREKIT | 12.9 | 15.7 | FCT\_VEND\_SALES, FCT\_INVENTORY | 02:23 | 02:36 | 02:35 | 02:50 | 03:30 | 03:14 |
| FCT\_KIOSK\_SALES | 9.8 | 11.4 | LOAD\_KIOSK, DIM\_MACHINE\_PRODUCT | 02:28 | 02:38 | 02:36 | 02:47 | 04:39 | 04:28 |
| MART\_ROUTE\_DAY | 8 | 9.4 | MART\_PREKIT, FCT\_CASHLESS | 02:36 | 02:44 | 02:51 | 03:00 | 04:30 | 04:20 |
| MART\_SALES\_DAILY | 16.8 | 20.3 | FCT\_VEND\_SALES, FCT\_CASHLESS, FCT\_KIOSK\_SALES | 02:38 | 02:55 | 02:47 | 03:08 | 05:00 | 04:39 |
| MART\_SHRINK | 8 | 9.2 | MART\_ROUTE\_DAY, FCT\_KIOSK\_SALES, FCT\_INVENTORY | 02:44 | 02:52 | 03:00 | 03:09 | 06:00 | 05:50 |
| OPERATOR\_EXTRACTS | 18.8 | 20.4 | MART\_SALES\_DAILY | 02:55 | 03:14 | 03:08 | 03:28 | 05:30 | 05:09 |
| AGG\_SALES\_13WK | 21.1 | 22.4 | MART\_SALES\_DAILY, MART\_SHRINK | 02:55 | 03:16 | 03:09 | 03:32 | 07:00 | 06:37 |
| LOAD\_SETTLEMENT | 5.5 | 6.1 | the clock | 05:00 | 05:05 | 05:00 | 05:06 | 06:50 | 06:44 |
| MART\_SETTLE\_RECON | 8 | 8.9 | LOAD\_SETTLEMENT | 05:05 | 05:13 | 05:06 | 05:15 | 07:00 | 06:51 |
| LATE\_DEX\_REMERGE | 31.5 | 33.2 | the clock | 03:45 | 04:16 | 03:45 | 04:18 | 04:55 | 04:22 |
| PURGE\_STAGE | 4 | 4 | LATE\_DEX\_REMERGE | 04:16 | 04:20 | 04:18 | 04:22 | 05:00 | 04:56 |
| Files: how much later than their latest landing each load starts |   |   |   |   |   |   |   |   |   |
| Load job | File | Latest landing, Sep 14 to Oct 11 | That night | Earliest start (typical night) | Minutes after latest landing |   |   |   |   |
| LOAD\_MASTER | VMS\_EXPORT | 00:12 | Thu Oct 1 | 01:35 | 83 |   |   |   |   |
| LOAD\_DEX | DEX\_READS | 01:14 | Mon Oct 5 | 01:38 | 24 |   |   |   |   |
| LOAD\_INVENTORY | VMS\_EXPORT | 00:12 | Thu Oct 1 | 01:44 | 92 |   |   |   |   |
| LOAD\_CASHLESS | CASHLESS | 01:31 | Mon Sep 21 | 01:58 | 27 |   |   |   |   |
| LOAD\_KIOSK | KIOSK\_SALES | 02:06 | Mon Sep 28 | 02:20 | 14 |   |   |   |   |
| LOAD\_SETTLEMENT | SETTLEMENT | 04:42 | Tue Sep 15 | 05:00 | 17 |   |   |   |   |
| Why Medium for the night, and Small with 2-minute auto-suspend for the dashboards |   |   |   |   |   |   |   |   |   |
| Night run at one size | Pick lists done, heavy (need 3:10) | November credits | Verdict |   |   |   |   |   |   |
| Small | 04:10 | 225 | Misses. The vends merge alone is 82 min and spills to disk |   |   |   |   |   |   |
| Medium | 02:51 | 243 | Holds. Chosen |   |   |   |   |   |   |
| Large | 02:23 | 389 | Holds, for about 146 credits more |   |   |   |   |   |   |
| Dashboards, size and auto-suspend | Page load, 19 of 20 (need 8 s) | November credits | Verdict |   |   |   |   |   |   |
| X-Small, 600 s | 10.4 | 232 | Too slow at every setting |   |   |   |   |   |   |
| Small, 60 s | 8.9 | 91 | Too slow |   |   |   |   |   |   |
| Small, 120 s | 6.8 | 161 | Fast enough and cheapest. Chosen |   |   |   |   |   |   |
| Medium, 60 s | 7.1 | 177 | Fast enough, costs more, less room |   |   |   |   |   |   |
| Small, 300 s | 5.4 | 315 | Faster, but the month would land about 600 |   |   |   |   |   |   |
| Things to know |   |   |   |   |   |   |   |   |   |
| Job times and page-load times are Randy's October tests with both new operators loaded. Typical = Wed Oct 7, heavy = Mon Oct 5. |   |   |   |   |   |   |   |   |   |
| Some jobs wait for another job only to take their turn, so that no more than two ever run together. Those are marked "(turn)" on the Schedule. |   |   |   |   |   |   |   |   |   |
| The kiosk file has no clock of its own. Its load is held back by the card jobs ahead of it, which puts it about 14 minutes after the latest kiosk file. If someone makes NIGHT\_WH bigger, that gap shrinks: check the Files table above first. |   |   |   |   |   |   |   |   |   |
| Clean-up runs after the late DEX re-merge and only if that worked, so late reads are never deleted before they are merged. |   |   |   |   |   |   |   |   |   |
| Nov 1, 2026 is the fall clock change. The old chain runs that morning; the new one starts on standard time on Nov 2. |   |   |   |   |   |   |   |   |   |
| Sun Mar 14, 2027: clocks jump from 2:00 to 3:00 in the middle of the pick list jobs, so pick lists would come out about 3:50. Run that one night with NIGHT\_WH at Large (about 3:23). |   |   |   |   |   |   |   |   |   |
