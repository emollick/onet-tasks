# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DBS-014\_Oracle\_Physical\_Design\_Standard.docx

[Open the file](inputs/DBS-014_Oracle_Physical_Design_Standard.docx) · Word document, 40 KB

DBS-014, revision 6, effective February 2, 2026. Owner: Agnieszka Cole, Data Architecture.

#### 1. Scope

Applies to every table, index, temporary table and stored program we create or change in FRTPRD, FRTTST and FRTDEV, including objects we add to the LoadPoint tables. LoadPoint supports added indexes and partitioning on its tables. It does not support changed column names, column types or primary keys.

#### 2. Names

| **Object**                     | **Pattern**                              | **Example**         |
|--------------------------------|------------------------------------------|---------------------|
| Index on columns               | \<table\>\_\<purpose\>\_IX               | CLAIM_OPENED_IX     |
| Index with an expression in it | \<table\>\_\<purpose\>\_FX               | CUSTOMER_NAME_UP_FX |
| Global temporary table         | GTT\_\<purpose\>                         | GTT_RATE_QUOTE      |
| First range partition          | P\_\<YYYYMM\> of the last month it holds | P_202312            |
| Package                        | PKG\_\<purpose\>                         | PKG_CLAIM_AGING     |
| Scheduler job                  | JOB\_\<purpose\>                         | JOB_CLAIM_AGING     |

An existing object keeps its name unless its columns change. Interval partitions keep the names the database gives them. Code finds them by HIGH_VALUE and never by name.

#### 3. Partitioning

- Consider it for any table over 50 million rows or 20 GB, or where retention removes data by age.

- The key is the column that both retention and the main date predicates use.

- Aim for partitions between 0.5 GB and 10 GB.

- New periods must be created without anyone having to remember to do it.

- Remove old periods by dropping partitions. Global indexes must be usable afterwards.

#### 4. Indexes

- Every index names the statement it serves. An index that serves none is dropped.

- On a partitioned table, indexes are local. A global index is allowed where the design sheet shows why that statement or constraint needs it.

- No more than eight indexes, the primary key included, on a table over 100 million rows.

- An expression index uses the expression exactly as the statement sends it. Where the statement is ours, change the statement if that gives a smaller index.

- Gather statistics on the hidden column after creating an expression index.

- Bitmap indexes are not used on tables with row-by-row inserts.

#### 5. Session data

- Rows that belong to one session go in a global temporary table and not in a permanent work table.

- State ON COMMIT DELETE ROWS or ON COMMIT PRESERVE ROWS every time, with the reason in a comment.

- Application connections are pooled. Assume that the next user of a connection is someone else.

#### 6. Scripts

- Plain SQL\*Plus, run by a DBA as a privileged user. Schema-qualify every object.

- Header block: change number, purpose, author, date, database, run order.

- WHENEVER SQLERROR EXIT FAILURE, SPOOL to a named log, SET SERVEROUTPUT ON, and DDL_LOCK_TIMEOUT set for the session.

- Tables written to around the clock are changed with online operations.

- Parallel may be used to build. Objects are set back to NOPARALLEL at the end.

- End with checks: object status, index status, partition list, invalid objects.

- Every deploy script has a backout script. Backout puts tables, indexes and packages back to their earlier definitions and keeps every row written since the deploy. Rows removed because they were past retention are not brought back.

#### 7. Sizing

For design sheets, estimate a B-tree index as: entries x (average key length + 10 bytes) / 0.90. For a global index on a partitioned table use 14 bytes in place of 10. Key length is the sum of the average lengths of the key columns, length bytes included. Entries are the rows where the key is not entirely null. Estimates are in GB of 1,073,741,824 bytes.

#### 8. Design sheet

One Word document, two to three pages, for the weekly design review. The reviewers are the DBA lead, the application owner and the architecture manager. It covers:

1.  Object, change number, author, date, and what changes in two or three sentences.

2.  Partition scheme: key, type, interval, number of partitions at go-live and typical size, rows kept and rows removed.

3.  Index table: name, columns or expression, local or global, statement served (SQL_ID), estimated size. Then the indexes dropped, with the reason.

4.  Statement table: each SQL_ID in the workload, how it reads the table today and how it will read it after the change, and any rewrite.

5.  Temporary tables: columns, commit behavior and why.

6.  Retention: how old data leaves from now on.

7.  Run order for the change window, and the backout: what it does and up to what point it can be used.

#### Revision history

| **Rev.** | **Date**     | **Change**                                                     |
|----------|--------------|----------------------------------------------------------------|
| 6        | Feb 2, 2026  | Section 5 rewritten for pooled connections. Eight-index limit. |
| 5        | Mar 10, 2025 | 19c: online conversion to partitioned tables allowed.          |
| 4        | Aug 21, 2023 | Names for expression indexes.                                  |

## Records\_Retention\_Schedule\_Operations.pdf

[Open the file](inputs/Records_Retention_Schedule_Operations.pdf) · PDF, 3 KB

