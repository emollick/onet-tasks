-- ======================================================================
-- 2026-08_wms_change.sql
-- Window:   Sunday 2026-08-23, 01:30-05:00
-- CRs:      26-028, 26-029, 26-030, 26-031, 26-032, 26-033, 26-034
-- Run as:   psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f 2026-08_wms_change.sql
-- Restart:  same command with  -v from=5  added starts at step 5 and runs on to the end
-- Backout:  2026-08_wms_backout.sql
--
-- Order:    new months first, because the gateway has nowhere to write on
--           September 1 without them. The long index build is last, so
--           nothing is waiting on it.
--   1  26-033  add Sep, Oct, Nov 2026         7  26-032  drop ix_scan_event_device
--   2  26-033  May, Jun, Jul 2023 to archive  8  26-031  old agency scans to 900, foreign key
--   3  26-028  lot numbers to 40              9  26-031  check the old rows against the key
--   4  26-029  add status recall_hold        10  26-030  pallet_id NOT NULL
--   5  26-029  on-hand view, move pallets    11  26-034  sensor index, every month
--   6  26-032  scans-by-person index
-- ======================================================================
\timing on
\pset pager off
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';
\if :{?from}
\else
  \set from 1
\endif

-- ----------------------------------------------------------------------
-- STEP 1   CR 26-033   Add September, October, November 2026
-- Built on the side and attached. CREATE TABLE ... PARTITION OF would take
-- ACCESS EXCLUSIVE on temp_reading; ATTACH takes SHARE UPDATE EXCLUSIVE and
-- the gateway keeps writing. The new tables are empty, so the scan ATTACH
-- does is instant and no CHECK constraint is needed to skip it.
-- Bounds are midnight Minneapolis time. Clocks go back on November 1, so
-- November starts at -05 and ends at -06.
-- ----------------------------------------------------------------------
SELECT :from <= 1 AS run_step \gset
\if :run_step
\echo
\echo STEP 1  CR 26-033  add Sep, Oct, Nov 2026     started `date +%H:%M:%S`
-- before: expect 40 months, newest temp_reading_y2026m08
SELECT count(*) AS months_online, max(c.relname) AS newest
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass;

BEGIN;
CREATE TABLE wh.temp_reading_y2026m09 (LIKE wh.temp_reading INCLUDING DEFAULTS INCLUDING CONSTRAINTS);
CREATE TABLE wh.temp_reading_y2026m10 (LIKE wh.temp_reading INCLUDING DEFAULTS INCLUDING CONSTRAINTS);
CREATE TABLE wh.temp_reading_y2026m11 (LIKE wh.temp_reading INCLUDING DEFAULTS INCLUDING CONSTRAINTS);
ALTER TABLE wh.temp_reading ATTACH PARTITION wh.temp_reading_y2026m09
      FOR VALUES FROM ('2026-09-01 00:00:00-05') TO ('2026-10-01 00:00:00-05');
ALTER TABLE wh.temp_reading ATTACH PARTITION wh.temp_reading_y2026m10
      FOR VALUES FROM ('2026-10-01 00:00:00-05') TO ('2026-11-01 00:00:00-05');
ALTER TABLE wh.temp_reading ATTACH PARTITION wh.temp_reading_y2026m11
      FOR VALUES FROM ('2026-11-01 00:00:00-05') TO ('2026-12-01 00:00:00-06');
COMMIT;

-- after: expect 43 months, newest temp_reading_y2026m11
SELECT count(*) AS months_online, max(c.relname) AS newest
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass;
\endif

