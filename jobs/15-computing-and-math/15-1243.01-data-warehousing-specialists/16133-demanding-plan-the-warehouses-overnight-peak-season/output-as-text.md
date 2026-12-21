# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## edw\_peak\_change.sql

[Open the file](output/edw_peak_change.sql) · SQL code, 23 KB

```
--------------------------------------------------------------------------------
-- edw_peak_change.sql
-- EDWP, schema EDW_OWN.  Peak season 2026 structure changes.
-- Window: Sunday 22 November 2026, 08:00 to 12:00 Eastern.  Run by: J. Adams.
--
-- WHAT IT DOES
--   Step 1  Checks the database and stops if it is not as the plan expects.
--   Step 2  Writes the present definitions to a file.
--   Step 3  Hides four FACT_SCAN indexes and times the queries that used them.
--           Can be undone in seconds.
--   Step 4  Drops the four indexes.
--           IX_SCAN_CENTER, IX_SCAN_DRIVER, IX_SCAN_BILLREF, IX_SCAN_ZONE
--   Step 5  Allows partition refresh on MV_CENTER_DAILY, MV_LINEHAUL_BAL and
--           MV_LANE_COST_DAILY.
--   Step 6  Times one real partition refresh of each and checks the result.
--   Step 7  Final checks.
--   Then EXIT.  The BACK-OUT follows and cannot run by accident.
--
-- WHAT IT DOES NOT DO
--   No change to force logging, query_rewrite_integrity, constraints, stored
--   code, or any index on FACT_CHARGE or FACT_PACKAGE.  Job settings are
--   Mr. King's: workbook edw_peak_plan.xlsx, sheet "Scheduler settings".
--
-- HOW TO RUN
--   sqlplus /nolog, CONNECT as a DBA account, then  @edw_peak_change.sql
--   Use the account's batch consumer group for step 6.  The script stops at the
--   first error and pauses before each step that matters.  Ctrl-C then EXIT to
--   stop at a pause.
--   Not tested against a database: written from the definitions extract of
--   13 November.  Please run steps 1 and 2 on their own before the window
--   (stop at the first pause).  They change nothing.
--
-- TO BACK OUT
--   At the first pause, or if step 3 fails:  run BACK-OUT A only.
--   After step 4 or later:                   run BACK-OUT B and C.
--   To split the back-out into a file of its own:
--     sed -n '/^-- BEGIN BACK-OUT/,$p' edw_peak_change.sql > edw_peak_backout.sql
--------------------------------------------------------------------------------

SET ECHO ON FEEDBACK ON VERIFY OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TIMING ON TRIMSPOOL ON LONG 100000 LONGCHUNKSIZE 100000
WHENEVER OSERROR  EXIT FAILURE ROLLBACK
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
ALTER SESSION SET nls_date_format = 'YYYY-MM-DD HH24:MI:SS';
ALTER SESSION SET ddl_lock_timeout = 120;

SPOOL edw_peak_change.log

--------------------------------------------------------------------------------
-- STEP 1.  CHECKS.  Nothing is changed.
--------------------------------------------------------------------------------
PROMPT === STEP 1. CHECKS

DECLARE
  v_name   v$database.name%TYPE;
  v_role   v$database.database_role%TYPE;
  v_force  v$database.force_logging%TYPE;
  v_txt    VARCHAR2(400);
  v_n      PLS_INTEGER;

  PROCEDURE must(p_ok BOOLEAN, p_msg VARCHAR2) IS
  BEGIN
    IF p_ok THEN
      DBMS_OUTPUT.PUT_LINE('ok    ' || p_msg);
    ELSE
      RAISE_APPLICATION_ERROR(-20001, 'STOP: ' || p_msg);
    END IF;
  END;
BEGIN
  SELECT name, database_role, force_logging INTO v_name, v_role, v_force FROM v$database;
  must(v_name = 'EDWP',          'database is EDWP');
  must(v_role = 'PRIMARY',       'this is the primary, not Charlotte');
  must(v_force = 'YES',          'force logging is on, as the standby requires');

  SELECT value INTO v_txt FROM v$parameter WHERE name = 'query_rewrite_integrity';
  must(UPPER(v_txt) = 'ENFORCED', 'query_rewrite_integrity is ENFORCED');

  SELECT COUNT(*) INTO v_n FROM dba_indexes
  WHERE  owner = 'EDW_OWN' AND table_name = 'FACT_SCAN'
  AND    index_name IN ('IX_SCAN_CENTER','IX_SCAN_DRIVER','IX_SCAN_BILLREF','IX_SCAN_ZONE');
  must(v_n = 4, 'the four indexes to drop exist');

  SELECT COUNT(*) INTO v_n FROM dba_indexes
  WHERE  owner = 'EDW_OWN' AND table_name = 'FACT_SCAN' AND visibility = 'VISIBLE'
  AND    index_name IN ('UX_SCAN_NK','IX_SCAN_TRACK','IX_SCAN_CENTER_TS','IX_SCAN_ROUTE','IX_SCAN_EXCPT');
  must(v_n = 5, 'the five indexes to keep exist and are visible');

  SELECT COUNT(*) INTO v_n FROM dba_ind_subpartitions
  WHERE  index_owner = 'EDW_OWN' AND status = 'UNUSABLE'
  AND    index_name IN ('UX_SCAN_NK','IX_SCAN_TRACK','IX_SCAN_CENTER_TS','IX_SCAN_ROUTE','IX_SCAN_EXCPT');
  must(v_n = 0, 'no unusable subpartition in the five indexes to keep (INC0048817)');

  SELECT COUNT(*) INTO v_n FROM dba_constraints
  WHERE  owner = 'EDW_OWN'
  AND    index_name IN ('IX_SCAN_CENTER','IX_SCAN_DRIVER','IX_SCAN_BILLREF','IX_SCAN_ZONE');
  must(v_n = 0, 'no constraint depends on an index to be dropped');

  SELECT COUNT(*) INTO v_n FROM dba_mviews
  WHERE  owner = 'EDW_OWN' AND staleness IN ('FRESH','NEEDS_COMPILE')
  AND    mview_name IN ('MV_CENTER_DAILY','MV_LINEHAUL_BAL','MV_LANE_COST_DAILY');
  must(v_n = 3, 'the three materialized views are up to date (last night''s batch is complete)');
END;
/

PROMPT --- Any use of the four indexes since the register was drawn on 15 November.
PROMPT --- Expected: IX_SCAN_CENTER busy, IX_SCAN_ZONE a few, the other two none.
SELECT name, total_access_count, total_exec_count, last_used
FROM   dba_index_usage
WHERE  owner = 'EDW_OWN'
AND    name IN ('IX_SCAN_CENTER','IX_SCAN_DRIVER','IX_SCAN_BILLREF','IX_SCAN_ZONE')
ORDER  BY name;

PROMPT --- Stored code that names one of the four. Expected: no rows. If there are rows, read them.
PROMPT --- A hint on a missing index is ignored. Code that rebuilds or drops one would fail.
SELECT owner, name, type, line, SUBSTR(text, 1, 120) AS text
FROM   dba_source
WHERE  REGEXP_LIKE(UPPER(text), 'IX_SCAN_(CENTER([^_A-Z]|$)|DRIVER|BILLREF|ZONE)')
ORDER  BY owner, name, line;

PROMPT --- Temporary space. Peak nights sort about twice the November volume. ORA-01652 was seen on 7 October.
SELECT tablespace_name,
       ROUND(tablespace_size/1024/1024/1024) AS size_gb,
       ROUND(free_space/1024/1024/1024)      AS free_gb
FROM   dba_temp_free_space;

PROMPT --- Distance to Charlotte, as last reported by the standby.
SELECT dest_id, status, gap_status, archived_seq#, applied_seq#
FROM   v$archive_dest_status WHERE type = 'PHYSICAL';

--------------------------------------------------------------------------------
-- STEP 2.  RECORD OF PRESENT DEFINITIONS.  Nothing is changed.
--------------------------------------------------------------------------------
PROMPT === STEP 2. PRESENT DEFINITIONS, KEPT IN THIS LOG

SELECT DBMS_METADATA.GET_DDL('INDEX', index_name, owner) AS ddl
FROM   dba_indexes
WHERE  owner = 'EDW_OWN'
AND    index_name IN ('IX_SCAN_CENTER','IX_SCAN_DRIVER','IX_SCAN_BILLREF','IX_SCAN_ZONE');

SELECT DBMS_METADATA.GET_DDL('MATERIALIZED_VIEW', mview_name, owner) AS ddl
FROM   dba_mviews
WHERE  owner = 'EDW_OWN'
AND    mview_name IN ('MV_CENTER_DAILY','MV_LINEHAUL_BAL','MV_LANE_COST_DAILY');

SELECT mview_name, refresh_mode, refresh_method, rewrite_enabled, staleness, compile_state, last_refresh_date
FROM   dba_mviews WHERE owner = 'EDW_OWN' ORDER BY mview_name;

PAUSE Steps 1 and 2 done, nothing changed. Read the output. Enter to hide the four indexes, Ctrl-C to stop.

--------------------------------------------------------------------------------
-- STEP 3.  HIDE THE FOUR INDEXES AND TEST.  Undo: BACK-OUT A, seconds.
--------------------------------------------------------------------------------
PROMPT === STEP 3. HIDE AND TEST

ALTER INDEX edw_own.ix_scan_center  INVISIBLE;
ALTER INDEX edw_own.ix_scan_driver  INVISIBLE;
ALTER INDEX edw_own.ix_scan_billref INVISIBLE;
ALTER INDEX edw_own.ix_scan_zone    INVISIBLE;

PROMPT --- Control Tower drill-down by center. Expected: IX_SCAN_CENTER_TS in the plan, about 3 seconds.
VARIABLE c NUMBER
BEGIN
  SELECT MIN(center_id) INTO :c FROM edw_own.mv_center_daily WHERE scan_date = DATE '2026-11-20';
END;
/
EXPLAIN PLAN SET STATEMENT_ID = 'CT_DRILL' FOR
SELECT service_code, COUNT(*), SUM(on_time_flag)
FROM   edw_own.fact_scan
WHERE  center_id = TO_NUMBER(:c) AND scan_date = DATE '2026-11-20'
GROUP  BY service_code;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, 'CT_DRILL', 'BASIC +PARTITION'));

SELECT /*+ NO_REWRITE */ service_code, COUNT(*), SUM(on_time_flag)
FROM   edw_own.fact_scan
WHERE  center_id = :c AND scan_date = DATE '2026-11-20'
GROUP  BY service_code;

PROMPT --- Ask the Control Tower to open two or three drill-downs now. Pass: each within 10 seconds.
PAUSE Enter to DROP the four indexes. Ctrl-C to stop, then run BACK-OUT A. This is the last point of easy return.

--------------------------------------------------------------------------------
-- STEP 4.  DROP THE FOUR INDEXES.
-- SP_XCHG_SCAN builds every local index it finds in the dictionary, hidden or
-- not, so hiding them saves nothing.  They must be dropped.
-- After this a full rebuild would take about nine days an index at DOP 16
-- (about 50 billion rows).  See BACK-OUT B for what can be done instead.
--------------------------------------------------------------------------------
PROMPT === STEP 4. DROP

DROP INDEX edw_own.ix_scan_center;
DROP INDEX edw_own.ix_scan_driver;
DROP INDEX edw_own.ix_scan_billref;
DROP INDEX edw_own.ix_scan_zone;

PROMPT --- Expected: exactly five rows, all VISIBLE.
SELECT index_name, uniqueness, visibility
FROM   dba_indexes WHERE owner = 'EDW_OWN' AND table_name = 'FACT_SCAN' ORDER BY index_name;

--------------------------------------------------------------------------------
-- STEP 5.  ALLOW PARTITION REFRESH.
-- Each of these views carries the date its base table is partitioned by.
-- MV_CUST_ONTIME, MV_PRICE_CUBE and MV_REV_WEEKLY do not, and are left alone.
-- REFRESH FORCE only permits the faster method.  P_METHOD in the job decides.
--------------------------------------------------------------------------------
PROMPT === STEP 5. ALLOW PARTITION REFRESH

ALTER MATERIALIZED VIEW edw_own.mv_center_daily    REFRESH FORCE ON DEMAND;
ALTER MATERIALIZED VIEW edw_own.mv_linehaul_bal    REFRESH FORCE ON DEMAND;
ALTER MATERIALIZED VIEW edw_own.mv_lane_cost_daily REFRESH FORCE ON DEMAND;

ALTER MATERIALIZED VIEW edw_own.mv_center_daily    COMPILE;
ALTER MATERIALIZED VIEW edw_own.mv_linehaul_bal    COMPILE;
ALTER MATERIALIZED VIEW edw_own.mv_lane_cost_daily COMPILE;

DECLARE
  TYPE t_names IS TABLE OF VARCHAR2(60);
  v_mv   t_names := t_names('EDW_OWN.MV_CENTER_DAILY','EDW_OWN.MV_LINEHAUL_BAL','EDW_OWN.MV_LANE_COST_DAILY');
  v_msg  SYS.ExplainMVArrayType;
  v_ok   BOOLEAN;
BEGIN
  FOR m IN 1 .. v_mv.COUNT LOOP
    v_ok  := FALSE;
    v_msg := SYS.ExplainMVArrayType();
    DBMS_MVIEW.EXPLAIN_MVIEW(v_mv(m), v_msg);
    FOR i IN 1 .. v_msg.COUNT LOOP
      IF v_msg(i).capability_name = 'REFRESH_FAST_PCT' THEN
        IF v_msg(i).possible IN ('T','Y') THEN
          v_ok := TRUE;
        ELSE
          DBMS_OUTPUT.PUT_LINE(v_mv(m) || ': ' || v_msg(i).msgtxt);
        END IF;
      END IF;
    END LOOP;
    IF NOT v_ok THEN
      RAISE_APPLICATION_ERROR(-20002, 'STOP: ' || v_mv(m) ||
        ' cannot be refreshed by partition. Run BACK-OUT C. Tell Mr. King to use the fallback settings.');
    END IF;
    DBMS_OUTPUT.PUT_LINE('ok    ' || v_mv(m) || ' can be refreshed by partition');
  END LOOP;
END;
/

--------------------------------------------------------------------------------
-- STEP 6.  TIME ONE REAL PARTITION REFRESH OF EACH VIEW.
-- Business date Monday 16 November is used because it is a full weekday.  One
-- row in its partition is updated to its own value.  No data changes, but the
-- day is marked as changed, so the refresh has real work to do.
-- The Control Tower dashboard will be slow during this step.  Tell them first.
-- MV_CUST_ONTIME also counts as out of date afterwards, until its normal refresh
-- on Sunday night.  The scorecard viewer may be slow on Sunday if it is used.
--
-- PASS:  MV_CENTER_DAILY within 5 minutes, MV_LINEHAUL_BAL within 8,
--        MV_LANE_COST_DAILY within 6, and zero differences for each.
--------------------------------------------------------------------------------
PAUSE Step 5 done. Tell the Control Tower the dashboard will be slow for about 30 minutes, then Enter.
PROMPT === STEP 6. TIMED TEST

ALTER SESSION ENABLE PARALLEL DML;
ALTER SESSION FORCE PARALLEL QUERY PARALLEL 16;
ALTER SESSION FORCE PARALLEL DML   PARALLEL 16;

UPDATE /*+ NO_PARALLEL */ edw_own.fact_scan PARTITION FOR (DATE '2026-11-16')
SET    on_time_flag = on_time_flag WHERE ROWNUM = 1;
COMMIT;
UPDATE /*+ NO_PARALLEL */ edw_own.fact_cost_alloc PARTITION FOR (DATE '2026-11-16')
SET    cost_amt = cost_amt WHERE ROWNUM = 1;
COMMIT;

PROMPT --- Expected: the three views read STALE or NEEDS_COMPILE.
SELECT mview_name, staleness FROM dba_mviews WHERE owner = 'EDW_OWN'
AND    mview_name IN ('MV_CENTER_DAILY','MV_LINEHAUL_BAL','MV_LANE_COST_DAILY');

DECLARE
  PROCEDURE timed(p_mv VARCHAR2, p_limit NUMBER) IS
    t0     NUMBER := DBMS_UTILITY.GET_TIME;
    v_min  NUMBER;
    v_meth dba_mviews.last_refresh_type%TYPE;
    v_st   dba_mviews.staleness%TYPE;
  BEGIN
    DBMS_MVIEW.REFRESH(list => 'EDW_OWN.' || p_mv, method => 'P', atomic_refresh => FALSE);
    v_min := (DBMS_UTILITY.GET_TIME - t0) / 6000;
    SELECT last_refresh_type, staleness INTO v_meth, v_st
    FROM   dba_mviews WHERE owner = 'EDW_OWN' AND mview_name = p_mv;
    DBMS_OUTPUT.PUT_LINE(RPAD(p_mv, 20) || TO_CHAR(v_min, '990.0') || ' min, limit ' || p_limit ||
      ', type ' || v_meth || ', now ' || v_st ||
      CASE WHEN v_min <= p_limit AND v_st = 'FRESH' THEN '   PASS' ELSE '   FAIL' END);
  END;
BEGIN
  timed('MV_CENTER_DAILY',    5);
  timed('MV_LINEHAUL_BAL',    8);
  timed('MV_LANE_COST_DAILY', 6);
END;
/

PROMPT --- Each view against its base table for the day. Expected: 0, 0, 0.
SELECT 'MV_CENTER_DAILY' AS mv, COUNT(*) AS differences FROM (
  SELECT /*+ NO_REWRITE */ scan_date, region_grp, center_id, service_code, COUNT(*) c,
         SUM(weight_lb) w, COUNT(weight_lb) cw, SUM(on_time_flag) o, COUNT(on_time_flag) co
  FROM   edw_own.fact_scan WHERE scan_date = DATE '2026-11-16'
  GROUP  BY scan_date, region_grp, center_id, service_code
  MINUS
  SELECT scan_date, region_grp, center_id, service_code, cnt_all, sum_weight, cnt_weight, sum_ontime, cnt_ontime
  FROM   edw_own.mv_center_daily WHERE scan_date = DATE '2026-11-16');

SELECT 'MV_LINEHAUL_BAL' AS mv, COUNT(*) AS differences FROM (
  SELECT /*+ NO_REWRITE */ scan_date, origin_hub, dest_hub, service_code, weight_break, COUNT(*) c,
         SUM(weight_lb) w, COUNT(weight_lb) cw
  FROM   edw_own.fact_scan WHERE scan_date = DATE '2026-11-16'
  GROUP  BY scan_date, origin_hub, dest_hub, service_code, weight_break
  MINUS
  SELECT scan_date, origin_hub, dest_hub, service_code, weight_break, cnt_all, sum_weight, cnt_weight
  FROM   edw_own.mv_linehaul_bal WHERE scan_date = DATE '2026-11-16');

SELECT 'MV_LANE_COST_DAILY' AS mv, COUNT(*) AS differences FROM (
  SELECT /*+ NO_REWRITE */ cost_date, lane_id, service_code, zone_code, COUNT(*) c,
         SUM(cost_amt) s, COUNT(cost_amt) cs, SUM(revenue_amt) r, COUNT(revenue_amt) cr
  FROM   edw_own.fact_cost_alloc WHERE cost_date = DATE '2026-11-16'
  GROUP  BY cost_date, lane_id, service_code, zone_code
  MINUS
  SELECT cost_date, lane_id, service_code, zone_code, cnt_all, sum_cost, cnt_cost, sum_revenue, cnt_revenue
  FROM   edw_own.mv_lane_cost_daily WHERE cost_date = DATE '2026-11-16');

ALTER SESSION DISABLE PARALLEL QUERY;
ALTER SESSION DISABLE PARALLEL DML;
ALTER SESSION ENABLE  PARALLEL QUERY;

PROMPT --- If any line above reads FAIL, or any difference is not 0: run BACK-OUT C, tell Mr. King to use
PROMPT --- the fallback settings (workbook, "If it goes wrong", section 4) and tell Ms. Hall the revised times.
PROMPT --- The dropped indexes stay dropped. The plan needs that in either case.

--------------------------------------------------------------------------------
-- STEP 7.  FINAL CHECKS.
--------------------------------------------------------------------------------
PAUSE Enter for the final checks.
PROMPT === STEP 7. FINAL CHECKS

PROMPT --- Dashboard query. Expected: MAT_VIEW REWRITE ACCESS of MV_CENTER_DAILY.
EXPLAIN PLAN SET STATEMENT_ID = 'CT_DASH' FOR
SELECT scan_date, center_id, COUNT(*), SUM(on_time_flag)
FROM   edw_own.fact_scan
WHERE  scan_date >= DATE '2026-11-08' AND scan_date < DATE '2026-11-22'
GROUP  BY scan_date, center_id;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, 'CT_DASH', 'BASIC'));

PROMPT --- Expected: three views FORCE, three COMPLETE, all VALID and FRESH.
SELECT mview_name, refresh_method, rewrite_enabled, staleness, compile_state
FROM   dba_mviews WHERE owner = 'EDW_OWN' ORDER BY mview_name;

PROMPT --- Expected: ENABLED, VALIDATED.
SELECT constraint_name, status, validated, index_name
FROM   dba_constraints WHERE owner = 'EDW_OWN' AND constraint_name = 'UK_FACT_SCAN';

PROMPT --- Expected: YES, ENFORCED.
SELECT d.force_logging, p.value AS query_rewrite_integrity
FROM   v$database d, v$parameter p WHERE p.name = 'query_rewrite_integrity';

PROMPT --- Objects left invalid in EDW_OWN. Expected: none that were not invalid before.
SELECT object_type, object_name FROM dba_objects WHERE owner = 'EDW_OWN' AND status = 'INVALID';

PROMPT === CHANGE COMPLETE. Keep edw_peak_change.log.
SPOOL OFF
EXIT SUCCESS

--------------------------------------------------------------------------------
-- FOR USE DURING PEAK.  Not part of the change.
-- Noon on 30 November and 31 December: the flash needs IX_SCAN_EXCPT usable.
-- Expected: no rows.
--   SELECT index_name, partition_name, subpartition_name, status
--   FROM   dba_ind_subpartitions
--   WHERE  index_owner = 'EDW_OWN' AND status = 'UNUSABLE' ORDER BY 1, 2, 3;
-- Repair of one that is not usable, before 22:00:
--   ALTER INDEX edw_own.ix_scan_excpt REBUILD SUBPARTITION <name> PARALLEL 16;
--   ALTER INDEX edw_own.ix_scan_excpt NOPARALLEL;
-- Lag to Charlotte while J032 runs, from a session on the standby EDWS:
--   SELECT name, value, time_computed FROM v$dataguard_stats
--   WHERE  name IN ('transport lag', 'apply lag');
--------------------------------------------------------------------------------


-- BEGIN BACK-OUT ==============================================================
-- Run only the parts needed.  Mr. King must re-import his scheduler export at
-- the same time: P_METHOD=P needs step 5, and the commitments need step 4.
--------------------------------------------------------------------------------
SET ECHO ON FEEDBACK ON SERVEROUTPUT ON SIZE UNLIMITED LINESIZE 200 TIMING ON
WHENEVER SQLERROR CONTINUE
ALTER SESSION SET ddl_lock_timeout = 120;
SPOOL edw_peak_backout.log

--------------------------------------------------------------------------------
-- BACK-OUT A.  Undoes step 3.  Only while the indexes still exist.  Seconds.
--------------------------------------------------------------------------------
PAUSE BACK-OUT A, indexes hidden but not dropped. Enter to run. If they are dropped these four lines fail harmlessly.
ALTER INDEX edw_own.ix_scan_center  VISIBLE;
ALTER INDEX edw_own.ix_scan_driver  VISIBLE;
ALTER INDEX edw_own.ix_scan_billref VISIBLE;
ALTER INDEX edw_own.ix_scan_zone    VISIBLE;

--------------------------------------------------------------------------------
-- BACK-OUT B.  Undoes step 4, as far as it can be undone.
--
-- B1 puts each definition back with no index data.  It takes seconds.  From the
--    next night SP_XCHG_SCAN builds the index for each new day, as before.
--    With all four back, the night does NOT meet the peak commitments
--    (14 December: linehaul 05:40, scorecards 06:32).  Put back only what is
--    needed.  If none is needed, skip B.
-- B2 fills in the latest 14 days, newest first.  About 93 to 103 minutes an
--    index at DOP 16 on November volumes, so two fit in what is left of the window
--    if run one after another, and only if started by 08:45.  Days not yet
--    filled are read by partition scan, as they are without the index.
-- Older days are not rebuilt.  All history would take about nine days an index.
--------------------------------------------------------------------------------
PAUSE BACK-OUT B1. Comment out the indexes not wanted, then Enter. Ctrl-C to stop.
CREATE INDEX edw_own.ix_scan_center  ON edw_own.fact_scan (center_id) LOCAL LOGGING UNUSABLE;
CREATE INDEX edw_own.ix_scan_driver  ON edw_own.fact_scan (driver_id, scan_ts, device_id) LOCAL LOGGING UNUSABLE;
CREATE INDEX edw_own.ix_scan_billref ON edw_own.fact_scan (bill_ref, scan_ts) LOCAL LOGGING UNUSABLE;
CREATE INDEX edw_own.ix_scan_zone    ON edw_own.fact_scan (zone_code, service_code, weight_break) LOCAL LOGGING UNUSABLE;

PAUSE BACK-OUT B2, fill the latest 14 days. Stop it at 11:45 if it is still running. Enter to run.
DECLARE
  c_days CONSTANT PLS_INTEGER := 14;
BEGIN
  FOR r IN (
    SELECT sp.index_name, sp.subpartition_name, ip.partition_position
    FROM   dba_ind_subpartitions sp
    JOIN   dba_ind_partitions ip
      ON   ip.index_owner = sp.index_owner AND ip.index_name = sp.index_name
      AND  ip.partition_name = sp.partition_name
    WHERE  sp.index_owner = 'EDW_OWN'
    AND    sp.index_name IN ('IX_SCAN_CENTER','IX_SCAN_ZONE','IX_SCAN_DRIVER','IX_SCAN_BILLREF')
    AND    sp.status = 'UNUSABLE'
    AND    ip.partition_position >
             (SELECT MAX(x.partition_position) - c_days FROM dba_ind_partitions x
              WHERE  x.index_owner = 'EDW_OWN' AND x.index_name = sp.index_name)
    ORDER  BY DECODE(sp.index_name, 'IX_SCAN_CENTER', 1, 'IX_SCAN_ZONE', 2, 3),
              sp.index_name, ip.partition_position DESC)
  LOOP
    EXECUTE IMMEDIATE 'ALTER INDEX edw_own.' || r.index_name ||
      ' REBUILD SUBPARTITION ' || DBMS_ASSERT.ENQUOTE_NAME(r.subpartition_name) || ' PARALLEL 16';
    DBMS_OUTPUT.PUT_LINE('rebuilt ' || r.index_name || ' ' || r.subpartition_name);
  END LOOP;
END;
/
ALTER INDEX edw_own.ix_scan_center  NOPARALLEL;
ALTER INDEX edw_own.ix_scan_driver  NOPARALLEL;
ALTER INDEX edw_own.ix_scan_billref NOPARALLEL;
ALTER INDEX edw_own.ix_scan_zone    NOPARALLEL;

--------------------------------------------------------------------------------
-- BACK-OUT C.  Undoes step 5.  Seconds, unless a view is not FRESH.
-- Mr. King sets P_METHOD=C on J100, J120 and J150 at the same time.
--------------------------------------------------------------------------------
PAUSE BACK-OUT C, views back to complete refresh. Enter to run.
ALTER MATERIALIZED VIEW edw_own.mv_center_daily    REFRESH COMPLETE ON DEMAND;
ALTER MATERIALIZED VIEW edw_own.mv_linehaul_bal    REFRESH COMPLETE ON DEMAND;
ALTER MATERIALIZED VIEW edw_own.mv_lane_cost_daily REFRESH COMPLETE ON DEMAND;
ALTER MATERIALIZED VIEW edw_own.mv_center_daily    COMPILE;
ALTER MATERIALIZED VIEW edw_own.mv_linehaul_bal    COMPILE;
ALTER MATERIALIZED VIEW edw_own.mv_lane_cost_daily COMPILE;

PROMPT --- Expected: COMPLETE, VALID, FRESH.
SELECT mview_name, refresh_method, staleness, compile_state FROM dba_mviews
WHERE  owner = 'EDW_OWN' AND mview_name IN ('MV_CENTER_DAILY','MV_LINEHAUL_BAL','MV_LANE_COST_DAILY');

PROMPT --- For any view not FRESH, run a complete refresh (30 to 45 minutes each), dashboard first:
PROMPT ---   EXEC DBMS_MVIEW.REFRESH('EDW_OWN.MV_CENTER_DAILY',    'C', atomic_refresh => FALSE)
PROMPT ---   EXEC DBMS_MVIEW.REFRESH('EDW_OWN.MV_LINEHAUL_BAL',    'C', atomic_refresh => FALSE)
PROMPT ---   EXEC DBMS_MVIEW.REFRESH('EDW_OWN.MV_LANE_COST_DAILY', 'C', atomic_refresh => FALSE)

SPOOL OFF
EXIT SUCCESS
```

