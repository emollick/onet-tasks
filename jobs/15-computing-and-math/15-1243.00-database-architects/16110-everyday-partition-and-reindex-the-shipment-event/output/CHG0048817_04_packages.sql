-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_04_packages.sql
-- Purpose:   Temporary table, package bodies, last old indexes, purge job on.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 4 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Bodies only. The package specifications are not touched, so the procedure names
--            and parameters the router and the dock board client use stay as they are.
--            The old dock board package kept a session variable. A pooled connection that has
--            used it gets ORA-04068 once on its next call. Recycle the dock board client's
--            connection pool right after this script.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_04_packages_&&db..log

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

-- The router and the board need these two. Do not switch the packages without them.
DECLARE
  l_n NUMBER;
BEGIN
  SELECT COUNT(*) INTO l_n FROM dba_indexes
   WHERE owner = 'OPS' AND index_name IN ('SHIPMENT_EVENT_ROUTER_FX','SHIPMENT_EVENT_APPT_FX','SHIPMENT_EVENT_TERMINAL_IX',
                                          'SHIPMENT_EVENT_TRAILER_IX','SHIPMENT_EVENT_PRO_NORM_FX','SHIPMENT_EVENT_CUST_REF_FX');
  IF l_n <> 6 THEN
    RAISE_APPLICATION_ERROR(-20008, 'Only ' || l_n || ' of 6 new indexes exist. Finish script 03 first.');
  END IF;
END;
/

SET ECHO ON TIMING ON

-- 1. Dock board rows
CREATE GLOBAL TEMPORARY TABLE OPS.GTT_TERM_BOARD
( PRO_NBR             VARCHAR2(20)   NOT NULL,
  LAST_EVENT_TYPE_CD  VARCHAR2(6),
  LAST_EVENT_DTM      DATE,
  TRAILER_NBR         VARCHAR2(12),
  APPT_TXT            VARCHAR2(12),
  EXCEPTION_FLG       CHAR(1)        DEFAULT 'N' NOT NULL
)
-- PRESERVE, because BUILD_BOARD commits and OPEN_BOARD is a separate call that must still
-- find the rows. With DELETE ROWS the board would come back empty. The rows therefore
-- outlive the board on a pooled connection, so BUILD_BOARD clears the table first.
ON COMMIT PRESERVE ROWS;

COMMENT ON TABLE OPS.GTT_TERM_BOARD IS 'Dock board for the current session. Filled by PKG_TERMINAL_BOARD.BUILD_BOARD, read by OPEN_BOARD.';