```
Sheyenne Valley Freight Lines
Records Retention Schedule: Operations (OPS)
Effective January 1, 2026. Approved by Oscar Gutierrez, Records Manager. Replaces the schedule of January 1,
2024.
Series
Record
Where it is kept
Keep
Then
OPS-101
Bills of lading, signed delivery receipts
(images)
Image archive
7 years from delivery
Destroy
OPS-104
Driver vehicle inspection reports
Maintenance system
3 months from date of report
Destroy
OPS-107
Hours of service records
ELD system
6 months from receipt
Destroy
OPS-110
Trailer and yard checks, warehouse
copy
Data warehouse
2 years
Destroy
OPS-114
Shipment event history, operating copy
(SHIPMENT_EVENT)
FRTPRD
Current month and the 24 full
months before it, by event date
Destroy within 60
days. The
warehouse copy is
the record.
OPS-115
Shipment event history, record copy
Data warehouse
7 years from event date
Destroy
OPS-118
Cargo claims and supporting papers
Claims system
7 years from closing
Destroy
OPS-121
Dock board screens and working lists
Not a record
End of session
None
OPS-125
Customer tariff and pricing agreements
Contract files
7 years from expiry
Destroy
OPS-131
Dispatch call recordings
Phone system
90 days
Destroy
Records under a legal hold are kept until the Law Department releases them. Holds on shipment events are applied
to the warehouse copy (OPS-115) and not to the operating copy.
System owners confirm each January that disposal is running. Questions: records@sheyennevalleyfreight.com.
```

## ops\_packages.sql

[Open the file](inputs/ops_packages.sql) · SQL code, 4 KB

```
-- FRTPRD  schema OPS  extracted 2026-08-15 06:14  hnguyen
-- PKG_EVENT_MAINT and PKG_TERMINAL_BOARD, spec and body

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
```

## shipment\_event\_ddl.sql

[Open the file](inputs/shipment_event_ddl.sql) · SQL code, 4 KB

```
-- FRTPRD  schema OPS  extracted 2026-08-15 06:12  hnguyen
-- DBMS_METADATA, storage clauses trimmed
-- Objects: SHIPMENT_EVENT and its indexes, WRK_TERM_BOARD, purge job

CREATE SEQUENCE OPS.SEQ_SHIPMENT_EVENT START WITH 1 INCREMENT BY 1 CACHE 1000 NOORDER;

CREATE TABLE OPS.SHIPMENT_EVENT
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
TABLESPACE OPS_DATA;

COMMENT ON TABLE  OPS.SHIPMENT_EVENT IS 'One row per event of any type. ATTR_TXT1-4 depend on EVENT_TYPE_CD, see REF_EVENT_TYPE.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.EVENT_DTM IS 'When it happened, local terminal time. Handheld clock errors are corrected from the LoadPoint event screen.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.PRO_NBR IS 'As sent by the source. Ours are 10 digits, with or without hyphens (041-558213-7). Interline partners send their own.';
COMMENT ON COLUMN OPS.SHIPMENT_EVENT.PROCESS_FLG IS 'N = waiting for event router, Y = routed, E = router error';

CREATE UNIQUE INDEX OPS.PK_SHIPMENT_EVENT     ON OPS.SHIPMENT_EVENT (EVENT_ID)                     TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_01  ON OPS.SHIPMENT_EVENT (PRO_NBR)                      TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_02  ON OPS.SHIPMENT_EVENT (EVENT_DTM)                    TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_03  ON OPS.SHIPMENT_EVENT (TERMINAL_CD)                  TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_04  ON OPS.SHIPMENT_EVENT (PROCESS_FLG)                  TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_05  ON OPS.SHIPMENT_EVENT (CUST_REF_NBR)                 TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_06  ON OPS.SHIPMENT_EVENT (TRAILER_NBR)                  TABLESPACE OPS_IDX;
CREATE INDEX        OPS.IX_SHIPMENT_EVENT_07  ON OPS.SHIPMENT_EVENT (EVENT_TYPE_CD, SOURCE_SYS_CD) TABLESPACE OPS_IDX;

ALTER TABLE OPS.SHIPMENT_EVENT ADD CONSTRAINT PK_SHIPMENT_EVENT PRIMARY KEY (EVENT_ID)
  USING INDEX OPS.PK_SHIPMENT_EVENT ENABLE;
ALTER TABLE OPS.SHIPMENT_EVENT ADD CONSTRAINT CK_SHIPMENT_EVENT_PROC CHECK (PROCESS_FLG IN ('N','Y','E')) ENABLE;
ALTER TABLE OPS.SHIPMENT_EVENT ADD CONSTRAINT FK_SHIPMENT_EVENT_TYPE FOREIGN KEY (EVENT_TYPE_CD)
  REFERENCES OPS.REF_EVENT_TYPE (EVENT_TYPE_CD) ENABLE;
-- no foreign keys reference SHIPMENT_EVENT; no triggers; no materialized view logs

GRANT SELECT, INSERT, UPDATE ON OPS.SHIPMENT_EVENT TO LOADPOINT_APP;
GRANT SELECT ON OPS.SHIPMENT_EVENT TO DW_EXTRACT;
GRANT SELECT ON OPS.SHIPMENT_EVENT TO OPS_REPORT_RO;
CREATE PUBLIC SYNONYM SHIPMENT_EVENT FOR OPS.SHIPMENT_EVENT;

-- ---------------------------------------------------------------------
-- Work table for the dock board. Rows keyed by audit session id.
-- 2,618,404 rows on 8/15, nearly all left behind by sessions that are gone.
CREATE TABLE OPS.WRK_TERM_BOARD
( SESSION_ID          NUMBER         NOT NULL,
  PRO_NBR             VARCHAR2(20)   NOT NULL,
  LAST_EVENT_TYPE_CD  VARCHAR2(6),
  LAST_EVENT_DTM      DATE,
  TRAILER_NBR         VARCHAR2(12),
  APPT_TXT            VARCHAR2(12),
  EXCEPTION_FLG       CHAR(1)        DEFAULT 'N' NOT NULL
)
TABLESPACE OPS_DATA;
-- no grants: only PKG_TERMINAL_BOARD touches it

-- ---------------------------------------------------------------------
BEGIN
  DBMS_SCHEDULER.CREATE_JOB(
    job_name        => 'OPS.JOB_EVENT_PURGE',
    job_type        => 'STORED_PROCEDURE',
    job_action      => 'OPS.PKG_EVENT_MAINT.PURGE_EVENTS',
    repeat_interval => 'FREQ=MONTHLY;BYMONTHDAY=1;BYHOUR=1;BYMINUTE=0',
    enabled         => FALSE,          -- disabled 2026-03-03 HN, last run 3/1
    comments        => 'Retention purge, OPS-114');
END;
/
```