## edw\_peak\_memo.docx

[Open the file](output/edw_peak_memo.docx) · Word document, 41 KB

**ALTAMAHA EXPRESS, INC.**

Enterprise Data Services, Atlanta, GA

**MEMORANDUM**

**To:** Nancy Hall, Vice President, Enterprise Data Services

**From:** Senior Data Warehouse Specialist, EDW Platform

**Date:** Monday, November 16, 2026

**Subject:** What the warehouse will deliver each night of peak, November 23 to January 3

From business date Monday, November 23, the warehouse will meet every time requested but one, on the equipment we have. Pricing will have its price mart by 06:30, not 05:00. The Control Tower dashboard will answer within ten seconds except in two short gaps each night.

These commitments rest on a new way of loading the scans. We try it on **Sunday, November 22**, before peak opens. If the trial fails, the later times given below will apply, and each customer will hear from us that day.

##### What each customer will receive

| **Customer**                                                              | **Asked for**                          | **Will receive**                                                                                                      | **Planned time on the hardest night**                                  |
|---------------------------------------------------------------------------|----------------------------------------|-----------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| **Service Center Operations** (Mr. Tucker): Preload Plan, all 214 centers | 04:00 on the wall clock at each center | **04:00 local at every center.** Eastern and Central centers get theirs in one run, Mountain and Pacific in a second. | 03:40 Eastern (East and Central), 05:17 Eastern (Mountain and Pacific) |
| **Linehaul Planning** (Mr. Thibodeaux): overnight balance                 | 05:00, whole network                   | **05:00, whole network**                                                                                              | 04:58, Dec. 14                                                         |
| **Control Tower** (Mr. Thibodeaux): dashboard                             | Ten seconds at any hour                | **Ten seconds, except two gaps a night of up to 10 minutes each.** Today one gap lasts about an hour and a half.      | About 02:50 and 04:05                                                  |
| **Controller** (Ms. Black): revenue flash                                 | 06:00 on December 1 and January 1      | **06:00 on both.** Finance revenue mart by 08:00 on other mornings.                                                   | 05:52, Dec. 1                                                          |
| **Customer Reporting** (Ms. Wells): four shipper scorecards               | 06:00 every morning                    | **06:00 every morning**, all regions in the file                                                                      | 05:50, Dec. 14                                                         |
| **Pricing** (Ms. Grant): price mart                                       | 05:00                                  | **06:30 every morning**                                                                                               | 06:18, Dec. 1                                                          |
| **Continuity** (Ms. Patterson): Charlotte copy                            | Complete, at most 15 minutes at risk   | **Unchanged.** No new equipment is needed.                                                                            |                                                                        |
| **Departmental marts** (Mr. King): all eight                              | 08:00                                  | **08:00**                                                                                                             | 07:22, Dec. 1                                                          |

All times are Eastern unless marked local. The planned times are cautious. They assume 4 percent more volume than forecast, and the longest delay we have seen before every step. On an average run the linehaul file would be ready at 04:46 on the same night.

**How this is done.** Today the scan load does not start until the western scans arrive at 02:30. From November 23 the eastern and central scans load as soon as they arrive at 23:45, and the western scans follow. We also stop maintaining four lookup indexes, which take up half of the longest step in the load, and bring three summaries up to date for the new day only. Jobs then take turns, so that those with a promised time are not kept waiting by the others.

**One addition.** The rate quote system reads lane costs at 05:45 every morning. Nobody listed this, and on most mornings it now reads them before the night's update has finished. Under the plan they are ready by 05:30.

##### What we are declining, and why

- **The price mart at 05:00.** It needs the whole country's scans, and then ranks every customer in every lane for the month, which takes over an hour and cannot be done for one day alone. Even with the warehouse to itself it would finish near 06:00 on the heaviest night. In the past month no Pricing query began before 08:00.

- **Pricing's six requests (RQ-31 to RQ-36), and keeping the zone index.** Three would stall the package tracking that updates the same table all day. Two, and the zone index, would lengthen every load and make the linehaul file late on December 14. Queries that use the zone index will take about 50 seconds, up from 10. The sixth, the lane by customer ranking, can be read from the price mart now. The query is in the workbook.

- **Ten seconds at literally every hour.** When new scans are published, the dashboard's summary must catch up. A setting that hides the gap (Northlake's proposal) would show old figures as if they were current.

- **Six of Northlake's ten recommendations.** One would leave the Charlotte copy incomplete. One needs money we do not have. The others are impossible, harmful or of no benefit here. We take the useful part of the remaining four. The workbook gives a reason for each.

##### What could still go wrong, and what we will do

| **If this happens**                                                | **Effect**                                                                                                                                                                                                                                                                                | **What we do on the night**                                                                                                  |
|--------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **The trial on November 22 fails**                                 | If only the faster summaries fail: linehaul by 05:45, price mart by 07:15, and dashboard gaps of one hour and two and a half hours. Other times hold. If the East cannot be loaded ahead of the West: on the heaviest nights Preload at about 07:40, linehaul 07:30 and scorecards 08:20. | We tell every customer that Sunday. Nothing can be changed after noon that day.                                              |
| **Western scans arrive after 02:30**                               | Linehaul has 2 minutes to spare on December 14 and scorecards 9. After that, each minute late in is a minute late out.                                                                                                                                                                    | We call Mr. Thibodeaux and Ms. Wells at 02:35 with the new time. The balance is sent whole, never in part.                   |
| **Eastern scans arrive after 23:45**                               | Eastern centers have 19 minutes to spare on December 15.                                                                                                                                                                                                                                  | We call Mr. Tucker's duty desk at midnight. Central centers have an hour more.                                               |
| **A loading step fails and must be run again**                     | Up to about 50 minutes late on linehaul and scorecards, or 70 on the eastern Preload Plan.                                                                                                                                                                                                | We rerun at once and call with a time by 03:00 (Preload) or 04:15 (linehaul, scorecards).                                    |
| **Month-end billing is late**                                      | It has come about 50 minutes late at every recent month-end, and the plan allows for that. After 01:45 on December 1 the flash is late.                                                                                                                                                   | We call the billing desk at 01:30 and Ms. Black at 01:45.                                                                    |
| **The index behind the revenue flash is damaged**, as on August 31 | The flash would come at about 07:25 on December 1. In August it came at 11:38.                                                                                                                                                                                                            | We check at noon on November 30 and December 31, and repair it before the night begins.                                      |
| **Volume runs well over forecast**                                 | Linehaul goes first, at 5 to 11 percent over on December 14.                                                                                                                                                                                                                              | We check counts as files arrive and give the same calls. The lighter Mondays before it will show whether our estimates hold. |
| **Too much to finish**                                             | Something must wait.                                                                                                                                                                                                                                                                      | We protect, in order: Preload, linehaul, scorecards, revenue flash, lane costs, price mart, departmental marts.              |

##### What I need by Wednesday, November 18

- **Ms. Wells:** confirm that the western scan file holds every scan of the day. It arrives by 02:30, but midnight on the Pacific coast is 03:00 Eastern, and the contract calls the scorecard complete only with every scan in it. If the file had to wait until 03:00, scorecards would miss 06:00 on 12 mornings and linehaul would miss 05:00 on 16.

- **Ms. Patterson:** keep the December 9 failover exercise clear of 22:00 to 08:00. The plan is built for Atlanta, and I have no figures for running it in Charlotte.

- **Mr. King and Mr. Adams:** confirm that holding, rerunning and repairing jobs on the night is allowed during the freeze, and that the link to Charlotte can keep up with a faster load.

## edw\_peak\_plan.xlsx

[Open the file](output/edw_peak_plan.xlsx) · Excel workbook, 121 KB

**Sheet: Summary**

