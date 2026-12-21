# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048817\_01\_precheck.sql

[Open the file](output/CHG0048817_01_precheck.sql) · SQL code, 8 KB

```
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
```

## CHG0048817\_02\_partition.sql

[Open the file](output/CHG0048817_02_partition.sql) · SQL code, 7 KB

```
-- ======================================================================
-- Change:    CHG0048817
-- Script:    CHG0048817_02_partition.sql
-- Purpose:   Convert OPS.SHIPMENT_EVENT to monthly interval partitions, online.
-- Author:    Ethan Arnold
-- Date:      August 19, 2026
-- Database:  FRTTST August 20, 2026; FRTPRD September 13, 2026, 01:00-07:00
-- Run order: 2 of 5
-- Run as:    DBA, SQL*Plus
-- Notes:
--            Inserts, updates and lookups go on while this runs.
--            No rows are removed here. That is script 03.
--            Hold the 02:15 warehouse extract until script 05 is done. It could fail with
--            ORA-08103 if it is reading the old segment when the conversion ends.
--            To stop the conversion: Ctrl-C. The table stays as it was. Then run the
--            backout, which puts back the four indexes dropped in step 2, or start again
--            from step 4.
--            Progress: V$SESSION_LONGOPS.
-- ======================================================================

SET ECHO OFF FEEDBACK ON VERIFY OFF TIMING OFF SERVEROUTPUT ON SIZE UNLIMITED
SET LINESIZE 200 PAGESIZE 200 TRIMSPOOL ON SQLBLANKLINES ON LONG 200 NUMWIDTH 14
WHENEVER OSERROR  EXIT FAILURE
WHENEVER SQLERROR EXIT FAILURE ROLLBACK

COLUMN db_name NEW_VALUE db NOPRINT
SELECT LOWER(SYS_CONTEXT('USERENV','DB_NAME')) AS db_name FROM dual;
SPOOL CHG0048817_02_partition_&&db..log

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

-- Oldest month kept = current month less 24. Both values come from the date the
-- script runs, so the test in August and the change in September each get the
-- right one:
--   run in September 2026:  P_202408, VALUES LESS THAN 2024-09-01
--   run in August 2026:     P_202407, VALUES LESS THAN 2024-08-01
COLUMN c1 NEW_VALUE cutoff_dt
COLUMN c2 NEW_VALUE first_part
COLUMN c3 NEW_VALUE past_dt
SELECT TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24),'YYYY-MM-DD')      AS c1,
       'P_' || TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-25),'YYYYMM')  AS c2,
       TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24) - 1,'YYYY-MM-DD')  AS c3
  FROM dual;

DECLARE
  l_part VARCHAR2(3);
BEGIN
  SELECT partitioned INTO l_part FROM dba_tables WHERE owner = 'OPS' AND table_name = 'SHIPMENT_EVENT';
  IF l_part = 'YES' THEN
    RAISE_APPLICATION_ERROR(-20004, 'SHIPMENT_EVENT is already partitioned. Go on to script 03.');
  END IF;
END;
/

SET ECHO ON TIMING ON

-- 1. New partitions are created by inserts from LOADPOINT_APP, and their space is
--    charged to the owner. Without quota the first insert of a month fails (ORA-01950).
ALTER USER OPS QUOTA UNLIMITED ON EVT_DATA QUOTA UNLIMITED ON EVT_IDX;

-- 2. Indexes no statement needs. They go first because OPS_IDX has 9 GB free and
--    the conversion needs up to 19 GB there for new copies of the other four.
--    03, 05 and 07: no use since July 11.  02: only the old purge and the
--    warehouse extract, which reads whole partitions from now on.
DROP INDEX OPS.IX_SHIPMENT_EVENT_03 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_05 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_07 ONLINE;
DROP INDEX OPS.IX_SHIPMENT_EVENT_02 ONLINE;

-- 3. The LoadPoint event screen corrects EVENT_DTM, sometimes by months. Without row
--    movement an update that crosses a partition boundary fails with ORA-14402.
--    Set before the conversion so there is no gap.
ALTER TABLE OPS.SHIPMENT_EVENT ENABLE ROW MOVEMENT;

-- 4. Row count up to a fixed EVENT_ID, for the comparison in step 7
VARIABLE v_max_id NUMBER
VARIABLE v_before NUMBER
BEGIN
  SELECT MAX(event_id) INTO :v_max_id FROM ops.shipment_event;
  SELECT /*+ PARALLEL(e 8) */ COUNT(*) INTO :v_before FROM ops.shipment_event e WHERE event_id <= :v_max_id;
  COMMIT;
  DBMS_OUTPUT.PUT_LINE('Rows up to EVENT_ID ' || :v_max_id || ': ' || :v_before);
END;
/

-- 5. The conversion. The first partition takes everything past retention and is the
--    one range partition an interval table must keep. Later months get their
--    partitions from the interval, with names from the database.
--    None of the four remaining indexes starts with EVENT_DTM, so UPDATE INDEXES
--    keeps them as ordinary global indexes, usable throughout.
ALTER SESSION FORCE PARALLEL QUERY PARALLEL 8;
ALTER SESSION FORCE PARALLEL DDL PARALLEL 8;

ALTER TABLE OPS.SHIPMENT_EVENT MODIFY
  PARTITION BY RANGE (EVENT_DTM)
  INTERVAL (NUMTOYMINTERVAL(1,'MONTH')) STORE IN (EVT_DATA)
  ( PARTITION &&first_part VALUES LESS THAN (TO_DATE('&&cutoff_dt','YYYY-MM-DD')) TABLESPACE EVT_DATA )
  ONLINE
  UPDATE INDEXES;

ALTER SESSION DISABLE PARALLEL DDL;
ALTER SESSION DISABLE PARALLEL QUERY;

-- 6. Table-level settings
ALTER TABLE OPS.SHIPMENT_EVENT MODIFY DEFAULT ATTRIBUTES TABLESPACE EVT_DATA;
ALTER TABLE OPS.SHIPMENT_EVENT ENABLE ROW MOVEMENT;
ALTER TABLE OPS.SHIPMENT_EVENT NOPARALLEL;
ALTER INDEX OPS.PK_SHIPMENT_EVENT    NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_01 NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_04 NOPARALLEL;
ALTER INDEX OPS.IX_SHIPMENT_EVENT_06 NOPARALLEL;

-- 7. No rows lost, no index unusable. More rows than before is normal: inserts that
--    were in flight at step 4.
DECLARE
  l_after NUMBER;
  l_bad   NUMBER;
BEGIN
  SELECT /*+ FULL(e) PARALLEL(e 8) */ COUNT(*) INTO l_after FROM ops.shipment_event e WHERE event_id <= :v_max_id;
  DBMS_OUTPUT.PUT_LINE('Before ' || :v_before || ', after ' || l_after);
  IF l_after < :v_before THEN
    RAISE_APPLICATION_ERROR(-20005, 'Rows are missing after the conversion. Do not run script 03.');
  END IF;
  SELECT COUNT(*) INTO l_bad FROM dba_indexes
   WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT' AND status <> 'VALID';
  IF l_bad > 0 THEN
    RAISE_APPLICATION_ERROR(-20006, l_bad || ' index(es) not VALID after the conversion.');
  END IF;
END;
/

COLUMN high_value FORMAT A90
COLUMN partition_name FORMAT A16
COLUMN tablespace_name FORMAT A12
SELECT partition_position, partition_name, interval, tablespace_name, high_value
  FROM dba_tab_partitions
 WHERE table_owner = 'OPS' AND table_name = 'SHIPMENT_EVENT'
 ORDER BY partition_position;

SET TIMING OFF ECHO OFF
PROMPT Partitioning finished. Script 03 removes the rows past retention. Those do not
PROMPT come back, so read the counts above first.

SPOOL OFF
```

