-- =====================================================================
-- 03_packages.sql
-- Change    : CHG0048817
-- Purpose   : Temporary table, both packages, then drop what they no longer use
-- Author    : Ethan Arnold
-- Date      : 2026-08-19
-- Database  : FRTTST (Aug 20), then FRTPRD (Sep 13, 2026, 01:00-07:00)
-- Run order : 01_convert, 02_indexes, 03_packages, 04_purge_and_checks. Backout: 90_backout.
-- =====================================================================
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
WHENEVER OSERROR EXIT FAILURE ROLLBACK
SET SERVEROUTPUT ON SIZE UNLIMITED ECHO ON TIMING ON LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON DEFINE OFF
SPOOL 03_packages_CHG0048817.log
ALTER SESSION SET DDL_LOCK_TIMEOUT = 60;

-- ON COMMIT PRESERVE ROWS: BUILD_BOARD commits, and OPEN_BOARD is a separate call
-- that must still see the rows. BUILD_BOARD clears the table first because the
-- connection is pooled.
CREATE GLOBAL TEMPORARY TABLE OPS.GTT_TERM_BOARD
( PRO_NBR             VARCHAR2(20)   NOT NULL,
  LAST_EVENT_TYPE_CD  VARCHAR2(6),
  LAST_EVENT_DTM      DATE,
  TRAILER_NBR         VARCHAR2(12),
  APPT_TXT            VARCHAR2(12),
  EXCEPTION_FLG       CHAR(1)        DEFAULT 'N' NOT NULL
) ON COMMIT PRESERVE ROWS;

CREATE OR REPLACE PACKAGE OPS.PKG_EVENT_MAINT AS
  -- 2021-05-03 jstallworth  event router calls
  -- 2022-11-14 jstallworth  purge added
  -- 2026-08-19 earnold      CHG0048817 purge drops partitions; router reads SHIPMENT_EVENT_ROUTER_FX
  TYPE t_event_id_tab IS TABLE OF NUMBER(14) INDEX BY PLS_INTEGER;

  -- event router polls every 5 seconds, one router process
  PROCEDURE get_next_batch (p_rc OUT SYS_REFCURSOR);
  PROCEDURE mark_processed (p_ids IN t_event_id_tab, p_flg IN VARCHAR2 DEFAULT 'Y');
  PROCEDURE purge_events;
END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_EVENT_MAINT AS

  PROCEDURE get_next_batch (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_rc FOR
      SELECT event_id, event_type_cd, event_dtm, pro_nbr, terminal_cd, trailer_nbr,
             cust_ref_nbr, source_sys_cd, attr_txt1, attr_txt2, attr_txt3, attr_txt4
        FROM shipment_event
       -- expression must match SHIPMENT_EVENT_ROUTER_FX; event ids start at 1
       WHERE CASE WHEN process_flg = 'N' THEN event_id END > 0
       ORDER BY CASE WHEN process_flg = 'N' THEN event_id END
       FETCH FIRST 500 ROWS ONLY;
  END get_next_batch;

  PROCEDURE mark_processed (p_ids IN t_event_id_tab, p_flg IN VARCHAR2 DEFAULT 'Y') IS
  BEGIN
    FORALL i IN 1 .. p_ids.COUNT
      UPDATE shipment_event
         SET process_flg = p_flg,
             process_dtm = SYSDATE
       WHERE event_id = p_ids(i);
    COMMIT;
  END mark_processed;

  -- Keeps the current month and the 24 full months before it.
  -- Drops every partition whose upper bound is at or before the cutoff. Partitions
  -- are found by HIGH_VALUE. A missed month is caught up by the next run.
  PROCEDURE purge_events IS
    l_cutoff DATE := ADD_MONTHS(TRUNC(SYSDATE,'MM'), -24);
    TYPE t_names IS TABLE OF VARCHAR2(128) INDEX BY PLS_INTEGER;
    l_drop   t_names;
    l_hv     VARCHAR2(4000);
    l_bound  DATE;
    e_last_range EXCEPTION;
    PRAGMA EXCEPTION_INIT(e_last_range, -14758);

    PROCEDURE drop_part (p_name IN VARCHAR2) IS
    BEGIN
      EXECUTE IMMEDIATE 'ALTER TABLE OPS.SHIPMENT_EVENT DROP PARTITION "' || p_name || '" UPDATE INDEXES';
      DBMS_OUTPUT.PUT_LINE('Dropped ' || p_name);
    END drop_part;
  BEGIN
    EXECUTE IMMEDIATE 'ALTER SESSION SET DDL_LOCK_TIMEOUT = 60';
    FOR r IN (SELECT partition_name, high_value
                FROM all_tab_partitions
               WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
               ORDER BY partition_position) LOOP
      l_hv := r.high_value;                       -- LONG to VARCHAR2
      EXECUTE IMMEDIATE 'SELECT ' || l_hv || ' FROM dual' INTO l_bound;
      IF l_bound <= l_cutoff THEN
        l_drop(l_drop.COUNT + 1) := r.partition_name;
      END IF;
    END LOOP;

    FOR i IN 1 .. l_drop.COUNT LOOP
      BEGIN
        drop_part(l_drop(i));
      EXCEPTION
        WHEN e_last_range THEN
          -- Some releases refuse to drop the last range partition. Restating the
          -- interval turns the existing interval partitions into range partitions.
          EXECUTE IMMEDIATE q'[ALTER TABLE OPS.SHIPMENT_EVENT SET INTERVAL (NUMTOYMINTERVAL(1,'MONTH'))]';
          drop_part(l_drop(i));
      END;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(l_drop.COUNT || ' partition(s) dropped, cutoff ' || TO_CHAR(l_cutoff,'YYYY-MM-DD'));
  END purge_events;

END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE OPS.PKG_TERMINAL_BOARD AS
  -- 2021-09-20 jstallworth  dock board
  -- 2023-02-06 jstallworth  appointments added
  -- 2026-08-19 earnold      CHG0048817 GTT_TERM_BOARD replaces WRK_TERM_BOARD; date ranges
  --
  -- The dock board client takes one connection from its pool, calls BUILD_BOARD,
  -- then OPEN_BOARD, fetches to the end and gives the connection back.
  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE);  -- date only, no time
  PROCEDURE open_board  (p_rc OUT SYS_REFCURSOR);