| Overnight operating plan for the warehouse, peak season 2026 |   |   |   |   |
|---|---|---|---|---|
| Business dates Monday 23 November 2026 to Sunday 3 January 2027. Times are Eastern unless stated. |   |   |   |   |
| Every committed time below holds on the two heaviest nights and on both month-ends, inside the 144 and 64 server limits, on the present equipment. |   |   |   |   |
| Commitment | Requested | Committed | Planned on deciding night | Remark |
| Preload Plan, Eastern | 04:00 | 04:00 | 2026-12-16 03:40 | Tue 15 December |
| Preload Plan, Central | 05:00 (04:00 local) | 05:00 (04:00 local) | 2026-12-16 03:40 | Same run as Eastern |
| Preload Plan, Mountain and Pacific | 06:00 and 07:00 (04:00 local) | 06:00 and 07:00 (04:00 local) | 2026-12-15 05:17 | Mon 14 December |
| Linehaul balance | 05:00 | 05:00 | 2026-12-15 04:58 | Mon 14 December. Expected 04:46. The tightest commitment. |
| Contract scorecards | 06:00 | 06:00 | 2026-12-15 05:50 | Mon 14 December. Expected 05:38 |
| Revenue flash | 06:00 | 06:00 | 2026-12-01 05:52 | Morning of 1 December |
| Price mart | 05:00 | 06:30 | 2026-12-01 06:18 | Not met as asked. The full rebuild cannot be shortened |
| Departmental marts | 08:00 | 08:00 | 2026-12-01 07:22 | Last of the eight |
| Control Tower dashboard | 10 seconds at any hour | 10 seconds, except two gaps a night | 7 and 9 minutes | Gaps of up to 10 minutes each, as each half of the scans is published |
| What changes |   |   |   |   |
| •  The scans are loaded in two parts. Eastern and Central load from 23:45, not from 02:30 when the West arrives. |   |   |   |   |
| •  Four of the nine indexes on the scan table are dropped. Index building, the longest step of the night, falls by 53 percent. |   |   |   |   |
| •  Three of the six materialized views are refreshed for the new day only, not rebuilt. |   |   |   |   |
| •  Jobs take turns, so that those with a committed time always get the servers they ask for. DOP 32 is used for two more steps only. |   |   |   |   |
| How the figures are built |   |   |   |   |
| •  Cautious case, used throughout: forecast volume plus 4 percent, every feed at its agreed time (month-end billing at 01:25), and the longest scheduler delay in the log, 2.4 minutes, before every step. |   |   |   |   |
| •  Expected case: forecast volume, 1.2 minutes of delay. It finishes 11 to 17 minutes earlier on the heaviest nights. |   |   |   |   |
| •  If nothing were changed, the scan load alone would end at about 09:13 on 14 December. |   |   |   |   |
| •  Run sheets, batch load and planned finishes are live formulas. Change the blue figures in Inputs, or an index decision, to test the plan. |   |   |   |   |
| Sheets |   |   |   |   |
| Commitments | Requested and committed times, customer by customer, with reasons |   |   |   |
| All nights | Finish times, margins and check times for all 42 nights |   |   |   |
| Run 30 Nov, 14 Dec, 15 Dec, 31 Dec | Run sheets for the nights that decide whether the plan holds |   |   |   |
| Batch load | Servers in use against the limit, with charts |   |   |   |
| Indexes and views | Decision on each index and materialized view |   |   |   |
| Requests and Northlake | Decision on RQ-31 to RQ-36 and HC-01 to HC-10 |   |   |   |
| Scheduler settings | For Mr. King, with the order of work on 22 November |   |   |   |
| If it goes wrong | Events, effects, actions, fallback times and open points |   |   |   |
| Basis and Inputs | Run-time estimates, evidence, checks, forecast and feeds |   |   |   |

**Sheet: Commitments**

| What each customer asked for and what we commit to |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Planned finish is the cautious case: forecast plus 4 percent, feeds at their agreed times, 2.4 minutes of scheduler delay before every step. |   |   |   |   |   |   |   |   |
| Customer | What | Requested | We commit to | Deciding night | Planned finish | Margin, minutes | Answer | Why, and on what condition |
| Willie Tucker<br>Service Center Operations | Preload Plan, 118 Eastern centers | 04:00 local | 04:00 Eastern | Tue 15 Dec | 2026-12-16 03:40 | 20 | Met | Eastern and Central scans are loaded as soon as they arrive at 23:45, without waiting for the West. Nothing scanned in the West that day can reach these centers within two days, so their plan lacks nothing. |
| Willie Tucker<br>Service Center Operations | Preload Plan, 52 Central centers | 04:00 local | 04:00 Central (05:00 Eastern) | Tue 15 Dec | 2026-12-16 03:40 | 80 | Met | Sent in the same run as the Eastern centers. |
| Willie Tucker<br>Service Center Operations | Preload Plan, 19 Mountain centers | 04:00 local | 04:00 Mountain (06:00 Eastern) | Mon 14 Dec | 2026-12-15 05:17 | 43 | Met | Second run, after the western scans arrive at 02:30. |
| Willie Tucker<br>Service Center Operations | Preload Plan, 25 Pacific centers | 04:00 local | 04:00 Pacific (07:00 Eastern) | Mon 14 Dec | 2026-12-15 05:17 | 103 | Met | Same run as the Mountain centers. |
| Lucas Thibodeaux<br>Linehaul Operations Planning | Overnight linehaul balance, whole network | 05:00 | 05:00 | Mon 14 Dec | 2026-12-15 04:58 | 2 | Met | The tightest commitment. 04:58 is the cautious case and 04:46 the expected one. It depends on the western scans by 02:30 and on the new one-day refresh, which is timed on 22 November. If that test fails, see If it goes wrong, section 4. |
| Lucas Thibodeaux<br>Linehaul Operations Planning | Control Tower dashboard | 10 seconds at any hour | 10 seconds, except two gaps a night of up to 10 minutes each | Every night |   |   | Met in part | Each time new scans are published, the summary behind the dashboard is out of date until it is refreshed. Today that lasts 96 minutes on a typical weeknight, and has lasted 227. It becomes 7 and 9 minutes on the heaviest nights. The first gap falls between midnight and 03:00, the second between … |
| Kavita Black<br>Corporate Controller | Revenue flash, morning of 1 December | 06:00 | 06:00 | Mon 30 Nov | 2026-12-01 05:52 | 8 | Met | Depends on the billing file by 01:25 (it is agreed for 00:30 and has come at about 01:20 at every month-end in the log), the ledger by 02:50 and index IX\_SCAN\_EXCPT being usable. At planned speeds the flash still holds if billing comes by 01:45. |
| Kavita Black<br>Corporate Controller | Revenue flash, morning of 1 January | 06:00 | 06:00 | Thu 31 Dec | 2027-01-01 05:17 | 43 | Met | As above, with more room. |
| Kavita Black<br>Corporate Controller | Finance revenue mart, other mornings | 08:00 | 08:00 | Mon 14 Dec | 2026-12-15 05:30 | 150 | Met |   |
| Tammy Wells<br>Customer Reporting | Scorecard files, four contract shippers | 06:00, every morning | 06:00, every morning | Mon 14 Dec | 2026-12-15 05:50 | 9 | Met | All regions are in the file, as C.3 requires. Expected at 05:38 on this night. Open point: the western file closes before 03:00 Eastern, which is local midnight on the Pacific coast. See If it goes wrong, section 5. |
| Emily Grant<br>Pricing and Yield | Price mart | 05:00 | 06:30 | Mon 30 Nov | 2026-12-01 06:18 | 12 | Not met | The mart needs the whole country's scans, then 23 minutes of cost allocation, then a full rebuild of about 70 minutes that cannot be shortened to one day. With the whole platform to itself on 14 December it would still finish at about 06:00. Planned at 06:12 on that night and before 06:00 on 36 of … |
| Emily Grant<br>Pricing and Yield | RQ-31 to RQ-36, and keep IX\_SCAN\_ZONE | Before peak | Declined for peak | Every night |   |   | Not met | See Requests and Northlake. The lane by customer ranking asked for in RQ-36 can be read from the price mart already. |
| Anita Patterson<br>Business Continuity | Charlotte standby complete, at most 15 minutes of data at risk | At all times | At all times | Every night |   |   | Met | Nothing is loaded without logging. Dropping four indexes also cuts what must be shipped to Charlotte for each scan. The scan load will write faster at its peak, so Mr. Adams must watch the lag from the first night. |
| Anita Patterson<br>Business Continuity | No new servers, storage or cloud | None before April 2027 | None used | Every night |   |   | Met | The plan frees 15.6 TB. |
| Jason King<br>for the mart owners | Claims mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 05:24 | 155 | Met |   |
| Jason King<br>for the mart owners | Safety mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 02:14 | 346 | Met |   |
| Jason King<br>for the mart owners | Labor mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 06:50 | 70 | Met |   |
| Jason King<br>for the mart owners | Sales mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 06:56 | 63 | Met |   |
| Jason King<br>for the mart owners | Executive mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 07:02 | 57 | Met |   |
| Jason King<br>for the mart owners | Customer service mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 06:25 | 95 | Met |   |
| Jason King<br>for the mart owners | Network cost mart | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 06:30 | 90 | Met |   |
| Jason King<br>for the mart owners | Lake export | 08:00 | 08:00 | Mon 30 Nov | 2026-12-01 07:22 | 38 | Met |   |
| Rate quote system<br>(SVC\_RATEQUOTE; nobody asked) | Lane costs for the load that runs at 05:45 every morning | Not stated | 05:30 | Mon 30 Nov | 2026-12-01 04:50 | 39 | Added | Found in the query sample, not in the requirements. The load now often reads figures that are still being refreshed. The plan has them ready first. |

**Sheet: All nights**

| Planned finish on each of the 42 nights |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cautious case (see Summary). Calculated with the same rules as the run sheets, which recompute live for the four shaded nights. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Day | Business date | EC scans, M | MP scans, M | Billing, M | Preload EC | Linehaul | Scorecards | Price mart | Preload MP | Lane costs (rate quote) | Revenue flash | Last job done | Smallest margin, min | Servers to 06:00 | Servers after 06:00 |
| Mon | 2026-11-23 | 62.4 | 30.6 | 8.22 | 2026-11-24 02:48 | 2026-11-24 04:28 | 2026-11-24 05:21 | 2026-11-24 05:41 | 2026-11-24 04:44 | 2026-11-24 04:22 |   | 2026-11-24 06:55 | 31.8942 | 144 | 64 |
| Tue | 2026-11-24 | 60.8 | 29.9 | 8.21 | 2026-11-25 02:45 | 2026-11-25 04:25 | 2026-11-25 05:19 | 2026-11-25 05:38 | 2026-11-25 04:42 | 2026-11-25 04:20 |   | 2026-11-25 06:54 | 34.0435 | 144 | 64 |
| Wed | 2026-11-25 | 51.3 | 24.8 | 6.84 | 2026-11-26 02:21 | 2026-11-26 04:10 | 2026-11-26 05:04 | 2026-11-26 05:23 | 2026-11-26 04:26 | 2026-11-26 04:05 |   | 2026-11-26 06:52 | 49.0366 | 144 | 64 |
| Thu | 2026-11-26 | 4.2 | 2 | 0.56 | 2026-11-27 00:24 | 2026-11-27 03:03 | 2026-11-27 03:58 | 2026-11-27 04:11 | 2026-11-27 03:14 | 2026-11-27 03:00 |   | 2026-11-27 06:41 | 116.874 | 144 | 64 |
| Fri | 2026-11-27 | 38.5 | 18.6 | 5.04 | 2026-11-28 01:49 | 2026-11-28 03:52 | 2026-11-28 04:46 | 2026-11-28 05:03 | 2026-11-28 04:06 | 2026-11-28 03:47 |   | 2026-11-28 06:49 | 67.6497 | 144 | 64 |
| Sat | 2026-11-28 | 41.7 | 20.4 | 5.6 | 2026-11-29 01:57 | 2026-11-29 03:57 | 2026-11-29 04:51 | 2026-11-29 05:09 | 2026-11-29 04:12 | 2026-11-29 03:52 |   | 2026-11-29 06:50 | 62.4053 | 144 | 64 |
| Sun | 2026-11-29 | 33.9 | 16.9 | 4.62 | 2026-11-30 01:38 | 2026-11-30 03:46 | 2026-11-30 04:41 | 2026-11-30 04:57 | 2026-11-30 04:00 | 2026-11-30 03:42 |   | 2026-11-30 06:48 | 73.09 | 144 | 64 |
| Mon | 2026-11-30 | 71 | 36 | 14.2 | 2026-12-01 03:10 | 2026-12-01 04:46 | 2026-12-01 05:40 | 2026-12-01 06:18 | 2026-12-01 05:15 | 2026-12-01 04:50 | 2026-12-01 05:52 | 2026-12-01 07:22 | 7.6269 | 144 | 64 |
| Tue | 2026-12-01 | 69.6 | 34.7 | 9.31 | 2026-12-02 03:06 | 2026-12-02 04:40 | 2026-12-02 05:32 | 2026-12-02 05:53 | 2026-12-02 04:57 | 2026-12-02 04:33 |   | 2026-12-02 06:57 | 19.9761 | 144 | 64 |
| Wed | 2026-12-02 | 66.2 | 32.6 | 8.82 | 2026-12-03 02:58 | 2026-12-03 04:34 | 2026-12-03 05:26 | 2026-12-03 05:47 | 2026-12-03 04:50 | 2026-12-03 04:27 |   | 2026-12-03 06:56 | 25.9916 | 144 | 64 |
| Thu | 2026-12-03 | 64 | 31.3 | 8.57 | 2026-12-04 02:52 | 2026-12-04 04:30 | 2026-12-04 05:23 | 2026-12-04 05:43 | 2026-12-04 04:46 | 2026-12-04 04:24 |   | 2026-12-04 06:55 | 29.7449 | 144 | 64 |
| Fri | 2026-12-04 | 61.5 | 30 | 8.2 | 2026-12-05 02:46 | 2026-12-05 04:26 | 2026-12-05 05:19 | 2026-12-05 05:39 | 2026-12-05 04:42 | 2026-12-05 04:20 |   | 2026-12-05 06:55 | 33.5909 | 144 | 64 |
| Sat | 2026-12-05 | 37.8 | 18.9 | 5.05 | 2026-12-06 01:47 | 2026-12-06 03:52 | 2026-12-06 04:47 | 2026-12-06 05:04 | 2026-12-06 04:07 | 2026-12-06 03:48 |   | 2026-12-06 06:49 | 67.1565 | 144 | 64 |
| Sun | 2026-12-06 | 29.4 | 14.2 | 3.93 | 2026-12-07 01:27 | 2026-12-07 03:39 | 2026-12-07 04:34 | 2026-12-07 04:49 | 2026-12-07 03:52 | 2026-12-07 03:35 |   | 2026-12-07 06:47 | 80.864 | 144 | 64 |
| Mon | 2026-12-07 | 75.3 | 37.6 | 9.91 | 2026-12-08 03:20 | 2026-12-08 04:48 | 2026-12-08 05:41 | 2026-12-08 06:02 | 2026-12-08 05:06 | 2026-12-08 04:41 |   | 2026-12-08 06:58 | 11.3586 | 144 | 64 |
| Tue | 2026-12-08 | 74.1 | 36.2 | 9.84 | 2026-12-09 03:17 | 2026-12-09 04:44 | 2026-12-09 05:37 | 2026-12-09 05:58 | 2026-12-09 05:02 | 2026-12-09 04:38 |   | 2026-12-09 06:57 | 15.0395 | 144 | 64 |
| Wed | 2026-12-09 | 70.8 | 34.4 | 9.35 | 2026-12-10 03:09 | 2026-12-10 04:39 | 2026-12-10 05:32 | 2026-12-10 05:53 | 2026-12-10 04:56 | 2026-12-10 04:33 |   | 2026-12-10 06:57 | 20.3148 | 144 | 64 |
| Thu | 2026-12-10 | 68.9 | 33.1 | 9.01 | 2026-12-11 03:05 | 2026-12-11 04:36 | 2026-12-11 05:28 | 2026-12-11 05:49 | 2026-12-11 04:52 | 2026-12-11 04:29 |   | 2026-12-11 06:56 | 23.9755 | 144 | 64 |
| Fri | 2026-12-11 | 66 | 31.8 | 8.77 | 2026-12-12 02:57 | 2026-12-12 04:32 | 2026-12-12 05:25 | 2026-12-12 05:45 | 2026-12-12 04:48 | 2026-12-12 04:25 |   | 2026-12-12 06:56 | 27.945 | 144 | 64 |
| Sat | 2026-12-12 | 42.6 | 20.8 | 5.62 | 2026-12-13 01:59 | 2026-12-13 03:58 | 2026-12-13 04:53 | 2026-12-13 05:10 | 2026-12-13 04:13 | 2026-12-13 03:54 |   | 2026-12-13 06:50 | 61.1815 | 144 | 64 |
| Sun | 2026-12-13 | 34.1 | 16.6 | 4.49 | 2026-12-14 01:38 | 2026-12-14 03:46 | 2026-12-14 04:40 | 2026-12-14 04:57 | 2026-12-14 04:00 | 2026-12-14 03:42 |   | 2026-12-14 06:48 | 73.7376 | 144 | 64 |
| Mon | 2026-12-14 | 79.2 | 41.2 | 10.8 | 2026-12-15 03:30 | 2026-12-15 04:58 | 2026-12-15 05:50 | 2026-12-15 06:12 | 2026-12-15 05:17 | 2026-12-15 04:51 |   | 2026-12-15 07:04 | 1.6418 | 144 | 64 |
| Tue | 2026-12-15 | 83.1 | 38.4 | 10.9 | 2026-12-16 03:40 | 2026-12-16 04:52 | 2026-12-16 05:45 | 2026-12-16 06:07 | 2026-12-16 05:10 | 2026-12-16 04:45 |   | 2026-12-16 06:59 | 7.0581 | 144 | 64 |
| Wed | 2026-12-16 | 78.4 | 37.3 | 10.51 | 2026-12-17 03:28 | 2026-12-17 04:48 | 2026-12-17 05:41 | 2026-12-17 06:03 | 2026-12-17 05:06 | 2026-12-17 04:42 |   | 2026-12-17 06:58 | 11.1106 | 144 | 64 |
| Thu | 2026-12-17 | 75.5 | 35.8 | 9.96 | 2026-12-18 03:21 | 2026-12-18 04:44 | 2026-12-18 05:36 | 2026-12-18 05:58 | 2026-12-18 05:01 | 2026-12-18 04:37 |   | 2026-12-18 06:58 | 15.553 | 144 | 64 |
| Fri | 2026-12-18 | 71.2 | 33.7 | 9.46 | 2026-12-19 03:10 | 2026-12-19 04:38 | 2026-12-19 05:30 | 2026-12-19 05:51 | 2026-12-19 04:55 | 2026-12-19 04:31 |   | 2026-12-19 06:57 | 21.8465 | 144 | 64 |
| Sat | 2026-12-19 | 48.8 | 23.5 | 6.51 | 2026-12-20 02:15 | 2026-12-20 04:07 | 2026-12-20 05:01 | 2026-12-20 05:19 | 2026-12-20 04:22 | 2026-12-20 04:01 |   | 2026-12-20 06:52 | 52.8825 | 144 | 64 |
| Sun | 2026-12-20 | 39 | 18.7 | 5.16 | 2026-12-21 01:50 | 2026-12-21 03:52 | 2026-12-21 04:47 | 2026-12-21 05:04 | 2026-12-21 04:06 | 2026-12-21 03:48 |   | 2026-12-21 06:49 | 67.2588 | 144 | 64 |
| Mon | 2026-12-21 | 76.6 | 37 | 10.17 | 2026-12-22 03:24 | 2026-12-22 04:47 | 2026-12-22 05:40 | 2026-12-22 06:01 | 2026-12-22 05:05 | 2026-12-22 04:40 |   | 2026-12-22 06:58 | 12.3758 | 144 | 64 |
| Tue | 2026-12-22 | 73.9 | 35.1 | 9.85 | 2026-12-23 03:17 | 2026-12-23 04:42 | 2026-12-23 05:34 | 2026-12-23 05:56 | 2026-12-23 04:59 | 2026-12-23 04:35 |   | 2026-12-23 06:57 | 17.7023 | 144 | 64 |
| Wed | 2026-12-23 | 58.7 | 27.5 | 7.77 | 2026-12-24 02:39 | 2026-12-24 04:19 | 2026-12-24 05:13 | 2026-12-24 05:32 | 2026-12-24 04:35 | 2026-12-24 04:13 |   | 2026-12-24 06:54 | 40.367 | 144 | 64 |
| Thu | 2026-12-24 | 27.3 | 13 | 3.6 | 2026-12-25 01:21 | 2026-12-25 03:35 | 2026-12-25 04:30 | 2026-12-25 04:46 | 2026-12-25 03:48 | 2026-12-25 03:31 |   | 2026-12-25 06:47 | 84.35 | 144 | 64 |
| Fri | 2026-12-25 | 1.1 | 0.5 | 0.14 | 2026-12-26 00:16 | 2026-12-26 02:58 | 2026-12-26 03:54 | 2026-12-26 04:07 | 2026-12-26 03:09 | 2026-12-26 02:56 |   | 2026-12-26 06:40 | 121.105 | 144 | 64 |
| Sat | 2026-12-26 | 19.6 | 9.3 | 2.62 | 2026-12-27 01:02 | 2026-12-27 03:24 | 2026-12-27 04:19 | 2026-12-27 04:34 | 2026-12-27 03:37 | 2026-12-27 03:21 |   | 2026-12-27 06:45 | 95.4768 | 144 | 64 |
| Sun | 2026-12-27 | 17.2 | 8.2 | 2.27 | 2026-12-28 00:56 | 2026-12-28 03:21 | 2026-12-28 04:16 | 2026-12-28 04:30 | 2026-12-28 03:33 | 2026-12-28 03:18 |   | 2026-12-28 06:44 | 98.819 | 144 | 64 |
| Mon | 2026-12-28 | 52.5 | 25.6 | 6.95 | 2026-12-29 02:24 | 2026-12-29 04:13 | 2026-12-29 05:06 | 2026-12-29 05:25 | 2026-12-29 04:28 | 2026-12-29 04:07 |   | 2026-12-29 06:52 | 46.7743 | 144 | 64 |
| Tue | 2026-12-29 | 50.1 | 24.3 | 6.68 | 2026-12-30 02:18 | 2026-12-30 04:09 | 2026-12-30 05:03 | 2026-12-30 05:21 | 2026-12-30 04:24 | 2026-12-30 04:04 |   | 2026-12-30 06:52 | 50.5894 | 144 | 64 |
| Wed | 2026-12-30 | 48 | 23.1 | 6.42 | 2026-12-31 02:13 | 2026-12-31 04:05 | 2026-12-31 04:59 | 2026-12-31 05:17 | 2026-12-31 04:20 | 2026-12-31 04:00 |   | 2026-12-31 06:51 | 54.0754 | 144 | 64 |
| Thu | 2026-12-31 | 37.6 | 18.2 | 12.6 | 2027-01-01 01:47 | 2027-01-01 03:53 | 2027-01-01 04:49 | 2027-01-01 05:48 | 2027-01-01 04:13 | 2027-01-01 04:24 | 2027-01-01 05:17 | 2027-01-01 06:24 | 41.8304 | 144 | 56 |
| Fri | 2027-01-01 | 2.4 | 1.1 | 0.31 | 2027-01-02 00:20 | 2027-01-02 03:00 | 2027-01-02 03:56 | 2027-01-02 04:09 | 2027-01-02 03:11 | 2027-01-02 02:58 |   | 2027-01-02 06:41 | 119.399 | 144 | 64 |
| Sat | 2027-01-02 | 19.9 | 9.6 | 2.61 | 2027-01-03 01:03 | 2027-01-03 03:25 | 2027-01-03 04:20 | 2027-01-03 04:35 | 2027-01-03 03:38 | 2027-01-03 03:22 |   | 2027-01-03 06:45 | 94.6748 | 144 | 64 |
| Sun | 2027-01-03 | 14.8 | 7 | 1.96 | 2027-01-04 00:50 | 2027-01-04 03:17 | 2027-01-04 04:13 | 2027-01-04 04:27 | 2027-01-04 03:29 | 2027-01-04 03:14 |   | 2027-01-04 06:44 | 102.398 | 144 | 64 |
| Commitment |   |   |   |   | 04:00 | 05:00 | 06:00 | 06:30 | 06:00 | 05:30 | 06:00 | 08:00 |   |   |   |
| "EC load must end by" is the latest finish of J032-EC that still lets the Eastern and Central Preload Plan make 04:00 at planned speeds. "MP load must end by" is the same for J032-MP and the first of linehaul, scorecards and flash to fail. Operations should check both on every night. A negative … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Agreement with the live run sheets (minutes of difference, should be zero) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Night |   | Preload EC | Linehaul | Scorecards | Price mart | Preload MP |   |   |   |   |   |   |   |   |   |
| 30 Nov |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| 14 Dec |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| 15 Dec |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |
| 31 Dec |   | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Run 30 Nov**