## CHG0048817\_03\_purge\_indexes.sql

[Open the file](output/CHG0048817_03_purge_indexes.sql) · SQL code, 7 KB

```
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
--            month kept. In September that is March to August 2024, 56,240,082 rows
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

-- Oldest month kept = current month less 24. Both values come from the date the
-- script runs, so the test in August and the change in September each get the
-- right one:
--   run in September 2026:  P_202408, VALUES LESS THAN 2024-09-01
--   run in August 2026:     P_202407, VALUES LESS THAN 2024-08-01
COLUMN c1 NEW_VALUE cutoff_dt
COLUMN c2 NEW_VALUE first_part
COLUMN c3 NEW_VALUE past_dt
SELECT TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24),'YYYY-MM-DD')      AS c1,
       'P_' || TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-25),'YYYYMM')  AS c2,
       TO_CHAR(ADD_MONTHS(TRUNC(SYSDATE,'MM'),-24) - 1,'YYYY-MM-DD')  AS c3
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
```

## CHG0048817\_04\_packages.sql

[Open the file](output/CHG0048817_04_packages.sql) · SQL code, 11 KB

```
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
```

## CHG0048817\_05\_checks.sql

[Open the file](output/CHG0048817_05_checks.sql) · SQL code, 12 KB

```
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
```

