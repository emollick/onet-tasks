-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_01_precheck.sql
-- Purpose:   Checks before the change. Reads only, changes nothing.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 1 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Run a few days ahead as well as at the start of the window.
--            Stops with an error when something would make script 02 or 03 fail.
--            Section 3 is for a person to read: rows that will be removed, odd dates,
--            and whether the 45-day appointment rule holds in the data.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_01_precheck_&&db..log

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
PROMPT === 1. Blocking checks ===
DECLARE
  l_n        NUMBER;
  l_bad      PLS_INTEGER := 0;
  l_tab_gb   NUMBER;
  l_keep_gb  NUMBER;
  l_drop_gb  NUMBER;
  l_ver      VARCHAR2(30);

  PROCEDURE chk (p_ok IN BOOLEAN, p_txt IN VARCHAR2) IS
  BEGIN
    DBMS_OUTPUT.PUT_LINE(CASE WHEN p_ok THEN 'ok    ' ELSE 'STOP  ' END || p_txt);
    IF NOT p_ok OR p_ok IS NULL THEN l_bad := l_bad + 1; END IF;
  END chk;

  FUNCTION free_gb (p_ts IN VARCHAR2) RETURN NUMBER IS
    l_gb NUMBER;
  BEGIN
    SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO l_gb FROM dba_free_space WHERE tablespace_name = p_ts;
    RETURN ROUND(l_gb,1);
  END free_gb;
BEGIN
  SELECT MAX(version_full) INTO l_ver FROM product_component_version WHERE product LIKE 'Oracle Database%';
  chk(l_ver LIKE '19.%', 'Database version ' || l_ver);

  SELECT COUNT(*) INTO l_n FROM dba_tables
   WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND partitioned = 'NO';
  chk(l_n = 1, 'OPS.SHIPMENT_EVENT exists and is not partitioned');

  -- anything below was not in the August 15 extract and would not survive the backout
  SELECT COUNT(*) INTO l_n FROM dba_triggers WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  chk(l_n = 0, 'Triggers on the table: ' || l_n);
  SELECT COUNT(*) INTO l_n FROM dba_mview_logs WHERE log_owner = 'OPS' AND master = 'SHIPMENT_EVENT';
  chk(l_n = 0, 'Materialized view logs: ' || l_n);
  SELECT COUNT(*) INTO l_n FROM dba_constraints
   WHERE constraint_type = 'R' AND r_owner = 'OPS' AND r_constraint_name = 'PK_SHIPMENT_EVENT';
  chk(l_n = 0, 'Foreign keys that reference the table: ' || l_n);
  SELECT COUNT(*) INTO l_n FROM dba_indexes
   WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
     AND index_name NOT IN ('PK_SHIPMENT_EVENT','IX_SHIPMENT_EVENT_01','IX_SHIPMENT_EVENT_02','IX_SHIPMENT_EVENT_03',
                            'IX_SHIPMENT_EVENT_04','IX_SHIPMENT_EVENT_05','IX_SHIPMENT_EVENT_06','IX_SHIPMENT_EVENT_07');
  chk(l_n = 0, 'Indexes that are not in the August 15 extract: ' || l_n);

  SELECT COUNT(*) INTO l_n FROM dba_tablespaces
   WHERE tablespace_name IN ('EVT_DATA','EVT_IDX') AND status = 'ONLINE';
  chk(l_n = 2, 'EVT_DATA and EVT_IDX exist and are online');

  SELECT NVL(SUM(bytes),0)/POWER(1024,3) INTO l_tab_gb FROM dba_segments
   WHERE owner = 'OPS' AND segment_name = 'SHIPMENT_EVENT';
  SELECT NVL(SUM(CASE WHEN segment_name IN ('PK_SHIPMENT_EVENT','IX_SHIPMENT_EVENT_01','IX_SHIPMENT_EVENT_04','IX_SHIPMENT_EVENT_06')
                      THEN bytes END),0)/POWER(1024,3),
         NVL(SUM(CASE WHEN segment_name IN ('IX_SHIPMENT_EVENT_02','IX_SHIPMENT_EVENT_03','IX_SHIPMENT_EVENT_05','IX_SHIPMENT_EVENT_07')
                      THEN bytes END),0)/POWER(1024,3)
    INTO l_keep_gb, l_drop_gb
    FROM dba_segments WHERE owner = 'OPS' AND segment_type = 'INDEX';

  chk(free_gb('EVT_DATA') >= l_tab_gb * 1.1,
      'EVT_DATA free ' || free_gb('EVT_DATA') || ' GB, needs ' || ROUND(l_tab_gb * 1.1,1));
  chk(free_gb('EVT_IDX') >= 45, 'EVT_IDX free ' || free_gb('EVT_IDX') || ' GB, needs 45');
  -- The conversion builds new copies of four indexes before it lets the old ones go.
  -- OPS_IDX has room for that only because script 02 drops four others first.
  chk(free_gb('OPS_IDX') + l_drop_gb >= l_keep_gb * 1.1,
      'OPS_IDX free ' || free_gb('OPS_IDX') || ' GB plus ' || ROUND(l_drop_gb,1)
      || ' GB from dropped indexes, needs ' || ROUND(l_keep_gb * 1.1,1));

  SELECT COUNT(*) INTO l_n FROM dba_scheduler_running_jobs WHERE owner = 'OPS' AND job_name = 'JOB_EVENT_PURGE';
  chk(l_n = 0, 'The old purge is not running');

  IF l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20003, l_bad || ' blocking check(s) failed. See the lines marked STOP.');
  END IF;
