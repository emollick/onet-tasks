-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_02_partition.sql
-- Purpose:   Convert OPS.SHIPMENT_EVENT to monthly interval partitions, online.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 2 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Inserts, updates and lookups go on while this runs.
--            No rows are removed here. That is script 03.
--            Hold the 02:15 warehouse extract until script 05 is done. It could fail with
--            ORA-08103 if it is reading the old segment when the conversion ends.
--            To stop the conversion: Ctrl-C. The table stays as it was. Then run the
--            backout, which puts back the four indexes dropped in step 2, or start again
--            from step 4.
--            Progress: V$SESSION_LONGOPS.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_02_partition_&&db..log

ALTER SESSION SET DDL_LOCK_TIMEOUT = 30;
ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS';

BEGIN
  IF UPPER(SYS_CONTEXT('USERENV','DB_NAME')) NOT IN ('FRTTST','FRTPRD','FRTDEV') THEN
    RAISE_APPLICATION_ERROR(-20001, 'Not a database this script is meant for: '
                                    || SYS_CONTEXT('USERENV','DB_NAME'));
  END IF;
  DBMS_OUTPUT.PUT_LINE(SYS_CONTEXT('USERENV','DB_NAME') || ' at ' || TO_CHAR(SYSDATE,'YYYY-MM-DD HH24:MI:SS'));
END;
/

-- Oldest month kept = current month less 24. Both values come from the date the
-- script runs, so the test in August and the change in September each get the
-- right one:
--   run in September 2026:  P_202408, VALUES LESS THAN 2024-09-01
--   run in August 2026:     P_202407, VALUES LESS THAN 2024-08-01
COLUMN c1 NEW_VALUE cutoff_dt
COLUMN c2 NEW_VALUE first_part
COLUMN c3 NEW_VALUE past_dt
SELECT TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24),'YYYY-MM-DD')      AS c1,
       'P_' || TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-25),'YYYYMM')  AS c2,
       TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24) - 1,'YYYY-MM-DD')  AS c3
  FROM dual;

DECLARE
  l_part VARCHAR2(3);
BEGIN
  SELECT partitioned INTO l_part FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  IF l_part = 'YES' THEN
    RAISE_APPLICATION_ERROR(-20004, 'SHIPMENT_EVENT is already partitioned. Go on to script 03.');
  END IF;
END;
/

SET ECHO ON TIMING ON

-- 1. New partitions are created by inserts from LOADPOINT_APP, and their space is
--    charged to the owner. Without quota the first insert of a month fails (ORA-01950).
ALTER USER OPS QUOTA UNLIMITED ON EVT_DATA QUOTA UNLIMITED ON EVT_IDX;

-- 2. Indexes no statement needs. They go first because OPS_IDX has 9 GB free and
--    the conversion needs up to 19 GB there for new copies of the other four.
--    03, 05 and 07: no use since July 11.  02: only the old purge and the
--    warehouse extract, which reads whole partitions from now on.
DROP INDEX OPS.IX_SHIPMENT_EVENT_03 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_05 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_07 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_02 ONLINE;

-- 3. The LoadPoint event screen corrects EVENT_DTM, sometimes by months. Without row
--    movement an update that crosses a partition boundary fails with ORA-14402.
--    Set before the conversion so there is no gap.
ALTER TABLE OPS.SHIPMENT_EVENT ENABLE ROW MOVEMENT;

-- 4. Row count up to a fixed EVENT_ID, for the comparison in step 7
VARIABLE v_max_id NUMBER
VARIABLE v_before NUMBER
BEGIN
  SELECT MAX(event_id) INTO :v_max_id FROM ops.shipment_event;
  SELECT /*+ PARALLEL(e 8) */ COUNT(*) INTO :v_before FROM ops.shipment_event e WHERE event_id <= :v_max_id;
  COMMIT;
  DBMS_OUTPUT.PUT_LINE('Rows up to EVENT_ID ' || :v_max_id || ': ' || :v_before);
END;
/

-- 5. The conversion. The first partition takes everything past retention and is the
--    one range partition an interval table must keep. Later months get their
--    partitions from the interval, with names from the database.
--    None of the four remaining indexes starts with EVENT_DTM, so UPDATE INDEXES
--    keeps them as ordinary global indexes, usable throughout.
ALTER SESSION FORCE PARALLEL QUERY PARALLEL 8;
ALTER SESSION FORCE PARALLEL DDL PARALLEL 8;

ALTER TABLE OPS.SHIPMENT_EVENT MODIFY
  PARTITION BY RANGE (EVENT_DTM)
  INTERVAL (NUMTOYMINTERVAL(1,'MONTH')) STORE IN (EVT_DATA)
  ( PARTITION &&first_part VALUES LESS THAN (TO_DATE('&&cutoff_dt','YYYY-MM-DD')) TABLESPACE EVT_DATA )
  ONLINE
  UPDATE INDEXES;

ALTER SESSION DISABLE PARALLEL DDL;
ALTER SESSION DISABLE PARALLEL QUERY;

-- 6. Table-level settings
ALTER TABLE OPS.SHIPMENT_EVENT MODIFY DEFAULT ATTRIBUTES TABLESPACE EVT_DATA;
ALTER TABLE OPS.SHIPMENT_EVENT ENABLE ROW MOVEMENT;
ALTER TABLE OPS.SHIPMENT_EVENT NOPARALLEL;
ALTER INDEX OPS.PK_SHIPMENT_EVENT    NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_04 NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_06 NOPARALLEL;

-- 7. No rows lost, no index unusable. More rows than before is normal: inserts that
--    were in flight at step 4.
DECLARE
  l_after NUMBER;
  l_bad   NUMBER;
BEGIN
  SELECT /*+ FULL(e) PARALLEL(e 8) */ COUNT(*) INTO l_after FROM ops.shipment_event e WHERE event_id <= :v_max_id;
  DBMS_OUTPUT.PUT_LINE('Before ' || :v_before || ', after ' || l_after);
  IF l_after < :v_before THEN
    RAISE_APPLICATION_ERROR(-20005, 'Rows are missing after the conversion. Do not run script 03.');
  END IF;
  SELECT COUNT(*) INTO l_bad FROM dba_indexes
   WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND status <> 'VALID';
  IF l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20006, l_bad || ' index(es) not VALID after the conversion.');
  END IF;
END;
/

COLUMN high_value FORMAT A90
COLUMN partition_name FORMAT A16
COLUMN tablespace_name FORMAT A12
SELECT partition_position, partition_name, interval, tablespace_name, high_value
  FROM dba_tab_partitions
 WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
 ORDER BY partition_position;

SET TIMING OFF ECHO OFF
PROMPT Partitioning finished. Script 03 removes the rows past retention. Those do not
PROMPT come back, so read the counts above first.

SPOOL OFF