## shipment\_event\_sample.csv

[Open the file](inputs/shipment_event_sample.csv) · CSV table, 59 KB

| EVENT\_ID | EVENT\_TYPE\_CD | EVENT\_DTM | PRO\_NBR | TERMINAL\_CD | TRAILER\_NBR | CUST\_REF\_NBR | SOURCE\_SYS\_CD | ATTR\_TXT1 | ATTR\_TXT2 | ATTR\_TXT3 | ATTR\_TXT4 | PROCESS\_FLG | PROCESS\_DTM | CREATED\_DTM | CREATED\_BY |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 418206550 | PKUP | 2026-08-12 04:16:36 | 0414996886 | MKT | SV28364 | PO45848 | HANDHELD | 1 | 4348 | 4897 | call before dlvy | Y | 2026-08-12 04:17:01 | 2026-08-12 04:16:59 | HH\_SVC |
| 418206755 | PKUP | 2026-08-12 04:20:43 | 0416997302 | ABR | SP28980 | So 99410 | HANDHELD | 10 | 7687 | 3861 | call before dlvy | Y | 2026-08-12 04:23:48 | 2026-08-12 04:23:45 | HH\_SVC |
| 418207147 | PKUP | 2026-08-12 04:45:53 | 0410254471 | HUR | SV28147 | 4500273050 | HANDHELD | 11 | 321 | 2848 |   | Y | 2026-08-12 04:47:20 | 2026-08-12 04:47:19 | HH\_SVC |
| 418207245 | PKUP | 2026-08-12 04:55:47 | 0418305101 | LNK | SV48487 | PO37425 | HANDHELD | 12 | 4485 | 3692 |   | Y | 2026-08-12 04:56:23 | 2026-08-12 04:56:21 | HH\_SVC |
| 418207454 | TPOS | 2026-08-12 04:58:00 |   | OMA | SV53287 |   | TELEMAT | 41.2047 | -96.0522 | 332299 | Yard | Y | 2026-08-12 04:59:11 | 2026-08-12 04:59:09 | TELEMATIC |
| 418207708 | TPOS | 2026-08-12 04:58:29 |   | FAR | SV53464 |   | TELEMAT | 45.6561 | -97.0482 | 424149 | Sisseton SD | Y | 2026-08-12 05:00:52 | 2026-08-12 05:00:49 | TELEMATIC |
| 418208000 | PKUP | 2026-08-12 04:57:43 | 0418775103 | FAR | SV53796 | So 81424 | HANDHELD | 1 | 8643 | 3402 | call before dlvy | Y | 2026-08-12 05:03:24 | 2026-08-12 05:03:22 | HH\_SVC |
| 418208152 | TPOS | 2026-08-12 05:01:04 |   | BIS | SV53745 |   | TELEMAT | 46.8102 | -100.7148 | 76209 | Yard | Y | 2026-08-12 05:03:42 | 2026-08-12 05:03:34 | TELEMATIC |
| 418208482 | BOLR | 2026-08-12 05:07:21 | 0416997302 | ABR |   | So 99410 | DISPATCH | IMG71336380 | 1 |   |   | Y | 2026-08-12 05:08:54 | 2026-08-12 05:08:49 | LOADPOINT |
| 418208573 | BOLR | 2026-08-12 05:13:57 | 0414996886 | MKT |   | PO45848 | DISPATCH | IMG72799151 | 1 |   |   | Y | 2026-08-12 05:15:38 | 2026-08-12 05:15:33 | LOADPOINT |
| 418208839 | ARRT | 2026-08-12 05:31:37 | 0416997302 | ABR | SP28980 |   | HANDHELD | 34 |   | 3861 |   | Y | 2026-08-12 05:34:00 | 2026-08-12 05:33:59 | HH\_SVC |
| 418209246 | PKUP | 2026-08-12 05:33:25 | 0412927491 | GTF | SP48402 | po-4418 | HANDHELD | 14 | 5321 | 3236 |   | Y | 2026-08-12 05:37:22 | 2026-08-12 05:37:13 | HH\_SVC |
| 418209404 | ARRT | 2026-08-12 05:37:20 | 0414996886 | MKT | SV28364 |   | HANDHELD | 22 |   | 4897 |   | Y | 2026-08-12 05:39:09 | 2026-08-12 05:39:03 | HH\_SVC |
| 418209675 | TPOS | 2026-08-12 05:51:48 |   | DLH | SP28436 |   | TELEMAT | 46.0138 | -92.9366 | 190585 | Hinckley MN | Y | 2026-08-12 05:55:18 | 2026-08-12 05:55:09 | TELEMATIC |
| 418210060 | PKUP | 2026-08-12 05:56:08 | 0418099496 | MKT | SV48541 | po-2093 | HANDHELD | 8 | 9282 | 2515 | call before dlvy | Y | 2026-08-12 05:57:40 | 2026-08-12 05:57:38 | HH\_SVC |
| 418210154 | PKUP | 2026-08-12 05:55:59 | 0412368040 | DSM | SV53113 | 4500319699 | HANDHELD | 3 | 2961 | 2900 | call before dlvy | Y | 2026-08-12 05:58:02 | 2026-08-12 05:58:01 | HH\_SVC |
| 418210522 | BOLR | 2026-08-12 06:05:17 | 0410254471 | HUR |   | 4500273050 | DISPATCH | IMG71455543 | 1 |   |   | Y | 2026-08-12 06:06:20 | 2026-08-12 06:06:19 | LOADPOINT |
| 418210824 | UNLD | 2026-08-12 06:08:12 | 0414996886 | MKT | SV28364 |   | HANDHELD | 1 | 28 | DW939 |   | Y | 2026-08-12 06:13:03 | 2026-08-12 06:12:59 | HH\_SVC |
| 418210927 | UNLD | 2026-08-12 06:18:45 | 0416997302 | ABR | SP28980 |   | HANDHELD | 10 | 48 | DW238 |   | Y | 2026-08-12 06:24:34 | 2026-08-12 06:24:30 | HH\_SVC |
| 418211085 | BOLR | 2026-08-12 06:23:25 | 0418305101 | LNK |   | PO37425 | DISPATCH | IMG79208801 | 1 |   |   | Y | 2026-08-12 06:25:19 | 2026-08-12 06:25:16 | LOADPOINT |
| 418211173 | TPOS | 2026-08-12 06:34:41 |   | LSE | SV48677 |   | TELEMAT | 43.9839 | -90.5021 | 195834 | Tomah WI | Y | 2026-08-12 06:39:02 | 2026-08-12 06:38:59 | TELEMATIC |
| 418211395 | BOLR | 2026-08-12 06:48:48 | 0418775103 | FAR |   | So 81424 | DISPATCH | IMG79904248 | 1 |   |   | Y | 2026-08-12 06:48:54 | 2026-08-12 06:48:49 | LOADPOINT |
| 418211691 | BOLR | 2026-08-12 06:59:23 | 0418099496 | MKT |   | po-2093 | DISPATCH | IMG73854202 | 1 |   |   | Y | 2026-08-12 07:01:49 | 2026-08-12 07:01:46 | LOADPOINT |
| 418212088 | LOAD | 2026-08-12 07:00:06 | 0414996886 | MKT | SV28128 |   | HANDHELD | 1 | 19 | DW939 |   | Y | 2026-08-12 07:03:53 | 2026-08-12 07:03:50 | HH\_SVC |
| 418212268 | ARRT | 2026-08-12 07:08:30 | 0418775103 | FAR | SV53796 |   | HANDHELD | 17 |   | 3402 |   | Y | 2026-08-12 07:11:27 | 2026-08-12 07:11:24 | HH\_SVC |
| 418212419 | TPOS | 2026-08-12 07:16:01 |   | MSP | SV28621 |   | TELEMAT | 45.0234 | -93.1998 | 185212 | Yard | Y | 2026-08-12 07:17:43 | 2026-08-12 07:17:40 | TELEMATIC |
| 418212645 | TPOS | 2026-08-12 07:14:23 |   | BIS | SV28266 |   | TELEMAT | 46.9099 | -98.7097 | 404151 | Jamestown ND | Y | 2026-08-12 07:17:31 | 2026-08-12 07:17:29 | TELEMATIC |
| 418212737 | ARRT | 2026-08-12 07:18:23 | 0410254471 | HUR | SV28147 |   | HANDHELD | 7 |   | 2848 |   | Y | 2026-08-12 07:23:12 | 2026-08-12 07:23:06 | HH\_SVC |
| 418213083 | PKUP | 2026-08-12 07:23:14 | 0414188714 | EAU | SV48543 | 4500889388 | HANDHELD | 7 | 7740 | 4532 | call before dlvy | Y | 2026-08-12 07:26:39 | 2026-08-12 07:26:38 | HH\_SVC |
| 418213487 | BOLR | 2026-08-12 07:26:35 | 0412927491 | GTF |   | po-4418 | DISPATCH | IMG76769221 | 1 |   |   | Y | 2026-08-12 07:26:37 | 2026-08-12 07:26:36 | LOADPOINT |
| 418213568 | ARRT | 2026-08-12 07:24:15 | 0418099496 | MKT | SV48541 |   | HANDHELD | 17 |   | 2515 |   | Y | 2026-08-12 07:31:04 | 2026-08-12 07:30:57 | HH\_SVC |
| 418213947 | UNLD | 2026-08-12 07:46:54 | 0418775103 | FAR | SV53796 |   | HANDHELD | 1 | 40 | DW694 |   | Y | 2026-08-12 07:50:15 | 2026-08-12 07:50:08 | HH\_SVC |
| 418214090 | BOLR | 2026-08-12 07:49:38 | 0412368040 | DSM |   | 4500319699 | DISPATCH | IMG78192147 | 1 |   |   | Y | 2026-08-12 07:50:19 | 2026-08-12 07:50:10 | LOADPOINT |
| 418214502 | UNLD | 2026-08-12 07:44:57 | 0410254471 | HUR | SV28147 |   | HANDHELD | 11 | 2 | DW580 |   | E | 2026-08-12 07:50:47 | 2026-08-12 07:50:41 | HH\_SVC |
| 418214724 | UNLD | 2026-08-12 07:50:20 | 0418099496 | MKT | SV48541 |   | HANDHELD | 8 | 1 | DW963 |   | Y | 2026-08-12 07:51:34 | 2026-08-12 07:51:28 | HH\_SVC |
| 418214873 | TPOS | 2026-08-12 07:49:32 |   | STC | SP48335 |   | TELEMAT | 45.8967 | -95.3818 | 501719 | Alexandria MN | Y | 2026-08-12 07:52:40 | 2026-08-12 07:52:39 | TELEMATIC |
| 418214987 | DEPT | 2026-08-12 07:53:20 | 0414996886 | MKT | SV28128 |   | DISPATCH | HUR | 3098292 | 4897 |   | Y | 2026-08-12 07:54:57 | 2026-08-12 07:54:49 | LOADPOINT |
| 418215175 | PKUP | 2026-08-12 07:54:31 | 0412821732 | KCK | SV53867 | po-3993 | HANDHELD | 8 | 6770 | 3925 |   | Y | 2026-08-12 07:55:50 | 2026-08-12 07:55:48 | HH\_SVC |
| 418215493 | PKUP | 2026-08-12 07:53:14 | 0412124101 | DSM | SV48378 | So 97341 | HANDHELD | 13 | 4980 | 4080 | call before dlvy | Y | 2026-08-12 07:57:18 | 2026-08-12 07:57:13 | HH\_SVC |
| 418215690 | ARRT | 2026-08-12 07:52:40 | 0418305101 | LNK | SV48487 |   | HANDHELD | 40 |   | 3692 |   | Y | 2026-08-12 07:58:18 | 2026-08-12 07:58:11 | HH\_SVC |
| 418215856 | ARRT | 2026-08-12 07:56:54 | 0412927491 | GTF | SP48402 |   | HANDHELD | 10 |   | 3236 |   | Y | 2026-08-12 07:58:12 | 2026-08-12 07:58:08 | HH\_SVC |
| 418216217 | LOAD | 2026-08-12 08:14:42 | 0410254471 | HUR | SP28530 |   | HANDHELD | 11 | 25 | DW580 |   | Y | 2026-08-12 08:18:43 | 2026-08-12 08:18:41 | HH\_SVC |
| 418216555 | UNLD | 2026-08-12 08:21:41 | 0412927491 | GTF | SP48402 |   | HANDHELD | 14 | 19 | DW941 |   | Y | 2026-08-12 08:22:25 | 2026-08-12 08:22:20 | HH\_SVC |
| 418216737 | TPOS | 2026-08-12 08:24:45 |   | BIS | SV48934 |   | TELEMAT | 46.8111 | -100.7159 | 288006 | Yard | Y | 2026-08-12 08:25:37 | 2026-08-12 08:25:33 | TELEMATIC |
| 418217027 | BOLR | 2026-08-12 08:36:51 | 0412124101 | DSM |   | So 97341 | DISPATCH | IMG77362716 | 1 |   |   | Y | 2026-08-12 08:37:52 | 2026-08-12 08:37:45 | LOADPOINT |
| 418217386 | DEPT | 2026-08-12 08:40:05 | 0410254471 | HUR | SP28530 |   | DISPATCH | LNK | 3409781 | 2848 |   | Y | 2026-08-12 08:40:42 | 2026-08-12 08:40:40 | LOADPOINT |
| 418217659 | BOLR | 2026-08-12 08:42:42 | 0412821732 | KCK |   | po-3993 | DISPATCH | IMG71852100 | 1 |   |   | Y | 2026-08-12 08:43:34 | 2026-08-12 08:43:31 | LOADPOINT |
| 418217797 | PKUP | 2026-08-12 08:46:17 | 0415152150 | WMR | SP48692 | WO9919b | HANDHELD | 4 | 4509 | 3331 | call before dlvy | Y | 2026-08-12 08:50:51 | 2026-08-12 08:50:43 | HH\_SVC |
| 418218116 | UNLD | 2026-08-12 08:52:42 | 0418305101 | LNK | SV48487 |   | HANDHELD | 12 | 28 | DW515 |   | Y | 2026-08-12 08:55:37 | 2026-08-12 08:55:33 | HH\_SVC |
| 418218512 | TPOS | 2026-08-12 08:55:12 |   | DIK | SV53371 |   | TELEMAT | 47.1101 | -104.7071 | 174459 | Glendive MT | Y | 2026-08-12 08:57:00 | 2026-08-12 08:56:52 | TELEMATIC |
| 418218809 | PKUP | 2026-08-12 08:59:57 | 0416310996 | GRB | SV53790 | po-2685 | HANDHELD | 6 | 278 | 2182 |   | Y | 2026-08-12 09:04:47 | 2026-08-12 09:04:41 | HH\_SVC |
| 418218893 | APPT | 2026-08-12 09:03:30 | 0412927491 | BIS |   | po-4418 | DISPATCH | 202608180730 | A | kmoen | Contact Deb x214 | Y | 2026-08-12 09:05:22 | 2026-08-12 09:05:16 | LOADPOINT |
| 418219187 | ARRT | 2026-08-12 09:05:31 | 0412124101 | DSM | SV48378 |   | HANDHELD | 48 |   | 4080 |   | Y | 2026-08-12 09:08:17 | 2026-08-12 09:08:16 | HH\_SVC |
| 418219456 | TPOS | 2026-08-12 09:08:24 |   | BIS | SP53942 |   | TELEMAT | 46.9177 | -98.7058 | 112829 | Jamestown ND | Y | 2026-08-12 09:12:48 | 2026-08-12 09:12:45 | TELEMATIC |
| 418219755 | BOLR | 2026-08-12 09:14:57 | 0414188714 | EAU |   | 4500889388 | DISPATCH | IMG77711917 | 1 |   |   | Y | 2026-08-12 09:17:02 | 2026-08-12 09:16:59 | LOADPOINT |
| 418220036 | TPOS | 2026-08-12 09:12:51 |   | RST | SP28103 |   | TELEMAT | 43.6443 | -93.3657 | 357690 | Albert Lea MN | Y | 2026-08-12 09:16:36 | 2026-08-12 09:16:28 | TELEMATIC |
| 418220190 | LOAD | 2026-08-12 09:12:12 | 0416997302 | ABR | SP28635 |   | HANDHELD | 10 | 28 | DW238 |   | Y | 2026-08-12 09:17:55 | 2026-08-12 09:17:51 | HH\_SVC |
| 418220296 | ARRT | 2026-08-12 09:17:00 | 0412368040 | DSM | SV53113 |   | HANDHELD | 45 |   | 2900 |   | Y | 2026-08-12 09:20:33 | 2026-08-12 09:20:31 | HH\_SVC |
| 418220412 | UNLD | 2026-08-12 09:30:35 | 0412124101 | DSM | SV48378 |   | HANDHELD | 13 | 36 | DW638 |   | Y | 2026-08-12 09:32:33 | 2026-08-12 09:32:28 | HH\_SVC |