## CHG0048817\_06\_test\_FRTTST.sql

[Open the file](output/CHG0048817_06_test_FRTTST.sql) · SQL code, 8 KB

```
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
```

## CHG0048817\_90\_backout.sql

[Open the file](output/CHG0048817_90_backout.sql) · SQL code, 20 KB

```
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

… (the rest is in the original file)
```

## CHG0048817\_design\_sheet.docx

[Open the file](output/CHG0048817_design_sheet.docx) · Word document, 43 KB

#### 1. Object and change

**Object** OPS.SHIPMENT_EVENT, FRTPRD **Change** CHG0048817 **Author** Ethan Arnold **Date** August 19, 2026

The table becomes partitioned by month of EVENT_DTM, so that the purge drops a month where it used to delete rows for 19 hours. Six indexes are dropped and six added, which takes the portal searches and the dock board off full scans. A temporary table replaces WRK_TERM_BOARD. LoadPoint’s SQL and the calls the router and the dock board client make stay the same.

#### 2. Partition scheme

| Key and type | EVENT_DTM, range with a one-month interval, in EVT_DATA. Retention goes by this date, and so do the date conditions in the workload. The database creates each new month on its first insert. |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| At go-live   | 26 partitions: P_202408, which holds everything before September 1, 2024 and is empty after the first purge, and 25 months, September 2024 to September 2026.                                 |
| Typical size | 1.4 GB a full month (1.3 to 1.6), 8.4 to 10.4 million rows.                                                                                                                                   |
| Rows kept    | 221,326,283 in the August 15 count, about 34 GB. About 231 million by September 13.                                                                                                           |
| Rows removed | 56,240,082, March to August 2024, about 8.6 GB.                                                                                                                                               |
| Row movement | On. The LoadPoint event screen corrects EVENT_DTM, sometimes by months. Without row movement, a correction into another month would fail with ORA-14402.                                      |

#### 3. Indexes

Eight, the DBS-014 limit, so a further index means giving one up. Sizes follow section 7, on the 221.3 million rows kept, assuming nulls are spread evenly over the months. September 13 adds about 4%. All are in EVT_IDX.

| **Name**                    | **Columns or expression**                                                                    | **Scope**                                                                                    | **Serves**                   | **GB**   |
|-----------------------------|----------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|------------------------------|----------|
| PK_SHIPMENT_EVENT (kept)    | EVENT_ID, unique                                                                             | Global: the key has no EVENT_DTM, and LoadPoint does not support changing it                 | 9xg4b2kdw7tpu, c1t8dq4xp6mvb | 4.8      |
| IX_SHIPMENT_EVENT_01 (kept) | PRO_NBR                                                                                      | Global: 88,400 runs a day with no date. Local would mean 26 probes for each PRO              | 3fhz8n0pru5ca                | 4.7      |
| SHIPMENT_EVENT_PRO_NORM_FX  | REPLACE(UPPER(PRO_NBR),'-','')                                                               | Global: no date in the statement, same reason                                                | 7kq2m9xw4vd1t                | 4.7      |
| SHIPMENT_EVENT_ROUTER_FX    | CASE WHEN PROCESS_FLG = 'N' THEN EVENT_ID END                                                | Global: no date, runs every 5 seconds, needs EVENT_ID order. Holds only waiting rows (1,412) | 2zu5r9kc0wg7j                | \<0.01   |
| SHIPMENT_EVENT_CUST_REF_FX  | UPPER(CUST_REF_NBR)                                                                          | Local                                                                                        | b5w1yt6gj93kx                | 1.0      |
| SHIPMENT_EVENT_TRAILER_IX   | TRAILER_NBR, EVENT_DTM                                                                       | Local                                                                                        | 0mv7c4rzq8s2n                | 5.7      |
| SHIPMENT_EVENT_TERMINAL_IX  | TERMINAL_CD, EVENT_DTM                                                                       | Local                                                                                        | 5hj0w7zs3yk9r                | 5.0      |
| SHIPMENT_EVENT_APPT_FX      | For rows with EVENT_TYPE_CD = 'APPT' and ATTR_TXT2 = 'A': TERMINAL_CD, SUBSTR(ATTR_TXT1,1,8) | Local. Holds active appointments only                                                        | gd6p2nuv8x4fm                | 0.2      |
| **Total**                   |                                                                                              |                                                                                              | Today 37.8 GB                | **26.0** |

