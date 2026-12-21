# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07\_wms\_backout.sql

[Open the file](inputs/2026-07_wms_backout.sql) · SQL code, 1 KB

```
-- ======================================================================
-- 2026-07_wms_backout.sql      undoes 2026-07_wms_change.sql, last step first
-- Run only the steps you need. Each one stands alone.
-- Run as:   psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms
-- ======================================================================
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';

-- STEP 3   CR 26-026
SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_appointment_door_scheduled_at;
SET lock_timeout = '5s';

-- STEP 2   CR 26-025   puts the blanks back from the before-image
BEGIN;
UPDATE wh.appointment a SET carrier = b.carrier
  FROM archive.bk_26_025_appointment b
 WHERE b.appt_id = a.appt_id AND a.carrier IS NULL;
COMMIT;

-- STEP 1   CR 26-024   loses any reefer temps keyed since the change
BEGIN;
ALTER TABLE wh.appointment DROP COLUMN reefer_temp_f;
COMMIT;
```

## 2026-07\_wms\_change.sql

[Open the file](inputs/2026-07_wms_change.sql) · SQL code, 3 KB

```
-- ======================================================================
-- 2026-07_wms_change.sql
-- Window:   Sunday 2026-07-26, 01:30-05:00
-- CRs:      26-024, 26-025, 26-026
-- Run as:   psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f 2026-07_wms_change.sql
-- Backout:  2026-07_wms_backout.sql
-- ======================================================================
\timing on
\pset pager off
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';

-- ----------------------------------------------------------------------
-- STEP 1   CR 26-024   Reefer temperature at the door
-- ----------------------------------------------------------------------
\echo STEP 1  CR 26-024  appointment.reefer_temp_f
-- before: expect 0
SELECT count(*) AS col_exists FROM information_schema.columns
 WHERE table_schema = 'wh' AND table_name = 'appointment' AND column_name = 'reefer_temp_f';

BEGIN;
ALTER TABLE wh.appointment ADD COLUMN reefer_temp_f numeric(4,1);
COMMENT ON COLUMN wh.appointment.reefer_temp_f IS 'Trailer air temp read at the door on arrival, deg F';
COMMIT;

-- after: expect 1
SELECT count(*) AS col_exists FROM information_schema.columns
 WHERE table_schema = 'wh' AND table_name = 'appointment' AND column_name = 'reefer_temp_f';

-- ----------------------------------------------------------------------
-- STEP 2   CR 26-025   Carrier names that are really blanks
-- ----------------------------------------------------------------------
\echo STEP 2  CR 26-025  blank carriers to NULL
-- before: expect 267 (count on 7/20)
SELECT count(*) AS blank_carriers FROM wh.appointment WHERE btrim(carrier) = '';

BEGIN;
CREATE TABLE archive.bk_26_025_appointment AS
SELECT appt_id, carrier FROM wh.appointment WHERE btrim(carrier) = '';
UPDATE wh.appointment a SET carrier = NULL
  FROM archive.bk_26_025_appointment b WHERE b.appt_id = a.appt_id;
COMMIT;

-- after: expect 0
SELECT count(*) AS blank_carriers FROM wh.appointment WHERE btrim(carrier) = '';

-- ----------------------------------------------------------------------
-- STEP 3   CR 26-026   Door board index
-- Not in a transaction block, so this one stands alone.
-- ----------------------------------------------------------------------
\echo STEP 3  CR 26-026  ix_appointment_door_scheduled_at
SET lock_timeout = 0;
CREATE INDEX CONCURRENTLY ix_appointment_door_scheduled_at
    ON wh.appointment (door, scheduled_at);
SET lock_timeout = '5s';

-- after: expect one row, indisvalid = t
SELECT indexrelid::regclass AS index_name, indisvalid
  FROM pg_index WHERE indexrelid = 'wh.ix_appointment_door_scheduled_at'::regclass;

ANALYZE wh.appointment;
\echo DONE  2026-07
```

## 2026-07\_wms\_runsheet.docx

[Open the file](inputs/2026-07_wms_runsheet.docx) · Word document, 37 KB

Window: Sunday July 26, 2026, 1:30 to 5:00 am Database: wms on scc-db01 (PostgreSQL 16.14) Run by: Tyler Shaw

#### Before you start

- Nightly dump finished: log ends with DONE and tonight's date. 1:26 TS

- No session in a transaction longer than a minute: SELECT pid, usename, state, now() - xact_start FROM pg_stat_activity WHERE xact_start \< now() - interval '1 minute'; expect 0 rows. 1:28 TS

- Go. If either check fails, wait 15 minutes and try again. If it is still failing at 3:30, call it off and leave me a note. 1:30 TS

#### Steps

psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f 2026-07_wms_change.sql

| **Step** | **CR** | **What it does**                                                                        | **Locks**                                   | **Should take** | **You should see**                  | **If not**                                                                            | **Manual**                                  | **Start** | **Finish** | **Init.** |
|----------|--------|-----------------------------------------------------------------------------------------|---------------------------------------------|-----------------|-------------------------------------|---------------------------------------------------------------------------------------|---------------------------------------------|-----------|------------|-----------|
| 1        | 26-024 | Adds reefer_temp_f to appointment. New column is empty.                                 | ACCESS EXCLUSIVE on appointment, an instant | under 1 sec     | col_exists 0, then 1                | Lock timeout: nothing changed, run the step again. Other error: stop, skip to step 2. | ALTER TABLE, Notes                          | 1:31      | 1:31       | TS        |
| 2        | 26-025 | Turns blank carrier names into NULL. Old values saved in archive.bk_26_025_appointment. | Row locks only                              | under 5 sec     | blank_carriers 267 or close, then 0 | It rolls back by itself. Skip it and go on.                                           | 13.3.1 Table-level locks                    | 1:31      | 1:31       | TS        |
| 3        | 26-026 | Index on appointment (door, scheduled_at) for the door board.                           | SHARE UPDATE EXCLUSIVE, writes carry on     | under 10 sec    | index listed, indisvalid t          | indisvalid f: run backout step 3, then try step 3 once more.                          | CREATE INDEX, Building Indexes Concurrently | 1:32      | 1:32       | TS        |

#### Backing out

2026-07_wms_backout.sql has the same step numbers, last one first. Step 1 can be undone any time, but any reefer temps keyed since then are lost. Steps 2 and 3 undo cleanly.

#### Afterward

Open the door board and the yard screen from the office PC. Both should load. 1:36 TS, both fine. 270 blank carriers, not 267, three new ones last week.

## change\_request\_log.xlsx

[Open the file](inputs/change_request_log.xlsx) · Excel workbook, 10 KB

**Sheet: Open**