-- ----------------------------------------------------------------------
-- STEP 2   CR 26-033   Take May, June, July 2023 offline
-- Keeps August 2023 to July 2026 (36 full months) plus August 2026.
-- DETACH ... CONCURRENTLY cannot be in a transaction block. Safe to run
-- again: it finishes a detach that was cut off and skips months already done.
-- ----------------------------------------------------------------------
SELECT :from <= 2 AS run_step \gset
\if :run_step
\echo
\echo STEP 2  CR 26-033  May, Jun, Jul 2023 to archive     started `date +%H:%M:%S`
-- before: expect 43 months, oldest temp_reading_y2023m05
SELECT count(*) AS months_online, min(c.relname) AS oldest
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass;

SET lock_timeout = 0;
-- normally nothing to do here: finishes a detach left half done by an earlier try
SELECT format('ALTER TABLE wh.temp_reading DETACH PARTITION wh.%I FINALIZE', c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass AND i.inhdetachpending
\gexec
-- writes and runs one DETACH ... CONCURRENTLY for each of the three months
SELECT format('ALTER TABLE wh.temp_reading DETACH PARTITION wh.%I CONCURRENTLY', c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND c.relname IN ('temp_reading_y2023m05', 'temp_reading_y2023m06', 'temp_reading_y2023m07')
 ORDER BY c.relname
\gexec
SET lock_timeout = '5s';

BEGIN;
ALTER TABLE IF EXISTS wh.temp_reading_y2023m05 SET SCHEMA archive;
ALTER TABLE IF EXISTS wh.temp_reading_y2023m06 SET SCHEMA archive;
ALTER TABLE IF EXISTS wh.temp_reading_y2023m07 SET SCHEMA archive;
COMMIT;

-- after: expect 40 months, oldest temp_reading_y2023m08
SELECT count(*) AS months_online, min(c.relname) AS oldest
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass;
-- after: expect 3
SELECT count(*) AS months_in_archive FROM pg_tables
 WHERE schemaname = 'archive'
   AND tablename IN ('temp_reading_y2023m05', 'temp_reading_y2023m06', 'temp_reading_y2023m07');
\endif

-- ----------------------------------------------------------------------
-- STEP 3   CR 26-028   Lot numbers up to 40 characters
-- Going from varchar(15) to varchar(40) does not rewrite the table or its
-- index. PostgreSQL will not change the column while a view reads it, so the
-- three views come off and go back in the same transaction, with the same
-- definitions, comments and grants. ALTER TABLE wh.lot is last on purpose:
-- the scanner reads lot, and this way it waits on nothing but that one lock.
-- ----------------------------------------------------------------------
SELECT :from <= 3 AS run_step \gset
\if :run_step
\echo
\echo STEP 3  CR 26-028  customer_lot_no to 40     started `date +%H:%M:%S`
-- before: expect 5 rows, all 15
SELECT table_name, character_maximum_length AS max_len FROM information_schema.columns
 WHERE table_schema = 'wh' AND column_name = 'customer_lot_no' ORDER BY 1;

BEGIN;
-- stops here if step 5 has already been run: the view below is the one from before step 5
DO $$
BEGIN
  IF pg_get_viewdef('wh.v_on_hand'::regclass) LIKE '%recall_hold%' THEN
    RAISE EXCEPTION 'step 5 is already in, so step 3 cannot be run tonight. Nothing changed';
  END IF;
END $$;
DROP VIEW wh.v_portal_inventory;
DROP VIEW wh.v_on_hand;
DROP VIEW wh.v_lot_trace;

ALTER TABLE wh.asn_line ALTER COLUMN customer_lot_no TYPE varchar(40);
ALTER TABLE wh.lot      ALTER COLUMN customer_lot_no TYPE varchar(40);

CREATE VIEW wh.v_lot_trace AS
SELECT l.customer_lot_no, i.sku, p.lpn, p.status, s.scan_type, s.scanned_at,
       lf.code AS from_location, lt.code AS to_location, s.employee_id, s.device_no
  FROM wh.lot l
  JOIN wh.item i ON i.item_id = l.item_id
  JOIN wh.pallet p ON p.lot_id = l.lot_id
  LEFT JOIN wh.scan_event s ON s.pallet_id = p.pallet_id
  LEFT JOIN wh.location lf ON lf.location_id = s.from_location_id
  LEFT JOIN wh.location lt ON lt.location_id = s.to_location_id;
COMMENT ON VIEW wh.v_lot_trace IS 'QA lot trace report';
GRANT SELECT ON wh.v_lot_trace TO wms_report, wms_app;

CREATE VIEW wh.v_on_hand AS
SELECT c.customer_id, c.code AS customer_code, i.item_id, i.sku, i.description,
       l.lot_id, l.customer_lot_no, l.best_by, i.zone_id,
       count(*) AS pallets,
       sum(p.cases) AS cases_on_hand,
       COALESCE(sum(p.cases) FILTER (WHERE p.status <> 'qa_hold'), 0::bigint) AS cases_available
  FROM wh.pallet p
  JOIN wh.lot l ON l.lot_id = p.lot_id
  JOIN wh.item i ON i.item_id = l.item_id
  JOIN wh.customer c ON c.customer_id = i.customer_id
 WHERE p.status IN ('received', 'stored', 'qa_hold')
 GROUP BY c.customer_id, c.code, i.item_id, i.sku, i.description,
          l.lot_id, l.customer_lot_no, l.best_by, i.zone_id;
COMMENT ON VIEW wh.v_on_hand IS 'Floor and office on-hand screen. Held stock counts as on hand but not as available.';
GRANT SELECT ON wh.v_on_hand TO wms_report, wms_app;

CREATE VIEW wh.v_portal_inventory AS
SELECT o.customer_code, o.sku, o.description, o.customer_lot_no, o.best_by,
       o.pallets, o.cases_on_hand, o.cases_available
  FROM wh.v_on_hand o
  JOIN wh.customer c ON c.customer_id = o.customer_id
 WHERE c.portal_enabled AND c.active;
COMMENT ON VIEW wh.v_portal_inventory IS 'Customer portal reads this; the portal filters by customer_code.';
GRANT SELECT ON wh.v_portal_inventory TO wms_report, wms_portal;
COMMIT;

ANALYZE wh.lot;
ANALYZE wh.asn_line;

-- after: expect 5 rows, all 40
SELECT table_name, character_maximum_length AS max_len FROM information_schema.columns
 WHERE table_schema = 'wh' AND column_name = 'customer_lot_no' ORDER BY 1;
-- after: expect 3 rows: v_lot_trace and v_on_hand  wms_app, wms_report
--                       v_portal_inventory         wms_portal, wms_report
SELECT table_name AS view_name, string_agg(grantee, ', ' ORDER BY grantee) AS can_read
  FROM information_schema.role_table_grants
 WHERE table_schema = 'wh' AND privilege_type = 'SELECT' AND grantee <> 'wms_owner'
   AND table_name IN ('v_lot_trace', 'v_on_hand', 'v_portal_inventory')
 GROUP BY 1 ORDER BY 1;
\endif

-- ----------------------------------------------------------------------
-- STEP 4   CR 26-029   New pallet status recall_hold
-- On its own because a new status cannot be used until it is committed, and
-- step 5 uses it. CANNOT BE UNDONE: PostgreSQL has no way to take a value
-- out of a type. Left unused it does no harm.
-- ----------------------------------------------------------------------
SELECT :from <= 4 AS run_step \gset
\if :run_step
\echo
\echo STEP 4  CR 26-029  add status recall_hold     started `date +%H:%M:%S`
-- before: expect expected, received, stored, qa_hold, picked, shipped, disposed
SELECT array_to_string(enum_range(NULL::wh.pallet_status), ', ') AS statuses;

ALTER TYPE wh.pallet_status ADD VALUE 'recall_hold' AFTER 'qa_hold';

-- after: expect the same list with recall_hold right after qa_hold
SELECT array_to_string(enum_range(NULL::wh.pallet_status), ', ') AS statuses;
\endif

-- ----------------------------------------------------------------------
-- STEP 5   CR 26-029   On-hand view, then move the recalled pallets
-- One transaction, so no one ever sees a recalled pallet drop off the
-- on-hand screen. The portal view reads v_on_hand, so it follows along.
-- CREATE OR REPLACE keeps the grants. trg_pallet_touch stamps updated_at on
-- the moved pallets; the old stamps are in the before-image.
-- ----------------------------------------------------------------------
SELECT :from <= 5 AS run_step \gset
\if :run_step
\echo
\echo STEP 5  CR 26-029  on-hand view, move recalled pallets     started `date +%H:%M:%S`
-- before: expect recall_to_move 43, qa_hold_all 131, recall_hold_all 0 (counts on 8/17)
SELECT count(*) FILTER (WHERE status = 'qa_hold' AND hold_note ILIKE 'RECALL%') AS recall_to_move,
       count(*) FILTER (WHERE status = 'qa_hold') AS qa_hold_all,
       count(*) FILTER (WHERE status = 'recall_hold') AS recall_hold_all
  FROM wh.pallet WHERE status IN ('qa_hold', 'recall_hold');
-- before: on-hand figures for the lots with recalled pallets. Compare with the same line below
SELECT count(*) AS recall_lots, sum(pallets) AS pallets,
       sum(cases_on_hand) AS cases_on_hand, sum(cases_available) AS cases_available
  FROM wh.v_on_hand
 WHERE lot_id IN (SELECT lot_id FROM wh.pallet
                   WHERE status IN ('qa_hold', 'recall_hold') AND hold_note ILIKE 'RECALL%');

BEGIN;
CREATE TABLE archive.bk_26_029_pallet AS
SELECT pallet_id, status, hold_note, updated_at
  FROM wh.pallet WHERE status = 'qa_hold' AND hold_note ILIKE 'RECALL%';

CREATE OR REPLACE VIEW wh.v_on_hand AS
SELECT c.customer_id, c.code AS customer_code, i.item_id, i.sku, i.description,
       l.lot_id, l.customer_lot_no, l.best_by, i.zone_id,
       count(*) AS pallets,
       sum(p.cases) AS cases_on_hand,
       COALESCE(sum(p.cases) FILTER (WHERE p.status NOT IN ('qa_hold', 'recall_hold')), 0::bigint) AS cases_available
  FROM wh.pallet p
  JOIN wh.lot l ON l.lot_id = p.lot_id
  JOIN wh.item i ON i.item_id = l.item_id
  JOIN wh.customer c ON c.customer_id = i.customer_id
 WHERE p.status IN ('received', 'stored', 'qa_hold', 'recall_hold')
 GROUP BY c.customer_id, c.code, i.item_id, i.sku, i.description,
          l.lot_id, l.customer_lot_no, l.best_by, i.zone_id;

UPDATE wh.pallet p SET status = 'recall_hold'
  FROM archive.bk_26_029_pallet b
 WHERE b.pallet_id = p.pallet_id AND p.status = 'qa_hold';
COMMIT;

-- after: expect recall_to_move 0, qa_hold_all 88, recall_hold_all 43
SELECT count(*) FILTER (WHERE status = 'qa_hold' AND hold_note ILIKE 'RECALL%') AS recall_to_move,
       count(*) FILTER (WHERE status = 'qa_hold') AS qa_hold_all,
       count(*) FILTER (WHERE status = 'recall_hold') AS recall_hold_all
  FROM wh.pallet WHERE status IN ('qa_hold', 'recall_hold');
-- after: expect the same four numbers as before the change
SELECT count(*) AS recall_lots, sum(pallets) AS pallets,
       sum(cases_on_hand) AS cases_on_hand, sum(cases_available) AS cases_available
  FROM wh.v_on_hand
 WHERE lot_id IN (SELECT lot_id FROM wh.pallet
                   WHERE status IN ('qa_hold', 'recall_hold') AND hold_note ILIKE 'RECALL%');
\endif

-- ----------------------------------------------------------------------
-- STEP 6   CR 26-032   Index for the scans-by-person report
-- Employee first (one value), then time (a range). scan_type rides along so
-- the report can be answered from the index alone.
-- Not in a transaction block. Safe to run again: the DROP clears away an
-- invalid index left by an earlier try, and does nothing the first time.
-- ----------------------------------------------------------------------
SELECT :from <= 6 AS run_step \gset
\if :run_step
\echo
\echo STEP 6  CR 26-032  ix_scan_event_employee_id_scanned_at     started `date +%H:%M:%S`
-- before: expect 0
SELECT count(*) AS index_exists FROM pg_indexes
 WHERE schemaname = 'wh' AND indexname = 'ix_scan_event_employee_id_scanned_at';

SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_scan_event_employee_id_scanned_at;
CREATE INDEX CONCURRENTLY ix_scan_event_employee_id_scanned_at
    ON wh.scan_event (employee_id, scanned_at) INCLUDE (scan_type);
SET lock_timeout = '5s';

-- after: expect one row, indisvalid = t
SELECT indexrelid::regclass AS index_name, indisvalid
  FROM pg_index WHERE indexrelid = 'wh.ix_scan_event_employee_id_scanned_at'::regclass;
\endif

-- ----------------------------------------------------------------------
-- STEP 7   CR 26-032   Drop the handheld index nobody uses
-- 0 scans since it was built in November 2025. Not in a transaction block.
-- ----------------------------------------------------------------------
SELECT :from <= 7 AS run_step \gset
\if :run_step
\echo
\echo STEP 7  CR 26-032  drop ix_scan_event_device     started `date +%H:%M:%S`
-- before: expect one row, idx_scan = 0
SELECT indexrelname, idx_scan FROM pg_stat_user_indexes
 WHERE schemaname = 'wh' AND indexrelname = 'ix_scan_event_device';

SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_scan_event_device;
SET lock_timeout = '5s';

-- after: expect 0
SELECT count(*) AS index_exists FROM pg_indexes
 WHERE schemaname = 'wh' AND indexname = 'ix_scan_event_device';
\endif

-- ----------------------------------------------------------------------
-- STEP 8   CR 26-031   Old agency scans to employee 900, then the key
-- The foreign key goes on last and NOT VALID: no scan of the table, so the
-- lock that stops new scans is held for an instant. From here on a scan with
-- an unknown employee is refused. Step 9 checks the old rows.
-- Only the three badge numbers on the request are moved.
-- ----------------------------------------------------------------------
SELECT :from <= 8 AS run_step \gset
\if :run_step
\echo
\echo STEP 8  CR 26-031  agency scans to 900, foreign key     started `date +%H:%M:%S`
-- before: expect 3 rows: 2031 = 611, 2044 = 498, 2052 = 209 (1,318 in all)
SELECT s.employee_id, count(*) AS scans
  FROM wh.scan_event s
 WHERE NOT EXISTS (SELECT FROM wh.employee e WHERE e.employee_id = s.employee_id)
 GROUP BY 1 ORDER BY 1;

BEGIN;
-- stops here, nothing changed, if the list above has any other number in it. With
-- the key on, that person's scans would be refused tonight
DO $$
BEGIN
  IF EXISTS (SELECT FROM wh.scan_event s
              WHERE s.employee_id NOT IN (2031, 2044, 2052)
                AND NOT EXISTS (SELECT FROM wh.employee e WHERE e.employee_id = s.employee_id)) THEN
    RAISE EXCEPTION 'scans from an employee number that is not on the request. Nothing changed, skip to step 10';
  END IF;
END $$;
CREATE TABLE archive.bk_26_031_scan_event AS
SELECT s.scan_id, s.employee_id
  FROM wh.scan_event s
 WHERE s.employee_id IN (2031, 2044, 2052)
   AND NOT EXISTS (SELECT FROM wh.employee e WHERE e.employee_id = s.employee_id);
UPDATE wh.scan_event s SET employee_id = 900
  FROM archive.bk_26_031_scan_event b WHERE b.scan_id = s.scan_id;
ALTER TABLE wh.scan_event ADD CONSTRAINT fk_scan_event_employee
      FOREIGN KEY (employee_id) REFERENCES wh.employee (employee_id) NOT VALID;
COMMIT;

-- after: expect saved 1318, now_on_900 1318
SELECT count(*) AS saved, count(*) FILTER (WHERE s.employee_id = 900) AS now_on_900
  FROM archive.bk_26_031_scan_event b JOIN wh.scan_event s USING (scan_id);
\endif

-- ----------------------------------------------------------------------
-- STEP 9   CR 26-031   Check the old rows against the employee table
-- Reads all of scan_event but lets writes through. On its own, so the lock
-- from step 8 is not held during the scan. Safe to run again.
-- ----------------------------------------------------------------------
SELECT :from <= 9 AS run_step \gset
\if :run_step
\echo
\echo STEP 9  CR 26-031  validate fk_scan_event_employee     started `date +%H:%M:%S`
-- before: expect one row, convalidated = f
SELECT conname, convalidated FROM pg_constraint
 WHERE conrelid = 'wh.scan_event'::regclass AND conname = 'fk_scan_event_employee';

ALTER TABLE wh.scan_event VALIDATE CONSTRAINT fk_scan_event_employee;

-- after: expect one row, convalidated = t
SELECT conname, convalidated FROM pg_constraint
 WHERE conrelid = 'wh.scan_event'::regclass AND conname = 'fk_scan_event_employee';
\endif

-- ----------------------------------------------------------------------
-- STEP 10   CR 26-030   Every scan must have a pallet
-- SET NOT NULL by itself reads all of scan_event under ACCESS EXCLUSIVE,
-- about 27 seconds with the freezer crew locked out. A validated CHECK first
-- lets it skip that read. Three parts that cannot share a transaction, or the
-- first lock would be held through the scan. The CHECK is dropped at the end,
-- NOT NULL does the job. Safe to run again.
-- ----------------------------------------------------------------------
SELECT :from <= 10 AS run_step \gset
\if :run_step
\echo
\echo STEP 10  CR 26-030  scan_event.pallet_id NOT NULL     started `date +%H:%M:%S`
-- before: expect 0
SELECT count(*) AS no_pallet FROM wh.scan_event WHERE pallet_id IS NULL;

-- stops here, nothing changed, if that was not 0
DO $$
BEGIN
  IF EXISTS (SELECT FROM wh.scan_event WHERE pallet_id IS NULL) THEN
    RAISE EXCEPTION 'there are scans with no pallet again. Nothing changed, skip to step 11';
  END IF;
END $$;

ALTER TABLE wh.scan_event
      DROP CONSTRAINT IF EXISTS ck_scan_event_pallet_id,
      ADD CONSTRAINT ck_scan_event_pallet_id CHECK (pallet_id IS NOT NULL) NOT VALID;

ALTER TABLE wh.scan_event VALIDATE CONSTRAINT ck_scan_event_pallet_id;

BEGIN;
ALTER TABLE wh.scan_event ALTER COLUMN pallet_id SET NOT NULL;
ALTER TABLE wh.scan_event DROP CONSTRAINT ck_scan_event_pallet_id;
COMMIT;

-- after: expect not_null = t, leftover_check = 0
SELECT a.attnotnull AS not_null,
       (SELECT count(*) FROM pg_constraint
         WHERE conrelid = a.attrelid AND conname = 'ck_scan_event_pallet_id') AS leftover_check
  FROM pg_attribute a
 WHERE a.attrelid = 'wh.scan_event'::regclass AND a.attname = 'pallet_id';
\endif

-- ----------------------------------------------------------------------
-- STEP 11   CR 26-034   Index temp_reading by sensor, then time
-- THE LONG ONE, 30 to 65 minutes. Do not start it after 3:45 am.
-- A partitioned table cannot be indexed CONCURRENTLY in one go, so:
--   a) an empty parent index, ON ONLY the parent
--   b) one CREATE INDEX CONCURRENTLY per month, newest first
--   c) attach each one; the parent turns valid when the last is attached
-- With the parent in place, every month added later gets the index by itself.
-- Not in a transaction block. Safe to run again: it clears away a half-built
-- month and carries on with the months that are still missing.
-- ----------------------------------------------------------------------
SELECT :from <= 11 AS run_step \gset
\if :run_step
\echo
\echo STEP 11  CR 26-034  sensor index on every month     started `date +%H:%M:%S`
-- before: expect 40 the first time, fewer on a second try
SELECT count(*) AS months_to_index
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND NOT EXISTS (SELECT FROM pg_index x JOIN pg_class ic ON ic.oid = x.indexrelid
                    WHERE x.indrelid = c.oid AND x.indisvalid
                      AND ic.relname = c.relname || '_sensor_id_read_at_idx');