… (378 more rows in the original file)

## shipment\_event\_stats.xlsx

[Open the file](inputs/shipment_event_stats.xlsx) · Excel workbook, 15 KB

**Sheet: Top SQL**

| FRTPRD, AWR, average per weekday Aug 3 to Aug 14, 2026. SHIPMENT\_EVENT and WRK\_TERM\_BOARD statements only. Elapsed, gets and rows are per execution. |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| SQL\_ID | What it is | Owner | Execs per day | Elapsed, s | Buffer gets | Rows | DB time, h per day | Plan today | SQL text | Note |
| 7kq2m9xw4vd1t | LoadPoint portal, trace by PRO | LoadPoint (vendor) | 2340 | 11.8 | 1340212 | 14 | 7.67 | INDEX FAST FULL SCAN IX\_SHIPMENT\_EVENT\_01, TABLE ACCESS BY INDEX ROWID | SELECT \* FROM SHIPMENT\_EVENT WHERE REPLACE(UPPER(PRO\_NBR),'-','') = :1 ORDER BY EVENT\_DTM DESC | New in LoadPoint 8.2 |
| 3fhz8n0pru5ca | LoadPoint dispatch, shipment history | LoadPoint (vendor) | 88400 | 0.004 | 27 | 21 | 0.1 | INLIST ITERATOR, INDEX RANGE SCAN IX\_SHIPMENT\_EVENT\_01 | SELECT \* FROM SHIPMENT\_EVENT WHERE PRO\_NBR IN (:1, :2) ORDER BY EVENT\_DTM | Sends the PRO both ways, plain and with hyphens |
| b5w1yt6gj93kx | LoadPoint portal, customer reference | LoadPoint (vendor) | 640 | 38.6 | 5702118 | 6 | 6.86 | TABLE ACCESS FULL SHIPMENT\_EVENT | SELECT \* FROM SHIPMENT\_EVENT WHERE UPPER(CUST\_REF\_NBR) = UPPER(:1) AND EVENT\_DTM &gt;= SYSDATE - 90 ORDER BY EVENT\_DTM DESC | New in LoadPoint 8.2 |
| 0mv7c4rzq8s2n | LoadPoint yard, trailer history | LoadPoint (vendor) | 5300 | 1.42 | 9184 | 58 | 2.09 | INDEX RANGE SCAN IX\_SHIPMENT\_EVENT\_06, TABLE ACCESS BY INDEX ROWID (filter EVENT\_DTM) | SELECT EVENT\_ID, EVENT\_TYPE\_CD, EVENT\_DTM, TERMINAL\_CD, PRO\_NBR, ATTR\_TXT1, ATTR\_TXT2 FROM SHIPMENT\_EVENT WHERE TRAILER\_NBR = :1 AND EVENT\_DTM BETWEEN :2 AND :3 ORDER BY EVENT\_DTM | Screen defaults to the last 14 days |
| 9xg4b2kdw7tpu | LoadPoint event screen, correct a time | LoadPoint (vendor) | 14 | 0.006 | 19 | 1 | 0 | INDEX UNIQUE SCAN PK\_SHIPMENT\_EVENT | UPDATE SHIPMENT\_EVENT SET EVENT\_DTM = :1 WHERE EVENT\_ID = :2 | Bad handheld clocks, some off by months |
| f8n3s6vhy1mqz | Event insert, all sources | LoadPoint (vendor) | 310000 | 0.003 | 41 | 1 | 0.26 | LOAD TABLE CONVENTIONAL | INSERT INTO SHIPMENT\_EVENT (EVENT\_ID, EVENT\_TYPE\_CD, EVENT\_DTM, ...) VALUES (SEQ\_SHIPMENT\_EVENT.NEXTVAL, :1, :2, ...) |   |
| 2zu5r9kc0wg7j | Event router, next batch | OPS packages | 17280 | 0.046 | 3866 | 19 | 0.22 | SORT ORDER BY STOPKEY, INDEX RANGE SCAN IX\_SHIPMENT\_EVENT\_04 | SELECT event\_id, event\_type\_cd, ... FROM shipment\_event WHERE process\_flg = 'N' ORDER BY event\_id FETCH FIRST 500 ROWS ONLY | PKG\_EVENT\_MAINT.GET\_NEXT\_BATCH |
| c1t8dq4xp6mvb | Event router, mark processed | OPS packages | 17100 | 0.011 | 212 | 19 | 0.05 | INDEX UNIQUE SCAN PK\_SHIPMENT\_EVENT | UPDATE shipment\_event SET process\_flg = :1, process\_dtm = SYSDATE WHERE event\_id = :2 | PKG\_EVENT\_MAINT.MARK\_PROCESSED, array bound |
| 5hj0w7zs3yk9r | Dock board, build | OPS packages | 558 | 42.3 | 5703480 | 318 | 6.56 | TABLE ACCESS FULL SHIPMENT\_EVENT, HASH GROUP BY | INSERT INTO wrk\_term\_board (...) SELECT ... FROM shipment\_event WHERE terminal\_cd = :1 AND TRUNC(event\_dtm) = :2 AND pro\_nbr IS NOT NULL GROUP BY ... | PKG\_TERMINAL\_BOARD.BUILD\_BOARD. 31 terminals, hourly, 18 hours |
| gd6p2nuv8x4fm | Dock board, appointments | OPS packages | 558 | 39.1 | 5702655 | 37 | 6.06 | TABLE ACCESS FULL SHIPMENT\_EVENT, MERGE | MERGE INTO wrk\_term\_board ... FROM shipment\_event WHERE event\_type\_cd = 'APPT' AND terminal\_cd = :1 AND SUBSTR(attr\_txt1,1,8) = TO\_CHAR(:2,'YYYYMMDD') AND attr\_txt2 = 'A' ... | PKG\_TERMINAL\_BOARD.BUILD\_BOARD |
| 8ya3k5mt1c7wh | Dock board, clear work rows | OPS packages | 558 | 1.9 | 19640 | 342 | 0.29 | TABLE ACCESS FULL WRK\_TERM\_BOARD | DELETE FROM wrk\_term\_board WHERE session\_id = :1 | PKG\_TERMINAL\_BOARD.BUILD\_BOARD |
| 4rx9z0gq6bnsd | Dock board, read | OPS packages | 558 | 1.7 | 19604 | 355 | 0.26 | TABLE ACCESS FULL WRK\_TERM\_BOARD, SORT ORDER BY | SELECT pro\_nbr, ... FROM wrk\_term\_board WHERE session\_id = :1 ORDER BY appt\_txt NULLS LAST, pro\_nbr | PKG\_TERMINAL\_BOARD.OPEN\_BOARD |
| av2f7h1wk8p5t | Warehouse extract | DW\_EXTRACT | 1 | 214 | 1022377 | 965210 | 0.06 | INDEX RANGE SCAN IX\_SHIPMENT\_EVENT\_02, TABLE ACCESS BY INDEX ROWID | SELECT \* FROM SHIPMENT\_EVENT WHERE EVENT\_DTM &gt;= TRUNC(SYSDATE) - 3 AND EVENT\_DTM &lt; TRUNC(SYSDATE) | Daily 02:15, reloads three days |
| 6cw4v9ysx2zgn | Exception report | OPS\_REPORT\_RO | 1 | 44.7 | 5702940 | 23918 | 0.01 | TABLE ACCESS FULL SHIPMENT\_EVENT | SELECT ... FROM SHIPMENT\_EVENT WHERE EVENT\_TYPE\_CD IN ('OSD','DMG','REFU') AND EVENT\_DTM &gt;= TRUNC(SYSDATE) - 7 | Daily 06:00 |
| 1pd8q3bmu0hkv | Retention purge | OPS packages |   | 68412 | 287604118 | 8214906 |   | INDEX RANGE SCAN IX\_SHIPMENT\_EVENT\_02, DELETE | DELETE FROM shipment\_event WHERE event\_dtm &lt; :1 AND ROWNUM &lt;= 50000 | PKG\_EVENT\_MAINT.PURGE\_EVENTS. Monthly, now disabled. Figures are for the whole run of March 1, 2026 |

