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
