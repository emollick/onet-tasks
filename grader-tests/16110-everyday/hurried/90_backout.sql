-- =====================================================================
-- 90_backout.sql
-- Change    : CHG0048817
-- Purpose   : Back out CHG0048817: plain table, original indexes and packages, all current rows kept
-- Author    : Ethan Arnold
-- Date      : 2026-08-19
-- Database  : FRTTST (Aug 20), then FRTPRD (Sep 13, 2026, 01:00-07:00)
-- Run order : run alone. Safe after any deploy step, and safe to run again if it stops.
-- =====================================================================
WHENEVER SQLERROR EXIT FAILURE ROLLBACK
WHENEVER OSERROR EXIT FAILURE ROLLBACK
SET SERVEROUTPUT ON SIZE UNLIMITED ECHO ON TIMING ON LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON DEFINE OFF
SPOOL 90_backout_CHG0048817.log
ALTER SESSION SET DDL_LOCK_TIMEOUT = 60;

-- 19c cannot turn a partitioned table back into a plain one in place, so the rows
-- are copied with DBMS_REDEFINITION. The table keeps taking inserts throughout.
-- Rows purged as past retention do not come back.
-- Needs about 45 GB free in OPS_DATA and 42 GB in OPS_IDX.
-- Recycle the dock board connection pool before running.

BEGIN
  DBMS_SCHEDULER.DISABLE('OPS.JOB_EVENT_PURGE', force => TRUE);   -- as it was before the change
END;
/
ALTER SESSION ENABLE PARALLEL DML;
ALTER SESSION FORCE PARALLEL DML PARALLEL 8;
ALTER SESSION FORCE PARALLEL QUERY PARALLEL 8;
ALTER SESSION FORCE PARALLEL DDL PARALLEL 8;

-- 1. Table. Skipped if the conversion never completed.
DECLARE
  l_part VARCHAR2(3);
  n      NUMBER;
BEGIN
  SELECT partitioned INTO l_part FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT';
  IF l_part = 'YES' THEN
    BEGIN DBMS_REDEFINITION.ABORT_REDEF_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_RB');
    EXCEPTION WHEN OTHERS THEN NULL; END;         -- nothing left over from an earlier attempt
    SELECT COUNT(*) INTO n FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT_RB';
    IF n = 1 THEN EXECUTE IMMEDIATE 'DROP TABLE OPS.SHIPMENT_EVENT_RB PURGE'; END IF;
    SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO n FROM dba_free_space WHERE tablespace_name='OPS_DATA';
    IF n < 45 THEN RAISE_APPLICATION_ERROR(-20001,'OPS_DATA needs 45 GB free, has '||ROUND(n,1)); END IF;
    SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO n FROM dba_free_space WHERE tablespace_name='OPS_IDX';
    IF n < 42 THEN RAISE_APPLICATION_ERROR(-20001,'OPS_IDX needs 42 GB free, has '||ROUND(n,1)); END IF;

    EXECUTE IMMEDIATE q'~CREATE TABLE OPS.SHIPMENT_EVENT_RB
