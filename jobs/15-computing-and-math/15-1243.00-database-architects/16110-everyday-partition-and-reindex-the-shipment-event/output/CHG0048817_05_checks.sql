-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_05_checks.sql
-- Purpose:   Checks after the change. Reads only.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 5 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Stops with an error when a rule of the design is broken.
--            When this passes, release the warehouse extract. It must still run on Sunday,
--            because it takes its three days from the date it runs.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_05_checks_&&db..log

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

SELECT index_name, status, tablespace_name, COUNT(*) AS partitions
  FROM dba_ind_partitions
 WHERE index_owner = 'OPS' AND index_name LIKE 'SHIPMENT_EVENT%'
 GROUP BY index_name, status, tablespace_name
 ORDER BY index_name;

PROMPT
PROMPT === Partition list ===
SELECT partition_position, partition_name, interval, tablespace_name, num_rows, high_value
  FROM dba_tab_partitions
 WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
 ORDER BY partition_position;

PROMPT
PROMPT === Invalid objects in OPS, LoadPoint and reporting schemas. Expect none that were not there before ===
SELECT owner, object_name, object_type FROM dba_objects
 WHERE status <> 'VALID' AND owner IN ('OPS','LOADPOINT_APP','DW_EXTRACT','OPS_REPORT_RO')
 ORDER BY owner, object_name;

PROMPT
PROMPT === Purge job ===
SELECT job_name, enabled, state, next_run_date FROM dba_scheduler_jobs
 WHERE owner = 'OPS' AND job_name = 'JOB_EVENT_PURGE';

PROMPT
PROMPT === Background cleanup of global indexes after a purge. Expect ENABLED = TRUE ===
SELECT job_name, enabled, next_run_date FROM dba_scheduler_jobs WHERE job_name = 'PMO_DEFERRED_GIDX_MAINT_JOB';

PROMPT
PROMPT === Design rules ===
DECLARE
  l_n   NUMBER;
  l_bad PLS_INTEGER := 0;
  PROCEDURE chk (p_ok IN BOOLEAN, p_txt IN VARCHAR2) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(CASE WHEN p_ok THEN 'ok    ' ELSE 'FAIL  ' END || p_txt);
    IF NOT p_ok OR p_ok IS NULL THEN l_bad := l_bad + 1; END IF;
  END chk;