| **Dropped**                                                                  | **Why**                                                                                                                                                                |
|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| IX_SHIPMENT_EVENT_02 (EVENT_DTM)                                             | Served the old purge and the warehouse extract. The purge is now a drop, and the extract reads whole partitions.                                                       |
| \_03 (TERMINAL_CD), \_05 (CUST_REF_NBR), \_07 (EVENT_TYPE_CD, SOURCE_SYS_CD) | No use since the counts restarted on July 11, and no statement in the workload needs them. Five weeks of counts would miss a quarterly or yearly job (see Still open). |
| \_04 (PROCESS_FLG)                                                           | Replaced by SHIPMENT_EVENT_ROUTER_FX: 4.3 GB to find 1,412 rows.                                                                                                       |
| \_06 (TRAILER_NBR)                                                           | Replaced by SHIPMENT_EVENT_TRAILER_IX, which also has the date.                                                                                                        |

#### 4. Statements

“Gets” are buffer gets per run. Today’s are from AWR. Those after the change are estimates until the FRTTST run. The rewritten statements will get new SQL_IDs.

| **SQL_ID**    | **Statement**              | **Today**                                           | **After**                                                                                         | **Rewrite**                                                                            |
|---------------|----------------------------|-----------------------------------------------------|---------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| 7kq2m9xw4vd1t | Portal, trace by PRO       | Full scan of index 01, 11.8 s, 1,340,212 gets       | PRO_NORM_FX range scan, about 20 gets                                                             | None (LoadPoint)                                                                       |
| 3fhz8n0pru5ca | Dispatch history           | Index 01, two probes, 27 gets                       | Same                                                                                              | None (LoadPoint)                                                                       |
| b5w1yt6gj93kx | Portal, customer reference | Full table scan, 38.6 s, 5,702,118 gets             | CUST_REF_FX in 4 partitions (90 days), about 20 gets                                              | None (LoadPoint)                                                                       |
| 0mv7c4rzq8s2n | Trailer history            | Index 06, all dates then filter, 1.42 s, 9,184 gets | TRAILER_IX in 1 or 2 partitions, about 70 gets                                                    | None (LoadPoint)                                                                       |
| 9xg4b2kdw7tpu | Correct a time             | Primary key, 19 gets                                | Same. The row moves if the month changes                                                          | None (LoadPoint)                                                                       |
| f8n3s6vhy1mqz | Event insert               | 8 indexes, 41 gets                                  | 8 indexes, though only appointments enter APPT_FX. The first insert of a month adds its partition | None (LoadPoint)                                                                       |
| 2zu5r9kc0wg7j | Router, next batch         | Index 04 and sort, 3,866 gets                       | ROUTER_FX in order, no sort, under 50 gets                                                        | Condition and sort use the CASE expression                                             |
| c1t8dq4xp6mvb | Router, mark processed     | Primary key, 212 gets                               | Same. Also takes the row out of ROUTER_FX                                                         | None                                                                                   |
| 5hj0w7zs3yk9r | Dock board, build          | Full table scan, 42.3 s, 5,703,480 gets             | TERMINAL_IX in 1 partition, about 10,000 gets                                                     | TRUNC(event_dtm) = day becomes a range from day to day + 1                             |
| gd6p2nuv8x4fm | Dock board, appointments   | Full table scan, 39.1 s, 5,702,655 gets             | APPT_FX in 2 or 3 partitions, about 50 gets                                                       | CASE expressions, and booked no earlier than 46 days before the board date (see below) |
| 8ya3k5mt1c7wh | Dock board, clear          | Full scan of WRK_TERM_BOARD, 1.9 s                  | This session’s rows only                                                                          | DELETE from GTT_TERM_BOARD, then COMMIT                                                |
| 4rx9z0gq6bnsd | Dock board, read           | Full scan of WRK_TERM_BOARD, 1.7 s                  | This session’s rows only                                                                          | Reads GTT_TERM_BOARD, no session condition                                             |
| av2f7h1wk8p5t | Warehouse extract          | Index 02, 214 s, 1,022,377 gets                     | Full scan of 1 or 2 partitions, at most about 250,000 gets                                        | None                                                                                   |
| 6cw4v9ysx2zgn | Exception report           | Full table scan, 44.7 s, 5,702,940 gets             | Full scan of 1 or 2 partitions, at most about 250,000 gets                                        | None                                                                                   |
| 1pd8q3bmu0hkv | Retention purge            | Index 02 and delete, 19 hours                       | DROP PARTITION, no row deletes                                                                    | New PURGE_EVENTS                                                                       |