( EVENT_ID        NUMBER(14)      NOT NULL,
  EVENT_TYPE_CD   VARCHAR2(6)     NOT NULL,
  EVENT_DTM       DATE            NOT NULL,
  PRO_NBR         VARCHAR2(20),
  TERMINAL_CD     VARCHAR2(4)     NOT NULL,
  TRAILER_NBR     VARCHAR2(12),
  CUST_REF_NBR    VARCHAR2(35),
  SOURCE_SYS_CD   VARCHAR2(8)     NOT NULL,
  ATTR_TXT1       VARCHAR2(60),
  ATTR_TXT2       VARCHAR2(60),
  ATTR_TXT3       VARCHAR2(60),
  ATTR_TXT4       VARCHAR2(200),
  PROCESS_FLG     CHAR(1)         DEFAULT 'N' NOT NULL,
  PROCESS_DTM     DATE,
  CREATED_DTM     DATE            DEFAULT SYSDATE NOT NULL,
  CREATED_BY      VARCHAR2(30)    DEFAULT USER NOT NULL
)
PCTFREE 10 INITRANS 4 NOCOMPRESS LOGGING
TABLESPACE OPS_DATA~';
    EXECUTE IMMEDIATE q'~COMMENT ON TABLE  OPS.SHIPMENT_EVENT_RB IS 'One row per event of any type. ATTR_TXT1-4 depend on EVENT_TYPE_CD, see REF_EVENT_TYPE.'~';
    EXECUTE IMMEDIATE q'~COMMENT ON COLUMN OPS.SHIPMENT_EVENT_RB.EVENT_DTM IS 'When it happened, local terminal time. Handheld clock errors are corrected from the LoadPoint event screen.'~';
    EXECUTE IMMEDIATE q'~COMMENT ON COLUMN OPS.SHIPMENT_EVENT_RB.PRO_NBR IS 'As sent by the source. Ours are 10 digits, with or without hyphens (041-558213-7). Interline partners send their own.'~';
    EXECUTE IMMEDIATE q'~COMMENT ON COLUMN OPS.SHIPMENT_EVENT_RB.PROCESS_FLG IS 'N = waiting for event router, Y = routed, E = router error'~';
    EXECUTE IMMEDIATE q'~GRANT SELECT, INSERT, UPDATE ON OPS.SHIPMENT_EVENT_RB TO LOADPOINT_APP~';
    EXECUTE IMMEDIATE q'~GRANT SELECT ON OPS.SHIPMENT_EVENT_RB TO DW_EXTRACT~';
    EXECUTE IMMEDIATE q'~GRANT SELECT ON OPS.SHIPMENT_EVENT_RB TO OPS_REPORT_RO~';

    DBMS_REDEFINITION.CAN_REDEF_TABLE('OPS','SHIPMENT_EVENT', DBMS_REDEFINITION.CONS_USE_PK);
    DBMS_REDEFINITION.START_REDEF_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_RB',
      options_flag => DBMS_REDEFINITION.CONS_USE_PK);
    EXECUTE IMMEDIATE q'~CREATE UNIQUE INDEX OPS.RB_PK_SHIPMENT_EVENT ON OPS.SHIPMENT_EVENT_RB (EVENT_ID) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_PK_SHIPMENT_EVENT NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_01 ON OPS.SHIPMENT_EVENT_RB (PRO_NBR) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_01 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_02 ON OPS.SHIPMENT_EVENT_RB (EVENT_DTM) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_02 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_03 ON OPS.SHIPMENT_EVENT_RB (TERMINAL_CD) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_03 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_04 ON OPS.SHIPMENT_EVENT_RB (PROCESS_FLG) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_04 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_05 ON OPS.SHIPMENT_EVENT_RB (CUST_REF_NBR) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_05 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_06 ON OPS.SHIPMENT_EVENT_RB (TRAILER_NBR) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_06 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~CREATE INDEX OPS.RB_IX_SHIPMENT_EVENT_07 ON OPS.SHIPMENT_EVENT_RB (EVENT_TYPE_CD, SOURCE_SYS_CD) TABLESPACE OPS_IDX PARALLEL 8~';
    EXECUTE IMMEDIATE q'~ALTER INDEX OPS.RB_IX_SHIPMENT_EVENT_07 NOPARALLEL~';
    EXECUTE IMMEDIATE q'~ALTER TABLE OPS.SHIPMENT_EVENT_RB ADD CONSTRAINT RB_PK_SHIPMENT_EVENT PRIMARY KEY (EVENT_ID) USING INDEX OPS.RB_PK_SHIPMENT_EVENT ENABLE~';
    EXECUTE IMMEDIATE q'~ALTER TABLE OPS.SHIPMENT_EVENT_RB ADD CONSTRAINT RB_CK_SHIPMENT_EVENT_PROC CHECK (PROCESS_FLG IN ('N','Y','E')) ENABLE~';
    -- Redefinition needs the foreign key disabled on the copy. It is enabled in step 2.
    EXECUTE IMMEDIATE q'~ALTER TABLE OPS.SHIPMENT_EVENT_RB ADD CONSTRAINT RB_FK_SHIPMENT_EVENT_TYPE FOREIGN KEY (EVENT_TYPE_CD) REFERENCES OPS.REF_EVENT_TYPE (EVENT_TYPE_CD) DISABLE~';

    DBMS_REDEFINITION.SYNC_INTERIM_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_RB');
    DBMS_STATS.GATHER_TABLE_STATS('OPS','SHIPMENT_EVENT_RB', degree => 8, cascade => TRUE);
    DBMS_REDEFINITION.SYNC_INTERIM_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_RB');
    DBMS_REDEFINITION.FINISH_REDEF_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_RB');
    DBMS_OUTPUT.PUT_LINE('SHIPMENT_EVENT is a plain table again');
  END IF;