END;
/

PROMPT
PROMPT === 2. For information: transactions open over 5 minutes, archive space, quotas ===
-- An online conversion waits for every transaction that was open when it started.
SELECT s.sid, s.serial#, s.username, s.program, t.start_date
  FROM v$transaction t JOIN v$session s ON s.taddr = t.addr
 WHERE t.start_date < SYSDATE - 5/1440;

-- Force logging is on, so the change writes about 90 GB of redo (estimate).
SELECT name, ROUND(space_limit/POWER(1024,3)) AS limit_gb,
       ROUND((space_used - space_reclaimable)/POWER(1024,3)) AS used_gb
  FROM v$recovery_file_dest;

SELECT tablespace_name, bytes, max_bytes FROM dba_ts_quotas WHERE username = 'OPS';
SELECT grantee, privilege FROM dba_sys_privs WHERE grantee = 'OPS' AND privilege = 'UNLIMITED TABLESPACE';

PROMPT How LoadPoint binds the dates in trailer history (0mv7c4rzq8s2n). DATE is what the
PROMPT design expects. With TIMESTAMP the screen would read every partition of the trailer index.
PROMPT Only FRTPRD can answer this, where the statement runs.
SELECT DISTINCT name, datatype_string FROM v$sql_bind_capture WHERE sql_id = '0mv7c4rzq8s2n';

PROMPT
PROMPT === 3. For a person to read ===
PROMPT Rows by month. Every month more than 24 back is removed in script 03.
PROMPT Compare those months with the warehouse copy (OPS-115) before script 03 runs.
PROMPT A month in the future is a wrong handheld clock and will get its own partition.
SELECT /*+ PARALLEL(e 8) */ TRUNC(event_dtm,'MM') AS event_month, COUNT(*) AS row_count,
       CASE WHEN TRUNC(event_dtm,'MM') < ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24) THEN 'removed'
            WHEN TRUNC(event_dtm,'MM') > TRUNC(SYSDATE,'MM') THEN 'FUTURE DATE' ELSE 'kept' END AS what_happens
  FROM ops.shipment_event e
 GROUP BY TRUNC(event_dtm,'MM')
 ORDER BY 1;

PROMPT Recent events with an old date, probably wrong clocks. They go with the old rows
PROMPT unless somebody corrects them on the LoadPoint event screen first. First 100.
SELECT /*+ PARALLEL(e 8) */ event_id, event_type_cd, event_dtm, created_dtm, terminal_cd, pro_nbr
  FROM ops.shipment_event e
 WHERE event_dtm < ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24)
   AND created_dtm > event_dtm + 60
 ORDER BY created_dtm DESC
 FETCH FIRST 100 ROWS ONLY;

PROMPT Active appointments more than 46 days after the booking date. Expect 0.
PROMPT The new dock board statement does not see these. If it is not 0, raise the
PROMPT 46 in PKG_TERMINAL_BOARD (script 04) before going on.
SELECT /*+ PARALLEL(e 8) */ COUNT(*) AS over_46_days
  FROM ops.shipment_event e
 WHERE event_type_cd = 'APPT'
   AND attr_txt2 = 'A'
   AND SUBSTR(attr_txt1,1,8) > TO_CHAR(event_dtm + 46,'YYYYMMDD');

PROMPT Precheck finished.

SPOOL OFF