END PKG_TERMINAL_BOARD;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_TERMINAL_BOARD AS

  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE) IS
  BEGIN
    -- The pooled connection may still hold another user's board. Commit the delete
    -- so that an error below leaves an empty board and not someone else's.
    DELETE FROM gtt_term_board;
    COMMIT;

    -- every shipment with activity at the terminal that day, latest event wins
    INSERT INTO gtt_term_board
          (pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, exception_flg)
    SELECT REPLACE(UPPER(pro_nbr),'-',''),
           MAX(event_type_cd) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(event_dtm),
           MAX(trailer_nbr)   KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(CASE WHEN event_type_cd IN ('OSD','DMG','REFU') THEN 'Y' ELSE 'N' END)
      FROM shipment_event
     WHERE terminal_cd = p_terminal_cd
       AND event_dtm >= p_board_date
       AND event_dtm <  p_board_date + 1
       AND pro_nbr IS NOT NULL
     GROUP BY REPLACE(UPPER(pro_nbr),'-','');

    -- active delivery appointments for that day, whether or not the freight has moved today
    MERGE INTO gtt_term_board w
    USING (SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr,
                  MIN(attr_txt1)                 AS appt_txt
             FROM shipment_event
            -- expressions must match SHIPMENT_EVENT_APPT_FX
            WHERE CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN terminal_cd END = p_terminal_cd
              AND CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN SUBSTR(attr_txt1,1,8) END
                  = TO_CHAR(p_board_date,'YYYYMMDD')
              -- EVENT_DTM is the booking time, at most 45 days ahead; one day of slack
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
        FROM gtt_term_board
       ORDER BY appt_txt NULLS LAST, pro_nbr;
  END open_board;

END PKG_TERMINAL_BOARD;
/

-- Stop here if either package is invalid, before anything is dropped.
BEGIN
  FOR r IN (SELECT name, type, line, text FROM dba_errors WHERE owner='OPS'
             AND name IN ('PKG_EVENT_MAINT','PKG_TERMINAL_BOARD') ORDER BY name, type, sequence) LOOP
    DBMS_OUTPUT.PUT_LINE(r.name||' '||r.type||' line '||r.line||': '||r.text);
  END LOOP;
  FOR r IN (SELECT object_name FROM dba_objects WHERE owner='OPS' AND status <> 'VALID'
             AND object_name IN ('PKG_EVENT_MAINT','PKG_TERMINAL_BOARD')) LOOP
    RAISE_APPLICATION_ERROR(-20001, r.object_name||' did not compile');
  END LOOP;
END;
/

-- Replaced by SHIPMENT_EVENT_ROUTER_FX and SHIPMENT_EVENT_TRAILER_IX.
DROP INDEX OPS.IX_SHIPMENT_EVENT_04 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_06 ONLINE;
DROP TABLE OPS.WRK_TERM_BOARD PURGE;

PROMPT Checks
SELECT object_type, object_name, status FROM dba_objects
 WHERE owner='OPS' AND object_name IN ('GTT_TERM_BOARD','WRK_TERM_BOARD','PKG_EVENT_MAINT','PKG_TERMINAL_BOARD');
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
