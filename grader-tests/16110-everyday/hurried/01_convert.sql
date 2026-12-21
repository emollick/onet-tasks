-- =====================================================================
-- 01_convert.sql
-- Change    : CHG0048817
-- Purpose   : Convert SHIPMENT_EVENT online to monthly interval partitions
-- Author    : Ethan Arnold
-- Date      : 2026-08-19
-- Database  : FRTTST (Aug 20), then FRTPRD (Sep 13, 2026, 01:00-07:00)
-- Run order : 01_convert, 02_indexes, 03_packages, 04_purge_and_checks. Backout: 90_backout.
-- =====================================================================
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
WHENEVER OSERROR EXIT FAILURE ROLLBACK
SET SERVEROUTPUT ON SIZE UNLIMITED ECHO ON TIMING ON LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON DEFINE OFF
SPOOL 01_convert_CHG0048817.log
ALTER SESSION SET DDL_LOCK_TIMEOUT = 60;

-- Checks first. Nothing is changed if one fails.
DECLARE
  n NUMBER;
  PROCEDURE need (p_ts VARCHAR2, p_gb NUMBER) IS
    l_gb NUMBER;
  BEGIN
    SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO l_gb FROM dba_free_space WHERE tablespace_name = p_ts;
    DBMS_OUTPUT.PUT_LINE(p_ts||' free GB: '||ROUND(l_gb,1)||', needed '||p_gb);
    IF l_gb < p_gb THEN RAISE_APPLICATION_ERROR(-20001, p_ts||' needs '||p_gb||' GB free'); END IF;
  END;
BEGIN
  IF SYS_CONTEXT('USERENV','DB_NAME') NOT IN ('FRTTST','FRTPRD') THEN
    RAISE_APPLICATION_ERROR(-20001,'Wrong database: '||SYS_CONTEXT('USERENV','DB_NAME'));
  END IF;
  SELECT COUNT(*) INTO n FROM dba_tables
   WHERE owner='OPS' AND table_name='SHIPMENT_EVENT' AND partitioned='NO';
  IF n <> 1 THEN RAISE_APPLICATION_ERROR(-20001,'OPS.SHIPMENT_EVENT missing or already partitioned'); END IF;
  need('EVT_DATA', 55);
  need('EVT_IDX', 45);
  need('OPS_IDX', 6);   -- 18.9 GB below is freed by the four drops
END;
/

-- New partitions are created by ordinary inserts, so OPS itself needs quota.
ALTER USER OPS QUOTA UNLIMITED ON EVT_DATA QUOTA UNLIMITED ON EVT_IDX;

-- Dropped before the conversion so they are not rebuilt by it.
-- 03, 05, 07: not used since July 11. 02: only the 02:15 extract and the old purge.
-- If that extract runs before the conversion ends it does one full scan (about 45 s).
DROP INDEX OPS.IX_SHIPMENT_EVENT_02 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_03 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_05 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_07 ONLINE;

-- P_202407 holds everything before August 1, 2024 and has expired in both
-- databases, so the FRTTST run drops a partition just as FRTPRD will.
-- The remaining indexes stay in OPS_IDX for now; 04_ moves the two that are kept.
ALTER SESSION ENABLE PARALLEL DML;
ALTER SESSION FORCE PARALLEL DDL PARALLEL 8;
ALTER SESSION FORCE PARALLEL QUERY PARALLEL 8;

ALTER TABLE OPS.SHIPMENT_EVENT MODIFY
  PARTITION BY RANGE (EVENT_DTM)
  INTERVAL (NUMTOYMINTERVAL(1,'MONTH')) STORE IN (EVT_DATA)
  ( PARTITION P_202407 VALUES LESS THAN (TO_DATE('2024-08-01','YYYY-MM-DD')) TABLESPACE EVT_DATA )
  ONLINE
  UPDATE INDEXES
  ( OPS.PK_SHIPMENT_EVENT    GLOBAL,
    OPS.IX_SHIPMENT_EVENT_01 GLOBAL,
    OPS.IX_SHIPMENT_EVENT_04 GLOBAL,
    OPS.IX_SHIPMENT_EVENT_06 GLOBAL );

-- The LoadPoint event screen corrects EVENT_DTM, sometimes by months. Without
-- this, a correction that crosses a month end fails with ORA-14402.
ALTER TABLE OPS.SHIPMENT_EVENT ENABLE ROW MOVEMENT;
ALTER TABLE OPS.SHIPMENT_EVENT MODIFY DEFAULT ATTRIBUTES TABLESPACE EVT_DATA;
ALTER TABLE OPS.SHIPMENT_EVENT NOPARALLEL;

PROMPT Table, partitions and indexes
SELECT partitioned, row_movement, degree FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT';
SELECT partition_position, partition_name, high_value, tablespace_name
  FROM dba_tab_partitions WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;
SELECT index_name, status, partitioned, degree FROM dba_indexes
 WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;

PROMPT Invalid objects in OPS (expect none new)
SELECT object_type, object_name, status FROM dba_objects
 WHERE owner = 'OPS' AND status <> 'VALID' ORDER BY 1, 2;

SPOOL OFF
EXIT SUCCESS