**Sheet: Rows by month**

| Count by TRUNC(EVENT\_DTM,'MM'), taken Aug 15, 2026 06:20. August is through the 14th. |   |
|---|---|
| Event month | Rows |
| 2024-03 | 9077401 |
| 2024-04 | 9434315 |
| 2024-05 | 9564047 |
| 2024-06 | 9427642 |
| 2024-07 | 9238762 |
| 2024-08 | 9497915 |
| 2024-09 | 9736411 |
| 2024-10 | 9989756 |
| 2024-11 | 8927682 |
| 2024-12 | 8515697 |
| 2025-01 | 8395215 |
| 2025-02 | 8381798 |
| 2025-03 | 9407968 |
| 2025-04 | 9689082 |
| 2025-05 | 9771710 |
| 2025-06 | 9962852 |
| 2025-07 | 9373733 |
| 2025-08 | 9870863 |
| 2025-09 | 10137342 |
| 2025-10 | 10357833 |
| 2025-11 | 9190396 |
| 2025-12 | 8623046 |
| 2026-01 | 8487263 |
| 2026-02 | 8359496 |
| 2026-03 | 9695961 |
| 2026-04 | 9886735 |
| 2026-05 | 10203025 |
| 2026-06 | 10219690 |
| 2026-07 | 9666644 |
| 2026-08 | 4476085 |
| Total | 277566365 |

