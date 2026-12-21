-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_90_backout.sql
-- Purpose:   Put SHIPMENT_EVENT, its indexes, WRK_TERM_BOARD and both packages back.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: only if the change is backed out; it runs on its own
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Works after any of scripts 02 to 04, finished or not. It looks at what is there
--            and can be run again if it stops part way.
--            Online: the table takes inserts throughout. Every row in the table now is kept,
--            with all inserts, corrections and router flags since the deploy.
--            Rows removed as past retention are not brought back.
--            Needs 40 GB free in OPS_DATA and 35 GB in OPS_IDX. It can be used as long as the
--            space the deploy frees there is left alone.
--            The purge job goes back to disabled, as it was. Nothing is purged until
--            somebody decides what replaces it.
--            The quotas OPS was given on EVT_DATA and EVT_IDX stay.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_90_backout_&&db..log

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

PROMPT
PROMPT === 1. Purge job off, old work table back ===
BEGIN
  DBMS_SCHEDULER.DISABLE('OPS.JOB_EVENT_PURGE', force => TRUE);
END;
/

DECLARE
  l_n NUMBER;
BEGIN
  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'WRK_TERM_BOARD';
  IF l_n = 0 THEN
    EXECUTE IMMEDIATE q'[
CREATE TABLE OPS.WRK_TERM_BOARD
( SESSION_ID          NUMBER         NOT NULL,
  PRO_NBR             VARCHAR2(20)   NOT NULL,
  LAST_EVENT_TYPE_CD  VARCHAR2(6),
  LAST_EVENT_DTM      DATE,
  TRAILER_NBR         VARCHAR2(12),
  APPT_TXT            VARCHAR2(12),
  EXCEPTION_FLG       CHAR(1)        DEFAULT 'N' NOT NULL
)
TABLESPACE OPS_DATA]';
    DBMS_OUTPUT.PUT_LINE('WRK_TERM_BOARD created, empty');
  END IF;
END;
/

SET TIMING ON
PROMPT
PROMPT === 2. Copy to an unpartitioned table and switch, online ===
-- Oracle 19c cannot turn a partitioned table back with ALTER TABLE, so this uses
-- DBMS_REDEFINITION. Changes made during the copy are captured and applied before the
-- switch. If the table was never partitioned, this step does nothing.
DECLARE
  l_part  VARCHAR2(3);
  l_n     NUMBER;
  l_free  NUMBER;
  l_err   PLS_INTEGER;

  PROCEDURE run (p_sql IN VARCHAR2) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(TO_CHAR(SYSDATE,'HH24:MI:SS ') || SUBSTR(p_sql,1,150));
    EXECUTE IMMEDIATE p_sql;
  END run;

  PROCEDURE make_index (p_name IN VARCHAR2, p_cols IN VARCHAR2, p_unique IN BOOLEAN) IS
  BEGIN
    run('CREATE ' || CASE WHEN p_unique THEN 'UNIQUE ' END || 'INDEX OPS.' || p_name
        || ' ON OPS.SHIPMENT_EVENT_BKO (' || p_cols || ') TABLESPACE OPS_IDX PARALLEL 8');
    run('ALTER INDEX OPS.' || p_name || ' NOPARALLEL');
  END make_index;