| WMS database change requests - open |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| CR | Opened | Requested by | Dept | Short title | What they want | Objects | Approved by | Approved | Status |
| 26-027 | 2026-07-14 | Linh Collins | Billing | Split storage and handling on invoices | Two charge lines per pallet instead of one. Waiting on Linh to settle the rate table with two customers first. | order\_hdr, new tables |   |   | Parked |
| 26-028 | 2026-07-16 | Jacqueline Pena | Customer accounts | Lot numbers up to 40 characters | Three customers are moving to longer traceability lot codes this fall. Longest sample they sent is 31 characters and we stop at 15, so their ASNs bounce. Make customer\_lot\_no 40 on the lot table and on the ASN lines that feed it. The on-hand screen, the customer portal and the lot trace report all … | wh.lot, wh.asn\_line | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-029 | 2026-07-21 | Judith Stephens | QA / food safety | Separate status for recalled pallets | Recalled stock is sitting in QA hold with everything else. Add a pallet status recall\_hold. It should come right after qa\_hold in the status list (the screens sort in the type's own order). Recalled pallets behave like QA hold on the on-hand screen and the portal: still counted on hand, not counted … | wh.pallet\_status, wh.pallet, wh.v\_on\_hand | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-030 | 2026-07-21 | Judith Stephens | QA / food safety | Every scan must have a pallet | Blank-pallet scans broke a lot trace in the spring audit. The old ones were cleaned up in June (26-021) and the app no longer sends them. Have the database refuse a scan\_event with no pallet\_id. | wh.scan\_event.pallet\_id | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-031 | 2026-07-23 | Jeanette Burns | Inventory control | Scans must belong to a real employee | 1,318 scans from summer 2022 carry agency badge numbers that were never set up as employees. Put those under employee 900 (TEMP LABOR - UNASSIGNED), then have the database only accept employee\_id values that exist in the employee table. | wh.scan\_event.employee\_id, wh.employee | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-032 | 2026-07-28 | Miguel Hunter | Warehouse floor | Faster scans-by-person report | End-of-shift report takes most of a minute per person. Lisa pulled the query: SELECT scan\_type, count(\*) FROM wh.scan\_event WHERE employee\_id = \$1 AND scanned\_at &gt;= \$2 AND scanned\_at &lt; \$3 GROUP BY scan\_type. Add an index that suits it. While you are there, drop ix\_scan\_event\_device. It was … | wh.scan\_event | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-033 | 2026-08-03 | Vincent Crabtree | Refrigeration | Temperature readings: quarterly month roll | The usual every-three-months job. Add September, October and November 2026. Take everything older than the 36 full months before August 2026 offline and into the archive schema. Keep those tables, Tyler dumps them before they are dropped. | wh.temp\_reading | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-034 | 2026-08-03 | Vincent Crabtree | Refrigeration | Faster sensor charts | Charting one sensor over a week or a month reads every sensor for that stretch. Index temp\_reading by sensor, then time. All the months that stay online, and new months should get it without anyone remembering to add it. | wh.temp\_reading | S. Welch | 2026-08-11 | Approved - Aug 23 |
| 26-035 | 2026-08-12 | Lisa Long | Applications | Dock door as its own table | Door numbers are typed in as plain numbers. Lisa would like a door table with type and leveler notes. | wh.appointment |   |   | New |
| 26-036 | 2026-08-14 | Linh Collins | Billing | Read-only login for the outside accountant | Wants month-end storage totals only. | to be decided |   |   | New |

**Sheet: Closed 2026**

| WMS database change requests - closed, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| CR | Opened | Requested by | Dept | Short title | Done |
| 26-001 | 2026-01-06 | Vincent Crabtree | Refrigeration | Add sensors T-105 to T-112 to sensor table | 2026-01-25 |
| 26-002 | 2026-01-08 | Jacqueline Pena | Customer accounts | portal\_enabled on for C0044 | 2026-01-12 |
| 26-003 | 2026-01-13 | Linh Collins | Billing | billing\_cycle check: allow S (semi-monthly) | 2026-01-25 |
| 26-004 | 2026-01-20 | Miguel Hunter | Warehouse floor | Mark aisle 14 locations unusable during rack repair | 2026-01-22 |
| 26-005 | 2026-02-02 | Vincent Crabtree | Refrigeration | Month roll: add Mar-May 2026, detach Nov 2022-Jan 2023 | 2026-02-22 |
| 26-006 | 2026-02-04 | Vincent Crabtree | Refrigeration | Rebuild bloated read\_at indexes on temp\_reading | 2026-02-22 |
| 26-007 | 2026-02-10 | Judith Stephens | QA / food safety | allergen code on item | 2026-02-22 |
| 26-008 | 2026-02-17 | Jeanette Burns | Inventory control | pallet status: add disposed | 2026-03-22 |
| 26-009 | 2026-02-24 | Lisa Long | Applications | touch trigger for pallet.updated\_at | 2026-03-22 |
| 26-010 | 2026-03-03 | Jeanette Burns | Inventory control | Partial index for QA hold list | 2026-03-22 |
| 26-011 | 2026-03-09 | Miguel Hunter | Warehouse floor | seal\_no on appointment | 2026-03-22 |
| 26-012 | 2026-03-17 | Judith Stephens | QA / food safety | v\_lot\_trace: add device number | 2026-04-26 |
| 26-013 | 2026-03-24 | Linh Collins | Billing | Fix two duplicate order numbers, C0017 | 2026-03-26 |
| 26-014 | 2026-04-07 | Lisa Long | Applications | Unique key on order number per customer | 2026-04-26 |
| 26-015 | 2026-04-14 | Jacqueline Pena | Customer accounts | country\_of\_origin on lot | 2026-04-26 |
| 26-016 | 2026-05-04 | Vincent Crabtree | Refrigeration | Month roll: add Jun-Aug 2026, detach Feb-Apr 2023 | 2026-05-17 |
| 26-017 | 2026-05-05 | Vincent Crabtree | Refrigeration | excursion: reviewed\_by | 2026-05-17 |
| 26-018 | 2026-05-12 | Miguel Hunter | Warehouse floor | blast\_in / blast\_out scan types | 2026-05-17 |
| 26-019 | 2026-05-19 | Lisa Long | Applications | v\_open\_appointments for the yard screen | 2026-06-28 |
| 26-020 | 2026-05-26 | Jeanette Burns | Inventory control | No negative case counts on pallet | 2026-06-28 |
| 26-021 | 2026-06-02 | Judith Stephens | QA / food safety | Clean up scans with no pallet; foreign key scan\_event to pallet | 2026-06-28 |
| 26-022 | 2026-06-09 | Linh Collins | Billing | Close 2019 orders left open by the conversion | 2026-06-28 |
| 26-023 | 2026-06-16 | Jacqueline Pena | Customer accounts | Rename C0052 after their merger | 2026-06-18 |
| 26-024 | 2026-06-30 | Judith Stephens | QA / food safety | Reefer temp at the door on appointment | 2026-07-26 |
| 26-025 | 2026-07-02 | Jeanette Burns | Inventory control | Blank carrier names to NULL | 2026-07-26 |
| 26-026 | 2026-07-07 | Miguel Hunter | Warehouse floor | Index for the door board | 2026-07-26 |

## db\_change\_procedure.docx

[Open the file](inputs/db_change_procedure.docx) · Word document, 38 KB

Shingle Creek Cold Storage \| Rev 6, March 2, 2026 \| Owner: Selam Welch

#### 1. When

Changes go in once a month, on a Sunday between 1:30 and 5:00 am. The nightly dump is finished by 12:45 am and receiving opens at 6:00. Tyler Shaw runs the packet. The DBA writes it and is asleep.

#### 2. What stays up

We do not take the WMS down. Two people run the blast freezers all night and scan pallets in and out, and the temperature gateway writes every sensor once a minute around the clock.

- Nothing may hold up scans or temperature readings for more than about 10 seconds. The gateway holds a minute of readings. After that it drops them, and those readings are a food safety record.

- That covers writes to pallet, scan_event and temp_reading, and lookups the scanner makes on lot, item, location and employee.

- A long step is fine if it lets those writes through. A step that blocks them has to be a quick one.

- Before each change, read the manual for the exact command: what it locks, whether it scans or rewrites the table, and whether it can go in a transaction block. The manual for the version we are running, not the newest one.

#### 3. The packet

Three files, named by month:

| **File**                  | **What it is**                                                             |
|---------------------------|----------------------------------------------------------------------------|
| YYYY-MM_wms_change.sql    | The change script. One file, run with psql from top to bottom.             |
| YYYY-MM_wms_backout.sql   | Undoes the change script, last step first. Each step can be run by itself. |
| YYYY-MM_wms_runsheet.docx | What Tyler has in front of him that night. Two or three pages.             |

#### 4. Script habits

- Runs as wms_owner: psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f \<file\>

- Numbered steps, each headed with its CR number. One CR can take more than one step. Put steps in whatever order works, the CR order does not matter.

- Each step has a check before it and a check after it, with the expected answer in a comment.

- SET lock_timeout = '5s' for anything that takes a strong lock, so a stuck session fails the step instead of piling up scans behind it. Turn it off for the CONCURRENTLY commands.

- Use a transaction block wherever the command allows one and the pieces belong together. Say so in a comment where it cannot be.

- If a step updates existing rows, first save the old values in archive.bk\_\<CR\>\_\<table\>, for example archive.bk_26_025_appointment.

- Always write the schema name on objects you create, change or drop.

- ANALYZE a table after its column types or a lot of its rows change.

#### 5. Names

| **Thing**          | **Pattern**                       | **Example**                       |
|--------------------|-----------------------------------|-----------------------------------|
| Index              | ix\_\<table\>\_\<columns\>        | ix_appointment_door_scheduled_at  |
| Foreign key        | fk\_\<table\>\_\<parent\>         | fk_scan_event_pallet              |
| Check              | ck\_\<table\>\_\<what\>           | ck_pallet_cases                   |
| Month of readings  | temp_reading_yYYYYmMM             | temp_reading_y2026m08             |
| Index on one month | \<month table\>\_\<columns\>\_idx | temp_reading_y2026m08_read_at_idx |

#### 6. Temperature readings

temp_reading is split by month. We keep the current month and the 36 full months before it online, and stay three months ahead. The roll is done in February, May, August and November. Months that come off go to the archive schema as they are. Tyler dumps them to the NAS and drops them a few weeks later.

#### 7. Backout

If a step fails, Tyler stops there and follows the run sheet. If something cannot be undone, or can only be undone for a while, say so in the backout script and on the run sheet, so nobody finds out at 3 am.

#### 8. Run sheet

One row per step: step number, CR, what it does, what it locks and for how long, how long it should run, what Tyler should see, and what to do if he does not see it. Give the manual page you worked from for each step. Leave columns for start, finish and initials. Put the go/no-go checks at the top and the latest time to start the last long step.

## pg16\_manual\_pages.pdf

[Open the file](inputs/pg16_manual_pages.pdf) · PDF, 24 KB

```
--- page 1 of 10 ---
PostgreSQL 16 Documentation (condensed)
1
PostgreSQL 16 Documentation: pages for change work
Condensed from the PostgreSQL 16 manual and kept in the change folder. Only the parts we use are here, and
some passages are shortened. Section names match the manual.
Part
Manual section
1
5.11.2.2 Partition Maintenance
2
5.14 Dependency Tracking
3
13.3.1 Table-Level Locks
4
ALTER TABLE
5
ALTER TYPE
6
CREATE INDEX
7
DROP INDEX
8
ALTER INDEX
PostgreSQL Database Management System. Portions Copyright (c) The PostgreSQL Global Development Group. Portions Copyright
(c) 1994, The Regents of the University of California. Permission to use, copy, modify, and distribute this software and its
documentation for any purpose, without fee, and without a written agreement is hereby granted, provided that the above copyright
notice and this paragraph appear in all copies.
5.11.2.2. Partition Maintenance
Normally the set of partitions established when initially defining the table is not intended to remain static. It is
common to want to remove partitions holding old data and periodically add new partitions for new data.
The simplest option for removing old data is to drop the partition that is no longer necessary. DROP TABLE on a
partition requires taking an ACCESS EXCLUSIVE lock on the parent table. Another option that is often preferable
is to remove the partition from the partitioned table but retain access to it as a table in its own right. This has
two forms:
ALTER TABLE measurement DETACH PARTITION measurement_y2006m02;
ALTER TABLE measurement DETACH PARTITION measurement_y2006m02 CONCURRENTLY;
These allow further operations to be performed on the data before it is dropped, for example backing it up with
COPY, pg_dump, or similar tools. The first form of the command requires an ACCESS EXCLUSIVE lock on the
parent table. Adding the CONCURRENTLY qualifier as in the second form allows the detach operation to require
only a SHARE UPDATE EXCLUSIVE lock on the parent table, but see ALTER TABLE ... DETACH PARTITION
for details on the restrictions.
Similarly, a new partition can be added to handle new data. An empty partition can be created in the partitioned
table just as the original partitions were created:
CREATE TABLE measurement_y2008m02 PARTITION OF measurement
    FOR VALUES FROM ('2008-02-01') TO ('2008-03-01');
As an alternative, it is sometimes more convenient to create a new table outside the partition structure, and
attach it as a partition later. This allows new data to be loaded, checked, and transformed prior to it appearing in
the partitioned table. Moreover, the ATTACH PARTITION operation requires only a SHARE UPDATE EXCLUSIVE
lock on the partitioned table, as opposed to the ACCESS EXCLUSIVE lock required by CREATE TABLE ...
PARTITION OF, so it is more friendly to concurrent operations on the partitioned table. The CREATE TABLE
... LIKE option is helpful to avoid tediously repeating the parent table's definition:

--- page 2 of 10 ---
PostgreSQL 16 Documentation (condensed)
2
CREATE TABLE measurement_y2008m02
  (LIKE measurement INCLUDING DEFAULTS INCLUDING CONSTRAINTS);
ALTER TABLE measurement_y2008m02 ADD CONSTRAINT y2008m02
   CHECK ( logdate >= DATE '2008-02-01' AND logdate < DATE '2008-03-01' );
ALTER TABLE measurement ATTACH PARTITION measurement_y2008m02
    FOR VALUES FROM ('2008-02-01') TO ('2008-03-01' );
Before running the ATTACH PARTITION command, it is recommended to create a CHECK constraint on the table
to be attached that matches the expected partition constraint. That way, the system will be able to skip the scan
which is otherwise needed to validate the implicit partition constraint. Without the CHECK constraint, the table
will be scanned to validate the partition constraint while holding an ACCESS EXCLUSIVE lock on that partition.
It is recommended to drop the now-redundant CHECK constraint after the ATTACH PARTITION is complete.
Indexes may be created on partitioned tables so that they are applied automatically to the entire hierarchy. This
is very convenient, as not only will the existing partitions become indexed, but also any partitions that are
created in the future will. One limitation is that it's not possible to use the CONCURRENTLY qualifier when
creating such a partitioned index. To avoid long lock times, it is possible to use CREATE INDEX ON ONLY the
partitioned table; such an index is marked invalid, and the partitions do not get the index applied automatically.
The indexes on partitions can be created individually using CONCURRENTLY, and then attached to the index on
the parent using ALTER INDEX .. ATTACH PARTITION. Once indexes for all partitions are attached to the
parent index, the parent index is marked valid automatically. Example:
CREATE INDEX measurement_usls_idx ON ONLY measurement (unitsales);
CREATE INDEX CONCURRENTLY measurement_usls_200602_idx
    ON measurement_y2006m02 (unitsales);
ALTER INDEX measurement_usls_idx
    ATTACH PARTITION measurement_usls_200602_idx;
...
5.14. Dependency Tracking
When you create complex database structures involving many tables with foreign key constraints, views,
triggers, functions, etc. you implicitly create a net of dependencies between the objects. For instance, a table
with a foreign key constraint depends on the table it references.
To ensure the integrity of the entire database structure, PostgreSQL makes sure that you cannot drop objects
that other objects still depend on. The error message names the dependent objects. With DROP ... CASCADE all
the dependent objects are removed as well, recursively. To check what DROP ... CASCADE will do, run DROP
without CASCADE and read the DETAIL output.
For a user-defined function or procedure whose body is defined as a string literal, PostgreSQL tracks
dependencies associated with the function's externally-visible properties, such as its argument and result types,
but not dependencies that could only be known by examining the function body.

--- page 3 of 10 ---
PostgreSQL 16 Documentation (condensed)
3
13.3.1. Table-Level Locks
The list below shows the available lock modes and the contexts in which they are used automatically by
PostgreSQL. Two transactions cannot hold locks of conflicting modes on the same table at the same time. Once
acquired, a lock is normally held until the end of the transaction.
ACCESS SHARE
Conflicts with the ACCESS EXCLUSIVE lock mode only. The SELECT command acquires a lock of this
mode on referenced tables.
ROW SHARE
Conflicts with the EXCLUSIVE and ACCESS EXCLUSIVE lock modes. Acquired by SELECT with a FOR
UPDATE, FOR NO KEY UPDATE, FOR SHARE or FOR KEY SHARE option.
ROW EXCLUSIVE
Conflicts with the SHARE, SHARE ROW EXCLUSIVE, EXCLUSIVE, and ACCESS EXCLUSIVE lock modes. The
commands UPDATE, DELETE, INSERT, and MERGE acquire this lock mode on the target table (in addition to
ACCESS SHARE locks on any other referenced tables).
SHARE UPDATE EXCLUSIVE
Conflicts with the SHARE UPDATE EXCLUSIVE, SHARE, SHARE ROW EXCLUSIVE, EXCLUSIVE, and ACCESS
EXCLUSIVE lock modes. This mode protects a table against concurrent schema changes and VACUUM runs.
Acquired by VACUUM (without FULL), ANALYZE, CREATE INDEX CONCURRENTLY, CREATE STATISTICS,
COMMENT ON, REINDEX CONCURRENTLY, and certain ALTER INDEX and ALTER TABLE variants.
SHARE
Conflicts with the ROW EXCLUSIVE, SHARE UPDATE EXCLUSIVE, SHARE ROW EXCLUSIVE, EXCLUSIVE,
and ACCESS EXCLUSIVE lock modes. Acquired by CREATE INDEX (without CONCURRENTLY).
SHARE ROW EXCLUSIVE
Conflicts with every mode except ACCESS SHARE and ROW SHARE. This mode protects a table against
concurrent data changes, and is self-exclusive. Acquired by CREATE TRIGGER and some forms of ALTER
TABLE.
EXCLUSIVE
Conflicts with every mode except ACCESS SHARE. Acquired by REFRESH MATERIALIZED VIEW
CONCURRENTLY.
ACCESS EXCLUSIVE
Conflicts with locks of all modes. This mode guarantees that the holder is the only transaction accessing
the table in any way. Acquired by the DROP TABLE, TRUNCATE, REINDEX, CLUSTER, VACUUM FULL, and
REFRESH MATERIALIZED VIEW (without CONCURRENTLY) commands. Many forms of ALTER INDEX and
ALTER TABLE also acquire a lock at this level. This is also the default lock mode for LOCK TABLE
statements that do not specify a mode explicitly.

--- page 4 of 10 ---
PostgreSQL 16 Documentation (condensed)
4
Table 13.2. Conflicting Lock Modes (columns: existing lock mode)
Requested mode
ACCESS
SHARE
ROW
SHARE
ROW
EXCL.
SHARE
UPD. EXCL.
SHARE
SHARE
ROW
EXCL.
EXCL.
ACCESS
EXCL.
ACCESS SHARE
X
ROW SHARE
X
X
ROW EXCL.
X
X
X
X
SHARE UPD. EXCL.
X
X
X
X
X
SHARE
X
X
X
X
X
SHARE ROW EXCL.
X
X
X
X
X
X
EXCL.
X
X
X
X
X
X
X
ACCESS EXCL.
X
X
X
X
X
X
X
X

--- page 5 of 10 ---
PostgreSQL 16 Documentation (condensed)
5
ALTER TABLE
ALTER TABLE [ IF EXISTS ] [ ONLY ] name [ * ]
    action [, ... ]
ALTER TABLE [ IF EXISTS ] name
    SET SCHEMA new_schema
ALTER TABLE [ IF EXISTS ] name
    ATTACH PARTITION partition_name { FOR VALUES partition_bound_spec | DEFAULT }
ALTER TABLE [ IF EXISTS ] name
    DETACH PARTITION partition_name [ CONCURRENTLY | FINALIZE ]
where action is one of (those used here):
    ADD [ COLUMN ] [ IF NOT EXISTS ] column_name data_type [ column_constraint [ ... ] ]
    DROP [ COLUMN ] [ IF EXISTS ] column_name [ RESTRICT | CASCADE ]
    ALTER [ COLUMN ] column_name [ SET DATA ] TYPE data_type [ USING expression ]
    ALTER [ COLUMN ] column_name { SET | DROP } NOT NULL
    ADD table_constraint [ NOT VALID ]
    VALIDATE CONSTRAINT constraint_name
    DROP CONSTRAINT [ IF EXISTS ]  constraint_name [ RESTRICT | CASCADE ]
Description
ALTER TABLE changes the definition of an existing table. There are several subforms described below. Note
that the lock level required may differ for each subform. An ACCESS EXCLUSIVE lock is acquired unless
explicitly noted. When multiple subcommands are given, the lock acquired will be the strictest one required by
any subcommand.
SET DATA TYPE
This form changes the type of a column of a table. Indexes and simple table constraints involving the
column will be automatically converted to use the new column type by reparsing the originally supplied
expression. The optional USING clause specifies how to compute the new column value from the old; if
omitted, the default conversion is the same as an assignment cast from old data type to new.
When this form is used, the column's statistics are removed, so running ANALYZE on the table afterwards is
recommended.
SET/DROP NOT NULL
These forms change whether a column is marked to allow null values or to reject null values.
SET NOT NULL may only be applied to a column provided none of the records in the table contain a NULL
value for the column. Ordinarily this is checked during the ALTER TABLE by scanning the entire table;
however, if a valid CHECK constraint is found which proves no NULL can exist, then the table scan is
skipped.
ADD table_constraint [ NOT VALID ]
This form adds a new constraint to a table using the same constraint syntax as CREATE TABLE, plus the
option NOT VALID, which is currently only allowed for foreign key and CHECK constraints.
Normally, this form will cause a scan of the table to verify that all existing rows in the table satisfy the new
constraint. But if the NOT VALID option is used, this potentially-lengthy scan is skipped. The constraint
will still be enforced against subsequent inserts or updates. But the database will not assume that the
constraint holds for all rows in the table, until it is validated by using the VALIDATE CONSTRAINT option.
Although most forms of ADD table_constraint require an ACCESS EXCLUSIVE lock, ADD FOREIGN
KEY requires only a SHARE ROW EXCLUSIVE lock. Note that ADD FOREIGN KEY also acquires a SHARE
ROW EXCLUSIVE lock on the referenced table, in addition to the lock on the table on which the constraint is
declared.

--- page 6 of 10 ---
PostgreSQL 16 Documentation (condensed)
6
Foreign key constraints on partitioned tables may not be declared NOT VALID at present.
VALIDATE CONSTRAINT
This form validates a foreign key or check constraint that was previously created as NOT VALID, by
scanning the table to ensure there are no rows for which the constraint is not satisfied. Nothing happens if
the constraint is already marked valid.
This command acquires a SHARE UPDATE EXCLUSIVE lock. For a foreign key it also takes a ROW SHARE
lock on the referenced table.
SET SCHEMA
This form moves the table into another schema. Associated indexes, constraints, and sequences owned by
table columns are moved as well.
ATTACH PARTITION partition_name { FOR VALUES partition_bound_spec | DEFAULT }
This form attaches an existing table (which might itself be partitioned) as a partition of the target table. For
each index in the target table, a corresponding one will be created in the attached table; or, if an equivalent
index already exists, it will be attached to the target table's index, as if ALTER INDEX ATTACH PARTITION
had been executed.
A partition using FOR VALUES uses the same syntax for partition_bound_spec as CREATE TABLE. The table
to be attached must have all the same columns as the target table and no more; moreover, the column types
must also match. It must have all the NOT NULL and CHECK constraints of the target table.
If the new partition is a regular table, a full table scan is performed to check that existing rows in the table
do not violate the partition constraint. It is possible to avoid this scan by adding a valid CHECK constraint to
the table that allows only rows satisfying the desired partition constraint before running this command.
Attaching a partition acquires a SHARE UPDATE EXCLUSIVE lock on the parent table, in addition to the
ACCESS EXCLUSIVE locks on the table being attached and on the default partition (if any).
DETACH PARTITION partition_name [ CONCURRENTLY | FINALIZE ]
This form detaches the specified partition of the target table. The detached partition continues to exist as a
standalone table, but no longer has any ties to the table from which it was detached. Any indexes that were
attached to the target table's indexes are detached.
If CONCURRENTLY is specified, it runs using a reduced lock level to avoid blocking other sessions that
might be accessing the partitioned table. In this mode, two transactions are used internally. During the first
transaction, a SHARE UPDATE EXCLUSIVE lock is taken on both parent table and partition, and the partition
is marked as undergoing detach; at that point, the transaction is committed and all other transactions using
the partitioned table are waited for. Once all those transactions have completed, the second transaction
acquires SHARE UPDATE EXCLUSIVE on the partitioned table and ACCESS EXCLUSIVE on the partition,
and completes the detach process.
A CHECK constraint that duplicates the partition constraint is added to the partition. CONCURRENTLY cannot
be run in a transaction block and is not allowed if the partitioned table contains a default partition.
If FINALIZE is specified, a previous DETACH CONCURRENTLY invocation that was canceled or interrupted
is completed. At most one partition in a partitioned table can be pending detach at a time.

--- page 7 of 10 ---
PostgreSQL 16 Documentation (condensed)
7
Notes
Adding a column with a volatile DEFAULT or changing the type of an existing column will require the entire
table and its indexes to be rewritten. As an exception, when changing the type of an existing column, if the
USING clause does not change the column contents and the old type is either binary coercible to the new type or
an unconstrained domain over the new type, a table rewrite is not needed. However, indexes must always be
rebuilt unless the system can verify that the new index would be logically equivalent to the existing one. Table
and/or index rebuilds may take a significant amount of time for a large table; and will temporarily require as
much as double the disk space.
Adding a CHECK or NOT NULL constraint requires scanning the table to verify that existing rows meet the
constraint, but does not require a table rewrite.
The main reason for providing the option to specify multiple changes in a single ALTER TABLE is that multiple
table scans or rewrites can thereby be combined into a single pass over the table.
Scanning a large table to verify a new foreign key or check constraint can take a long time, and other updates to
the table are locked out until the ALTER TABLE ADD CONSTRAINT command is committed. The main purpose
of the NOT VALID constraint option is to reduce the impact of adding a constraint on concurrent updates. With
NOT VALID, the ADD CONSTRAINT command does not scan the table and can be committed immediately. After
that, a VALIDATE CONSTRAINT command can be issued to verify that existing rows satisfy the constraint. The
validation step does not need to lock out concurrent updates, since it knows that other transactions will be
enforcing the constraint for rows that they insert or update; only pre-existing rows need to be checked. Hence,
validation acquires only a SHARE UPDATE EXCLUSIVE lock on the table being altered.

--- page 8 of 10 ---
PostgreSQL 16 Documentation (condensed)
8
ALTER TYPE
ALTER TYPE name ADD VALUE [ IF NOT EXISTS ] new_enum_value
    [ { BEFORE | AFTER } neighbor_enum_value ]
ALTER TYPE name RENAME VALUE existing_enum_value TO new_enum_value
ADD VALUE [ IF NOT EXISTS ] new_enum_value [ { BEFORE | AFTER } neighbor_enum_value ]
This form adds a new value to an enum type. The new value's place in the enum's ordering can be specified
as being BEFORE or AFTER one of the existing values. Otherwise, the new item is added at the end of the
list of values.
If IF NOT EXISTS is specified, it is not an error if the type already contains the new value: a notice is
issued but no other action is taken.
RENAME VALUE
This form renames a value of an enum type. The value's place in the enum's ordering is not affected.
Notes
If ALTER TYPE ... ADD VALUE (the form that adds a new value to an enum type) is executed inside a
transaction block, the new value cannot be used until after the transaction has been committed.
Comparisons involving an added enum value will sometimes be slower than comparisons involving only
original members of the enum type. This will usually only occur if BEFORE or AFTER is used to set the new
value's sort position somewhere other than at the end of the list. The slowdown is usually insignificant.
From section 8.7, Enumerated Types: existing values cannot be removed from an enum type, nor can the sort
ordering of such values be changed, short of dropping and re-creating the enum type.
CREATE INDEX
CREATE [ UNIQUE ] INDEX [ CONCURRENTLY ] [ [ IF NOT EXISTS ] name ]
    ON [ ONLY ] table_name [ USING method ]
    ( { column_name | ( expression ) } [ ASC | DESC ] [ NULLS { FIRST | LAST } ] [, ...] )
    [ INCLUDE ( column_name [, ...] ) ]
    [ WITH ( storage_parameter [= value] [, ... ] ) ]
    [ TABLESPACE tablespace_name ]
    [ WHERE predicate ]
CONCURRENTLY
When this option is used, PostgreSQL will build the index without taking any locks that prevent
concurrent inserts, updates, or deletes on the table; whereas a standard index build locks out writes (but not
reads) on the table until it's done. There are several caveats to be aware of when using this option; see
Building Indexes Concurrently below.
IF NOT EXISTS
Do not throw an error if a relation with the same name already exists. Note that there is no guarantee that
the existing index is anything like the one that would have been created. Index name is required when IF
NOT EXISTS is specified.
ONLY
Indicates not to recurse creating indexes on partitions, if the table is partitioned. The default is to recurse.
name
The name of the index to be created. No schema name can be included here; the index is always created in
the same schema as its parent table.

--- page 9 of 10 ---
PostgreSQL 16 Documentation (condensed)
9
Building Indexes Concurrently

… (the rest is in the original file)
```

## prod\_checks\_2026-08-17.txt

[Open the file](inputs/prod_checks_2026-08-17.txt) · text, 12 KB

```
Production checks for the August change packet
Server: scc-db01   Database: wms   Pulled: Mon 2026-08-17, 10:05 am   By: T. Shaw
(psql session as wms_owner, pasted; my notes start with --)

wms=> \timing on
Timing is on.
wms=> SELECT current_setting('server_version') AS version, current_setting('TimeZone') AS tz;
                version                |       tz        
---------------------------------------+-----------------
 16.14 (Ubuntu 16.14-0ubuntu0.24.04.1) | America/Chicago
(1 row)

wms=> SELECT name, setting, unit FROM pg_settings
wms-> WHERE name IN ('lock_timeout','statement_timeout','maintenance_work_mem','max_parallel_maintenance_workers',
wms->                'work_mem','idle_in_transaction_session_timeout','autovacuum') ORDER BY 1;
                name                 | setting | unit 
-------------------------------------+---------+------
 autovacuum                          | on      | 
 idle_in_transaction_session_timeout | 300000  | ms
 lock_timeout                        | 0       | ms
 maintenance_work_mem                | 1048576 | kB
 max_parallel_maintenance_workers    | 2       | 
 statement_timeout                   | 0       | ms
 work_mem                            | 16384   | kB
(7 rows)


-- sizes. temp_reading is the total of all its partitions

wms=> SELECT table_name, est_rows, table_size, index_size FROM wms_sizes;   -- my temp view over pg_class
   table_name   | est_rows  | table_size | index_size 
----------------+-----------+------------+------------
 temp_reading   | 179206193 | 10 GB      | 7161 MB
 scan_event     |  17893880 | 1171 MB    | 1001 MB
 temp_hourly    |   3104778 | 178 MB     | 89 MB
 pallet         |    912406 | 80 MB      | 74 MB
 order_line     |    688120 | 34 MB      | 14 MB
 asn_line       |    231904 | 13 MB      | 4982 kB
 order_hdr      |    142377 | 12 MB      | 8342 kB
 appointment    |    118262 | 12 MB      | 6005 kB
 lot            |     96318 | 6772 kB    | 6396 kB
 asn            |     61940 | 4718 kB    | 1331 kB
 location       |     14208 | 777 kB     | 722 kB
 item           |      2317 | 217 kB     | 181 kB
 temp_excursion |      1466 | 128 kB     | 64 kB
 employee       |       188 | 40 kB      | 32 kB
 sensor         |       118 | 16 kB      | 32 kB
 customer       |        61 | 16 kB      | 32 kB
 temp_zone      |         5 | 8192 bytes | 16 kB
(17 rows)


-- temp_reading by month

wms=> SELECT c.relname, pg_get_expr(c.relpartbound, c.oid) AS bound, c.reltuples::bigint AS est_rows,
wms->        pg_size_pretty(pg_total_relation_size(c.oid)) AS total
wms-> FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
wms-> WHERE i.inhparent = 'wh.temp_reading'::regclass ORDER BY 1;
        relname        |                                  bound                                   | est_rows | total  
-----------------------+--------------------------------------------------------------------------+----------+--------
 temp_reading_y2023m05 | FOR VALUES FROM ('2023-05-01 00:00:00-05') TO ('2023-06-01 00:00:00-05') |  4276751 | 419 MB
 temp_reading_y2023m06 | FOR VALUES FROM ('2023-06-01 00:00:00-05') TO ('2023-07-01 00:00:00-05') |  4141657 | 406 MB
 temp_reading_y2023m07 | FOR VALUES FROM ('2023-07-01 00:00:00-05') TO ('2023-08-01 00:00:00-05') |  4273185 | 419 MB
 temp_reading_y2023m08 | FOR VALUES FROM ('2023-08-01 00:00:00-05') TO ('2023-09-01 00:00:00-05') |  4278558 | 420 MB
 temp_reading_y2023m09 | FOR VALUES FROM ('2023-09-01 00:00:00-05') TO ('2023-10-01 00:00:00-05') |  4142447 | 406 MB
 temp_reading_y2023m10 | FOR VALUES FROM ('2023-10-01 00:00:00-05') TO ('2023-11-01 00:00:00-05') |  4273062 | 419 MB
 temp_reading_y2023m11 | FOR VALUES FROM ('2023-11-01 00:00:00-05') TO ('2023-12-01 00:00:00-06') |  4124086 | 405 MB
 temp_reading_y2023m12 | FOR VALUES FROM ('2023-12-01 00:00:00-06') TO ('2024-01-01 00:00:00-06') |  4264174 | 418 MB
 temp_reading_y2024m01 | FOR VALUES FROM ('2024-01-01 00:00:00-06') TO ('2024-02-01 00:00:00-06') |  4264960 | 418 MB
 temp_reading_y2024m02 | FOR VALUES FROM ('2024-02-01 00:00:00-06') TO ('2024-03-01 00:00:00-06') |  4001126 | 392 MB
 temp_reading_y2024m03 | FOR VALUES FROM ('2024-03-01 00:00:00-06') TO ('2024-04-01 00:00:00-05') |  4270052 | 419 MB
 temp_reading_y2024m04 | FOR VALUES FROM ('2024-04-01 00:00:00-05') TO ('2024-05-01 00:00:00-05') |  4137915 | 406 MB
 temp_reading_y2024m05 | FOR VALUES FROM ('2024-05-01 00:00:00-05') TO ('2024-06-01 00:00:00-05') |  4278163 | 420 MB
 temp_reading_y2024m06 | FOR VALUES FROM ('2024-06-01 00:00:00-05') TO ('2024-07-01 00:00:00-05') |  4141592 | 406 MB
 temp_reading_y2024m07 | FOR VALUES FROM ('2024-07-01 00:00:00-05') TO ('2024-08-01 00:00:00-05') |  4277233 | 420 MB
 temp_reading_y2024m08 | FOR VALUES FROM ('2024-08-01 00:00:00-05') TO ('2024-09-01 00:00:00-05') |  4261343 | 418 MB
 temp_reading_y2024m09 | FOR VALUES FROM ('2024-09-01 00:00:00-05') TO ('2024-10-01 00:00:00-05') |  4469840 | 438 MB
 temp_reading_y2024m10 | FOR VALUES FROM ('2024-10-01 00:00:00-05') TO ('2024-11-01 00:00:00-05') |  4619372 | 453 MB
 temp_reading_y2024m11 | FOR VALUES FROM ('2024-11-01 00:00:00-05') TO ('2024-12-01 00:00:00-06') |  4470505 | 438 MB
 temp_reading_y2024m12 | FOR VALUES FROM ('2024-12-01 00:00:00-06') TO ('2025-01-01 00:00:00-06') |  4634176 | 455 MB
 temp_reading_y2025m01 | FOR VALUES FROM ('2025-01-01 00:00:00-06') TO ('2025-02-01 00:00:00-06') |  4631365 | 454 MB
 temp_reading_y2025m02 | FOR VALUES FROM ('2025-02-01 00:00:00-06') TO ('2025-03-01 00:00:00-06') |  4176254 | 410 MB
 temp_reading_y2025m03 | FOR VALUES FROM ('2025-03-01 00:00:00-06') TO ('2025-04-01 00:00:00-05') |  4621177 | 453 MB
 temp_reading_y2025m04 | FOR VALUES FROM ('2025-04-01 00:00:00-05') TO ('2025-05-01 00:00:00-05') |  4469238 | 438 MB
 temp_reading_y2025m05 | FOR VALUES FROM ('2025-05-01 00:00:00-05') TO ('2025-06-01 00:00:00-05') |  4617600 | 453 MB
 temp_reading_y2025m06 | FOR VALUES FROM ('2025-06-01 00:00:00-05') TO ('2025-07-01 00:00:00-05') |  4832347 | 474 MB
 temp_reading_y2025m07 | FOR VALUES FROM ('2025-07-01 00:00:00-05') TO ('2025-08-01 00:00:00-05') |  4979929 | 488 MB
 temp_reading_y2025m08 | FOR VALUES FROM ('2025-08-01 00:00:00-05') TO ('2025-09-01 00:00:00-05') |  4978217 | 488 MB
 temp_reading_y2025m09 | FOR VALUES FROM ('2025-09-01 00:00:00-05') TO ('2025-10-01 00:00:00-05') |  4821799 | 473 MB
 temp_reading_y2025m10 | FOR VALUES FROM ('2025-10-01 00:00:00-05') TO ('2025-11-01 00:00:00-05') |  4991058 | 490 MB
 temp_reading_y2025m11 | FOR VALUES FROM ('2025-11-01 00:00:00-05') TO ('2025-12-01 00:00:00-06') |  4822613 | 473 MB
 temp_reading_y2025m12 | FOR VALUES FROM ('2025-12-01 00:00:00-06') TO ('2026-01-01 00:00:00-06') |  4993357 | 490 MB
 temp_reading_y2026m01 | FOR VALUES FROM ('2026-01-01 00:00:00-06') TO ('2026-02-01 00:00:00-06') |  4971382 | 488 MB
 temp_reading_y2026m02 | FOR VALUES FROM ('2026-02-01 00:00:00-06') TO ('2026-03-01 00:00:00-06') |  4491903 | 441 MB
 temp_reading_y2026m03 | FOR VALUES FROM ('2026-03-01 00:00:00-06') TO ('2026-04-01 00:00:00-05') |  4981442 | 489 MB
 temp_reading_y2026m04 | FOR VALUES FROM ('2026-04-01 00:00:00-05') TO ('2026-05-01 00:00:00-05') |  4826975 | 473 MB
 temp_reading_y2026m05 | FOR VALUES FROM ('2026-05-01 00:00:00-05') TO ('2026-06-01 00:00:00-05') |  4972051 | 488 MB
 temp_reading_y2026m06 | FOR VALUES FROM ('2026-06-01 00:00:00-05') TO ('2026-07-01 00:00:00-05') |  4820128 | 473 MB
 temp_reading_y2026m07 | FOR VALUES FROM ('2026-07-01 00:00:00-05') TO ('2026-08-01 00:00:00-05') |  4972741 | 488 MB
 temp_reading_y2026m08 | FOR VALUES FROM ('2026-08-01 00:00:00-05') TO ('2026-09-01 00:00:00-05') |  2634420 | 258 MB
(40 rows)

wms=> SELECT partdefid::regclass AS default_partition FROM pg_partitioned_table WHERE partrelid = 'wh.temp_reading'::regclass;
 default_partition 
-------------------
 -
(1 row)


-- no default partition. If a month is missing the gateway inserts just fail


-- 26-028 lot numbers

wms=> SELECT max(length(customer_lot_no)) AS longest, count(*) FILTER (WHERE length(customer_lot_no) = 15) AS at_15 FROM wh.lot;
 longest | at_15 
---------+-------
      15 |  1204
(1 row)

Time: 41.882 ms


-- 26-029 pallets on recall

wms=> SELECT status, count(*) FROM wh.pallet
wms-> WHERE hold_note ILIKE 'RECALL%' GROUP BY 1;
 status  | count 
---------+-------
 qa_hold |    43
(1 row)

Time: 388.107 ms

wms=> SELECT count(*) AS qa_hold_all FROM wh.pallet WHERE status = 'qa_hold';
 qa_hold_all 
-------------
         131
(1 row)

Time: 2.310 ms


-- 26-030 scans with no pallet. Zero since the June cleanup (26-021)

wms=> SELECT count(*) AS total, count(*) FILTER (WHERE pallet_id IS NULL) AS no_pallet FROM wh.scan_event;
  total   | no_pallet 
----------+-----------
 17906412 |         0
(1 row)

Time: 26911.440 ms (00:26.911)


-- 26-031 scans whose employee is not in the employee table

wms=> SELECT s.employee_id, count(*), min(s.scanned_at)::date AS first_scan, max(s.scanned_at)::date AS last_scan
wms-> FROM wh.scan_event s LEFT JOIN wh.employee e USING (employee_id)
wms-> WHERE e.employee_id IS NULL GROUP BY 1 ORDER BY 1;
 employee_id | count | first_scan | last_scan  
-------------+-------+------------+------------
        2031 |   611 | 2022-06-13 | 2022-08-26
        2044 |   498 | 2022-06-20 | 2022-08-26
        2052 |   209 | 2022-07-11 | 2022-08-12
(3 rows)

Time: 31027.915 ms (00:31.028)

wms=> SELECT employee_id, badge_no, full_name, left_on FROM wh.employee WHERE employee_id BETWEEN 900 AND 909;
 employee_id | badge_no |        full_name        | left_on 
-------------+----------+-------------------------+---------
         900 | X900     | TEMP LABOR - UNASSIGNED | 
         901 | X901     | SYSTEM / CONVERSION     | 
(2 rows)


-- 26-032 scan_event indexes. Stats last reset 2025-09-14

wms=> SELECT indexrelname, idx_scan, pg_size_pretty(pg_relation_size(indexrelid)) AS size
wms-> FROM pg_stat_user_indexes WHERE relname = 'scan_event' ORDER BY 1;
       indexrelname       | idx_scan |  size  
--------------------------+----------+--------
 ix_scan_event_device     |        0 | 117 MB
 ix_scan_event_pallet     |  2418806 | 116 MB
 ix_scan_event_scanned_at |    60412 | 384 MB
 scan_event_pkey          |     3377 | 384 MB
(4 rows)


-- general health

wms=> SELECT count(*) AS invalid_indexes FROM pg_index WHERE NOT indisvalid;
 invalid_indexes 
-----------------
               0
(1 row)

wms=> SELECT count(*) AS unvalidated FROM pg_constraint WHERE NOT convalidated;
 unvalidated 
-------------
           0
(1 row)

wms=> SELECT usename, state, count(*), max(now() - xact_start) AS oldest_xact
wms-> FROM pg_stat_activity WHERE datname = 'wms' GROUP BY 1, 2 ORDER BY 1, 2;
   usename    | state  | count |   oldest_xact   
--------------+--------+-------+-----------------
 temp_gateway | idle   |     2 | 
 wms_app      | active |     1 | 00:00:00.004118
 wms_app      | idle   |    11 | 
 wms_owner    | active |     1 | 00:00:00
 wms_portal   | idle   |     3 | 
 wms_report   | idle   |     1 | 
(6 rows)

wms=> \dt archive.*
Did not find any relation named "archive.*".

-- disk
tshaw@scc-db01:~$ df -h /var/lib/postgresql
Filesystem                    Size  Used Avail Use% Mounted on
/dev/mapper/vg0-pgdata        118G   38G   75G  34% /var/lib/postgresql

-- cron for postgres
tshaw@scc-db01:~$ sudo crontab -u postgres -l
30 23 * * *  /opt/scc/bin/pg_dump_nightly.sh wms       # takes about 1h05, done by 00:40
10 *  * * *  /opt/scc/bin/roll_temp_hourly.sh          # under 10 seconds
20 5  * * 0  /opt/scc/bin/vacuum_report.sh

-- how long things took last time, from my old run sheets
scan_event   CREATE INDEX CONCURRENTLY ix_scan_event_device (Nov 2025, 1 column)     2 min 50
scan_event   VALIDATE fk_scan_event_pallet (June, 26-021)                            48 sec
temp_reading one month, REINDEX CONCURRENTLY read_at index (Feb)                     35 sec
temp_reading DETACH ... CONCURRENTLY (May, one month)                                under 1 sec
```

## wms\_schema\_2026-08-17.sql

[Open the file](inputs/wms_schema_2026-08-17.sql) · SQL code, 86 KB

```
--
-- PostgreSQL database dump
--

\restrict BaRVP1QWq2l7n6VOdY58BznlRoqMFnuaOobmljBFexfh2p2S0L75lyKC4pZsLN6

-- Dumped from database version 16.14 (Ubuntu 16.14-0ubuntu0.24.04.1)
-- Dumped by pg_dump version 16.14 (Ubuntu 16.14-0ubuntu0.24.04.1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: archive; Type: SCHEMA; Schema: -; Owner: wms_owner
--

CREATE SCHEMA archive;


ALTER SCHEMA archive OWNER TO wms_owner;

--
-- Name: SCHEMA archive; Type: COMMENT; Schema: -; Owner: wms_owner
--

COMMENT ON SCHEMA archive IS 'Detached partitions and before-image tables. Cleared out by hand after they are dumped.';


--
-- Name: wh; Type: SCHEMA; Schema: -; Owner: wms_owner
--

CREATE SCHEMA wh;


ALTER SCHEMA wh OWNER TO wms_owner;

--
-- Name: pallet_status; Type: TYPE; Schema: wh; Owner: wms_owner
--

CREATE TYPE wh.pallet_status AS ENUM (
    'expected',
    'received',
    'stored',
    'qa_hold',
    'picked',
    'shipped',
    'disposed'
);


ALTER TYPE wh.pallet_status OWNER TO wms_owner;

--
-- Name: scan_type; Type: TYPE; Schema: wh; Owner: wms_owner
--

CREATE TYPE wh.scan_type AS ENUM (
    'receive',
    'putaway',
    'move',
    'pick',
    'load',
    'count',
    'blast_in',
    'blast_out'
);


ALTER TYPE wh.scan_type OWNER TO wms_owner;

--
-- Name: roll_temp_hourly(timestamp with time zone); Type: FUNCTION; Schema: wh; Owner: wms_owner
--

CREATE FUNCTION wh.roll_temp_hourly(p_hour timestamp with time zone) RETURNS void
    LANGUAGE sql
    AS $$
    INSERT INTO wh.temp_hourly (sensor_id, hour_start, min_f, max_f, avg_f, readings)
    SELECT sensor_id, date_trunc('hour', p_hour), min(temp_f), max(temp_f), round(avg(temp_f),2), count(*)
    FROM wh.temp_reading
    WHERE read_at >= date_trunc('hour', p_hour) AND read_at < date_trunc('hour', p_hour) + interval '1 hour'
    GROUP BY sensor_id
    ON CONFLICT (sensor_id, hour_start) DO UPDATE
       SET min_f = excluded.min_f, max_f = excluded.max_f, avg_f = excluded.avg_f, readings = excluded.readings;
$$;


ALTER FUNCTION wh.roll_temp_hourly(p_hour timestamp with time zone) OWNER TO wms_owner;

--
-- Name: touch_updated_at(); Type: FUNCTION; Schema: wh; Owner: wms_owner
--

CREATE FUNCTION wh.touch_updated_at() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
    NEW.updated_at := now();
    RETURN NEW;
END $$;


ALTER FUNCTION wh.touch_updated_at() OWNER TO wms_owner;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: appointment; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.appointment (
    appt_id integer NOT NULL,
    customer_id integer NOT NULL,
    direction character(1) NOT NULL,
    door smallint,
    carrier character varying(60),
    trailer_no character varying(20),
    seal_no character varying(20),
    scheduled_at timestamp with time zone NOT NULL,
    arrived_at timestamp with time zone,
    departed_at timestamp with time zone,
    reefer_temp_f numeric(4,1),
    CONSTRAINT appointment_direction_check CHECK ((direction = ANY (ARRAY['I'::bpchar, 'O'::bpchar])))
);


ALTER TABLE wh.appointment OWNER TO wms_owner;

--
-- Name: COLUMN appointment.reefer_temp_f; Type: COMMENT; Schema: wh; Owner: wms_owner
--

COMMENT ON COLUMN wh.appointment.reefer_temp_f IS 'Trailer air temp read at the door on arrival, deg F';


--
-- Name: appointment_appt_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.appointment ALTER COLUMN appt_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.appointment_appt_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: asn; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.asn (
    asn_id integer NOT NULL,
    customer_id integer NOT NULL,
    reference_no character varying(30) NOT NULL,
    appt_id integer,
    source character varying(10) DEFAULT 'EDI943'::character varying NOT NULL,
    received_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE wh.asn OWNER TO wms_owner;

--
-- Name: asn_asn_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.asn ALTER COLUMN asn_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.asn_asn_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: asn_line; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.asn_line (
    asn_id integer NOT NULL,
    line_no smallint NOT NULL,
    item_id integer NOT NULL,
    customer_lot_no character varying(15),
    cases integer NOT NULL
);


ALTER TABLE wh.asn_line OWNER TO wms_owner;

--
-- Name: customer; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.customer (
    customer_id integer NOT NULL,
    code character varying(8) NOT NULL,
    name character varying(80) NOT NULL,
    portal_enabled boolean DEFAULT false NOT NULL,
    billing_cycle character(1) DEFAULT 'M'::bpchar NOT NULL,
    active boolean DEFAULT true NOT NULL,
    created_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT ck_customer_billing_cycle CHECK ((billing_cycle = ANY (ARRAY['W'::bpchar, 'S'::bpchar, 'M'::bpchar])))
);


ALTER TABLE wh.customer OWNER TO wms_owner;

--
-- Name: employee; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.employee (
    employee_id integer NOT NULL,
    badge_no character varying(10) NOT NULL,
    full_name character varying(60) NOT NULL,
    shift character(1),
    hired_on date,
    left_on date
);


ALTER TABLE wh.employee OWNER TO wms_owner;

--
-- Name: TABLE employee; Type: COMMENT; Schema: wh; Owner: wms_owner
--

COMMENT ON TABLE wh.employee IS 'employee_id 900-909 are placeholders, not people';


--
-- Name: item; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.item (
    item_id integer NOT NULL,
    customer_id integer NOT NULL,
    sku character varying(24) NOT NULL,
    description character varying(120) NOT NULL,
    cases_per_pallet smallint,
    case_weight_lb numeric(7,2),
    zone_id smallint NOT NULL,
    allergen character varying(12),
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE wh.item OWNER TO wms_owner;

--
-- Name: item_item_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.item ALTER COLUMN item_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.item_item_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: location; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.location (
    location_id integer NOT NULL,
    code character varying(12) NOT NULL,
    zone_id smallint NOT NULL,
    aisle character varying(3),
    bay smallint,
    lvl smallint,
    usable boolean DEFAULT true NOT NULL
);


ALTER TABLE wh.location OWNER TO wms_owner;

--
-- Name: location_location_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.location ALTER COLUMN location_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.location_location_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: lot; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.lot (
    lot_id integer NOT NULL,
    item_id integer NOT NULL,
    customer_lot_no character varying(15) NOT NULL,
    production_date date,
    best_by date,
    country_of_origin character(2),
    asn_id integer,
    created_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE wh.lot OWNER TO wms_owner;

--
-- Name: lot_lot_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.lot ALTER COLUMN lot_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.lot_lot_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: order_hdr; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.order_hdr (
    order_id integer NOT NULL,
    customer_id integer NOT NULL,
    order_no character varying(30) NOT NULL,
    appt_id integer,
    ship_to character varying(120),
    due_on date,
    closed_at timestamp with time zone
);


ALTER TABLE wh.order_hdr OWNER TO wms_owner;

--
-- Name: order_hdr_order_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.order_hdr ALTER COLUMN order_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.order_hdr_order_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: order_line; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.order_line (
    order_id integer NOT NULL,
    line_no smallint NOT NULL,
    item_id integer NOT NULL,
    lot_id integer,
    cases_ordered integer NOT NULL,
    cases_shipped integer DEFAULT 0 NOT NULL
);


ALTER TABLE wh.order_line OWNER TO wms_owner;

--
-- Name: pallet; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.pallet (
    pallet_id integer NOT NULL,
    lpn character varying(18) NOT NULL,
    lot_id integer NOT NULL,
    location_id integer,
    status wh.pallet_status DEFAULT 'expected'::wh.pallet_status NOT NULL,
    cases integer NOT NULL,
    gross_lb numeric(8,1),
    hold_note character varying(200),
    received_at timestamp with time zone,
    shipped_at timestamp with time zone,
    updated_at timestamp with time zone DEFAULT now() NOT NULL,
    CONSTRAINT ck_pallet_cases CHECK ((cases >= 0))
);


ALTER TABLE wh.pallet OWNER TO wms_owner;

--
-- Name: pallet_pallet_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.pallet ALTER COLUMN pallet_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.pallet_pallet_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: scan_event; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.scan_event (
    scan_id bigint NOT NULL,
    pallet_id integer,
    scan_type wh.scan_type NOT NULL,
    from_location_id integer,
    to_location_id integer,
    employee_id integer NOT NULL,
    device_no character varying(8),
    scanned_at timestamp with time zone DEFAULT now() NOT NULL
);


ALTER TABLE wh.scan_event OWNER TO wms_owner;

--
-- Name: scan_event_scan_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.scan_event ALTER COLUMN scan_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.scan_event_scan_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: sensor; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.sensor (
    sensor_id smallint NOT NULL,
    tag character varying(16) NOT NULL,
    zone_id smallint NOT NULL,
    location_note character varying(60),
    installed_on date,
    calibrated_on date,
    active boolean DEFAULT true NOT NULL
);


ALTER TABLE wh.sensor OWNER TO wms_owner;

--
-- Name: temp_excursion; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_excursion (
    excursion_id integer NOT NULL,
    sensor_id smallint NOT NULL,
    started_at timestamp with time zone NOT NULL,
    ended_at timestamp with time zone,
    peak_f numeric(5,2),
    cause character varying(200),
    reviewed_by integer
);


ALTER TABLE wh.temp_excursion OWNER TO wms_owner;

--
-- Name: temp_excursion_excursion_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.temp_excursion ALTER COLUMN excursion_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.temp_excursion_excursion_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: temp_hourly; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_hourly (
    sensor_id smallint NOT NULL,
    hour_start timestamp with time zone NOT NULL,
    min_f numeric(5,2),
    max_f numeric(5,2),
    avg_f numeric(5,2),
    readings smallint
);


ALTER TABLE wh.temp_hourly OWNER TO wms_owner;

--
-- Name: temp_reading; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
)
PARTITION BY RANGE (read_at);


ALTER TABLE wh.temp_reading OWNER TO wms_owner;

--
-- Name: TABLE temp_reading; Type: COMMENT; Schema: wh; Owner: wms_owner
--

COMMENT ON TABLE wh.temp_reading IS 'One row per sensor per minute from the gateway. Monthly partitions; 36 full months plus the current month stay online.';


--
-- Name: temp_reading_reading_id_seq; Type: SEQUENCE; Schema: wh; Owner: wms_owner
--

ALTER TABLE wh.temp_reading ALTER COLUMN reading_id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME wh.temp_reading_reading_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: temp_reading_y2023m05; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m05 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m05 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m06; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m06 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m06 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m07; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m07 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m07 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m08; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m08 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m08 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m09; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m09 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m09 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m10; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m10 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m10 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m11; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m11 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m11 OWNER TO wms_owner;

--
-- Name: temp_reading_y2023m12; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2023m12 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2023m12 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m01; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m01 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m01 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m02; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m02 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m02 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m03; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m03 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m03 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m04; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m04 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m04 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m05; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m05 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m05 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m06; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m06 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m06 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m07; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m07 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m07 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m08; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m08 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m08 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m09; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m09 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m09 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m10; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m10 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m10 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m11; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m11 (
    reading_id bigint NOT NULL,
    sensor_id smallint NOT NULL,
    read_at timestamp with time zone NOT NULL,
    temp_f numeric(5,2) NOT NULL,
    battery_pct smallint
);


ALTER TABLE wh.temp_reading_y2024m11 OWNER TO wms_owner;

--
-- Name: temp_reading_y2024m12; Type: TABLE; Schema: wh; Owner: wms_owner
--

CREATE TABLE wh.temp_reading_y2024m12 (
    reading_id bigint NOT NULL,

… (the rest is in the original file)
```