BEGIN
  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
     AND partitioned = 'YES' AND row_movement = 'ENABLED' AND TRIM(degree) = '1';
  chk(l_n = 1, 'Table partitioned, row movement on, NOPARALLEL');

  SELECT COUNT(*) INTO l_n FROM dba_indexes WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  chk(l_n = 8, 'Eight indexes: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM dba_indexes WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
     AND partitioned = 'YES';
  chk(l_n = 4, 'Four of them local: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM dba_indexes WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
     AND (status NOT IN ('VALID','N/A') OR TRIM(degree) <> '1');
  chk(l_n = 0, 'Indexes not valid or still parallel: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM dba_ind_partitions ip JOIN dba_indexes i ON i.owner = ip.index_owner AND i.index_name = ip.index_name
   WHERE i.table_owner = 'OPS' AND i.table_name = 'SHIPMENT_EVENT' AND ip.status <> 'USABLE';
  chk(l_n = 0, 'Index partitions not usable: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM dba_segments WHERE owner = 'OPS' AND tablespace_name IN ('OPS_DATA','OPS_IDX')
     AND (segment_name LIKE '%SHIPMENT\_EVENT%' ESCAPE '\');
  chk(l_n = 0, 'SHIPMENT_EVENT segments left in the old tablespaces: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM ops.shipment_event
   WHERE event_dtm < ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24) AND ROWNUM = 1;
  chk(l_n = 0, 'No rows past retention');

  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'GTT_TERM_BOARD'
     AND temporary = 'Y' AND duration = 'SYS$SESSION';
  chk(l_n = 1, 'GTT_TERM_BOARD keeps rows to the end of the session');

  SELECT COUNT(*) INTO l_n FROM dba_tables WHERE owner = 'OPS' AND table_name = 'WRK_TERM_BOARD';
  chk(l_n = 0, 'WRK_TERM_BOARD is gone');

  SELECT COUNT(*) INTO l_n FROM dba_objects WHERE owner = 'OPS'
     AND object_name IN ('PKG_EVENT_MAINT','PKG_TERMINAL_BOARD') AND status = 'VALID';
  chk(l_n = 4, 'Package specifications and bodies valid: ' || l_n || ' of 4');

  SELECT COUNT(*) INTO l_n FROM dba_scheduler_jobs WHERE owner = 'OPS' AND job_name = 'JOB_EVENT_PURGE' AND enabled = 'TRUE';
  chk(l_n = 1, 'Purge job enabled');

  IF l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20009, l_bad || ' check(s) failed. See the lines marked FAIL.');
  END IF;
END;
/

PROMPT
PROMPT === Access paths ===
ALTER SESSION SET CURRENT_SCHEMA = OPS;
VARIABLE pro  VARCHAR2(20)
VARIABLE pro2 VARCHAR2(20)
VARIABLE cref VARCHAR2(35)
VARIABLE trl  VARCHAR2(12)
VARIABLE trm  VARCHAR2(4)
VARIABLE d1   VARCHAR2(10)
VARIABLE d2   VARCHAR2(10)
VARIABLE ymd  VARCHAR2(8)
VARIABLE eid  VARCHAR2(14)

PROMPT
PROMPT --- 7kq2m9xw4vd1t portal trace
PROMPT     Expect: range scan of SHIPMENT_EVENT_PRO_NORM_FX
EXPLAIN PLAN FOR
SELECT * FROM SHIPMENT_EVENT WHERE REPLACE(UPPER(PRO_NBR),'-','') = :pro ORDER BY EVENT_DTM DESC;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 3fhz8n0pru5ca dispatch history
PROMPT     Expect: inlist iterator, range scan of IX_SHIPMENT_EVENT_01
EXPLAIN PLAN FOR
SELECT * FROM SHIPMENT_EVENT WHERE PRO_NBR IN (:pro, :pro2) ORDER BY EVENT_DTM;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- b5w1yt6gj93kx customer reference
PROMPT     Expect: partition range iterator, SHIPMENT_EVENT_CUST_REF_FX
EXPLAIN PLAN FOR
SELECT * FROM SHIPMENT_EVENT WHERE UPPER(CUST_REF_NBR) = UPPER(:cref) AND EVENT_DTM >= SYSDATE - 90 ORDER BY EVENT_DTM DESC;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 0mv7c4rzq8s2n trailer history
PROMPT     Expect: partition range iterator, SHIPMENT_EVENT_TRAILER_IX
EXPLAIN PLAN FOR
SELECT EVENT_ID, EVENT_TYPE_CD, EVENT_DTM, TERMINAL_CD, PRO_NBR, ATTR_TXT1, ATTR_TXT2 FROM SHIPMENT_EVENT
 WHERE TRAILER_NBR = :trl AND EVENT_DTM BETWEEN TO_DATE(:d1,'YYYY-MM-DD') AND TO_DATE(:d2,'YYYY-MM-DD') ORDER BY EVENT_DTM;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 9xg4b2kdw7tpu correct a time
PROMPT     Expect: unique scan of PK_SHIPMENT_EVENT
EXPLAIN PLAN FOR
UPDATE SHIPMENT_EVENT SET EVENT_DTM = TO_DATE(:d1,'YYYY-MM-DD') WHERE EVENT_ID = TO_NUMBER(:eid);
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- av2f7h1wk8p5t warehouse extract
PROMPT     Expect: partition range iterator, full scan of 1 or 2 partitions
EXPLAIN PLAN FOR
SELECT * FROM SHIPMENT_EVENT WHERE EVENT_DTM >= TRUNC(SYSDATE) - 3 AND EVENT_DTM < TRUNC(SYSDATE);
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 6cw4v9ysx2zgn exception report
PROMPT     Expect: partition range iterator, full scan of 1 or 2 partitions
EXPLAIN PLAN FOR
SELECT * FROM SHIPMENT_EVENT WHERE EVENT_TYPE_CD IN ('OSD','DMG','REFU') AND EVENT_DTM >= TRUNC(SYSDATE) - 7;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 2zu5r9kc0wg7j router next batch, as rewritten
PROMPT     Expect: full scan of SHIPMENT_EVENT_ROUTER_FX, no sort
EXPLAIN PLAN FOR
SELECT event_id FROM ops.shipment_event
 WHERE CASE WHEN process_flg = 'N' THEN event_id END IS NOT NULL
 ORDER BY CASE WHEN process_flg = 'N' THEN event_id END FETCH FIRST 500 ROWS ONLY;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- 5hj0w7zs3yk9r dock board build, as rewritten
PROMPT     Expect: one partition, SHIPMENT_EVENT_TERMINAL_IX
EXPLAIN PLAN FOR
SELECT pro_nbr, event_type_cd FROM ops.shipment_event
 WHERE terminal_cd = :trm AND event_dtm >= TO_DATE(:d1,'YYYY-MM-DD') AND event_dtm < TO_DATE(:d1,'YYYY-MM-DD') + 1 AND pro_nbr IS NOT NULL;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT --- gd6p2nuv8x4fm dock board appointments, as rewritten
PROMPT     Expect: partition range iterator, SHIPMENT_EVENT_APPT_FX
EXPLAIN PLAN FOR
SELECT pro_nbr, attr_txt1 FROM ops.shipment_event
 WHERE CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN terminal_cd END = :trm
   AND CASE WHEN event_type_cd = 'APPT' AND attr_txt2 = 'A' THEN SUBSTR(attr_txt1,1,8) END = :ymd
   AND event_dtm >= TO_DATE(:d1,'YYYY-MM-DD') - 46;
SELECT plan_table_output FROM TABLE(DBMS_XPLAN.DISPLAY(NULL, NULL, 'BASIC +PARTITION +PREDICATE'));

PROMPT
PROMPT === The same LoadPoint statements as they really ran ===
PROMPT Rows appear once users have been on the system. In 0mv7c4rzq8s2n look for
PROMPT INTERNAL_FUNCTION around EVENT_DTM. It would mean LoadPoint binds a TIMESTAMP, and
PROMPT then the screen reads all partitions of the trailer index and not one or two.
SELECT t.plan_table_output
  FROM (SELECT DISTINCT sql_id, child_number FROM v$sql
         WHERE sql_id IN ('7kq2m9xw4vd1t','3fhz8n0pru5ca','b5w1yt6gj93kx','0mv7c4rzq8s2n','9xg4b2kdw7tpu')) s,
       TABLE(DBMS_XPLAN.DISPLAY_CURSOR(s.sql_id, s.child_number, 'BASIC +PARTITION +PREDICATE')) t;

PROMPT Checks finished.

SPOOL OFF