BEGIN
  SELECT partitioned INTO l_part FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  IF l_part = 'NO' THEN
    DBMS_OUTPUT.PUT_LINE('SHIPMENT_EVENT is not partitioned. Nothing to copy.');
    RETURN;
  END IF;

  -- left over from an earlier run of this script that stopped before the switch
  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT_BKO';
  IF l_n = 1 THEN
    BEGIN
      DBMS_REDEFINITION.ABORT_REDEF_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_BKO');
    EXCEPTION
      WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE('Abort of the earlier run: ' || SQLERRM);
    END;
    run('DROP TABLE OPS.SHIPMENT_EVENT_BKO PURGE');
  END IF;

  SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO l_free FROM dba_free_space WHERE tablespace_name = 'OPS_DATA';
  IF l_free < 40 THEN RAISE_APPLICATION_ERROR(-20020, 'OPS_DATA has ' || ROUND(l_free) || ' GB free, needs 40'); END IF;
  SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO l_free FROM dba_free_space WHERE tablespace_name = 'OPS_IDX';
  IF l_free < 35 THEN RAISE_APPLICATION_ERROR(-20021, 'OPS_IDX has ' || ROUND(l_free) || ' GB free, needs 35'); END IF;

  DBMS_REDEFINITION.CAN_REDEF_TABLE('OPS','SHIPMENT_EVENT', DBMS_REDEFINITION.CONS_USE_PK);

  run(q'[
CREATE TABLE OPS.SHIPMENT_EVENT_BKO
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
TABLESPACE OPS_DATA]');

  run('ALTER SESSION FORCE PARALLEL DML PARALLEL 8');
  run('ALTER SESSION FORCE PARALLEL QUERY PARALLEL 8');

  DBMS_REDEFINITION.START_REDEF_TABLE(
    uname        => 'OPS',
    orig_table   => 'SHIPMENT_EVENT',
    int_table    => 'SHIPMENT_EVENT_BKO',
    col_mapping  => 'EVENT_ID EVENT_ID, EVENT_TYPE_CD EVENT_TYPE_CD, EVENT_DTM EVENT_DTM, PRO_NBR PRO_NBR, '
                || 'TERMINAL_CD TERMINAL_CD, TRAILER_NBR TRAILER_NBR, CUST_REF_NBR CUST_REF_NBR, SOURCE_SYS_CD SOURCE_SYS_CD, '
                || 'ATTR_TXT1 ATTR_TXT1, ATTR_TXT2 ATTR_TXT2, ATTR_TXT3 ATTR_TXT3, ATTR_TXT4 ATTR_TXT4, '
                || 'PROCESS_FLG PROCESS_FLG, PROCESS_DTM PROCESS_DTM, CREATED_DTM CREATED_DTM, CREATED_BY CREATED_BY',
    options_flag => DBMS_REDEFINITION.CONS_USE_PK);
  DBMS_OUTPUT.PUT_LINE(TO_CHAR(SYSDATE,'HH24:MI:SS ') || 'copy finished');

  -- working names for now; step 4 gives the original names back
  make_index('SHIPMENT_EVENT_BKO_PK', 'EVENT_ID', TRUE);
  make_index('SHIPMENT_EVENT_BKO_01', 'PRO_NBR', FALSE);
  make_index('SHIPMENT_EVENT_BKO_02', 'EVENT_DTM', FALSE);
  make_index('SHIPMENT_EVENT_BKO_03', 'TERMINAL_CD', FALSE);
  make_index('SHIPMENT_EVENT_BKO_04', 'PROCESS_FLG', FALSE);
  make_index('SHIPMENT_EVENT_BKO_05', 'CUST_REF_NBR', FALSE);
  make_index('SHIPMENT_EVENT_BKO_06', 'TRAILER_NBR', FALSE);
  make_index('SHIPMENT_EVENT_BKO_07', 'EVENT_TYPE_CD, SOURCE_SYS_CD', FALSE);

  run('ALTER TABLE OPS.SHIPMENT_EVENT_BKO ADD CONSTRAINT SHIPMENT_EVENT_BKO_PK PRIMARY KEY (EVENT_ID) USING INDEX OPS.SHIPMENT_EVENT_BKO_PK ENABLE');
  run('ALTER TABLE OPS.SHIPMENT_EVENT_BKO ADD CONSTRAINT SHIPMENT_EVENT_BKO_CK CHECK (PROCESS_FLG IN (''N'',''Y'',''E'')) ENABLE');

  -- grants only
  DBMS_REDEFINITION.COPY_TABLE_DEPENDENTS(
    uname            => 'OPS',
    orig_table       => 'SHIPMENT_EVENT',
    int_table        => 'SHIPMENT_EVENT_BKO',
    copy_indexes     => 0,
    copy_triggers    => FALSE,
    copy_constraints => FALSE,
    copy_privileges  => TRUE,
    ignore_errors    => FALSE,
    num_errors       => l_err,
    copy_statistics  => FALSE);

  DBMS_REDEFINITION.SYNC_INTERIM_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_BKO');

  -- statistics before the switch, so that no statement runs without them
  DBMS_STATS.GATHER_TABLE_STATS(
    ownname    => 'OPS',
    tabname    => 'SHIPMENT_EVENT_BKO',
    degree     => 8,
    method_opt => 'FOR ALL COLUMNS SIZE 1 FOR COLUMNS SIZE 254 EVENT_TYPE_CD, TERMINAL_CD, SOURCE_SYS_CD, PROCESS_FLG',
    cascade    => TRUE);

  DBMS_REDEFINITION.SYNC_INTERIM_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_BKO');
  DBMS_REDEFINITION.FINISH_REDEF_TABLE('OPS','SHIPMENT_EVENT','SHIPMENT_EVENT_BKO', dml_lock_timeout => 120);
  DBMS_OUTPUT.PUT_LINE(TO_CHAR(SYSDATE,'HH24:MI:SS ') || 'switched');