-- 2. Package bodies
CREATE OR REPLACE PACKAGE BODY OPS.PKG_EVENT_MAINT AS
  -- CHG0048817: get_next_batch reads SHIPMENT_EVENT_ROUTER_FX, purge drops partitions

  PROCEDURE get_next_batch (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    -- The CASE expression is the index expression. Keep the two the same.
    OPEN p_rc FOR
      SELECT event_id, event_type_cd, event_dtm, pro_nbr, terminal_cd, trailer_nbr,
             cust_ref_nbr, source_sys_cd, attr_txt1, attr_txt2, attr_txt3, attr_txt4
        FROM ops.shipment_event
       WHERE CASE WHEN process_flg = 'N' THEN event_id END IS NOT NULL
       ORDER BY CASE WHEN process_flg = 'N' THEN event_id END
       FETCH FIRST 500 ROWS ONLY;
  END get_next_batch;

  PROCEDURE mark_processed (p_ids IN t_event_id_tab, p_flg IN VARCHAR2 DEFAULT 'Y') IS
  BEGIN
    FORALL i IN 1 .. p_ids.COUNT
      UPDATE ops.shipment_event
         SET process_flg = p_flg,
             process_dtm = SYSDATE
       WHERE event_id = p_ids(i);
    COMMIT;
  END mark_processed;

  -- Keeps the current month and the 24 full months before it (OPS-114).
  -- Partitions are found by HIGH_VALUE. An interval partition is dropped. The first,
  -- range partition cannot go, so it is emptied if a wrong clock put rows in it.
  -- If a lock is not free within 60 seconds the job fails, and the next run takes
  -- whatever this one left.
  PROCEDURE purge_events IS
    TYPE t_part IS RECORD (part_name VARCHAR2(128), is_interval VARCHAR2(3), high_dt DATE);
    TYPE t_part_tab IS TABLE OF t_part INDEX BY PLS_INTEGER;
    l_parts    t_part_tab;
    l_cutoff   DATE := ADD_MONTHS(TRUNC(SYSDATE,'MM'), -24);
    l_high_txt VARCHAR2(4000);
    l_high_dt  DATE;
    l_for      VARCHAR2(60);
    l_found    PLS_INTEGER;
    l_removed  PLS_INTEGER := 0;
    n          PLS_INTEGER;
  BEGIN
    EXECUTE IMMEDIATE 'ALTER SESSION SET DDL_LOCK_TIMEOUT = 60';

    -- list first, then act: the dictionary changes with every drop
    FOR r IN (SELECT tp.partition_name, tp.interval AS is_interval, tp.high_value
                FROM all_tab_partitions tp
               WHERE tp.table_owner = 'OPS'
                 AND tp.table_name = 'SHIPMENT_EVENT'
               ORDER BY tp.partition_position)
    LOOP
      l_high_txt := r.high_value;
      EXECUTE IMMEDIATE 'SELECT ' || l_high_txt || ' FROM dual' INTO l_high_dt;
      IF l_high_dt <= l_cutoff THEN
        n := l_parts.COUNT + 1;
        l_parts(n).part_name   := r.partition_name;
        l_parts(n).is_interval := r.is_interval;
        l_parts(n).high_dt     := l_high_dt;
      END IF;
    END LOOP;

    FOR i IN 1 .. l_parts.COUNT LOOP
      -- last day inside the partition
      l_for := 'PARTITION FOR (TO_DATE(''' || TO_CHAR(l_parts(i).high_dt - 1,'YYYY-MM-DD') || ''',''YYYY-MM-DD''))';

      IF l_parts(i).is_interval = 'YES' THEN
        EXECUTE IMMEDIATE 'ALTER TABLE ops.shipment_event DROP ' || l_for || ' UPDATE GLOBAL INDEXES';
        l_removed := l_removed + 1;
        DBMS_OUTPUT.PUT_LINE('Dropped ' || l_parts(i).part_name || ', before ' || TO_CHAR(l_parts(i).high_dt,'YYYY-MM-DD'));
      ELSE
        EXECUTE IMMEDIATE 'SELECT COUNT(*) FROM ops.shipment_event ' || l_for || ' WHERE ROWNUM = 1' INTO l_found;
        IF l_found > 0 THEN
          EXECUTE IMMEDIATE 'ALTER TABLE ops.shipment_event TRUNCATE ' || l_for || ' DROP STORAGE UPDATE GLOBAL INDEXES';
          l_removed := l_removed + 1;
          DBMS_OUTPUT.PUT_LINE('Emptied ' || l_parts(i).part_name || ', before ' || TO_CHAR(l_parts(i).high_dt,'YYYY-MM-DD'));
        END IF;
      END IF;
    END LOOP;

    DBMS_OUTPUT.PUT_LINE('Purge: cutoff ' || TO_CHAR(l_cutoff,'YYYY-MM-DD') || ', partitions removed or emptied: ' || l_removed);
  END purge_events;

END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_TERMINAL_BOARD AS
  -- CHG0048817: GTT_TERM_BOARD in place of WRK_TERM_BOARD, both reads by index

  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE) IS
  BEGIN
    -- The connection is pooled, so these may be the rows of another terminal. The COMMIT
    -- makes sure they stay gone if the build fails and its work is rolled back.
    DELETE FROM ops.gtt_term_board;
    COMMIT;

    -- every shipment with activity at the terminal that day, latest event wins
    INSERT INTO ops.gtt_term_board
          (pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, exception_flg)
    SELECT REPLACE(UPPER(pro_nbr),'-',''),
           MAX(event_type_cd) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(event_dtm),
           MAX(trailer_nbr)   KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(CASE WHEN event_type_cd IN ('OSD','DMG','REFU') THEN 'Y' ELSE 'N' END)
      FROM ops.shipment_event
     WHERE terminal_cd = p_terminal_cd
       AND event_dtm >= p_board_date
       AND event_dtm <  p_board_date + 1
       AND pro_nbr IS NOT NULL
     GROUP BY REPLACE(UPPER(pro_nbr),'-','');

    -- Active delivery appointments for that day, whether or not the freight has moved today.
    -- The two CASE expressions are the index expressions of SHIPMENT_EVENT_APPT_FX. Keep
    -- them the same.
    -- EVENT_DTM is when the appointment was BOOKED, not the board date. LoadPoint and the
    -- portal book at most 45 days ahead. One day is added for time zones and late entry.
    -- If LoadPoint ever books further ahead, raise the 46.
    MERGE INTO ops.gtt_term_board w
    USING (SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr,
                  MIN(attr_txt1)                 AS appt_txt
             FROM ops.shipment_event
            WHERE CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN terminal_cd END = p_terminal_cd
              AND CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN SUBSTR(attr_txt1,1,8) END
                  = TO_CHAR(p_board_date,'YYYYMMDD')
              AND event_dtm >= p_board_date - 46
            GROUP BY REPLACE(UPPER(pro_nbr),'-','')) a
       ON (w.pro_nbr = a.pro_nbr)
     WHEN MATCHED THEN UPDATE SET w.appt_txt = a.appt_txt
     WHEN NOT MATCHED THEN INSERT (pro_nbr, appt_txt, exception_flg)
                           VALUES (a.pro_nbr, a.appt_txt, 'N');
    COMMIT;
  END build_board;

  PROCEDURE open_board (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_rc FOR
      SELECT pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, appt_txt, exception_flg
        FROM ops.gtt_term_board
       ORDER BY appt_txt NULLS LAST, pro_nbr;
  END open_board;

END PKG_TERMINAL_BOARD;
/

SHOW ERRORS PACKAGE BODY OPS.PKG_EVENT_MAINT
SHOW ERRORS PACKAGE BODY OPS.PKG_TERMINAL_BOARD

-- A compile error is only a warning to SQL*Plus, so it is checked here
DECLARE
  l_bad NUMBER;
BEGIN
  SELECT COUNT(*) INTO l_bad FROM dba_objects
   WHERE owner = 'OPS' AND object_name IN ('PKG_EVENT_MAINT','PKG_TERMINAL_BOARD') AND status <> 'VALID';
  IF l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20007, 'A package did not compile. See SHOW ERRORS above.');
  END IF;
END;
/

-- 3. Old indexes the old packages and plans still needed until now
--    04: replaced by SHIPMENT_EVENT_ROUTER_FX.  06: replaced by SHIPMENT_EVENT_TRAILER_IX
DROP INDEX OPS.IX_SHIPMENT_EVENT_04 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_06 ONLINE;

-- 4. Old work table, with the rows dead sessions left in it
DROP TABLE OPS.WRK_TERM_BOARD PURGE;

-- 5. The purge job keeps its name, action and schedule: the 1st at 01:00
EXEC DBMS_SCHEDULER.ENABLE('OPS.JOB_EVENT_PURGE')

SET TIMING OFF ECHO OFF
PROMPT Packages finished. Recycle the dock board client's connection pool now.

SPOOL OFF