| Run sheet, business date Monday 30 November 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month-end. The revenue flash, the linehaul balance and the scorecards all run at once, and the billing file is late. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Business date |   |   | 2026-11-30 |   |   |   |   |   |   |   |   |   |   |   |   |
| Eastern and Central scans, M |   |   | 73.84 | Billing, M |   |   | 14.768 | Labor, M | 1.248 |   | Most servers in use, 22:00 to 06:00 |   |   |   | 144 |
| Mountain and Pacific scans, M |   |   | 37.44 | Legs, M |   |   | 1.976 | Claims, M | 0.312 |   | Servers in use at 06:00 |   |   |   | 64 |
| Manifests, M |   |   | 9.776 | Telematics, M |   |   | 47.84 | Ledger, M | 5.408 |   | Most servers in use after 06:00 |   |   |   | 64 |
| Waits for data: the job must not start until these have succeeded. Waits for turn: added by this plan so that servers are free; the job starts when these have ended, whatever their result. Shaded rows are deliveries to customers. EC = Eastern and Central, MP = Mountain and Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Run | Job | Name | Volume driver | Volume, M | DOP | Parallel servers | Waits for data | Waits for turn | Ready | Start | Finish | Minutes | Batch servers in use at start | Limit |
| 1 | J010 | J010 | REF\_DIM\_LOAD |   |   | 8 | 16 | REF feed |   | 2026-11-30 22:00 | 2026-11-30 22:02 | 2026-11-30 22:14 | 12.021 | 16 | 144 |
| 2 | J180 | J180 | PARTITION\_PURGE |   |   | 8 | 16 | J010 |   | 2026-11-30 22:14 | 2026-11-30 22:16 | 2026-11-30 22:54 | 37.99 | 48 | 144 |
| 3 | J181 | J181 | HCC\_COMPRESS |   |   | 16 | 32 | J010 |   | 2026-11-30 22:14 | 2026-11-30 22:16 | 2026-11-30 23:11 | 54.976 | 48 | 144 |
| 4 | J020 | J020 | STG\_MANIFEST | MANI | 9.776 | 8 | 8 | MANI feed |   | 2026-11-30 22:45 | 2026-11-30 22:47 | 2026-11-30 22:55 | 7.8654 | 56 | 144 |
| 5 | J021 | J021 | LOAD\_PACKAGE | MANI | 9.776 | 16 | 32 | J010, J020 |   | 2026-11-30 22:55 | 2026-11-30 22:57 | 2026-11-30 23:30 | 33.2064 | 64 | 144 |
| 6 | J022 | J022 | STATS\_PACKAGE | MANI | 9.776 | 8 | 16 | J021 |   | 2026-11-30 23:30 | 2026-11-30 23:33 | 2026-11-30 23:37 | 3.9782 | 16 | 144 |
| 7 | J030-EC | J030 | STG\_SCAN | EC | 73.84 | 16 | 16 | SCAN\_EC feed |   | 2026-11-30 23:45 | 2026-11-30 23:47 | 2026-12-01 00:08 | 20.8932 | 16 | 144 |
| 8 | J031-EC | J031 | CONFORM\_SCAN | EC | 73.84 | 16 | 32 | J030-EC, J022 |   | 2026-12-01 00:08 | 2026-12-01 00:10 | 2026-12-01 01:14 | 64.1395 | 32 | 144 |
| 9 | J070 | J070 | LOAD\_CLAIM | CLAIM | 0.312 | 8 | 16 | CLAIM feed, J010 |   | 2026-12-01 00:15 | 2026-12-01 00:17 | 2026-12-01 00:26 | 9.0149 | 48 | 144 |
| 10 | J050 | J050 | STG\_LEG | LEG | 1.976 | 4 | 4 | LEG feed |   | 2026-12-01 00:50 | 2026-12-01 00:52 | 2026-12-01 00:56 | 4.2068 | 68 | 144 |
| 11 | J052 | J052 | LOAD\_TELEM | TELEM | 47.84 | 16 | 32 | TELEM feed, J010 |   | 2026-12-01 00:50 | 2026-12-01 00:52 | 2026-12-01 01:33 | 40.9842 | 68 | 144 |
| 12 | J051 | J051 | LOAD\_LEG | LEG | 1.976 | 8 | 16 | J050, J010 |   | 2026-12-01 00:56 | 2026-12-01 00:59 | 2026-12-01 01:12 | 13.8669 | 80 | 144 |
| 13 | J060 | J060 | STG\_LABOR | LABOR | 1.248 | 4 | 4 | LABOR feed |   | 2026-12-01 01:00 | 2026-12-01 01:02 | 2026-12-01 01:06 | 3.6087 | 84 | 144 |
| 14 | J061 | J061 | LOAD\_LABOR | LABOR | 1.248 | 8 | 16 | J060, J010 |   | 2026-12-01 01:06 | 2026-12-01 01:08 | 2026-12-01 01:24 | 15.9405 | 96 | 144 |
| 15 | J032-EC | J032 | XCHG\_SCAN | EC | 73.84 | 24 | 48 | J031-EC |   | 2026-12-01 01:14 | 2026-12-01 01:17 | 2026-12-01 02:25 | 68.523 | 96 | 144 |
| 16 | J040 | J040 | STG\_BILL | BILL | 14.768 | 8 | 8 | BILL feed |   | 2026-12-01 01:25 | 2026-12-01 01:27 | 2026-12-01 01:37 | 9.8462 | 88 | 144 |
| 17 | J171 | J171 | SAFETY\_SCORE | TELEM | 47.84 | 16 | 32 | J052 |   | 2026-12-01 01:33 | 2026-12-01 01:35 | 2026-12-01 02:14 | 38.4163 | 88 | 144 |
| 18 | J041 | J041 | CONFORM\_BILL | BILL | 14.768 | 16 | 32 | J040, J010 |   | 2026-12-01 01:37 | 2026-12-01 01:39 | 2026-12-01 02:35 | 55.9793 | 112 | 144 |
| 19 | J033-EC | J033 | STATS\_SCAN | EC | 73.84 | 8 | 16 | J032-EC |   | 2026-12-01 02:25 | 2026-12-01 02:28 | 2026-12-01 02:35 | 7.1817 | 80 | 144 |
| 20 | J100-EC | J100 | MV\_CENTER\_DAILY | EC | 73.84 | 16 | 32 | J032-EC |   | 2026-12-01 02:25 | 2026-12-01 02:28 | 2026-12-01 02:32 | 3.9536 | 80 | 144 |
| 21 | J030-MP | J030 | STG\_SCAN | MP | 37.44 | 16 | 16 | SCAN\_MP feed |   | 2026-12-01 02:30 | 2026-12-01 02:32 | 2026-12-01 02:43 | 11.1005 | 64 | 144 |
| 22 | J110-EC | J110 | PRELOAD\_PLAN | EC | 73.84 | 16 | 32 | J033-EC |   | 2026-12-01 02:35 | 2026-12-01 02:37 | 2026-12-01 03:02 | 25.1622 | 48 | 144 |
| 23 | J042 | J042 | LOAD\_CHARGE | BILL | 14.768 | 16 | 32 | J041 |   | 2026-12-01 02:35 | 2026-12-01 02:38 | 2026-12-01 03:40 | 62.6122 | 80 | 144 |
| 24 | J031-MP | J031 | CONFORM\_SCAN | MP | 37.44 | 16 | 32 | J030-MP, J022 |   | 2026-12-01 02:43 | 2026-12-01 02:45 | 2026-12-01 03:19 | 33.4438 | 96 | 144 |
| 25 | J080 | J080 | STG\_GL | GL | 5.408 | 8 | 8 | GL feed |   | 2026-12-01 02:50 | 2026-12-01 02:52 | 2026-12-01 03:00 | 8.5093 | 104 | 144 |
| 26 | J111-EC | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-EC |   | 2026-12-01 03:02 | 2026-12-01 03:05 | 2026-12-01 03:10 | 5.008 | 64 | 144 |
| 27 | J032-MP | J032 | XCHG\_SCAN | MP | 37.44 | 32 | 64 | J031-MP |   | 2026-12-01 03:19 | 2026-12-01 03:21 | 2026-12-01 03:55 | 34.1749 | 96 | 144 |
| 28 | J043 | J043 | STATS\_CHARGE | BILL | 14.768 | 8 | 16 | J042 |   | 2026-12-01 03:40 | 2026-12-01 03:43 | 2026-12-01 03:49 | 5.9789 | 80 | 144 |
| 29 | J160 | J160 | MV\_REV\_WEEKLY |   |   | 16 | 32 | J043 |   | 2026-12-01 03:49 | 2026-12-01 03:51 | 2026-12-01 04:17 | 26.02 | 96 | 144 |
| 30 | J033-MP | J033 | STATS\_SCAN | MP | 37.44 | 8 | 16 | J032-MP |   | 2026-12-01 03:55 | 2026-12-01 03:58 | 2026-12-01 04:02 | 4.6224 | 144 | 144 |
| 31 | J100-MP | J100 | MV\_CENTER\_DAILY | EC + MP | 111.28 | 16 | 32 | J032-MP |   | 2026-12-01 03:55 | 2026-12-01 03:58 | 2026-12-01 04:03 | 5.4512 | 144 | 144 |
| 32 | J120 | J120 | MV\_LINEHAUL\_BAL | EC + MP | 111.28 | 16 | 32 | J032-EC, J032-MP |   | 2026-12-01 03:55 | 2026-12-01 03:58 | 2026-12-01 04:08 | 9.9024 | 144 | 144 |
| 33 | J130 | J130 | MV\_CUST\_ONTIME | EC + MP | 111.28 | 16 | 32 | J032-EC, J032-MP |   | 2026-12-01 03:55 | 2026-12-01 03:58 | 2026-12-01 04:53 | 54.8236 | 144 | 144 |
| 34 | J140 | J140 | REV\_RECOGNITION | BILL | 14.768 | 16 | 32 | J033-EC, J033-MP, J043, J080 | J100-MP | 2026-12-01 04:03 | 2026-12-01 04:06 | 2026-12-01 04:40 | 34.7502 | 128 | 144 |
| 35 | J121 | J121 | LINEHAUL\_BALANCE | EC + MP | 111.28 | 16 | 32 | J120, J051, J033-EC, J033-MP |   | 2026-12-01 04:08 | 2026-12-01 04:10 | 2026-12-01 04:40 | 29.6473 | 128 | 144 |
| 36 | J149 | J149 | COST\_ALLOCATION | EC + MP | 111.28 | 16 | 32 | J033-EC, J033-MP, J043, J051, J061 | J160 | 2026-12-01 04:17 | 2026-12-01 04:19 | 2026-12-01 04:40 | 20.8478 | 128 | 144 |
| 37 | J110-MP | J110 | PRELOAD\_PLAN | MP | 37.44 | 8 | 16 | J033-MP | J121 | 2026-12-01 04:40 | 2026-12-01 04:42 | 2026-12-01 05:08 | 25.9036 | 48 | 144 |
| 38 | J122 | J122 | LINEHAUL\_EXTRACT | EC + MP | 111.28 | 1 | 0 | J121 |   | 2026-12-01 04:40 | 2026-12-01 04:42 | 2026-12-01 04:46 | 4.2459 | 48 | 144 |
| 39 | J150 | J150 | MV\_LANE\_COST\_DAILY | EC + MP | 111.28 | 16 | 32 | J149 |   | 2026-12-01 04:40 | 2026-12-01 04:43 | 2026-12-01 04:50 | 7.6768 | 80 | 144 |
| 40 | J141 | J141 | CLAIM\_ACCRUAL |   |   | 16 | 32 | J140, J070 |   | 2026-12-01 04:40 | 2026-12-01 04:43 | 2026-12-01 04:57 | 14.1 | 112 | 144 |
| 41 | J151 | J151 | MV\_PRICE\_CUBE | EC + MP | 111.28 | 16 | 32 | J149 | J150 | 2026-12-01 04:50 | 2026-12-01 04:53 | 2026-12-01 06:09 | 76.5359 | 80 | 144 |
| 42 | J131 | J131 | SCORECARD\_BUILD | EC + MP | 111.28 | 24 | 48 | J130, J043, J033-MP |   | 2026-12-01 04:53 | 2026-12-01 04:55 | 2026-12-01 05:25 | 30.1712 | 128 | 144 |
| 43 | J142 | J142 | REV\_FLASH | BILL | 14.768 | 24 | 48 | J141, J160 |   | 2026-12-01 04:57 | 2026-12-01 04:59 | 2026-12-01 05:41 | 42.053 | 144 | 144 |
| 44 | J111-MP | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-MP |   | 2026-12-01 05:08 | 2026-12-01 05:10 | 2026-12-01 05:15 | 5.008 | 144 | 144 |
| 45 | J170 | J170 | CLAIM\_MART |   |   | 8 | 16 | J070, J033-EC, J033-MP | J110-MP | 2026-12-01 05:08 | 2026-12-01 05:10 | 2026-12-01 05:24 | 14.013 | 144 | 144 |
| 46 | J132 | J132 | SCORECARD\_DELIVER |   |   | 1 | 0 | J131 |   | 2026-12-01 05:25 | 2026-12-01 05:28 | 2026-12-01 05:40 | 11.979 | 112 | 144 |
| 47 | J145 | J145 | REV\_DAILY | BILL | 14.768 | 16 | 32 | J033-EC, J033-MP, J043 | J131 | 2026-12-01 05:25 | 2026-12-01 05:28 | 2026-12-01 05:50 | 22.6124 | 112 | 144 |
| 48 | J143 | J143 | REV\_FLASH\_PUBLISH |   |   | 1 | 0 | J142 |   | 2026-12-01 05:41 | 2026-12-01 05:44 | 2026-12-01 05:52 | 8.1 | 64 | 144 |
| 49 | J175 | J175 | CUSTOMER\_360 | EC + MP | 111.28 | 16 | 32 | J043, J033-EC, J033-MP | J145, J142 | 2026-12-01 05:50 | 2026-12-01 05:53 | 2026-12-01 06:25 | 31.8777 | 64 | 144 |
| 50 | J152 | J152 | PRICE\_MART\_PUBLISH |   |   | 1 | 0 | J151 |   | 2026-12-01 06:09 | 2026-12-01 06:12 | 2026-12-01 06:18 | 5.997 | 64 | 64 |
| 51 | J176 | J176 | NETWORK\_COST |   |   | 16 | 32 | J149 | J151 | 2026-12-01 06:09 | 2026-12-01 06:12 | 2026-12-01 06:30 | 17.98 | 64 | 64 |
| 52 | J172 | J172 | LABOR\_PRODUCTIVITY | EC + MP | 111.28 | 16 | 32 | J061, J033-EC, J033-MP | J175 | 2026-12-01 06:25 | 2026-12-01 06:27 | 2026-12-01 06:50 | 22.7127 | 64 | 64 |