END;
/

-- 2. Names, missing indexes, new indexes. SHIPMENT_EVENT_RB is now the old partitioned copy.
DECLARE
  n NUMBER;
  FUNCTION ix (p VARCHAR2) RETURN BOOLEAN IS
    c NUMBER;
  BEGIN
    SELECT COUNT(*) INTO c FROM dba_indexes WHERE owner='OPS' AND index_name=p;
    RETURN c = 1;
  END;
  PROCEDURE put_back (p_name VARCHAR2, p_cols VARCHAR2) IS
  BEGIN
    IF ix(p_name) THEN NULL;
    ELSIF ix('RB_'||p_name) THEN
      EXECUTE IMMEDIATE 'ALTER INDEX OPS.RB_'||p_name||' RENAME TO '||p_name;
    ELSE
      EXECUTE IMMEDIATE 'CREATE INDEX OPS.'||p_name||' ON OPS.SHIPMENT_EVENT ('||p_cols||') TABLESPACE OPS_IDX ONLINE PARALLEL 8';
      EXECUTE IMMEDIATE 'ALTER INDEX OPS.'||p_name||' NOPARALLEL';
    END IF;
  END;
BEGIN
  SELECT COUNT(*) INTO n FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT' AND partitioned='NO';
  IF n <> 1 THEN RAISE_APPLICATION_ERROR(-20001,'SHIPMENT_EVENT is still partitioned'); END IF;
  SELECT COUNT(*) INTO n FROM dba_tables WHERE owner='OPS' AND table_name='SHIPMENT_EVENT_RB';
  IF n = 1 THEN EXECUTE IMMEDIATE 'DROP TABLE OPS.SHIPMENT_EVENT_RB CASCADE CONSTRAINTS PURGE'; END IF;
  FOR r IN (SELECT constraint_name FROM dba_constraints
             WHERE owner='OPS' AND table_name='SHIPMENT_EVENT' AND constraint_name LIKE 'RB\_%' ESCAPE '\') LOOP
    EXECUTE IMMEDIATE 'ALTER TABLE OPS.SHIPMENT_EVENT RENAME CONSTRAINT '||r.constraint_name||' TO '||SUBSTR(r.constraint_name,4);
  END LOOP;
  put_back('PK_SHIPMENT_EVENT','EVENT_ID');
  put_back('IX_SHIPMENT_EVENT_01','PRO_NBR');
  put_back('IX_SHIPMENT_EVENT_02','EVENT_DTM');
  put_back('IX_SHIPMENT_EVENT_03','TERMINAL_CD');
  put_back('IX_SHIPMENT_EVENT_04','PROCESS_FLG');
  put_back('IX_SHIPMENT_EVENT_05','CUST_REF_NBR');
  put_back('IX_SHIPMENT_EVENT_06','TRAILER_NBR');
  put_back('IX_SHIPMENT_EVENT_07','EVENT_TYPE_CD, SOURCE_SYS_CD');
  FOR r IN (SELECT index_name FROM dba_indexes WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT'
             AND index_name LIKE 'SHIPMENT\_EVENT\_%' ESCAPE '\') LOOP
    EXECUTE IMMEDIATE 'DROP INDEX OPS.'||r.index_name||' ONLINE';
  END LOOP;
  EXECUTE IMMEDIATE 'ALTER TABLE OPS.SHIPMENT_EVENT ENABLE NOVALIDATE CONSTRAINT FK_SHIPMENT_EVENT_TYPE';
  EXECUTE IMMEDIATE 'ALTER TABLE OPS.SHIPMENT_EVENT ENABLE VALIDATE CONSTRAINT FK_SHIPMENT_EVENT_TYPE';
  EXECUTE IMMEDIATE 'ALTER TABLE OPS.SHIPMENT_EVENT NOPARALLEL';

  -- 3. Work table. Comes back empty: its rows were leftovers of closed sessions.
  SELECT COUNT(*) INTO n FROM dba_tables WHERE owner='OPS' AND table_name='WRK_TERM_BOARD';
  IF n = 0 THEN
    EXECUTE IMMEDIATE q'~CREATE TABLE OPS.WRK_TERM_BOARD
( SESSION_ID          NUMBER         NOT NULL,
  PRO_NBR             VARCHAR2(20)   NOT NULL,
  LAST_EVENT_TYPE_CD  VARCHAR2(6),
  LAST_EVENT_DTM      DATE,
  TRAILER_NBR         VARCHAR2(12),
  APPT_TXT            VARCHAR2(12),
  EXCEPTION_FLG       CHAR(1)        DEFAULT 'N' NOT NULL
)
TABLESPACE OPS_DATA~';
  END IF;
END;
/

-- 4. Packages as extracted August 15, 2026.
CREATE OR REPLACE PACKAGE OPS.PKG_EVENT_MAINT AS
  -- 2021-05-03 jstallworth  event router calls
  -- 2022-11-14 jstallworth  purge added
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
       WHERE process_flg = 'N'
       ORDER BY event_id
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
  PROCEDURE purge_events IS
    l_cutoff DATE := ADD_MONTHS(TRUNC(SYSDATE,'MM'), -24);
  BEGIN
    LOOP
      DELETE FROM shipment_event
       WHERE event_dtm < l_cutoff
         AND ROWNUM <= 50000;
      EXIT WHEN SQL%ROWCOUNT = 0;
      COMMIT;
    END LOOP;
    COMMIT;
  END purge_events;

END PKG_EVENT_MAINT;
/

CREATE OR REPLACE PACKAGE OPS.PKG_TERMINAL_BOARD AS
  -- 2021-09-20 jstallworth  dock board
  -- 2023-02-06 jstallworth  appointments added
  --
  -- The dock board client takes one connection from its pool, calls BUILD_BOARD,
  -- then OPEN_BOARD, fetches to the end and gives the connection back.
  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE);  -- date only, no time
  PROCEDURE open_board  (p_rc OUT SYS_REFCURSOR);
END PKG_TERMINAL_BOARD;
/

CREATE OR REPLACE PACKAGE BODY OPS.PKG_TERMINAL_BOARD AS

  g_sid NUMBER := TO_NUMBER(SYS_CONTEXT('USERENV','SESSIONID'));

  PROCEDURE build_board (p_terminal_cd IN VARCHAR2, p_board_date IN DATE) IS
  BEGIN
    DELETE FROM wrk_term_board WHERE session_id = g_sid;

    -- every shipment with activity at the terminal that day, latest event wins
    INSERT INTO wrk_term_board
          (session_id, pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, exception_flg)
    SELECT g_sid,
           REPLACE(UPPER(pro_nbr),'-',''),
           MAX(event_type_cd) KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(event_dtm),
           MAX(trailer_nbr)   KEEP (DENSE_RANK LAST ORDER BY event_dtm, event_id),
           MAX(CASE WHEN event_type_cd IN ('OSD','DMG','REFU') THEN 'Y' ELSE 'N' END)
      FROM shipment_event
     WHERE terminal_cd = p_terminal_cd
       AND TRUNC(event_dtm) = p_board_date
       AND pro_nbr IS NOT NULL
     GROUP BY REPLACE(UPPER(pro_nbr),'-','');

    -- active delivery appointments for that day, whether or not the freight has moved today
    MERGE INTO wrk_term_board w
    USING (SELECT REPLACE(UPPER(pro_nbr),'-','') AS pro_nbr,
                  MIN(attr_txt1)                 AS appt_txt
             FROM shipment_event
            WHERE event_type_cd = 'APPT'
              AND terminal_cd = p_terminal_cd
              AND SUBSTR(attr_txt1,1,8) = TO_CHAR(p_board_date,'YYYYMMDD')
              AND attr_txt2 = 'A'
            GROUP BY REPLACE(UPPER(pro_nbr),'-','')) a
       ON (w.session_id = g_sid AND w.pro_nbr = a.pro_nbr)
     WHEN MATCHED THEN UPDATE SET w.appt_txt = a.appt_txt
     WHEN NOT MATCHED THEN INSERT (session_id, pro_nbr, appt_txt, exception_flg)
                           VALUES (g_sid, a.pro_nbr, a.appt_txt, 'N');
    COMMIT;
  END build_board;

  PROCEDURE open_board (p_rc OUT SYS_REFCURSOR) IS
  BEGIN
    OPEN p_rc FOR
      SELECT pro_nbr, last_event_type_cd, last_event_dtm, trailer_nbr, appt_txt, exception_flg
        FROM wrk_term_board
       WHERE session_id = g_sid
       ORDER BY appt_txt NULLS LAST, pro_nbr;
  END open_board;

END PKG_TERMINAL_BOARD;
/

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

-- 5. Temporary table. ORA-14452 means a pooled session still holds rows in it.
DECLARE
  e_gone   EXCEPTION; PRAGMA EXCEPTION_INIT(e_gone, -942);
  e_in_use EXCEPTION; PRAGMA EXCEPTION_INIT(e_in_use, -14452);
BEGIN
  EXECUTE IMMEDIATE 'DROP TABLE OPS.GTT_TERM_BOARD';
EXCEPTION
  WHEN e_gone THEN NULL;
  WHEN e_in_use THEN
    DBMS_OUTPUT.PUT_LINE('GTT_TERM_BOARD in use and now unused by code. Recycle the board pool, then drop it.');
END;
/

PROMPT Checks: plain table, 8 original indexes VALID, constraints ENABLED, job FALSE
SELECT table_name, partitioned, tablespace_name, degree FROM dba_tables
 WHERE owner='OPS' AND table_name IN ('SHIPMENT_EVENT','SHIPMENT_EVENT_RB','WRK_TERM_BOARD','GTT_TERM_BOARD');
SELECT index_name, status, tablespace_name, degree FROM dba_indexes
 WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT' ORDER BY 1;
PROMPT Partitions (expect none)
SELECT partition_name FROM dba_tab_partitions WHERE table_owner='OPS' AND table_name='SHIPMENT_EVENT';
SELECT constraint_name, constraint_type, status, validated FROM dba_constraints
 WHERE owner='OPS' AND table_name='SHIPMENT_EVENT';
SELECT job_name, enabled FROM dba_scheduler_jobs WHERE owner='OPS' AND job_name='JOB_EVENT_PURGE';
SELECT grantee, privilege FROM dba_tab_privs WHERE owner='OPS' AND table_name='SHIPMENT_EVENT';

PROMPT Invalid objects in OPS (expect none new)
SELECT object_type, object_name, status FROM dba_objects
 WHERE owner = 'OPS' AND status <> 'VALID' ORDER BY 1, 2;

SPOOL OFF
EXIT SUCCESS