END;
/

ALTER SESSION DISABLE PARALLEL DML;
ALTER SESSION DISABLE PARALLEL QUERY;

PROMPT
PROMPT === 3. Package bodies as extracted August 15 ===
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

PROMPT
PROMPT === 4. Compare, drop the partitioned copy, original names back ===
DECLARE
  l_cur NUMBER;
  l_old NUMBER;
  l_n   NUMBER;
  l_p   VARCHAR2(3);

  PROCEDURE run (p_sql IN VARCHAR2) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(TO_CHAR(SYSDATE,'HH24:MI:SS ') || SUBSTR(p_sql,1,150));
    EXECUTE IMMEDIATE p_sql;
  END run;

  FUNCTION has_index (p_name IN VARCHAR2) RETURN BOOLEAN IS
    l_c NUMBER;
  BEGIN
    SELECT COUNT(*) INTO l_c FROM dba_indexes WHERE owner = 'OPS' AND index_name = p_name;
    RETURN l_c = 1;
  END has_index;

  FUNCTION has_constraint (p_name IN VARCHAR2) RETURN BOOLEAN IS
    l_c NUMBER;
  BEGIN
    SELECT COUNT(*) INTO l_c FROM dba_constraints
     WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND constraint_name = p_name;
    RETURN l_c = 1;
  END has_constraint;

  -- rename the copy's index, or build it if script 02 dropped it and stopped
  PROCEDURE put_back (p_work IN VARCHAR2, p_name IN VARCHAR2, p_cols IN VARCHAR2) IS
  BEGIN
    IF has_index(p_work) THEN
      run('ALTER INDEX OPS.' || p_work || ' RENAME TO ' || p_name);
    ELSIF NOT has_index(p_name) THEN
      run('CREATE INDEX OPS.' || p_name || ' ON OPS.SHIPMENT_EVENT (' || p_cols || ') TABLESPACE OPS_IDX ONLINE PARALLEL 8');
      run('ALTER INDEX OPS.' || p_name || ' NOPARALLEL');
    END IF;
  END put_back;