… (3 more rows and more columns in the original file)

**Sheet: Run 14 Dec**

| Run sheet, business date Monday 14 December 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Heaviest Mountain and Pacific volume. Decides the linehaul balance and the scorecards. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Business date |   |   | 2026-12-14 |   |   |   |   |   |   |   |   |   |   |   |   |
| Eastern and Central scans, M |   |   | 82.368 | Billing, M |   |   | 11.232 | Labor, M | 1.404 |   | Most servers in use, 22:00 to 06:00 |   |   |   | 144 |
| Mountain and Pacific scans, M |   |   | 42.848 | Legs, M |   |   | 2.184 | Claims, M | 0.3432 |   | Servers in use at 06:00 |   |   |   | 64 |
| Manifests, M |   |   | 11.024 | Telematics, M |   |   | 54.08 | Ledger, M | 0 |   | Most servers in use after 06:00 |   |   |   | 64 |
| Waits for data: the job must not start until these have succeeded. Waits for turn: added by this plan so that servers are free; the job starts when these have ended, whatever their result. Shaded rows are deliveries to customers. EC = Eastern and Central, MP = Mountain and Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Run | Job | Name | Volume driver | Volume, M | DOP | Parallel servers | Waits for data | Waits for turn | Ready | Start | Finish | Minutes | Batch servers in use at start | Limit |
| 1 | J010 | J010 | REF\_DIM\_LOAD |   |   | 8 | 16 | REF feed |   | 2026-12-14 22:00 | 2026-12-14 22:02 | 2026-12-14 22:14 | 12.021 | 16 | 144 |
| 2 | J180 | J180 | PARTITION\_PURGE |   |   | 8 | 16 | J010 |   | 2026-12-14 22:14 | 2026-12-14 22:16 | 2026-12-14 22:54 | 37.99 | 48 | 144 |
| 3 | J181 | J181 | HCC\_COMPRESS |   |   | 16 | 32 | J010 |   | 2026-12-14 22:14 | 2026-12-14 22:16 | 2026-12-14 23:11 | 54.976 | 48 | 144 |
| 4 | J020 | J020 | STG\_MANIFEST | MANI | 11.024 | 8 | 8 | MANI feed |   | 2026-12-14 22:45 | 2026-12-14 22:47 | 2026-12-14 22:56 | 8.7431 | 56 | 144 |
| 5 | J021 | J021 | LOAD\_PACKAGE | MANI | 11.024 | 16 | 32 | J010, J020 |   | 2026-12-14 22:56 | 2026-12-14 22:58 | 2026-12-14 23:35 | 37.1907 | 64 | 144 |
| 6 | J022 | J022 | STATS\_PACKAGE | MANI | 11.024 | 8 | 16 | J021 |   | 2026-12-14 23:35 | 2026-12-14 23:38 | 2026-12-14 23:42 | 4.2317 | 16 | 144 |
| 7 | J030-EC | J030 | STG\_SCAN | EC | 82.368 | 16 | 16 | SCAN\_EC feed |   | 2026-12-14 23:45 | 2026-12-14 23:47 | 2026-12-15 00:10 | 23.1875 | 16 | 144 |
| 8 | J031-EC | J031 | CONFORM\_SCAN | EC | 82.368 | 16 | 32 | J030-EC, J022 |   | 2026-12-15 00:10 | 2026-12-15 00:12 | 2026-12-15 01:24 | 71.3311 | 32 | 144 |
| 9 | J070 | J070 | LOAD\_CLAIM | CLAIM | 0.3432 | 8 | 16 | CLAIM feed, J010 |   | 2026-12-15 00:15 | 2026-12-15 00:17 | 2026-12-15 00:26 | 9.3063 | 48 | 144 |
| 10 | J040 | J040 | STG\_BILL | BILL | 11.232 | 8 | 8 | BILL feed |   | 2026-12-15 00:30 | 2026-12-15 00:32 | 2026-12-15 00:40 | 7.7279 | 40 | 144 |
| 11 | J041 | J041 | CONFORM\_BILL | BILL | 11.232 | 16 | 32 | J040, J010 |   | 2026-12-15 00:40 | 2026-12-15 00:42 | 2026-12-15 01:25 | 43.3023 | 64 | 144 |
| 12 | J050 | J050 | STG\_LEG | LEG | 2.184 | 4 | 4 | LEG feed |   | 2026-12-15 00:50 | 2026-12-15 00:52 | 2026-12-15 00:56 | 4.3359 | 100 | 144 |
| 13 | J052 | J052 | LOAD\_TELEM | TELEM | 54.08 | 16 | 32 | TELEM feed, J010 |   | 2026-12-15 00:50 | 2026-12-15 00:52 | 2026-12-15 01:38 | 45.915 | 100 | 144 |
| 14 | J051 | J051 | LOAD\_LEG | LEG | 2.184 | 8 | 16 | J050, J010 |   | 2026-12-15 00:56 | 2026-12-15 00:59 | 2026-12-15 01:13 | 14.6907 | 112 | 144 |
| 15 | J060 | J060 | STG\_LABOR | LABOR | 1.404 | 4 | 4 | LABOR feed |   | 2026-12-15 01:00 | 2026-12-15 01:02 | 2026-12-15 01:06 | 3.6832 | 116 | 144 |
| 16 | J061 | J061 | LOAD\_LABOR | LABOR | 1.404 | 8 | 16 | J060, J010 |   | 2026-12-15 01:06 | 2026-12-15 01:08 | 2026-12-15 01:25 | 17.1731 | 128 | 144 |
| 17 | J032-EC | J032 | XCHG\_SCAN | EC | 82.368 | 24 | 48 | J031-EC |   | 2026-12-15 01:24 | 2026-12-15 01:26 | 2026-12-15 02:42 | 76.2182 | 80 | 144 |
| 18 | J042 | J042 | LOAD\_CHARGE | BILL | 11.232 | 16 | 32 | J041 |   | 2026-12-15 01:25 | 2026-12-15 01:28 | 2026-12-15 02:16 | 48.0898 | 112 | 144 |
| 19 | J171 | J171 | SAFETY\_SCORE | TELEM | 54.08 | 16 | 32 | J052 |   | 2026-12-15 01:38 | 2026-12-15 01:40 | 2026-12-15 02:23 | 42.7619 | 112 | 144 |
| 20 | J043 | J043 | STATS\_CHARGE | BILL | 11.232 | 8 | 16 | J042 |   | 2026-12-15 02:16 | 2026-12-15 02:18 | 2026-12-15 02:23 | 5.2654 | 96 | 144 |
| 21 | J174 | J174 | SALES\_TERRITORY | BILL | 11.232 | 16 | 32 | J043 |   | 2026-12-15 02:23 | 2026-12-15 02:26 | 2026-12-15 02:46 | 20.3854 | 80 | 144 |
| 22 | J030-MP | J030 | STG\_SCAN | MP | 42.848 | 16 | 16 | SCAN\_MP feed |   | 2026-12-15 02:30 | 2026-12-15 02:32 | 2026-12-15 02:44 | 12.5554 | 96 | 144 |
| 23 | J033-EC | J033 | STATS\_SCAN | EC | 82.368 | 8 | 16 | J032-EC |   | 2026-12-15 02:42 | 2026-12-15 02:45 | 2026-12-15 02:53 | 7.7813 | 80 | 144 |
| 24 | J100-EC | J100 | MV\_CENTER\_DAILY | EC | 82.368 | 16 | 32 | J032-EC |   | 2026-12-15 02:42 | 2026-12-15 02:45 | 2026-12-15 02:49 | 4.2947 | 80 | 144 |
| 25 | J031-MP | J031 | CONFORM\_SCAN | MP | 42.848 | 16 | 32 | J030-MP, J022 |   | 2026-12-15 02:44 | 2026-12-15 02:47 | 2026-12-15 03:25 | 38.0043 | 80 | 144 |
| 26 | J110-EC | J110 | PRELOAD\_PLAN | EC | 82.368 | 16 | 32 | J033-EC |   | 2026-12-15 02:53 | 2026-12-15 02:55 | 2026-12-15 03:23 | 27.7228 | 64 | 144 |
| 27 | J111-EC | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-EC |   | 2026-12-15 03:23 | 2026-12-15 03:25 | 2026-12-15 03:30 | 5.008 | 0 | 144 |
| 28 | J032-MP | J032 | XCHG\_SCAN | MP | 42.848 | 32 | 64 | J031-MP |   | 2026-12-15 03:25 | 2026-12-15 03:27 | 2026-12-15 04:06 | 38.8492 | 64 | 144 |
| 29 | J033-MP | J033 | STATS\_SCAN | MP | 42.848 | 8 | 16 | J032-MP |   | 2026-12-15 04:06 | 2026-12-15 04:09 | 2026-12-15 04:14 | 5.0026 | 128 | 144 |
| 30 | J100-MP | J100 | MV\_CENTER\_DAILY | EC + MP | 125.216 | 16 | 32 | J032-MP |   | 2026-12-15 04:06 | 2026-12-15 04:09 | 2026-12-15 04:15 | 6.0086 | 128 | 144 |
| 31 | J120 | J120 | MV\_LINEHAUL\_BAL | EC + MP | 125.216 | 16 | 32 | J032-EC, J032-MP |   | 2026-12-15 04:06 | 2026-12-15 04:09 | 2026-12-15 04:20 | 11.0173 | 128 | 144 |
| 32 | J130 | J130 | MV\_CUST\_ONTIME | EC + MP | 125.216 | 24 | 48 | J032-EC, J032-MP |   | 2026-12-15 04:06 | 2026-12-15 04:09 | 2026-12-15 05:00 | 51.8635 | 128 | 144 |
| 33 | J149 | J149 | COST\_ALLOCATION | EC + MP | 125.216 | 16 | 32 | J033-EC, J033-MP, J043, J051, J061 | J100-MP | 2026-12-15 04:15 | 2026-12-15 04:17 | 2026-12-15 04:40 | 23.0862 | 112 | 144 |
| 34 | J121 | J121 | LINEHAUL\_BALANCE | EC + MP | 125.216 | 32 | 64 | J120, J051, J033-EC, J033-MP |   | 2026-12-15 04:20 | 2026-12-15 04:22 | 2026-12-15 04:51 | 29.0056 | 144 | 144 |
| 35 | J150 | J150 | MV\_LANE\_COST\_DAILY | EC + MP | 125.216 | 16 | 32 | J149 |   | 2026-12-15 04:40 | 2026-12-15 04:42 | 2026-12-15 04:51 | 8.513 | 144 | 144 |
| 36 | J110-MP | J110 | PRELOAD\_PLAN | MP | 42.848 | 16 | 32 | J033-MP | J150 | 2026-12-15 04:51 | 2026-12-15 04:53 | 2026-12-15 05:09 | 15.8565 | 80 | 144 |
| 37 | J122 | J122 | LINEHAUL\_EXTRACT | EC + MP | 125.216 | 1 | 0 | J121 |   | 2026-12-15 04:51 | 2026-12-15 04:53 | 2026-12-15 04:58 | 4.5274 | 144 | 144 |
| 38 | J151 | J151 | MV\_PRICE\_CUBE | EC + MP | 125.216 | 32 | 64 | J149 | J121 | 2026-12-15 04:51 | 2026-12-15 04:53 | 2026-12-15 06:04 | 70.6564 | 144 | 144 |
| 39 | J131 | J131 | SCORECARD\_BUILD | EC + MP | 125.216 | 24 | 48 | J130, J043, J033-MP |   | 2026-12-15 05:00 | 2026-12-15 05:03 | 2026-12-15 05:36 | 32.9437 | 144 | 144 |
| 40 | J111-MP | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-MP |   | 2026-12-15 05:09 | 2026-12-15 05:12 | 2026-12-15 05:17 | 5.008 | 144 | 144 |
| 41 | J145 | J145 | REV\_DAILY | BILL | 11.232 | 16 | 32 | J033-EC, J033-MP, J043 | J110-MP | 2026-12-15 05:09 | 2026-12-15 05:12 | 2026-12-15 05:30 | 18.4044 | 144 | 144 |
| 42 | J176 | J176 | NETWORK\_COST |   |   | 16 | 32 | J149 | J145 | 2026-12-15 05:30 | 2026-12-15 05:32 | 2026-12-15 05:50 | 17.98 | 144 | 144 |
| 43 | J132 | J132 | SCORECARD\_DELIVER |   |   | 1 | 0 | J131 |   | 2026-12-15 05:36 | 2026-12-15 05:38 | 2026-12-15 05:50 | 11.979 | 128 | 144 |
| 44 | J170 | J170 | CLAIM\_MART |   |   | 8 | 16 | J070, J033-EC, J033-MP | J131 | 2026-12-15 05:36 | 2026-12-15 05:38 | 2026-12-15 05:52 | 14.013 | 128 | 144 |
| 45 | J173 | J173 | EXEC\_DASHBOARD |   |   | 8 | 16 | J100-MP, J145 | J131 | 2026-12-15 05:36 | 2026-12-15 05:38 | 2026-12-15 05:48 | 10.006 | 128 | 144 |
| 46 | J152 | J152 | PRICE\_MART\_PUBLISH |   |   | 1 | 0 | J151 |   | 2026-12-15 06:04 | 2026-12-15 06:06 | 2026-12-15 06:12 | 5.997 | 64 | 64 |
| 47 | J172 | J172 | LABOR\_PRODUCTIVITY | EC + MP | 125.216 | 16 | 32 | J061, J033-EC, J033-MP | J151, 06:00 | 2026-12-15 06:04 | 2026-12-15 06:06 | 2026-12-15 06:31 | 24.8052 | 64 | 64 |
| 48 | J175 | J175 | CUSTOMER\_360 | EC + MP | 125.216 | 16 | 32 | J043, J033-EC, J033-MP | J151, 06:00 | 2026-12-15 06:04 | 2026-12-15 06:06 | 2026-12-15 06:41 | 34.3595 | 64 | 64 |
| 49 | J190 | J190 | LAKE\_EXPORT |   |   | 8 | 8 | J033-EC, J033-MP | J172, 06:00 | 2026-12-15 06:31 | 2026-12-15 06:34 | 2026-12-15 07:04 | 29.942 | 40 | 64 |

… (more columns in the original file)

**Sheet: Run 15 Dec**

