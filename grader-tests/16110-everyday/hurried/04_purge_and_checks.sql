-- =====================================================================
-- 04_purge_and_checks.sql
-- Change    : CHG0048817
-- Purpose   : First purge, move the two kept indexes, statistics, job on, final checks
-- Author    : Ethan Arnold
-- Date      : 2026-08-19
-- Database  : FRTTST (Aug 20), then FRTPRD (Sep 13, 2026, 01:00-07:00)
-- Run order : 01_convert, 02_indexes, 03_packages, 04_purge_and_checks. Backout: 90_backout.
-- =====================================================================
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
WHENEVER OSERROR EXIT FAILURE ROLLBACK
SET SERVEROUTPUT ON SIZE UNLIMITED ECHO ON TIMING ON LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON DEFINE OFF
SPOOL 04_purge_and_checks_CHG0048817.log
ALTER SESSION SET DDL_LOCK_TIMEOUT = 60;

-- NOT REVERSIBLE: removes rows past retention (OPS-114).
-- FRTTST in August: P_202407 only. FRTPRD on September 13: P_202407 and August 2024.
EXEC OPS.PKG_EVENT_MAINT.PURGE_EVENTS

-- Rebuilt after the purge, so the dropped rows' entries go too.
ALTER INDEX OPS.PK_SHIPMENT_EVENT    REBUILD ONLINE TABLESPACE EVT_IDX PARALLEL 8;
ALTER INDEX OPS.PK_SHIPMENT_EVENT    NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 REBUILD ONLINE TABLESPACE EVT_IDX PARALLEL 8;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_PRO_FX    COALESCE CLEANUP;
ALTER INDEX OPS.SHIPMENT_EVENT_ROUTER_FX COALESCE CLEANUP;

-- FOR ALL COLUMNS includes the hidden columns behind the expression indexes.
BEGIN
  DBMS_STATS.GATHER_TABLE_STATS('OPS','SHIPMENT_EVENT',
    method_opt => 'FOR ALL COLUMNS SIZE AUTO', degree => 8, cascade => TRUE, no_invalidate => FALSE);
END;
/

-- Existing job, same name and schedule: the 1st of each month at 01:00.
EXEC DBMS_SCHEDULER.ENABLE('OPS.JOB_EVENT_PURGE')

PROMPT Partitions (FRTPRD: 25, first bound 2024-10-01. FRTTST in August: 25, first bound 2024-09-01)
SELECT partition_position, partition_name, high_value, interval, num_rows, tablespace_name
  FROM dba_tab_partitions WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;
PROMPT Indexes (expect 8, all NOPARALLEL; VALID, or N/A where local)
SELECT index_name, partitioned, status, degree, visibility FROM dba_indexes
 WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;
PROMPT Unusable index partitions (expect none)
SELECT index_name, partition_name, status FROM dba_ind_partitions
 WHERE index_owner='OPS' AND index_name LIKE 'SHIPMENT_EVENT%' AND status <> 'USABLE';
PROMPT Hidden column statistics
SELECT column_name, num_distinct, num_nulls, last_analyzed FROM dba_tab_cols
 WHERE owner='OPS' AND table_name='SHIPMENT_EVENT' AND hidden_column='YES';
PROMPT Segment sizes, GB
SELECT segment_name, tablespace_name, ROUND(SUM(bytes)/POWER(1024,3),2) gb FROM dba_segments
 WHERE owner='OPS' AND segment_name LIKE '%SHIPMENT_EVENT%' GROUP BY segment_name, tablespace_name ORDER BY 1;
PROMPT Table and job
SELECT partitioned, row_movement, degree FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT';
SELECT job_name, enabled, next_run_date FROM dba_scheduler_jobs WHERE owner='OPS' AND job_name='JOB_EVENT_PURGE';

PROMPT Invalid objects in OPS (expect none new)
SELECT object_type, object_name, status FROM dba_objects
 WHERE owner = 'OPS' AND status <> 'VALID' ORDER BY 1, 2;

SPOOL OFF
EXIT SUCCESS