**Appointments.** EVENT_DTM on an APPT row is when the appointment was booked, not the day it is for, so the board date alone would look in the wrong month. LoadPoint and the portal book at most 45 days ahead. The statement looks back 46, the extra day being for time zones. If that limit is ever raised, this number has to follow.

#### 5. Temporary table

**GTT_TERM_BOARD**: PRO_NBR, LAST_EVENT_TYPE_CD, LAST_EVENT_DTM, TRAILER_NBR, APPT_TXT, EXCEPTION_FLG, with the types they had in WRK_TERM_BOARD. SESSION_ID goes, because a session sees only its own rows.

**ON COMMIT PRESERVE ROWS.** BUILD_BOARD commits, and OPEN_BOARD is a separate call that must still find the rows. The connection then goes back to the pool with the rows in it, so BUILD_BOARD clears the table and commits before it does anything else. The next terminal never sees the last one’s board, even if its own build fails.

#### 6. Retention

- JOB_EVENT_PURGE keeps its name and schedule (the 1st, 01:00) and is switched back on. It drops every month older than the 24 full months before the current one, found by HIGH_VALUE. The first scheduled run, October 1, drops September 2024.

- Global indexes stay usable. Oracle clears their leftover entries in its own nightly job.

- P_202408 cannot be dropped, because the interval starts from it. If a wrong handheld clock puts a row there, the purge empties it.

- OPS-114 allows 60 days to destroy. March to June 2024, 37,503,405 rows, will be past that on September 13. The first purge clears them, and July and August with them. OPS-114 puts no legal holds on this copy.

#### 7. Run order and backout

**Before 01:00.** Warehouse team confirms that March to August 2024 is in the record copy (OPS-115). Hold the 02:15 extract: it could fail if it is reading when the table switches. About 90 GB of redo goes to the archive area and the standby.

| **Script**       | **What it does**                                                                                           | **Go on when**                                                                                                                    |
|------------------|------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| 01_precheck      | Reads only: space, objects, odd dates, the 45-day rule                                                     | No line says STOP                                                                                                                 |
| 02_partition     | Drops 02, 03, 05, 07 to make room in OPS_IDX, then converts online                                         | Row counts agree. If it is not done by 04:00, cancel it. The table stays unpartitioned, and the backout rebuilds the four indexes |
| 03_purge_indexes | Empties P_202408, builds six indexes, moves two, gathers statistics. **The removed rows do not come back** | It ends without an error                                                                                                          |
| 04_packages      | Temporary table, package bodies, drops 04, 06 and WRK_TERM_BOARD, job on                                   | Packages valid. Then recycle the dock board pool: old connections get ORA-04068 once                                              |
| 05_checks        | Object, index, partition and plan checks                                                                   | All lines ok. Run the extract the same Sunday, and the 06:00 exception report again if it failed                                  |

The 04:00 limit is a proposal, to be set from the FRTTST timings. Inserts and lookups continue through every step. A long query that is running at the moment the table switches can fail once.

**Backout** (90_backout). Copies the table online to an unpartitioned one with DBMS_REDEFINITION, switches, and puts back the eight indexes, WRK_TERM_BOARD and both package bodies. It works after any of scripts 02 to 04, finished or not. Every row in the table is kept, with all inserts and corrections since the deploy. Rows removed as past retention are not brought back. The purge job goes back to disabled, so retention would need another answer.

**Usable until** the space the deploy frees is used for something else: it needs 40 GB in OPS_DATA and 35 GB in OPS_IDX, and about 73 and 47 will be free. Proposal: keep that space until October 2, the day after the first scheduled purge, then close the backout.

#### Still open

- **Application owner:** is there a quarterly or yearly job that looks up by TERMINAL_CD, CUST_REF_NBR or EVENT_TYPE_CD and has not run since July 11? If so, its plan changes.

- **DBA lead:** the time each script takes in FRTTST, and from that the 04:00 limit.

- **DBA lead:** does LoadPoint’s trailer history send its dates as DATE? If it sends TIMESTAMP, Oracle cannot pick out the months and will probe the trailer index in all 26 partitions. Script 01, run in FRTPRD, shows which it is.