**Sheet: Segments**

| DBA\_SEGMENTS and DBA\_INDEX\_USAGE, Aug 15, 2026. Usage counts restarted July 11, 2026 with the LoadPoint 8.2 upgrade. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Segment | Type | Columns | Rows or entries | Size, GB | Tablespace | Times used | Last used |
| SHIPMENT\_EVENT | Table |   | 277566365 | 42.4 | OPS\_DATA |   |   |
| PK\_SHIPMENT\_EVENT | Index | EVENT\_ID | 277566365 | 5 | OPS\_IDX | 11902340 | 2026-08-14 |
| IX\_SHIPMENT\_EVENT\_01 | Index | PRO\_NBR | 216955294 | 5.5 | OPS\_IDX | 2640118 | 2026-08-14 |
| IX\_SHIPMENT\_EVENT\_02 | Index | EVENT\_DTM | 277566365 | 5.6 | OPS\_IDX | 35 | 2026-08-14 |
| IX\_SHIPMENT\_EVENT\_03 | Index | TERMINAL\_CD | 277566365 | 4.3 | OPS\_IDX | 0 | none since 2026-07-11 |
| IX\_SHIPMENT\_EVENT\_04 | Index | PROCESS\_FLG | 277566365 | 4.3 | OPS\_IDX | 518470 | 2026-08-14 |
| IX\_SHIPMENT\_EVENT\_05 | Index | CUST\_REF\_NBR | 50794644 | 1.4 | OPS\_IDX | 0 | none since 2026-07-11 |
| IX\_SHIPMENT\_EVENT\_06 | Index | TRAILER\_NBR | 212060702 | 4.1 | OPS\_IDX | 159330 | 2026-08-14 |
| IX\_SHIPMENT\_EVENT\_07 | Index | EVENT\_TYPE\_CD, SOURCE\_SYS\_CD | 277566365 | 7.6 | OPS\_IDX | 0 | none since 2026-07-11 |
| WRK\_TERM\_BOARD | Table |   | 2618404 | 0.15 | OPS\_DATA |   |   |