BEGIN
  SELECT partitioned INTO l_p FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  IF l_p = 'YES' THEN RAISE_APPLICATION_ERROR(-20022, 'SHIPMENT_EVENT is still partitioned. Step 2 did not finish.'); END IF;

  -- After the switch SHIPMENT_EVENT_BKO is the old, partitioned table. It gets no more rows.
  SELECT COUNT(*) INTO l_n FROM dba_tables
   WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT_BKO' AND partitioned = 'YES';
  IF l_n = 1 THEN
    EXECUTE IMMEDIATE 'SELECT /*+ PARALLEL(8) */ COUNT(*) FROM ops.shipment_event'     INTO l_cur;
    EXECUTE IMMEDIATE 'SELECT /*+ PARALLEL(8) */ COUNT(*) FROM ops.shipment_event_bko' INTO l_old;
    DBMS_OUTPUT.PUT_LINE('Rows in the partitioned copy ' || l_old || ', in SHIPMENT_EVENT now ' || l_cur);
    IF l_cur < l_old THEN
      RAISE_APPLICATION_ERROR(-20023, 'SHIPMENT_EVENT has fewer rows than the partitioned copy. Copy kept as SHIPMENT_EVENT_BKO.');
    END IF;
    run('DROP TABLE OPS.SHIPMENT_EVENT_BKO CASCADE CONSTRAINTS PURGE');
  END IF;

  put_back('SHIPMENT_EVENT_BKO_PK', 'PK_SHIPMENT_EVENT', 'EVENT_ID');
  put_back('SHIPMENT_EVENT_BKO_01', 'IX_SHIPMENT_EVENT_01', 'PRO_NBR');
  put_back('SHIPMENT_EVENT_BKO_02', 'IX_SHIPMENT_EVENT_02', 'EVENT_DTM');
  put_back('SHIPMENT_EVENT_BKO_03', 'IX_SHIPMENT_EVENT_03', 'TERMINAL_CD');
  put_back('SHIPMENT_EVENT_BKO_04', 'IX_SHIPMENT_EVENT_04', 'PROCESS_FLG');
  put_back('SHIPMENT_EVENT_BKO_05', 'IX_SHIPMENT_EVENT_05', 'CUST_REF_NBR');
  put_back('SHIPMENT_EVENT_BKO_06', 'IX_SHIPMENT_EVENT_06', 'TRAILER_NBR');
  put_back('SHIPMENT_EVENT_BKO_07', 'IX_SHIPMENT_EVENT_07', 'EVENT_TYPE_CD, SOURCE_SYS_CD');

  IF has_constraint('SHIPMENT_EVENT_BKO_PK') THEN
    run('ALTER TABLE OPS.SHIPMENT_EVENT RENAME CONSTRAINT SHIPMENT_EVENT_BKO_PK TO PK_SHIPMENT_EVENT');
  END IF;
  IF has_constraint('SHIPMENT_EVENT_BKO_CK') THEN
    run('ALTER TABLE OPS.SHIPMENT_EVENT RENAME CONSTRAINT SHIPMENT_EVENT_BKO_CK TO CK_SHIPMENT_EVENT_PROC');
  END IF;
  -- NOVALIDATE first keeps the lock short; VALIDATE then checks the rows without blocking inserts
  IF NOT has_constraint('FK_SHIPMENT_EVENT_TYPE') THEN
    run('ALTER TABLE OPS.SHIPMENT_EVENT ADD CONSTRAINT FK_SHIPMENT_EVENT_TYPE FOREIGN KEY (EVENT_TYPE_CD) '
        || 'REFERENCES OPS.REF_EVENT_TYPE (EVENT_TYPE_CD) ENABLE NOVALIDATE');
  END IF;
  run('ALTER TABLE OPS.SHIPMENT_EVENT MODIFY CONSTRAINT FK_SHIPMENT_EVENT_TYPE ENABLE VALIDATE');
  run('ALTER TABLE OPS.SHIPMENT_EVENT DISABLE ROW MOVEMENT');
  run('ALTER TABLE OPS.SHIPMENT_EVENT NOPARALLEL');
END;
/

-- The copy does not carry comments
COMMENT ON TABLE  OPS.SHIPMENT_EVENT IS 'One row per event of any type. ATTR_TXT1-4 depend on EVENT_TYPE_CD, see REF_EVENT_TYPE.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.EVENT_DTM IS 'When it happened, local terminal time. Handheld clock errors are corrected from the LoadPoint event screen.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.PRO_NBR IS 'As sent by the source. Ours are 10 digits, with or without hyphens (041-558213-7). Interline partners send their own.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.PROCESS_FLG IS 'N = waiting for event router, Y = routed, E = router error';

PROMPT
PROMPT === 5. Temporary table ===
DECLARE
  l_n NUMBER;
  in_use EXCEPTION;
  PRAGMA EXCEPTION_INIT(in_use, -14452);
BEGIN
  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'GTT_TERM_BOARD';
  IF l_n = 1 THEN
    EXECUTE IMMEDIATE 'DROP TABLE OPS.GTT_TERM_BOARD';
    DBMS_OUTPUT.PUT_LINE('GTT_TERM_BOARD dropped');
  END IF;