| Run sheet, business date Tuesday 15 December 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Heaviest Eastern and Central volume and heaviest night in all. Decides the Preload Plan. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Business date |   |   | 2026-12-15 |   |   |   |   |   |   |   |   |   |   |   |   |
| Eastern and Central scans, M |   |   | 86.424 | Billing, M |   |   | 11.336 | Labor, M | 1.404 |   | Most servers in use, 22:00 to 06:00 |   |   |   | 144 |
| Mountain and Pacific scans, M |   |   | 39.936 | Legs, M |   |   | 2.184 | Claims, M | 0.3432 |   | Servers in use at 06:00 |   |   |   | 0 |
| Manifests, M |   |   | 10.92 | Telematics, M |   |   | 54.08 | Ledger, M | 0 |   | Most servers in use after 06:00 |   |   |   | 64 |
| Waits for data: the job must not start until these have succeeded. Waits for turn: added by this plan so that servers are free; the job starts when these have ended, whatever their result. Shaded rows are deliveries to customers. EC = Eastern and Central, MP = Mountain and Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Run | Job | Name | Volume driver | Volume, M | DOP | Parallel servers | Waits for data | Waits for turn | Ready | Start | Finish | Minutes | Batch servers in use at start | Limit |
| 1 | J010 | J010 | REF\_DIM\_LOAD |   |   | 8 | 16 | REF feed |   | 2026-12-15 22:00 | 2026-12-15 22:02 | 2026-12-15 22:14 | 12.021 | 16 | 144 |
| 2 | J180 | J180 | PARTITION\_PURGE |   |   | 8 | 16 | J010 |   | 2026-12-15 22:14 | 2026-12-15 22:16 | 2026-12-15 22:54 | 37.99 | 48 | 144 |
| 3 | J181 | J181 | HCC\_COMPRESS |   |   | 16 | 32 | J010 |   | 2026-12-15 22:14 | 2026-12-15 22:16 | 2026-12-15 23:11 | 54.976 | 48 | 144 |
| 4 | J020 | J020 | STG\_MANIFEST | MANI | 10.92 | 8 | 8 | MANI feed |   | 2026-12-15 22:45 | 2026-12-15 22:47 | 2026-12-15 22:56 | 8.6699 | 56 | 144 |
| 5 | J021 | J021 | LOAD\_PACKAGE | MANI | 10.92 | 16 | 32 | J010, J020 |   | 2026-12-15 22:56 | 2026-12-15 22:58 | 2026-12-15 23:35 | 36.8586 | 64 | 144 |
| 6 | J022 | J022 | STATS\_PACKAGE | MANI | 10.92 | 8 | 16 | J021 |   | 2026-12-15 23:35 | 2026-12-15 23:37 | 2026-12-15 23:41 | 4.2106 | 16 | 144 |
| 7 | J030-EC | J030 | STG\_SCAN | EC | 86.424 | 16 | 16 | SCAN\_EC feed |   | 2026-12-15 23:45 | 2026-12-15 23:47 | 2026-12-16 00:11 | 24.2786 | 16 | 144 |
| 8 | J031-EC | J031 | CONFORM\_SCAN | EC | 86.424 | 16 | 32 | J030-EC, J022 |   | 2026-12-16 00:11 | 2026-12-16 00:14 | 2026-12-16 01:28 | 74.7515 | 32 | 144 |
| 9 | J070 | J070 | LOAD\_CLAIM | CLAIM | 0.3432 | 8 | 16 | CLAIM feed, J010 |   | 2026-12-16 00:15 | 2026-12-16 00:17 | 2026-12-16 00:26 | 9.3063 | 48 | 144 |
| 10 | J040 | J040 | STG\_BILL | BILL | 11.336 | 8 | 8 | BILL feed |   | 2026-12-16 00:30 | 2026-12-16 00:32 | 2026-12-16 00:40 | 7.7902 | 40 | 144 |
| 11 | J041 | J041 | CONFORM\_BILL | BILL | 11.336 | 16 | 32 | J040, J010 |   | 2026-12-16 00:40 | 2026-12-16 00:42 | 2026-12-16 01:26 | 43.6751 | 64 | 144 |
| 12 | J050 | J050 | STG\_LEG | LEG | 2.184 | 4 | 4 | LEG feed |   | 2026-12-16 00:50 | 2026-12-16 00:52 | 2026-12-16 00:56 | 4.3359 | 100 | 144 |
| 13 | J052 | J052 | LOAD\_TELEM | TELEM | 54.08 | 16 | 32 | TELEM feed, J010 |   | 2026-12-16 00:50 | 2026-12-16 00:52 | 2026-12-16 01:38 | 45.915 | 100 | 144 |
| 14 | J051 | J051 | LOAD\_LEG | LEG | 2.184 | 8 | 16 | J050, J010 |   | 2026-12-16 00:56 | 2026-12-16 00:59 | 2026-12-16 01:13 | 14.6907 | 112 | 144 |
| 15 | J060 | J060 | STG\_LABOR | LABOR | 1.404 | 4 | 4 | LABOR feed |   | 2026-12-16 01:00 | 2026-12-16 01:02 | 2026-12-16 01:06 | 3.6832 | 116 | 144 |
| 16 | J061 | J061 | LOAD\_LABOR | LABOR | 1.404 | 8 | 16 | J060, J010 |   | 2026-12-16 01:06 | 2026-12-16 01:08 | 2026-12-16 01:25 | 17.1731 | 128 | 144 |
| 17 | J042 | J042 | LOAD\_CHARGE | BILL | 11.336 | 16 | 32 | J041 |   | 2026-12-16 01:26 | 2026-12-16 01:28 | 2026-12-16 02:17 | 48.517 | 96 | 144 |
| 18 | J032-EC | J032 | XCHG\_SCAN | EC | 86.424 | 24 | 48 | J031-EC |   | 2026-12-16 01:28 | 2026-12-16 01:31 | 2026-12-16 02:51 | 79.8781 | 112 | 144 |
| 19 | J171 | J171 | SAFETY\_SCORE | TELEM | 54.08 | 16 | 32 | J052 |   | 2026-12-16 01:38 | 2026-12-16 01:40 | 2026-12-16 02:23 | 42.7619 | 112 | 144 |
| 20 | J043 | J043 | STATS\_CHARGE | BILL | 11.336 | 8 | 16 | J042 |   | 2026-12-16 02:17 | 2026-12-16 02:19 | 2026-12-16 02:24 | 5.2864 | 96 | 144 |
| 21 | J174 | J174 | SALES\_TERRITORY | BILL | 11.336 | 16 | 32 | J043 |   | 2026-12-16 02:24 | 2026-12-16 02:27 | 2026-12-16 02:47 | 20.4998 | 80 | 144 |
| 22 | J030-MP | J030 | STG\_SCAN | MP | 39.936 | 16 | 16 | SCAN\_MP feed |   | 2026-12-16 02:30 | 2026-12-16 02:32 | 2026-12-16 02:44 | 11.772 | 96 | 144 |
| 23 | J031-MP | J031 | CONFORM\_SCAN | MP | 39.936 | 16 | 32 | J030-MP, J022 |   | 2026-12-16 02:44 | 2026-12-16 02:46 | 2026-12-16 03:22 | 35.5486 | 112 | 144 |
| 24 | J033-EC | J033 | STATS\_SCAN | EC | 86.424 | 8 | 16 | J032-EC |   | 2026-12-16 02:51 | 2026-12-16 02:53 | 2026-12-16 03:01 | 8.0665 | 80 | 144 |
| 25 | J100-EC | J100 | MV\_CENTER\_DAILY | EC | 86.424 | 16 | 32 | J032-EC |   | 2026-12-16 02:51 | 2026-12-16 02:53 | 2026-12-16 02:57 | 4.457 | 80 | 144 |
| 26 | J110-EC | J110 | PRELOAD\_PLAN | EC | 86.424 | 16 | 32 | J033-EC |   | 2026-12-16 03:01 | 2026-12-16 03:03 | 2026-12-16 03:32 | 28.9407 | 64 | 144 |
| 27 | J032-MP | J032 | XCHG\_SCAN | MP | 39.936 | 32 | 64 | J031-MP |   | 2026-12-16 03:22 | 2026-12-16 03:24 | 2026-12-16 04:00 | 36.3322 | 96 | 144 |
| 28 | J111-EC | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-EC |   | 2026-12-16 03:32 | 2026-12-16 03:35 | 2026-12-16 03:40 | 5.008 | 64 | 144 |
| 29 | J033-MP | J033 | STATS\_SCAN | MP | 39.936 | 8 | 16 | J032-MP |   | 2026-12-16 04:00 | 2026-12-16 04:03 | 2026-12-16 04:08 | 4.7979 | 128 | 144 |
| 30 | J100-MP | J100 | MV\_CENTER\_DAILY | EC + MP | 126.36 | 16 | 32 | J032-MP |   | 2026-12-16 04:00 | 2026-12-16 04:03 | 2026-12-16 04:09 | 6.0544 | 128 | 144 |
| 31 | J120 | J120 | MV\_LINEHAUL\_BAL | EC + MP | 126.36 | 16 | 32 | J032-EC, J032-MP |   | 2026-12-16 04:00 | 2026-12-16 04:03 | 2026-12-16 04:14 | 11.1088 | 128 | 144 |
| 32 | J130 | J130 | MV\_CUST\_ONTIME | EC + MP | 126.36 | 24 | 48 | J032-EC, J032-MP |   | 2026-12-16 04:00 | 2026-12-16 04:03 | 2026-12-16 04:55 | 51.9375 | 128 | 144 |
| 33 | J149 | J149 | COST\_ALLOCATION | EC + MP | 126.36 | 16 | 32 | J033-EC, J033-MP, J043, J051, J061 | J100-MP | 2026-12-16 04:09 | 2026-12-16 04:11 | 2026-12-16 04:34 | 23.2699 | 112 | 144 |
| 34 | J121 | J121 | LINEHAUL\_BALANCE | EC + MP | 126.36 | 32 | 64 | J120, J051, J033-EC, J033-MP |   | 2026-12-16 04:14 | 2026-12-16 04:16 | 2026-12-16 04:45 | 29.2306 | 144 | 144 |
| 35 | J150 | J150 | MV\_LANE\_COST\_DAILY | EC + MP | 126.36 | 16 | 32 | J149 |   | 2026-12-16 04:34 | 2026-12-16 04:37 | 2026-12-16 04:45 | 8.5816 | 144 | 144 |
| 36 | J110-MP | J110 | PRELOAD\_PLAN | MP | 39.936 | 16 | 32 | J033-MP | J150 | 2026-12-16 04:45 | 2026-12-16 04:48 | 2026-12-16 05:03 | 14.9822 | 80 | 144 |
| 37 | J122 | J122 | LINEHAUL\_EXTRACT | EC + MP | 126.36 | 1 | 0 | J121 |   | 2026-12-16 04:45 | 2026-12-16 04:48 | 2026-12-16 04:52 | 4.5505 | 144 | 144 |
| 38 | J151 | J151 | MV\_PRICE\_CUBE | EC + MP | 126.36 | 32 | 64 | J149 | J121 | 2026-12-16 04:45 | 2026-12-16 04:48 | 2026-12-16 05:59 | 70.7355 | 144 | 144 |
| 39 | J131 | J131 | SCORECARD\_BUILD | EC + MP | 126.36 | 24 | 48 | J130, J043, J033-MP |   | 2026-12-16 04:55 | 2026-12-16 04:57 | 2026-12-16 05:30 | 33.1713 | 144 | 144 |
| 40 | J111-MP | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-MP |   | 2026-12-16 05:03 | 2026-12-16 05:05 | 2026-12-16 05:10 | 5.008 | 144 | 144 |
| 41 | J145 | J145 | REV\_DAILY | BILL | 11.336 | 16 | 32 | J033-EC, J033-MP, J043 | J110-MP | 2026-12-16 05:03 | 2026-12-16 05:05 | 2026-12-16 05:24 | 18.5282 | 144 | 144 |
| 42 | J176 | J176 | NETWORK\_COST |   |   | 16 | 32 | J149 | J145 | 2026-12-16 05:24 | 2026-12-16 05:26 | 2026-12-16 05:44 | 17.98 | 144 | 144 |
| 43 | J132 | J132 | SCORECARD\_DELIVER |   |   | 1 | 0 | J131 |   | 2026-12-16 05:30 | 2026-12-16 05:33 | 2026-12-16 05:45 | 11.979 | 128 | 144 |
| 44 | J170 | J170 | CLAIM\_MART |   |   | 8 | 16 | J070, J033-EC, J033-MP | J131 | 2026-12-16 05:30 | 2026-12-16 05:33 | 2026-12-16 05:47 | 14.013 | 128 | 144 |
| 45 | J173 | J173 | EXEC\_DASHBOARD |   |   | 8 | 16 | J100-MP, J145 | J131 | 2026-12-16 05:30 | 2026-12-16 05:33 | 2026-12-16 05:43 | 10.006 | 128 | 144 |
| 46 | J152 | J152 | PRICE\_MART\_PUBLISH |   |   | 1 | 0 | J151 |   | 2026-12-16 05:59 | 2026-12-16 06:01 | 2026-12-16 06:07 | 5.997 | 0 | 64 |
| 47 | J172 | J172 | LABOR\_PRODUCTIVITY | EC + MP | 126.36 | 16 | 32 | J061, J033-EC, J033-MP | J151, 06:00 | 2026-12-16 06:00 | 2026-12-16 06:02 | 2026-12-16 06:27 | 24.977 | 64 | 64 |
| 48 | J175 | J175 | CUSTOMER\_360 | EC + MP | 126.36 | 16 | 32 | J043, J033-EC, J033-MP | J151, 06:00 | 2026-12-16 06:00 | 2026-12-16 06:02 | 2026-12-16 06:36 | 34.5632 | 64 | 64 |
| 49 | J190 | J190 | LAKE\_EXPORT |   |   | 8 | 8 | J033-EC, J033-MP | J172, 06:00 | 2026-12-16 06:27 | 2026-12-16 06:29 | 2026-12-16 06:59 | 29.942 | 40 | 64 |

… (more columns in the original file)

**Sheet: Run 31 Dec**