**Sheet: Columns**

| SHIPMENT\_EVENT column statistics, gathered Aug 15, 2026. Length is the average over rows that are not null and includes the length byte. Average row length 141 bytes. |   |   |   |   |
|---|---|---|---|---|
| Column | Distinct values | Nulls | Avg length, bytes | Histogram |
| EVENT\_ID | 277566365 | 0 | 7 | None |
| EVENT\_TYPE\_CD | 14 | 0 | 5 | Frequency |
| EVENT\_DTM | 61204992 | 0 | 8 | None |
| PRO\_NBR | 10318464 | 60611071 | 12 | None |
| TERMINAL\_CD | 31 | 0 | 4 | Frequency |
| TRAILER\_NBR | 6214 | 65505663 | 7 | None |
| CUST\_REF\_NBR | 9871360 | 226771721 | 13 | None |
| SOURCE\_SYS\_CD | 5 | 0 | 9 | Frequency |
| ATTR\_TXT1 | 18440192 | 1110265 | 11 | None |
| ATTR\_TXT2 | 5190656 | 36361193 | 8 | None |
| ATTR\_TXT3 | 1604608 | 42190087 | 8 | None |
| ATTR\_TXT4 | 4201472 | 205954242 | 27 | None |
| PROCESS\_FLG | 3 | 0 | 2 | Frequency |
| PROCESS\_DTM | 58720256 | 1412 | 8 | None |
| CREATED\_DTM | 63700992 | 0 | 8 | None |
| CREATED\_BY | 412 | 0 | 10 | None |
| PROCESS\_FLG values |   |   |   |   |
| Y | 277561866 |   |   |   |
| E | 3087 |   |   |   |
| N | 1412 |   |   |   |