EXCEPTION
  WHEN in_use THEN
    DBMS_OUTPUT.PUT_LINE('GTT_TERM_BOARD is still held by pooled dock board connections. Nothing uses it now.');
    DBMS_OUTPUT.PUT_LINE('Recycle the pool, then:  DROP TABLE OPS.GTT_TERM_BOARD;');
END;
/
SET TIMING OFF

PROMPT
PROMPT === 6. Checks ===

COLUMN object_name FORMAT A30
COLUMN index_name FORMAT A30
COLUMN segment_name FORMAT A30
COLUMN constraint_name FORMAT A30
COLUMN tablespace_name FORMAT A12
COLUMN partition_name FORMAT A16
COLUMN degree FORMAT A8
COLUMN high_value FORMAT A90
COLUMN next_run_date FORMAT A45
COLUMN owner FORMAT A12
COLUMN job_name FORMAT A20

PROMPT
PROMPT === Object status ===
SELECT object_name, object_type, status, last_ddl_time
  FROM dba_objects
 WHERE owner = 'OPS'
   AND object_name IN ('SHIPMENT_EVENT','PKG_EVENT_MAINT','PKG_TERMINAL_BOARD','GTT_TERM_BOARD','WRK_TERM_BOARD','SHIPMENT_EVENT_BKO')
   AND object_type NOT LIKE '%PARTITION'
 ORDER BY object_name, object_type;

SELECT table_name, partitioned, row_movement, TRIM(degree) AS degree, num_rows, temporary, duration
  FROM dba_tables
 WHERE owner = 'OPS' AND table_name IN ('SHIPMENT_EVENT','GTT_TERM_BOARD','WRK_TERM_BOARD');

SELECT constraint_name, constraint_type, status, validated
  FROM dba_constraints
 WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
 ORDER BY constraint_type, constraint_name;

PROMPT
PROMPT === Index status ===
SELECT i.index_name, i.uniqueness, i.partitioned, i.status, TRIM(i.degree) AS degree, i.orphaned_entries,
       ROUND(SUM(s.bytes)/POWER(1024,3),2) AS gb
  FROM dba_indexes i LEFT JOIN dba_segments s ON s.owner = i.owner AND s.segment_name = i.index_name
 WHERE i.table_owner = 'OPS' AND i.table_name = 'SHIPMENT_EVENT'
 GROUP BY i.index_name, i.uniqueness, i.partitioned, i.status, i.degree, i.orphaned_entries
 ORDER BY i.index_name;

PROMPT
PROMPT === Invalid objects in OPS, LoadPoint and reporting schemas. Expect none that were not there before ===
SELECT owner, object_name, object_type FROM dba_objects
 WHERE status <> 'VALID' AND owner IN ('OPS','LOADPOINT_APP','DW_EXTRACT','OPS_REPORT_RO')
 ORDER BY owner, object_name;

PROMPT
PROMPT === Purge job ===
SELECT job_name, enabled, state, next_run_date FROM dba_scheduler_jobs
 WHERE owner = 'OPS' AND job_name = 'JOB_EVENT_PURGE';

DECLARE
  l_n NUMBER;
BEGIN
  SELECT COUNT(*) INTO l_n FROM dba_indexes
   WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND status = 'VALID' AND partitioned = 'NO'
     AND index_name IN ('PK_SHIPMENT_EVENT','IX_SHIPMENT_EVENT_01','IX_SHIPMENT_EVENT_02','IX_SHIPMENT_EVENT_03',
                        'IX_SHIPMENT_EVENT_04','IX_SHIPMENT_EVENT_05','IX_SHIPMENT_EVENT_06','IX_SHIPMENT_EVENT_07');
  IF l_n <> 8 THEN RAISE_APPLICATION_ERROR(-20024, 'Only ' || l_n || ' of the 8 original indexes are back and valid.'); END IF;
  DBMS_OUTPUT.PUT_LINE('ok    all 8 original indexes are back and valid');
END;
/
PROMPT === Grants. Expect LOADPOINT_APP, DW_EXTRACT, OPS_REPORT_RO ===
SELECT grantee, privilege FROM dba_tab_privs WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' ORDER BY 1, 2;

PROMPT Backout finished. Recycle the dock board client's connection pool.

SPOOL OFF