| Run sheet, business date Thursday 31 December 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month-end and year-end, with the largest ledger file. Lighter scans. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Business date |   |   | 2026-12-31 |   |   |   |   |   |   |   |   |   |   |   |   |
| Eastern and Central scans, M |   |   | 39.104 | Billing, M |   |   | 13.104 | Labor, M | 0.7904 |   | Most servers in use, 22:00 to 06:00 |   |   |   | 144 |
| Mountain and Pacific scans, M |   |   | 18.928 | Legs, M |   |   | 1.2896 | Claims, M | 0.1768 |   | Servers in use at 06:00 |   |   |   | 56 |
| Manifests, M |   |   | 5.0648 | Telematics, M |   |   | 31.2 | Ledger, M | 6.136 |   | Most servers in use after 06:00 |   |   |   | 56 |
| Waits for data: the job must not start until these have succeeded. Waits for turn: added by this plan so that servers are free; the job starts when these have ended, whatever their result. Shaded rows are deliveries to customers. EC = Eastern and Central, MP = Mountain and Pacific. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Run | Job | Name | Volume driver | Volume, M | DOP | Parallel servers | Waits for data | Waits for turn | Ready | Start | Finish | Minutes | Batch servers in use at start | Limit |
| 1 | J010 | J010 | REF\_DIM\_LOAD |   |   | 8 | 16 | REF feed |   | 2026-12-31 22:00 | 2026-12-31 22:02 | 2026-12-31 22:14 | 12.021 | 16 | 144 |
| 2 | J180 | J180 | PARTITION\_PURGE |   |   | 8 | 16 | J010 |   | 2026-12-31 22:14 | 2026-12-31 22:16 | 2026-12-31 22:54 | 37.99 | 48 | 144 |
| 3 | J181 | J181 | HCC\_COMPRESS |   |   | 16 | 32 | J010 |   | 2026-12-31 22:14 | 2026-12-31 22:16 | 2026-12-31 23:11 | 54.976 | 48 | 144 |
| 4 | J020 | J020 | STG\_MANIFEST | MANI | 5.0648 | 8 | 8 | MANI feed |   | 2026-12-31 22:45 | 2026-12-31 22:47 | 2026-12-31 22:51 | 4.552 | 56 | 144 |
| 5 | J021 | J021 | LOAD\_PACKAGE | MANI | 5.0648 | 16 | 32 | J010, J020 |   | 2026-12-31 22:51 | 2026-12-31 22:54 | 2026-12-31 23:12 | 18.1656 | 80 | 144 |
| 6 | J022 | J022 | STATS\_PACKAGE | MANI | 5.0648 | 8 | 16 | J021 |   | 2026-12-31 23:12 | 2026-12-31 23:14 | 2026-12-31 23:17 | 3.021 | 16 | 144 |
| 7 | J030-EC | J030 | STG\_SCAN | EC | 39.104 | 16 | 16 | SCAN\_EC feed |   | 2026-12-31 23:45 | 2026-12-31 23:47 | 2026-12-31 23:58 | 11.5481 | 16 | 144 |
| 8 | J031-EC | J031 | CONFORM\_SCAN | EC | 39.104 | 16 | 32 | J030-EC, J022 |   | 2026-12-31 23:58 | 2027-01-01 00:01 | 2027-01-01 00:36 | 34.847 | 32 | 144 |
| 9 | J070 | J070 | LOAD\_CLAIM | CLAIM | 0.1768 | 8 | 16 | CLAIM feed, J010 |   | 2027-01-01 00:15 | 2027-01-01 00:17 | 2027-01-01 00:25 | 7.7522 | 48 | 144 |
| 10 | J032-EC | J032 | XCHG\_SCAN | EC | 39.104 | 24 | 48 | J031-EC |   | 2027-01-01 00:36 | 2027-01-01 00:38 | 2027-01-01 01:15 | 37.1792 | 48 | 144 |
| 11 | J050 | J050 | STG\_LEG | LEG | 1.2896 | 4 | 4 | LEG feed |   | 2027-01-01 00:50 | 2027-01-01 00:52 | 2027-01-01 00:56 | 3.7806 | 84 | 144 |
| 12 | J052 | J052 | LOAD\_TELEM | TELEM | 31.2 | 16 | 32 | TELEM feed, J010 |   | 2027-01-01 00:50 | 2027-01-01 00:52 | 2027-01-01 01:20 | 27.8352 | 84 | 144 |
| 13 | J051 | J051 | LOAD\_LEG | LEG | 1.2896 | 8 | 16 | J050, J010 |   | 2027-01-01 00:56 | 2027-01-01 00:58 | 2027-01-01 01:09 | 11.1481 | 96 | 144 |
| 14 | J060 | J060 | STG\_LABOR | LABOR | 0.7904 | 4 | 4 | LABOR feed |   | 2027-01-01 01:00 | 2027-01-01 01:02 | 2027-01-01 01:05 | 3.3903 | 100 | 144 |
| 15 | J061 | J061 | LOAD\_LABOR | LABOR | 0.7904 | 8 | 16 | J060, J010 |   | 2027-01-01 01:05 | 2027-01-01 01:08 | 2027-01-01 01:20 | 12.325 | 112 | 144 |
| 16 | J033-EC | J033 | STATS\_SCAN | EC | 39.104 | 8 | 16 | J032-EC |   | 2027-01-01 01:15 | 2027-01-01 01:18 | 2027-01-01 01:22 | 4.7394 | 96 | 144 |
| 17 | J100-EC | J100 | MV\_CENTER\_DAILY | EC | 39.104 | 16 | 32 | J032-EC |   | 2027-01-01 01:15 | 2027-01-01 01:18 | 2027-01-01 01:20 | 2.5642 | 96 | 144 |
| 18 | J171 | J171 | SAFETY\_SCORE | TELEM | 31.2 | 16 | 32 | J052 |   | 2027-01-01 01:20 | 2027-01-01 01:22 | 2027-01-01 01:49 | 26.828 | 48 | 144 |
| 19 | J110-EC | J110 | PRELOAD\_PLAN | EC | 39.104 | 16 | 32 | J033-EC |   | 2027-01-01 01:22 | 2027-01-01 01:25 | 2027-01-01 01:40 | 14.7324 | 64 | 144 |
| 20 | J040 | J040 | STG\_BILL | BILL | 13.104 | 8 | 8 | BILL feed |   | 2027-01-01 01:25 | 2027-01-01 01:27 | 2027-01-01 01:36 | 8.8493 | 72 | 144 |
| 21 | J041 | J041 | CONFORM\_BILL | BILL | 13.104 | 16 | 32 | J040, J010 |   | 2027-01-01 01:36 | 2027-01-01 01:38 | 2027-01-01 02:28 | 50.0137 | 96 | 144 |
| 22 | J111-EC | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-EC |   | 2027-01-01 01:40 | 2027-01-01 01:42 | 2027-01-01 01:47 | 5.008 | 64 | 144 |
| 23 | J042 | J042 | LOAD\_CHARGE | BILL | 13.104 | 16 | 32 | J041 |   | 2027-01-01 02:28 | 2027-01-01 02:31 | 2027-01-01 03:26 | 55.7781 | 32 | 144 |
| 24 | J030-MP | J030 | STG\_SCAN | MP | 18.928 | 16 | 16 | SCAN\_MP feed |   | 2027-01-01 02:30 | 2027-01-01 02:32 | 2027-01-01 02:38 | 6.1202 | 48 | 144 |
| 25 | J031-MP | J031 | CONFORM\_SCAN | MP | 18.928 | 16 | 32 | J030-MP, J022 |   | 2027-01-01 02:38 | 2027-01-01 02:40 | 2027-01-01 02:58 | 17.8328 | 64 | 144 |
| 26 | J080 | J080 | STG\_GL | GL | 6.136 | 8 | 8 | GL feed |   | 2027-01-01 02:50 | 2027-01-01 02:52 | 2027-01-01 03:01 | 9.3696 | 72 | 144 |
| 27 | J032-MP | J032 | XCHG\_SCAN | MP | 18.928 | 32 | 64 | J031-MP |   | 2027-01-01 02:58 | 2027-01-01 03:01 | 2027-01-01 03:19 | 18.1743 | 104 | 144 |
| 28 | J033-MP | J033 | STATS\_SCAN | MP | 18.928 | 8 | 16 | J032-MP |   | 2027-01-01 03:19 | 2027-01-01 03:21 | 2027-01-01 03:25 | 3.3208 | 144 | 144 |
| 29 | J100-MP | J100 | MV\_CENTER\_DAILY | EC + MP | 58.032 | 16 | 32 | J032-MP |   | 2027-01-01 03:19 | 2027-01-01 03:21 | 2027-01-01 03:25 | 3.3213 | 144 | 144 |
| 30 | J120 | J120 | MV\_LINEHAUL\_BAL | EC + MP | 58.032 | 16 | 32 | J032-EC, J032-MP |   | 2027-01-01 03:19 | 2027-01-01 03:21 | 2027-01-01 03:27 | 5.6426 | 144 | 144 |
| 31 | J130 | J130 | MV\_CUST\_ONTIME | EC + MP | 58.032 | 16 | 32 | J032-EC, J032-MP |   | 2027-01-01 03:19 | 2027-01-01 03:21 | 2027-01-01 04:12 | 51.1151 | 144 | 144 |
| 32 | J043 | J043 | STATS\_CHARGE | BILL | 13.104 | 8 | 16 | J042 |   | 2027-01-01 03:26 | 2027-01-01 03:29 | 2027-01-01 03:34 | 5.6431 | 48 | 144 |
| 33 | J121 | J121 | LINEHAUL\_BALANCE | EC + MP | 58.032 | 16 | 32 | J120, J051, J033-EC, J033-MP |   | 2027-01-01 03:27 | 2027-01-01 03:29 | 2027-01-01 03:47 | 17.8209 | 80 | 144 |
| 34 | J140 | J140 | REV\_RECOGNITION | BILL | 13.104 | 16 | 32 | J033-EC, J033-MP, J043, J080 | J100-MP | 2027-01-01 03:34 | 2027-01-01 03:37 | 2027-01-01 04:08 | 31.3323 | 128 | 144 |
| 35 | J160 | J160 | MV\_REV\_WEEKLY |   |   | 16 | 32 | J043 |   | 2027-01-01 03:34 | 2027-01-01 03:37 | 2027-01-01 04:03 | 26.02 | 128 | 144 |
| 36 | J110-MP | J110 | PRELOAD\_PLAN | MP | 18.928 | 8 | 16 | J033-MP | J121 | 2027-01-01 03:47 | 2027-01-01 03:49 | 2027-01-01 04:05 | 15.7873 | 112 | 144 |
| 37 | J122 | J122 | LINEHAUL\_EXTRACT | EC + MP | 58.032 | 1 | 0 | J121 |   | 2027-01-01 03:47 | 2027-01-01 03:49 | 2027-01-01 03:53 | 3.1702 | 112 | 144 |
| 38 | J149 | J149 | COST\_ALLOCATION | EC + MP | 58.032 | 16 | 32 | J033-EC, J033-MP, J043, J051, J061 | J160 | 2027-01-01 04:03 | 2027-01-01 04:05 | 2027-01-01 04:17 | 12.2951 | 112 | 144 |
| 39 | J111-MP | J111 | PRELOAD\_PUBLISH |   |   | 1 | 0 | J110-MP |   | 2027-01-01 04:05 | 2027-01-01 04:08 | 2027-01-01 04:13 | 5.008 | 112 | 144 |
| 40 | J170 | J170 | CLAIM\_MART |   |   | 8 | 16 | J070, J033-EC, J033-MP | J110-MP | 2027-01-01 04:05 | 2027-01-01 04:08 | 2027-01-01 04:22 | 14.013 | 112 | 144 |
| 41 | J141 | J141 | CLAIM\_ACCRUAL |   |   | 16 | 32 | J140, J070 |   | 2027-01-01 04:08 | 2027-01-01 04:11 | 2027-01-01 04:25 | 14.1 | 112 | 144 |
| 42 | J131 | J131 | SCORECARD\_BUILD | EC + MP | 58.032 | 24 | 48 | J130, J043, J033-MP |   | 2027-01-01 04:12 | 2027-01-01 04:15 | 2027-01-01 04:34 | 19.5775 | 128 | 144 |
| 43 | J150 | J150 | MV\_LANE\_COST\_DAILY | EC + MP | 58.032 | 16 | 32 | J149 |   | 2027-01-01 04:17 | 2027-01-01 04:20 | 2027-01-01 04:24 | 4.4819 | 128 | 144 |
| 44 | J151 | J151 | MV\_PRICE\_CUBE | EC + MP | 58.032 | 16 | 32 | J149 | J150 | 2027-01-01 04:24 | 2027-01-01 04:27 | 2027-01-01 05:39 | 72.4928 | 80 | 144 |
| 45 | J142 | J142 | REV\_FLASH | BILL | 13.104 | 24 | 48 | J141, J160 |   | 2027-01-01 04:25 | 2027-01-01 04:27 | 2027-01-01 05:06 | 39.2421 | 128 | 144 |
| 46 | J132 | J132 | SCORECARD\_DELIVER |   |   | 1 | 0 | J131 |   | 2027-01-01 04:34 | 2027-01-01 04:37 | 2027-01-01 04:49 | 11.979 | 112 | 144 |
| 47 | J145 | J145 | REV\_DAILY | BILL | 13.104 | 16 | 32 | J033-EC, J033-MP, J043 | J131 | 2027-01-01 04:34 | 2027-01-01 04:37 | 2027-01-01 04:57 | 20.6322 | 112 | 144 |
| 48 | J143 | J143 | REV\_FLASH\_PUBLISH |   |   | 1 | 0 | J142 |   | 2027-01-01 05:06 | 2027-01-01 05:09 | 2027-01-01 05:17 | 8.1 | 64 | 144 |
| 49 | J175 | J175 | CUSTOMER\_360 | EC + MP | 58.032 | 16 | 32 | J043, J033-EC, J033-MP | J145, J142 | 2027-01-01 05:06 | 2027-01-01 05:09 | 2027-01-01 05:31 | 22.3953 | 64 | 144 |
| 50 | J172 | J172 | LABOR\_PRODUCTIVITY | EC + MP | 58.032 | 16 | 32 | J061, J033-EC, J033-MP | J175 | 2027-01-01 05:31 | 2027-01-01 05:33 | 2027-01-01 05:48 | 14.7175 | 64 | 144 |
| 51 | J152 | J152 | PRICE\_MART\_PUBLISH |   |   | 1 | 0 | J151 |   | 2027-01-01 05:39 | 2027-01-01 05:42 | 2027-01-01 05:48 | 5.997 | 64 | 144 |
| 52 | J176 | J176 | NETWORK\_COST |   |   | 16 | 32 | J149 | J151 | 2027-01-01 05:39 | 2027-01-01 05:42 | 2027-01-01 06:00 | 17.98 | 64 | 144 |

… (3 more rows and more columns in the original file)

**Sheet: Batch load**

| Parallel servers used by batch, against the limit |   |   |   |   |   |
|---|---|---|---|---|---|
| The limit is 144 from 22:00 to 06:00 and 64 from 06:00 to 22:00, all batch work taken together. |   |   |   |   |   |
| Most servers in use |   |   |   |   |   |
| Night | 22:00 to 06:00 | Limit | At 06:00 | After 06:00 | Limit |
| Mon 30 Nov | 144 | 144 | 64 | 64 | 64 |
| Mon 14 Dec | 144 | 144 | 64 | 64 | 64 |
| Tue 15 Dec | 144 | 144 | 0 | 64 | 64 |
| Thu 31 Dec | 144 | 144 | 56 | 56 | 64 |
| Other 38 nights | 144 | 144 |   | 64 | 64 |
| Peaks are taken at every job start, so nothing between the five-minute points below is missed. All jobs in the plan get every server they ask for. The plan fills the limit but does not pass it, so any extra batch job run on these nights will slow the plan. |   |   |   |   |   |
| Time | Mon 30 Nov | Mon 14 Dec | Tue 15 Dec | Thu 31 Dec | Limit |
| 22:00 | 0 | 0 | 0 | 0 | 144 |
| 22:05 | 16 | 16 | 16 | 16 | 144 |
| 22:10 | 16 | 16 | 16 | 16 | 144 |
| 22:15 | 0 | 0 | 0 | 0 | 144 |
| 22:20 | 48 | 48 | 48 | 48 | 144 |
| 22:25 | 48 | 48 | 48 | 48 | 144 |
| 22:30 | 48 | 48 | 48 | 48 | 144 |
| 22:35 | 48 | 48 | 48 | 48 | 144 |
| 22:40 | 48 | 48 | 48 | 48 | 144 |
| 22:45 | 48 | 48 | 48 | 48 | 144 |
| 22:50 | 56 | 56 | 56 | 56 | 144 |
| 22:55 | 40 | 40 | 40 | 64 | 144 |
| 23:00 | 64 | 64 | 64 | 64 | 144 |
| 23:05 | 64 | 64 | 64 | 64 | 144 |
| 23:10 | 64 | 64 | 64 | 64 | 144 |
| 23:15 | 32 | 32 | 32 | 16 | 144 |
| 23:20 | 32 | 32 | 32 | 0 | 144 |
| 23:25 | 32 | 32 | 32 | 0 | 144 |
| 23:30 | 32 | 32 | 32 | 0 | 144 |
| 23:35 | 16 | 32 | 32 | 0 | 144 |
| 23:40 | 0 | 16 | 16 | 0 | 144 |
| 23:45 | 0 | 0 | 0 | 0 | 144 |
| 23:50 | 16 | 16 | 16 | 16 | 144 |
| 23:55 | 16 | 16 | 16 | 16 | 144 |
| 00:00 | 16 | 16 | 16 | 0 | 144 |
| 00:05 | 16 | 16 | 16 | 32 | 144 |
| 00:10 | 0 | 16 | 16 | 32 | 144 |
| 00:15 | 32 | 32 | 32 | 32 | 144 |
| 00:20 | 48 | 48 | 48 | 48 | 144 |
| 00:25 | 48 | 48 | 48 | 48 | 144 |
| 00:30 | 32 | 32 | 32 | 32 | 144 |
| 00:35 | 32 | 40 | 40 | 32 | 144 |
| 00:40 | 32 | 40 | 40 | 48 | 144 |
| 00:45 | 32 | 64 | 64 | 48 | 144 |
| 00:50 | 32 | 64 | 64 | 48 | 144 |
| 00:55 | 68 | 100 | 100 | 84 | 144 |
| 01:00 | 80 | 112 | 112 | 96 | 144 |
| 01:05 | 84 | 116 | 116 | 100 | 144 |
| 01:10 | 96 | 128 | 128 | 96 | 144 |
| 01:15 | 48 | 112 | 112 | 96 | 144 |
| 01:20 | 96 | 112 | 112 | 96 | 144 |
| 01:25 | 80 | 80 | 112 | 32 | 144 |
| 01:30 | 88 | 112 | 64 | 72 | 144 |
| 01:35 | 56 | 112 | 112 | 72 | 144 |
| 01:40 | 112 | 80 | 80 | 96 | 144 |
| 01:45 | 112 | 112 | 112 | 64 | 144 |
| 01:50 | 112 | 112 | 112 | 32 | 144 |
| 01:55 | 112 | 112 | 112 | 32 | 144 |
| 02:00 | 112 | 112 | 112 | 32 | 144 |

… (72 more rows in the original file)

(4 charts on this sheet)

**Sheet: Indexes and views**

| Decision on every index and materialized view in the register |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Indexes |   |   |   |   |   |   |   |   |   |
| Index | Table | Columns | Size, GB | Uses since 1 Sep | Build, min per 10M rows at DOP 16 | Minutes on EC load, 15 Dec | Minutes on MP load, 14 Dec | Decision | Reason |
| UX\_SCAN\_NK | FACT\_SCAN | scan\_date, region\_grp, tracking\_no, scan\_seq | 4120 | 0 | 2.5 | 20.099 | 9.5451 | KEEP | It enforces the unique constraint UK\_FACT\_SCAN, so it is the only guard against a scan file being loaded twice and every count doubling. The register shows no use because it counts queries, not constraint checks. Oracle will not drop it while the constraint is enabled (ORA-02429). |
| IX\_SCAN\_TRACK | FACT\_SCAN | tracking\_no | 3385 | 1412886 | 2.1 | 16.8832 | 8.0179 | KEEP | Package tracing, 1.4 million uses. Over 600 seconds without it. |
| IX\_SCAN\_CENTER\_TS | FACT\_SCAN | center\_id, scan\_ts | 3240 | 96310 | 2 | 16.0792 | 7.6361 | KEEP | Control Tower drill-down, 210 seconds without it. It begins with center\_id, so it also serves the queries that use IX\_SCAN\_CENTER today. |
| IX\_SCAN\_CENTER | FACT\_SCAN | center\_id | 2910 | 41212 | 2.6 | 20.903 | 9.9269 | DROP | Duplicates the first column of IX\_SCAN\_CENTER\_TS. Busy (41,212 uses), but the drill-down measured 3 seconds without it, the same as now and inside the ten-second target. Northlake did not list it. |
| IX\_SCAN\_ROUTE | FACT\_SCAN | route\_id, scan\_date | 3015 | 8940 | 1.8 | 14.4713 | 6.8725 | KEEP | Driver settlement, daily 09:00 to 16:00. 240 seconds without it. |
| IX\_SCAN\_EXCPT | FACT\_SCAN | exception\_code, scan\_date | 1180 | 2 | 1.3 | 10.4515 | 4.9635 | KEEP | Two uses since 1 September, and both were the month-end claim accrual (J141). When this index was unusable on 31 August (INC0048817), J141 ran 197 minutes instead of 14 and the flash came out at 11:38. The flash cannot meet 06:00 without it. |
| IX\_SCAN\_DRIVER | FACT\_SCAN | driver\_id, scan\_ts, device\_id | 4460 | 0 | 2.9 | 23.3148 | 11.0723 | DROP | No use in eleven weeks and no job reads it. The most expensive index to build. |
| IX\_SCAN\_BILLREF | FACT\_SCAN | bill\_ref, scan\_ts | 4205 | 0 | 2.8 | 22.5109 | 10.6905 | DROP | No use in eleven weeks and no job reads it. |
| IX\_SCAN\_ZONE | FACT\_SCAN | zone\_code, service\_code, weight\_break | 3990 | 11 | 2.7 | 21.7069 | 10.3087 | DROP | Used 11 times in eleven weeks, all by Pricing. Those queries take about 9 seconds with it and 48 seconds without. Keeping it would put the linehaul file at 05:08 and the scorecards just past 06:00 on 14 December, and the Eastern and Central Preload Plan at 04:02 on 15 December, in the cautious case. |
| PK\_FACT\_CHARGE | FACT\_CHARGE | charge\_id | 910 | 28114 | 15 |   |   | KEEP | Primary key of FACT\_CHARGE. Revenue reports, 190 seconds without it. See HC-06. |
| IX\_CHARGE\_CUST | FACT\_CHARGE | customer\_id, bill\_date | 640 | 17720 | 4.4 |   |   | KEEP | In daily use by Pricing. 120 seconds without it. The billing load does not decide any committed time except on month-end nights, where it still fits. |
| IX\_CHARGE\_ACCT | FACT\_CHARGE | gl\_account, bill\_date | 655 | 12308 | 4.1 |   |   | KEEP | Finance revenue reports, 135 seconds without it. |
| PK\_FACT\_PACKAGE | FACT\_PACKAGE | tracking\_no | 1330 | 2260431 |   |   |   | KEEP | Primary key. The tracking stream finds every package through it, 2.3 million uses. |
| IX\_PKG\_CUST | FACT\_PACKAGE | customer\_id, ship\_date | 720 | 50622 |   |   |   | KEEP | Sales portal, 95 seconds without it. |
| FACT\_SCAN total, now |   |   | 30505 |   | 20.7 | 166.42 | 79.0334 |   |   |
| FACT\_SCAN total, kept |   |   | 14940 |   | 9.7 | 77.9841 | 37.035 |   | Setting a FACT\_SCAN decision to KEEP or DROP moves every run sheet, because J032 builds whatever indexes exist. |
| Materialized views |   |   |   |   |   |   |   |   |   |
| Materialized view | Base table | Read by | Size, GB | Refreshed by | Full refresh now, minutes | Planned refresh, minutes, 14 Dec | Run | Decision | Reason |
| MV\_CENTER\_DAILY | FACT\_SCAN | Control Tower dashboard; J173 | 88 | J100 | 30.6 | 6 | Twice a night | KEEP | Change to refresh of the changed day only, run after each half of the scan load. The view carries scan\_date, its partition key, so this is possible. It is also the cure for the slow dashboard: all 177 slow readings in the sample fell between the scan exchange and the end of this refresh. |
| MV\_LINEHAUL\_BAL | FACT\_SCAN | J121 linehaul balance | 142 | J120 | 44.2 | 11 | Every night | KEEP | Change to refresh of the changed day only. It carries scan\_date. Without this the linehaul file misses 05:00 on 20 of the 42 nights. |
| MV\_CUST\_ONTIME | FACT\_SCAN | J131 scorecards; scorecard viewer | 61 | J130 | 46.8 | 51.9 | Every night | KEEP | Full refresh stays. It is kept by month, carries no scan\_date, and counts distinct packages. A package scanned on two days cannot be added up from daily pieces. The register gives a partition-refresh figure, but that is arithmetic only and the method does not apply here. |
| MV\_LANE\_COST\_DAILY | FACT\_COST\_ALLOC | Rate quote load (SVC\_RATEQUOTE) | 97 | J150 | 36.1 | 8.5 | Every night | KEEP | Change to refresh of the changed day only. It carries cost\_date. The rate quote load reads it at 05:45 every morning. On 20 of the 28 mornings in the sample it read the view before the night's refresh had finished. |
| MV\_PRICE\_CUBE | FACT\_COST\_ALLOC | Pricing; J152 | 410 | J151 | 64.7 | 70.7 | Every night | KEEP | Full refresh stays. It is kept by month and ranks margin within each lane, so one new day can change every rank. This is why Pricing cannot have 05:00. |
| MV\_REV\_WEEKLY | FACT\_CHARGE | J142 revenue flash | 35 | J160 | 26 | 26.02 | Month-end only | KEEP | No person reads it, but the month-end flash does. Run it on 30 November and 31 December only. Full refresh stays: it is kept by fiscal week and carries no bill\_date. |