-- a) parent index. SHARE lock for an instant
CREATE INDEX IF NOT EXISTS ix_temp_reading_sensor_id_read_at
    ON ONLY wh.temp_reading (sensor_id, read_at);

-- b) the months. ECHO prints each command as it starts, so you can see where it is
SET lock_timeout = 0;
-- normally nothing to do here: drops a half-built index left by an earlier try
SELECT format('DROP INDEX CONCURRENTLY wh.%I', ic.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
  JOIN pg_index x ON x.indrelid = c.oid JOIN pg_class ic ON ic.oid = x.indexrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass AND NOT x.indisvalid
   AND ic.relname = c.relname || '_sensor_id_read_at_idx'
\gexec
SELECT format('CREATE INDEX CONCURRENTLY %I ON wh.%I (sensor_id, read_at)',
              c.relname || '_sensor_id_read_at_idx', c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND NOT EXISTS (SELECT FROM pg_index x JOIN pg_class ic ON ic.oid = x.indexrelid
                    WHERE x.indrelid = c.oid AND ic.relname = c.relname || '_sensor_id_read_at_idx')
 ORDER BY c.relname DESC
\set ECHO all
\gexec
\set ECHO none
SET lock_timeout = '5s';

-- c) attach. Each one is its own short transaction
SELECT format('ALTER INDEX wh.ix_temp_reading_sensor_id_read_at ATTACH PARTITION wh.%I', ic.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
  JOIN pg_index x ON x.indrelid = c.oid JOIN pg_class ic ON ic.oid = x.indexrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass AND x.indisvalid
   AND ic.relname = c.relname || '_sensor_id_read_at_idx'
   AND NOT EXISTS (SELECT FROM pg_inherits a WHERE a.inhrelid = ic.oid)
 ORDER BY ic.relname
\gexec

-- after: expect parent_valid = t, months_attached = 40
SELECT x.indisvalid AS parent_valid,
       (SELECT count(*) FROM pg_inherits a WHERE a.inhparent = x.indexrelid) AS months_attached
  FROM pg_index x WHERE x.indexrelid = 'wh.ix_temp_reading_sensor_id_read_at'::regclass;
\endif

-- ----------------------------------------------------------------------
-- last look: expect 0 and 0
-- ----------------------------------------------------------------------
\echo
SELECT (SELECT count(*) FROM pg_index WHERE NOT indisvalid) AS invalid_indexes,
       (SELECT count(*) FROM pg_constraint WHERE NOT convalidated) AS unvalidated;
\echo DONE  2026-08     `date +%H:%M:%S`
