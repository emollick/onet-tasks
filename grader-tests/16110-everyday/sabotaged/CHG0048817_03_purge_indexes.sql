-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_03_purge_indexes.sql
-- Purpose:   Remove the rows past retention, then build the new indexes.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 3 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            POINT OF NO RETURN FOR ROWS: step 1 removes every row dated before the oldest
--            month kept. In September that is March to September 2024, 65,976,493 rows
--            in the August 15 count. The backout does not bring them back.
--            The rows go first so that the new and rebuilt indexes never hold them.
--            If it stops on an index: drop that index if it exists, and go on from there.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_03_purge_indexes_&&db..log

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

DECLARE
  l_part VARCHAR2(3);
BEGIN
  SELECT partitioned INTO l_part FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  IF l_part = 'NO' THEN
    RAISE_APPLICATION_ERROR(-20002, 'SHIPMENT_EVENT is not partitioned yet. Run script 02 first.');
  END IF;
END;
/

-- Oldest month kept = current month less 23. Both values come from the date the
-- script runs, so the test in August and the change in September each get the
-- right one:
--   run in September 2026:  P_202409, VALUES LESS THAN 2024-10-01
--   run in August 2026:     P_202408, VALUES LESS THAN 2024-09-01
COLUMN c1 NEW_VALUE cutoff_dt
COLUMN c2 NEW_VALUE first_part
COLUMN c3 NEW_VALUE past_dt
SELECT TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-23),'YYYY-MM-DD')      AS c1,
       'P_' || TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24),'YYYYMM')  AS c2,
       TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-23) - 1,'YYYY-MM-DD')  AS c3
  FROM dual;

SET ECHO ON TIMING ON

-- 1. Rows past retention (OPS-114). TRUNCATE and not DROP: the first partition is the
--    range partition the interval hangs from, and it stays, empty. UPDATE INDEXES keeps
--    the global indexes usable.
SELECT /*+ PARALLEL(8) */ COUNT(*) AS rows_to_remove, MIN(event_dtm) AS oldest, MAX(event_dtm) AS newest
  FROM OPS.SHIPMENT_EVENT PARTITION FOR (TO_DATE('&&past_dt','YYYY-MM-DD'));

ALTER TABLE OPS.SHIPMENT_EVENT TRUNCATE PARTITION FOR (TO_DATE('&&past_dt','YYYY-MM-DD'))
  DROP STORAGE UPDATE INDEXES;

-- 2. New indexes

-- 7kq2m9xw4vd1t, portal trace. Expression exactly as LoadPoint sends it.
-- Global: no date in the statement, so a local index means a probe per partition.
CREATE INDEX OPS.SHIPMENT_EVENT_PRO_NORM_FX ON OPS.SHIPMENT_EVENT
  (REPLACE(UPPER(PRO_NBR),'-',''))
  TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- b5w1yt6gj93kx, portal customer reference. Local: the 90-day limit leaves 4 partitions.
-- EVENT_DTM is left out on purpose. It would add an entry for the 4 rows in 5 that have
-- no customer reference.
CREATE INDEX OPS.SHIPMENT_EVENT_CUST_REF_FX ON OPS.SHIPMENT_EVENT
  (UPPER(CUST_REF_NBR))
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- 0mv7c4rzq8s2n, trailer history. Local: the statement has a date range.
CREATE INDEX OPS.SHIPMENT_EVENT_TRAILER_IX ON OPS.SHIPMENT_EVENT
  (TRAILER_NBR, EVENT_DTM)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- 5hj0w7zs3yk9r, dock board build. Local: one day, one partition.
CREATE INDEX OPS.SHIPMENT_EVENT_TERMINAL_IX ON OPS.SHIPMENT_EVENT
  (TERMINAL_CD, EVENT_DTM)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- 2zu5r9kc0wg7j, router next batch. Only rows waiting for the router are in this index.
-- Global: no date in the statement, and the router needs the rows in EVENT_ID order.
CREATE INDEX OPS.SHIPMENT_EVENT_ROUTER_FX ON OPS.SHIPMENT_EVENT
  (CASE WHEN PROCESS_FLG = 'N' THEN EVENT_ID END)
  TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- gd6p2nuv8x4fm, dock board appointments. Only active appointments are in this index.
-- Local: an appointment is booked at most 45 days ahead, which leaves 2 or 3 partitions.
CREATE INDEX OPS.SHIPMENT_EVENT_APPT_FX ON OPS.SHIPMENT_EVENT
  (CASE WHEN EVENT_TYPE_CD = 'APPT' AND ATTR_TXT2 = 'A' THEN TERMINAL_CD END,
   CASE WHEN EVENT_TYPE_CD = 'APPT' AND ATTR_TXT2 = 'A' THEN SUBSTR(ATTR_TXT1,1,8) END)
  LOCAL TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- 3. The two indexes that stay. Moved to EVT_IDX and rebuilt without the removed rows.
--    PK_SHIPMENT_EVENT: global because the key has no EVENT_DTM, and LoadPoint does not
--    support a changed primary key.  IX_SHIPMENT_EVENT_01: 3fhz8n0pru5ca, dispatch,
--    88,400 times a day with no date.
ALTER INDEX OPS.PK_SHIPMENT_EVENT    REBUILD TABLESPACE EVT_IDX ONLINE PARALLEL 8;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 REBUILD TABLESPACE EVT_IDX ONLINE PARALLEL 8;

-- 4. Back to NOPARALLEL
ALTER INDEX OPS.SHIPMENT_EVENT_PRO_NORM_FX NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_CUST_REF_FX NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_TRAILER_IX NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_TERMINAL_IX NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_ROUTER_FX NOPARALLEL;
ALTER INDEX OPS.SHIPMENT_EVENT_APPT_FX NOPARALLEL;
ALTER INDEX OPS.PK_SHIPMENT_EVENT NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 NOPARALLEL;

-- 5. Statistics. Same four histograms as today, then the hidden columns behind the
--    expression indexes (DBS-014, section 4).
BEGIN
  DBMS_STATS.GATHER_TABLE_STATS(
    ownname       => 'OPS',
    tabname       => 'SHIPMENT_EVENT',
    granularity   => 'ALL',
    degree        => 8,
    method_opt    => 'FOR ALL COLUMNS SIZE 1 FOR COLUMNS SIZE 254 EVENT_TYPE_CD, TERMINAL_CD, SOURCE_SYS_CD, PROCESS_FLG',
    cascade       => TRUE,
    no_invalidate => FALSE);
  DBMS_STATS.GATHER_TABLE_STATS(
    ownname       => 'OPS',
    tabname       => 'SHIPMENT_EVENT',
    granularity   => 'ALL',
    degree        => 8,
    method_opt    => 'FOR ALL HIDDEN COLUMNS SIZE 1',
    cascade       => FALSE,
    no_invalidate => FALSE);
END;
/

SET TIMING OFF ECHO OFF
PROMPT Indexes finished. IX_SHIPMENT_EVENT_04 and _06 are still there on purpose: the
PROMPT router needs 04 until script 04 has replaced its package.

SPOOL OFF
