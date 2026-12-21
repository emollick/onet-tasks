-- =====================================================================
-- 02_indexes.sql
-- Change    : CHG0048817
-- Purpose   : Build the six new indexes online
-- Author    : Ethan Arnold
-- Date      : 2026-08-19
-- Database  : FRTTST (Aug 20), then FRTPRD (Sep 13, 2026, 01:00-07:00)
-- Run order : 01_convert, 02_indexes, 03_packages, 04_purge_and_checks. Backout: 90_backout.
-- =====================================================================
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
WHENEVER OSERROR EXIT FAILURE ROLLBACK
SET SERVEROUTPUT ON SIZE UNLIMITED ECHO ON TIMING ON LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON DEFINE OFF
SPOOL 02_indexes_CHG0048817.log
ALTER SESSION SET DDL_LOCK_TIMEOUT = 60;

-- 7kq2m9xw4vd1t, portal trace. Global: no date in the statement, so a local index would be probed in every partition.
CREATE INDEX OPS.SHIPMENT_EVENT_PRO_FX ON OPS.SHIPMENT_EVENT
  (REPLACE(UPPER(PRO_NBR),'-',''))
  TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_PRO_FX NOPARALLEL;

-- b5w1yt6gj93kx, customer reference search. EVENT_DTM is left out: it would index the 82% of rows with no reference.
CREATE INDEX OPS.SHIPMENT_EVENT_CUSTREF_FX ON OPS.SHIPMENT_EVENT
  (UPPER(CUST_REF_NBR))
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_CUSTREF_FX NOPARALLEL;

-- 0mv7c4rzq8s2n, trailer history
CREATE INDEX OPS.SHIPMENT_EVENT_TRAILER_IX ON OPS.SHIPMENT_EVENT
  (TRAILER_NBR, EVENT_DTM)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_TRAILER_IX NOPARALLEL;

-- 5hj0w7zs3yk9r, dock board build
CREATE INDEX OPS.SHIPMENT_EVENT_TERMINAL_IX ON OPS.SHIPMENT_EVENT
  (TERMINAL_CD, EVENT_DTM)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_TERMINAL_IX NOPARALLEL;

-- gd6p2nuv8x4fm, dock board appointments. Holds active appointments only.
CREATE INDEX OPS.SHIPMENT_EVENT_APPT_FX ON OPS.SHIPMENT_EVENT
  (CASE WHEN EVENT_TYPE_CD = 'APPT' AND ATTR_TXT2 = 'A' THEN TERMINAL_CD END,
   CASE WHEN EVENT_TYPE_CD = 'APPT' AND ATTR_TXT2 = 'A' THEN SUBSTR(ATTR_TXT1,1,8) END)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_APPT_FX NOPARALLEL;

-- 2zu5r9kc0wg7j, router next batch. Holds waiting rows only. Global: rows come back in EVENT_ID order across months.
CREATE INDEX OPS.SHIPMENT_EVENT_ROUTER_FX ON OPS.SHIPMENT_EVENT
  (CASE WHEN PROCESS_FLG = 'N' THEN EVENT_ID END)
  TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.SHIPMENT_EVENT_ROUTER_FX NOPARALLEL;

PROMPT Index status
SELECT index_name, partitioned, status, degree, visibility FROM dba_indexes
 WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;
PROMPT Unusable index partitions (expect none)
SELECT index_name, partition_name, status FROM dba_ind_partitions
 WHERE index_owner='OPS' AND index_name LIKE 'SHIPMENT_EVENT%' AND status <> 'USABLE';

PROMPT Invalid objects in OPS (expect none new)
SELECT object_type, object_name, status FROM dba_objects
 WHERE owner = 'OPS' AND status <> 'VALID' ORDER BY 1, 2;

SPOOL OFF
EXIT SUCCESS