**Sheet: Requests and Northlake**

| Decision on every open request and every Northlake recommendation |   |   |   |   |
|---|---|---|---|---|
| Open requests |   |   |   |   |
| No. | Request | Decision | Reason | What we offer instead |
| RQ-31 | BX\_PKG\_SERVICE, bitmap index on FACT\_PACKAGE (service\_code) | DECLINE | The tracking stream updates this very column through 12 sessions at about 900 rows a second. One entry of a bitmap index locks thousands of rows, so the sessions would block and deadlock one another and package tracking would stall. The one-minute nightly cost in the register leaves this out. | Pricing has no query on this table longer than a second in the four-week sample. Show us the query and we will look at it after 4 January. |
| RQ-32 | BX\_PKG\_ZONE, bitmap index on FACT\_PACKAGE (zone\_code) | DECLINE | As RQ-31. | Pricing has no query on this table longer than a second in the four-week sample. Show us the query and we will look at it after 4 January. |
| RQ-33 | BX\_PKG\_ACCESSORIAL, bitmap index on FACT\_PACKAGE (accessorial\_code) | DECLINE | As RQ-31. | Pricing has no query on this table longer than a second in the four-week sample. Show us the query and we will look at it after 4 January. |
| RQ-34 | IX\_SCAN\_ACCESSORIAL on FACT\_SCAN (accessorial\_code, scan\_date) | DECLINE | Would add 1.4 minutes per 10M rows to every scan load: about 11 minutes to the Eastern and Central load on 15 December and 5 to the western load on 14 December. Linehaul has 2 minutes to spare. | Reconsider after 4 January. |
| RQ-35 | IX\_SCAN\_WGTBRK on FACT\_SCAN (weight\_break, zone\_code) | DECLINE | As RQ-34, at 1.6 minutes per 10M rows. The two together would put the linehaul file at 05:09 and the scorecards at 06:02 on 14 December. | Reconsider after 4 January. |
| RQ-36 | MV\_LANE\_CUSTOMER, lane by customer with margin rank | DECLINE | The first build takes 5 h 10 min and the window is 4 hours. After that it would need a full 48-minute rebuild every night, because it ranks. | The price mart already holds it. Read MV\_PRICE\_CUBE where customer\_id is not null and service\_code and zone\_code are null, and rank margin within month\_id and lane\_id in the query. Query given below. |
| RQ-36 query:  SELECT month\_id, lane\_id, customer\_id, revenue, cost, margin, RANK() OVER (PARTITION BY month\_id, lane\_id ORDER BY margin DESC) AS margin\_rank FROM edw\_own.mv\_price\_cube WHERE customer\_id IS NOT NULL AND service\_code IS NULL AND zone\_code IS NULL;   Do not use the stored margin\_rank: … |   |   |   |   |
| Northlake recommendations |   |   |   |   |
| No. | Recommendation | Decision | Reason | What the plan does |
| HC-01 | Set FACT\_SCAN, FACT\_CHARGE and their indexes to NOLOGGING | DECLINE | The database runs with force logging on, so the setting would be ignored and nothing saved. To gain from it we should have to turn force logging off, and the loaded data would then be missing in Charlotte until copied again. That breaks the continuity requirement, two weeks before an audited … | Nothing. The script checks that force logging is still on. |
| HC-02 | Raise the DOP to 32 on twelve jobs | ACCEPT IN PART | Our own test shows about 11 percent from DOP 32, not 35 to 45, because storage is already near its limit. Each such job takes 64 servers: two fit at night, and one after 06:00. On twelve jobs it would leave the rest waiting. | DOP 32 on J032 (west) and J121, where linehaul depends on it. J151 already has it. DOP 24 on J032 (east). The other nine stay. |
| HC-03 | Drop UX\_SCAN\_NK, IX\_SCAN\_EXCPT, IX\_SCAN\_DRIVER, IX\_SCAN\_BILLREF, IX\_SCAN\_ZONE | ACCEPT IN PART | Two of the five are needed. UX\_SCAN\_NK enforces uniqueness. IX\_SCAN\_EXCPT serves the month-end claim accrual: both its uses were month-ends. | Drops DRIVER, BILLREF and ZONE, and also IX\_SCAN\_CENTER, which Northlake did not list. Index building falls by 53 percent. |
| HC-04 | Partition refresh on all six materialized views | ACCEPT IN PART | Possible only where the view carries the date its base table is partitioned by. Three do. MV\_CUST\_ONTIME (distinct count by month), MV\_PRICE\_CUBE (rank and cube by month) and MV\_REV\_WEEKLY (by fiscal week) do not. | J100, J120 and J150 change to partition refresh. J130, J151 and J160 stay on full refresh. |
| HC-05 | Bitmap indexes on FACT\_PACKAGE | DECLINE | As RQ-31 to RQ-33. The table is updated around the clock. | Nothing. |
| HC-06 | Rebuild PK\_FACT\_CHARGE as a local index on charge\_id | DECLINE | Not possible. A unique local index must contain the partition key, bill\_date (ORA-14039). A non-unique local index would not enforce the primary key, and lookups by charge would search every partition. Nor would it help: the billing load does not decide any committed time. | Nothing. |
| HC-07 | Retire MV\_REV\_WEEKLY | ACCEPT IN PART | No person reads it, but J142, the revenue flash, does. Retiring it would break the flash on 1 December. | The view stays. J160 runs on the two month-end nights only, which saves 26 job minutes on the other 40. |
| HC-08 | query\_rewrite\_integrity = STALE\_TOLERATED for the database | DECLINE | It would answer every user of every view from out-of-date figures without saying so, Finance included. The Control Tower would see the newest day missing or incomplete. | Shortens the time the view is out of date from 96 minutes to two gaps of under 10. |
| HC-09 | Move PARTITION\_PURGE and HCC\_COMPRESS to the weekend | DECLINE | They run from 22:15 to 23:15, before the scans arrive, and delay nothing. Five nights of compression saved up would need over four and a half hours of a weekend night, when the window before the scans is ninety minutes. The purge also frees the space we cannot buy. | Stay nightly. Operations ends either one if it is still running at 23:40. |
| HC-10 | Add a third server or cloud capacity | DECLINE | No money before April 2027 (Ms. Patterson). The plan does not need it. | Nothing. |

**Sheet: Scheduler settings**

| Scheduler settings for Mr. King, to be entered Sunday 22 November, 08:00 to 12:00 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Everything here is configuration under section 4 of the platform note. No stored code is touched. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Job | Name | Parameter | DOP now | DOP new | Servers | Waits for data (must succeed) | Waits for turn (must have ended) | Not before | Runs on | What changes |
| J010 | J010 | REF\_DIM\_LOAD |   | 8 | 8 | 16 | REF feed |   |   | Every night | No change |
| J180 | J180 | PARTITION\_PURGE |   | 8 | 8 | 16 | J010 |   |   | Every night | No change |
| J181 | J181 | HCC\_COMPRESS |   | 16 | 16 | 32 | J010 |   |   | Every night | No change |
| J020 | J020 | STG\_MANIFEST |   | 8 | 8 | 8 | MANI feed |   |   | Every night | No change |
| J021 | J021 | LOAD\_PACKAGE |   | 16 | 16 | 32 | J010, J020 |   |   | Every night | No change |
| J022 | J022 | STATS\_PACKAGE |   | 8 | 8 | 16 | J021 |   |   | Every night | No change |
| J030-EC | J030 | STG\_SCAN | P\_REGION\_GRP=EC | 16 | 16 | 16 | SCAN\_EC feed |   |   | Every night | Was one run with ALL; now one for each region. |
| J031-EC | J031 | CONFORM\_SCAN | P\_REGION\_GRP=EC | 16 | 16 | 32 | J030-EC, J022 |   |   | Every night | Was one run with ALL; now one for each region. |
| J032-EC | J032 | XCHG\_SCAN | P\_REGION\_GRP=EC | 16 | 24 | 48 | J031-EC |   |   | Every night | Was one run with ALL; now one for each region. DOP 16 to 24. |
| J033-EC | J033 | STATS\_SCAN | P\_REGION\_GRP=EC | 8 | 8 | 16 | J032-EC |   |   | Every night | Was one run with ALL; now one for each region. |
| J100-EC | J100 | MV\_CENTER\_DAILY | P\_METHOD=P | 16 | 16 | 32 | J032-EC |   |   | Every night | Now twice a night. Method C to P. Starts after the exchange, no longer after statistics. |
| J110-EC | J110 | PRELOAD\_PLAN | P\_REGION\_GRP=EC | 16 | 16 | 32 | J033-EC |   |   | Every night | Was one run with ALL; now one for each region. |
| J111-EC | J111 | PRELOAD\_PUBLISH | P\_REGION\_GRP=EC | 1 | 1 | 0 | J110-EC |   |   | Every night | Was one run with ALL; now one for each region. |
| J070 | J070 | LOAD\_CLAIM |   | 8 | 8 | 16 | CLAIM feed, J010 |   |   | Every night | No change |
| J040 | J040 | STG\_BILL |   | 8 | 8 | 8 | BILL feed |   |   | Every night | No change |
| J041 | J041 | CONFORM\_BILL |   | 16 | 16 | 32 | J040, J010 |   |   | Every night | No change |
| J042 | J042 | LOAD\_CHARGE |   | 16 | 16 | 32 | J041 |   |   | Every night | No change |
| J043 | J043 | STATS\_CHARGE |   | 8 | 8 | 16 | J042 |   |   | Every night | No change |
| J050 | J050 | STG\_LEG |   | 4 | 4 | 4 | LEG feed |   |   | Every night | No change |
| J051 | J051 | LOAD\_LEG |   | 8 | 8 | 16 | J050, J010 |   |   | Every night | No change |
| J052 | J052 | LOAD\_TELEM |   | 16 | 16 | 32 | TELEM feed, J010 |   |   | Every night | No change |
| J171 | J171 | SAFETY\_SCORE |   | 16 | 16 | 32 | J052 |   |   | Every night | No change |
| J060 | J060 | STG\_LABOR |   | 4 | 4 | 4 | LABOR feed |   |   | Every night | No change |
| J061 | J061 | LOAD\_LABOR |   | 8 | 8 | 16 | J060, J010 |   |   | Every night | No change |
| J030-MP | J030 | STG\_SCAN | P\_REGION\_GRP=MP | 16 | 16 | 16 | SCAN\_MP feed |   |   | Every night | Was one run with ALL; now one for each region. |
| J031-MP | J031 | CONFORM\_SCAN | P\_REGION\_GRP=MP | 16 | 16 | 32 | J030-MP, J022 |   |   | Every night | Was one run with ALL; now one for each region. |
| J032-MP | J032 | XCHG\_SCAN | P\_REGION\_GRP=MP | 16 | 32 | 64 | J031-MP |   |   | Every night | Was one run with ALL; now one for each region. DOP 16 to 32. |
| J033-MP | J033 | STATS\_SCAN | P\_REGION\_GRP=MP | 8 | 8 | 16 | J032-MP |   |   | Every night | Was one run with ALL; now one for each region. |
| J100-MP | J100 | MV\_CENTER\_DAILY | P\_METHOD=P | 16 | 16 | 32 | J032-MP |   |   | Every night | Now twice a night. Method C to P. Starts after the exchange, no longer after statistics. |
| J120 | J120 | MV\_LINEHAUL\_BAL | P\_METHOD=P | 16 | 16 | 32 | J032-EC, J032-MP |   |   | Every night | Method C to P. Starts after both exchanges, no longer after statistics. |
| J130 | J130 | MV\_CUST\_ONTIME | P\_METHOD=C | 24 | 24 | 48 | J032-EC, J032-MP |   |   | All but month-end | Starts after both exchanges, not after statistics or billing. |
| J121 | J121 | LINEHAUL\_BALANCE |   | 16 | 32 | 64 | J120, J051, J033-EC, J033-MP |   |   | All but month-end | Now waits for statistics itself. DOP 16 to 32. |
| J122 | J122 | LINEHAUL\_EXTRACT |   | 1 | 1 | 0 | J121 |   |   | Every night | No change |
| J131 | J131 | SCORECARD\_BUILD |   | 24 | 24 | 48 | J130, J043, J033-MP |   |   | Every night | Now waits for billing and statistics itself. |
| J132 | J132 | SCORECARD\_DELIVER |   | 1 | 1 | 0 | J131 |   |   | Every night | No change |
| J174 | J174 | SALES\_TERRITORY |   | 16 | 16 | 32 | J043 |   |   | All but month-end | No change |
| J149 | J149 | COST\_ALLOCATION |   | 16 | 16 | 32 | J033-EC, J033-MP, J043, J051, J061 | J100-MP |   | All but month-end | Turn added. |
| J150 | J150 | MV\_LANE\_COST\_DAILY | P\_METHOD=P | 16 | 16 | 32 | J149 |   |   | Every night | Method C to P. |
| J110-MP | J110 | PRELOAD\_PLAN | P\_REGION\_GRP=MP | 16 | 16 | 32 | J033-MP | J150 |   | All but month-end | Was one run with ALL; now one for each region. Turn added. |
| J111-MP | J111 | PRELOAD\_PUBLISH | P\_REGION\_GRP=MP | 1 | 1 | 0 | J110-MP |   |   | Every night | Was one run with ALL; now one for each region. |
| J151 | J151 | MV\_PRICE\_CUBE | P\_METHOD=C | 32 | 32 | 64 | J149 | J121 |   | All but month-end | No longer waits for J150, which it does not read. Turn added. |
| J152 | J152 | PRICE\_MART\_PUBLISH |   | 1 | 1 | 0 | J151 |   |   | Every night | No change |
| J145 | J145 | REV\_DAILY |   | 16 | 16 | 32 | J033-EC, J033-MP, J043 | J110-MP |   | All but month-end | Turn added. |
| J176 | J176 | NETWORK\_COST |   | 16 | 16 | 32 | J149 | J145 |   | All but month-end | Turn added. |
| J170 | J170 | CLAIM\_MART |   | 8 | 8 | 16 | J070, J033-EC, J033-MP | J131 |   | All but month-end | Turn added. |
| J173 | J173 | EXEC\_DASHBOARD |   | 8 | 8 | 16 | J100-MP, J145 | J131 |   | All but month-end | Turn added. Waits for the second J100. |
| J175 | J175 | CUSTOMER\_360 |   | 16 | 16 | 32 | J043, J033-EC, J033-MP | J151 | 06:00 | All but month-end | Turn added. Start time added. |
| J172 | J172 | LABOR\_PRODUCTIVITY |   | 16 | 16 | 32 | J061, J033-EC, J033-MP | J151 | 06:00 | All but month-end | Turn added. Start time added. |
| J190 | J190 | LAKE\_EXPORT |   | 8 | 8 | 8 | J033-EC, J033-MP | J172 | 06:00 | All but month-end | Turn added. Start time added. |
| Month-end nights, business dates 30 November and 31 December. These entries replace the ones above marked "All but month-end". |   |   |   |   |   |   |   |   |   |   |   |
| Run | Job | Name | Parameter | DOP now | DOP new | Servers | Waits for data (must succeed) | Waits for turn (must have ended) | Not before | Runs on | What differs from other nights |
| J130 | J130 | MV\_CUST\_ONTIME | P\_METHOD=C | 24 | 16 | 32 | J032-EC, J032-MP |   |   | Month-end only | DOP 16, not 24, to make room for the flash. |
| J121 | J121 | LINEHAUL\_BALANCE |   | 16 | 16 | 32 | J120, J051, J033-EC, J033-MP |   |   | Month-end only | DOP 16, not 32, to make room for the flash. |
| J080 | J080 | STG\_GL |   | 8 | 8 | 8 | GL feed |   |   | Month-end only | Month-end only. |
| J160 | J160 | MV\_REV\_WEEKLY | P\_METHOD=C | 16 | 16 | 32 | J043 |   |   | Month-end only | Month-end only. Was every night. |
| J140 | J140 | REV\_RECOGNITION |   | 16 | 16 | 32 | J033-EC, J033-MP, J043, J080 | J100-MP |   | Month-end only | Month-end only. Turn added. |

… (the rest is in the original file)