**Sheet: Event types**

| REF\_EVENT\_TYPE with row counts, Aug 15, 2026. Blank means the attribute is not used for that type. TPOS rows carry no PRO. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| EVENT\_TYPE\_CD | Description | Rows | ATTR\_TXT1 | ATTR\_TXT2 | ATTR\_TXT3 | ATTR\_TXT4 |
| PKUP | Pickup complete | 11950678 | Pieces | Weight, lb | Driver no. | Shipper remarks |
| BOLR | Bill of lading received | 11983146 | Image id | Page count |   |   |
| ARRT | Arrived at terminal | 30941093 | Door | Seal no. | Driver no. |   |
| DEPT | Departed terminal | 30210976 | Next terminal | Seal no. | Driver no. |   |
| LOAD | Scanned onto trailer | 41023242 | Pieces | Door | Dock worker |   |
| UNLD | Scanned off trailer | 40647498 | Pieces | Door | Dock worker |   |
| OFD | Out for delivery | 12189934 | Route | Stop no. | Driver no. |   |
| DLVD | Delivered | 11626003 | Signed by | Pieces | Driver no. | Receiver remarks |
| APPT | Delivery appointment | 8604327 | Appointment, YYYYMMDDHH24MI | A = active, C = cancelled or moved | Booked by | Contact and dock notes |
| OSD | Over or short | 1667260 | O or S | Pieces | Claim no. | Remarks |
| DMG | Damage | 1105291 | Damage code | Pieces | Claim no. | Remarks |
| REFU | Refused by receiver | 557188 | Reason code | Pieces |   | Remarks |
| STAT | Status from interline partner (EDI 214) | 14448658 | AT7 status code | AT7 reason code | Partner SCAC |   |
| TPOS | Trailer position or yard check | 60611071 | Latitude | Longitude | Odometer | Nearest place |
| APPT: LoadPoint and the portal do not take appointments more than 45 days ahead. EVENT\_DTM is when the appointment was booked. |   |   |   |   |   |   |

**Sheet: Environment**

| Instance settings that bear on this table. |   |
|---|---|
| Item | Value |
| Database | FRTPRD, Oracle Database 19c Enterprise Edition 19.24, Linux x86-64, single instance with one Data Guard standby |
| Licensed options | Partitioning, Diagnostics Pack, Tuning Pack |
| Not licensed | Advanced Compression, In-Memory, RAC |
| Server | 24 cores, 256 GB; SGA 120 GB, PGA target 40 GB |
| db\_block\_size | 8192 |
| cursor\_sharing | EXACT |
| query\_rewrite\_enabled | TRUE |
| global\_temp\_table\_stats | SESSION |
| temp\_undo\_enabled | FALSE |
| undo\_retention | 14400 |
| parallel\_max\_servers | 32 |
| force\_logging | YES (standby database) |
| Tablespace OPS\_DATA | 118 GB, 31 GB free |
| Tablespace OPS\_IDX | 64 GB, 9 GB free |
| Tablespace EVT\_DATA | 90 GB, empty, for SHIPMENT\_EVENT |
| Tablespace EVT\_IDX | 70 GB, empty, for SHIPMENT\_EVENT |
| Tablespace TEMP | 96 GB |
| Test database | FRTTST, same version and options, full copy of SHIPMENT\_EVENT refreshed Aug 9 |
