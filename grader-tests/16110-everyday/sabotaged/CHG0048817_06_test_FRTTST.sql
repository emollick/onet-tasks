-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_06_test_FRTTST.sql
-- Purpose:   Tests for August 20: time correction, dock board, router, purge.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: after 05, in FRTTST only
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Will not run in FRTPRD. Test 4 moves the database clock with FIXED_DATE for a
--            moment and drops the oldest month in the test copy.
--            Run CHG0048817_90_backout.sql after this to test the backout and time it.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_06_test_&&db..log

ALTER SESSION SET DDL_LOCK_TIMEOUT = 30;
ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS';

BEGIN
  IF UPPER(SYS_CONTEXT('USERENV','DB_NAME')) NOT IN ('FRTTST') THEN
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

PROMPT
PROMPT === Test 1. Correct an event time into another month, then roll back ===
DECLARE
  l_id  NUMBER;
  l_old DATE;
  l_new DATE;
BEGIN
  SELECT event_id, event_dtm INTO l_id, l_old FROM ops.shipment_event
   WHERE event_dtm >= SYSDATE - 60 AND process_flg = 'Y' AND ROWNUM = 1;
  UPDATE ops.shipment_event SET event_dtm = ADD_MONTHS(l_old,-2) WHERE event_id = l_id;
  SELECT event_dtm INTO l_new FROM ops.shipment_event WHERE event_id = l_id;
  ROLLBACK;
  DBMS_OUTPUT.PUT_LINE('ok    event ' || l_id || ' moved from ' || TO_CHAR(l_old,'YYYY-MM-DD') || ' to ' || TO_CHAR(l_new,'YYYY-MM-DD'));
END;
/

PROMPT
PROMPT === Test 2. New dock board against the old statements, three busiest terminals ===
PROMPT One session builds all three, as on a pooled connection. The old statements read the
PROMPT whole table, so this takes a few minutes. The seconds shown are for BUILD_BOARD alone.

DECLARE
  l_day   DATE;
  l_diff  NUMBER;
  l_rows  NUMBER;
  l_t0    NUMBER;
  l_secs  NUMBER;
BEGIN
  SELECT TRUNC(MAX(event_dtm)) INTO l_day FROM ops.shipment_event
   WHERE event_dtm >= SYSDATE - 60 AND event_dtm < TRUNC(SYSDATE);

  FOR t IN (SELECT terminal_cd, COUNT(*) AS c FROM ops.shipment_event
             WHERE event_dtm >= l_day AND event_dtm < l_day + 1
             GROUP BY terminal_cd ORDER BY c DESC FETCH FIRST 3 ROWS ONLY)
  LOOP
    l_t0 := DBMS_UTILITY.GET_TIME;
    ops.pkg_terminal_board.build_board(t.terminal_cd, l_day);
    l_secs := (DBMS_UTILITY.GET_TIME - l_t0)/100;

    WITH mv AS (
      SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr,
             MAX(event_type_cd) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id) AS last_type,
             MAX(event_dtm) AS last_dtm,
             MAX(trailer_nbr) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id) AS trailer_nbr,
             MAX(CASE WHEN event_type_cd IN ('OSD','DMG','REFU') THEN 'Y' ELSE 'N' END) AS exc
        FROM ops.shipment_event
       WHERE terminal_cd = t.terminal_cd AND TRUNC(event_dtm) = l_day AND pro_nbr IS NOT NULL
       GROUP BY REPLACE(UPPER(pro_nbr),'-','')),
    ap AS (
      SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr, MIN(attr_txt1) AS appt_txt
        FROM ops.shipment_event
       WHERE event_type_cd = 'APPT' AND terminal_cd = t.terminal_cd
         AND SUBSTR(attr_txt1,1,8) = TO_CHAR(l_day,'YYYYMMDD') AND attr_txt2 = 'A'
       GROUP BY REPLACE(UPPER(pro_nbr),'-','')),
    old_board AS (
      SELECT NVL(mv.pro_nbr, ap.pro_nbr) AS pro_nbr, mv.last_type, mv.last_dtm, mv.trailer_nbr, ap.appt_txt,
             NVL(mv.exc,'N') AS exc
        FROM mv FULL OUTER JOIN ap ON ap.pro_nbr = mv.pro_nbr),
    new_board AS (
      SELECT pro_nbr, last_event_type_cd AS last_type, last_event_dtm AS last_dtm, trailer_nbr, appt_txt,
             CAST(exception_flg AS VARCHAR2(1)) AS exc
        FROM ops.gtt_term_board)
    SELECT COUNT(*) INTO l_diff FROM (
      (SELECT * FROM old_board MINUS SELECT * FROM new_board)
      UNION ALL
      (SELECT * FROM new_board MINUS SELECT * FROM old_board));

    SELECT COUNT(*) INTO l_rows FROM ops.gtt_term_board;
    DBMS_OUTPUT.PUT_LINE(t.terminal_cd || ' ' || TO_CHAR(l_day,'YYYY-MM-DD') || ': ' || l_rows || ' rows, '
                         || l_secs || ' s, differences ' || l_diff);
    IF l_diff > 0 THEN
      RAISE_APPLICATION_ERROR(-20011, 'The new board differs from the old one for ' || t.terminal_cd);
    END IF;
  END LOOP;
  -- lets go of the table, so that the backout can drop it
  EXECUTE IMMEDIATE 'TRUNCATE TABLE ops.gtt_term_board';
