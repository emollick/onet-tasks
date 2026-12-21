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