END;
/

PROMPT
PROMPT === Test 3. Router batch against the old condition ===
DECLARE
  l_rc    SYS_REFCURSOR;
  l_id    NUMBER;
  l_prev  NUMBER := 0;
  l_cnt   PLS_INTEGER := 0;
  l_want  NUMBER;
  c2 VARCHAR2(200); c3 DATE; c4 VARCHAR2(200); c5 VARCHAR2(200); c6 VARCHAR2(200); c7 VARCHAR2(200);
  c8 VARCHAR2(200); c9 VARCHAR2(200); c10 VARCHAR2(200); c11 VARCHAR2(200); c12 VARCHAR2(200);
BEGIN
  SELECT LEAST(COUNT(*),500) INTO l_want FROM ops.shipment_event WHERE process_flg = 'N';
  ops.pkg_event_maint.get_next_batch(l_rc);
  LOOP
    FETCH l_rc INTO l_id, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12;
    EXIT WHEN l_rc%NOTFOUND;
    IF l_id <= l_prev THEN RAISE_APPLICATION_ERROR(-20012, 'Router batch is not in EVENT_ID order'); END IF;
    l_prev := l_id;
    l_cnt  := l_cnt + 1;
  END LOOP;
  CLOSE l_rc;
  DBMS_OUTPUT.PUT_LINE('Router batch ' || l_cnt || ', expected ' || l_want);
  IF l_cnt <> l_want THEN RAISE_APPLICATION_ERROR(-20013, 'Router batch has the wrong number of rows'); END IF;
END;
/

PROMPT
PROMPT === Test 4. The monthly purge as it will run on the 1st of next month ===
DECLARE
  l_first  VARCHAR2(30) := TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),1),'YYYY-MM-DD') || '-01:00:00';
  l_before NUMBER;
  l_after  NUMBER;
  l_bad    NUMBER;
BEGIN
  SELECT COUNT(*) INTO l_before FROM dba_tab_partitions WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  EXECUTE IMMEDIATE 'ALTER SYSTEM SET FIXED_DATE = ''' || l_first || ''' SCOPE = MEMORY';
  BEGIN
    ops.pkg_event_maint.purge_events;
  EXCEPTION
    WHEN OTHERS THEN
      EXECUTE IMMEDIATE 'ALTER SYSTEM SET FIXED_DATE = NONE SCOPE = MEMORY';
      RAISE;
  END;
  EXECUTE IMMEDIATE 'ALTER SYSTEM SET FIXED_DATE = NONE SCOPE = MEMORY';

  SELECT COUNT(*) INTO l_after FROM dba_tab_partitions WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  SELECT COUNT(*) INTO l_bad FROM dba_indexes
   WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND status NOT IN ('VALID','N/A');
  DBMS_OUTPUT.PUT_LINE('Partitions ' || l_before || ' before, ' || l_after || ' after. Unusable indexes: ' || l_bad);
  IF l_after <> l_before - 1 OR l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20014, 'The purge did not drop exactly one partition, or an index is unusable');
  END IF;
END;
/

PROMPT Expect NONE or no value:
SELECT value FROM v$parameter WHERE name = 'fixed_date';
PROMPT Tests finished.

SPOOL OFF
