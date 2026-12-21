# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-08\_wms\_backout.sql

[Open the file](output/2026-08_wms_backout.sql) · SQL code, 14 KB

```
-- ======================================================================
-- 2026-08_wms_backout.sql      undoes 2026-08_wms_change.sql, last step first
-- Run only the steps you need. Each one stands alone.
-- One step:    psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -v step=11 -f 2026-08_wms_backout.sql
-- Everything:  the same without  -v step=11
--
-- What cannot be undone, or only for a while:
--   Step 1   only until September 1. After that the new months hold readings
--            and the script leaves them alone.
--   Step 2   only until Tyler drops the three tables from archive.
--   Step 3   only until the first lot number over 15 characters is saved.
--   Step 4   never. recall_hold stays in the list.
-- ======================================================================
\timing on
\pset pager off
SET search_path = wh, pg_temp;
SET lock_timeout = '5s';
\if :{?step}
\else
  \set step 0
\endif

-- ----------------------------------------------------------------------
-- STEP 11   CR 26-034   any time. Charts go back to being slow
-- An index on a partitioned table cannot be dropped CONCURRENTLY, so this is
-- a quick ACCESS EXCLUSIVE on temp_reading. Half-done months go CONCURRENTLY.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 11) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 11  CR 26-034
DROP INDEX IF EXISTS wh.ix_temp_reading_sensor_id_read_at;
SET lock_timeout = 0;
SELECT format('DROP INDEX CONCURRENTLY wh.%I', ic.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
  JOIN pg_index x ON x.indrelid = c.oid JOIN pg_class ic ON ic.oid = x.indexrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND ic.relname = c.relname || '_sensor_id_read_at_idx'
\gexec
SET lock_timeout = '5s';
-- expect 0
SELECT count(*) AS sensor_indexes_left FROM pg_indexes
 WHERE schemaname = 'wh' AND indexname LIKE '%temp\_reading%sensor\_id\_read\_at%';
\endif

-- ----------------------------------------------------------------------
-- STEP 10   CR 26-030   any time
-- ----------------------------------------------------------------------
SELECT :step IN (0, 10) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 10  CR 26-030
BEGIN;
ALTER TABLE wh.scan_event ALTER COLUMN pallet_id DROP NOT NULL;
ALTER TABLE wh.scan_event DROP CONSTRAINT IF EXISTS ck_scan_event_pallet_id;
COMMIT;
-- expect f
SELECT attnotnull AS not_null FROM pg_attribute
 WHERE attrelid = 'wh.scan_event'::regclass AND attname = 'pallet_id';
\endif

-- ----------------------------------------------------------------------
-- STEP 9   CR 26-031   nothing to undo by itself. Step 8 drops the key
-- ----------------------------------------------------------------------
SELECT :step = 9 AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 9  CR 26-031: nothing to undo by itself. Run it with step=8 to drop the key.
\endif

-- ----------------------------------------------------------------------
-- STEP 8   CR 26-031   any time. Drops the key, puts the old numbers back
-- The key has to go first or it would refuse the old numbers.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 8) AS run_step,
       to_regclass('archive.bk_26_031_scan_event') IS NOT NULL AS has_saved \gset
\if :run_step
\echo
\echo BACKOUT STEP 8  CR 26-031
\if :has_saved
BEGIN;
ALTER TABLE wh.scan_event DROP CONSTRAINT IF EXISTS fk_scan_event_employee;
UPDATE wh.scan_event s SET employee_id = b.employee_id
  FROM archive.bk_26_031_scan_event b
 WHERE b.scan_id = s.scan_id AND s.employee_id = 900;
COMMIT;
-- expect 1318
SELECT count(*) AS old_numbers_back
  FROM archive.bk_26_031_scan_event b JOIN wh.scan_event s USING (scan_id, employee_id);
\else
\echo Step 8 never went in. Nothing to undo.
\endif
\endif

-- ----------------------------------------------------------------------
-- STEP 7   CR 26-032   any time. Builds the old index again, about 3 minutes
-- ----------------------------------------------------------------------
SELECT :step IN (0, 7) AS run_step,
       NOT EXISTS (SELECT FROM pg_index WHERE indexrelid = to_regclass('wh.ix_scan_event_device')
                      AND indisvalid) AS is_gone \gset
\if :run_step
\echo
\echo BACKOUT STEP 7  CR 26-032
\if :is_gone
SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_scan_event_device;
CREATE INDEX CONCURRENTLY ix_scan_event_device ON wh.scan_event (device_no);
SET lock_timeout = '5s';
\endif
-- expect one row, indisvalid = t
SELECT indexrelid::regclass AS index_name, indisvalid
  FROM pg_index WHERE indexrelid = 'wh.ix_scan_event_device'::regclass;
\endif

-- ----------------------------------------------------------------------
-- STEP 6   CR 26-032   any time
-- ----------------------------------------------------------------------
SELECT :step IN (0, 6) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 6  CR 26-032
SET lock_timeout = 0;
DROP INDEX CONCURRENTLY IF EXISTS wh.ix_scan_event_employee_id_scanned_at;
SET lock_timeout = '5s';
-- expect 0
SELECT count(*) AS index_exists FROM pg_indexes
 WHERE schemaname = 'wh' AND indexname = 'ix_scan_event_employee_id_scanned_at';
\endif

-- ----------------------------------------------------------------------
-- STEP 5   CR 26-029   any time
-- Every pallet on recall_hold goes back to qa_hold, including any put there
-- after the change: the old view does not know recall_hold and would drop
-- them from on hand. After this nobody may use recall_hold.
-- updated_at gets a new stamp again. The original ones stay in
-- archive.bk_26_029_pallet.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 5) AS run_step,
       to_regclass('archive.bk_26_029_pallet') IS NOT NULL AS has_saved \gset
\if :run_step
\echo
\echo BACKOUT STEP 5  CR 26-029
\if :has_saved
-- pallets put on recall_hold since the change. Write them down for QA. 0 rows on the night
SELECT p.pallet_id, p.lpn, p.hold_note FROM wh.pallet p
 WHERE p.status = 'recall_hold'
   AND NOT EXISTS (SELECT FROM archive.bk_26_029_pallet b WHERE b.pallet_id = p.pallet_id)
 ORDER BY 1;
BEGIN;
UPDATE wh.pallet SET status = 'qa_hold' WHERE status = 'recall_hold';
CREATE OR REPLACE VIEW wh.v_on_hand AS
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
COMMIT;
-- expect recall_hold_all 0, qa_hold_all 131 or close
SELECT count(*) FILTER (WHERE status::text = 'recall_hold') AS recall_hold_all,
       count(*) FILTER (WHERE status = 'qa_hold') AS qa_hold_all
  FROM wh.pallet WHERE status::text IN ('qa_hold', 'recall_hold');
\else
\echo Step 5 never went in. Nothing to undo.
\endif
\endif

-- ----------------------------------------------------------------------
-- STEP 4   CR 26-029   CANNOT BE UNDONE
-- PostgreSQL cannot take a value out of a type. recall_hold stays in the
-- list. It does no harm as long as nobody picks it.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 4) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 4  CR 26-029: cannot be undone. recall_hold stays in the list, unused.
\endif

-- ----------------------------------------------------------------------
-- STEP 3   CR 26-028   only until a lot number over 15 characters is saved
-- Going back to 15 does rewrite both tables. They are small, a second or two,
-- but the scanner waits that long on lot. v_on_hand goes back exactly as it
-- is now, so this works whether or not step 5 has been undone.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 3) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 3  CR 26-028
-- expect 0. Anything else and it is too late to go back
SELECT (SELECT count(*) FROM wh.lot WHERE length(customer_lot_no) > 15)
     + (SELECT count(*) FROM wh.asn_line WHERE length(customer_lot_no) > 15) AS lots_over_15;
SELECT (SELECT count(*) FROM wh.lot WHERE length(customer_lot_no) > 15)
     + (SELECT count(*) FROM wh.asn_line WHERE length(customer_lot_no) > 15) = 0 AS fits,
       pg_get_viewdef('wh.v_on_hand'::regclass) AS on_hand_now \gset
\if :fits
BEGIN;
DROP VIEW wh.v_portal_inventory;
DROP VIEW wh.v_on_hand;
DROP VIEW wh.v_lot_trace;

ALTER TABLE wh.asn_line ALTER COLUMN customer_lot_no TYPE varchar(15);
ALTER TABLE wh.lot      ALTER COLUMN customer_lot_no TYPE varchar(15);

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

CREATE VIEW wh.v_on_hand AS :on_hand_now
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
\else
\echo Too late to undo step 3: there are lot numbers over 15 characters. Nothing changed.
\endif
-- expect 5 rows, all 15
SELECT table_name, character_maximum_length AS max_len FROM information_schema.columns
 WHERE table_schema = 'wh' AND column_name = 'customer_lot_no' ORDER BY 1;
\endif

-- ----------------------------------------------------------------------
-- STEP 2   CR 26-033   only until the three tables are dropped from archive
-- DETACH left a CHECK on each table that matches its month, so ATTACH does
-- not read the table. If the sensor index (step 11) is in place, ATTACH also
-- builds it for each month, a minute or two each. The gateway keeps writing.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 2) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 2  CR 26-033
SET lock_timeout = 0;
SELECT format('ALTER TABLE wh.temp_reading DETACH PARTITION wh.%I FINALIZE', c.relname)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass AND i.inhdetachpending
\gexec
SET lock_timeout = '5s';
BEGIN;
ALTER TABLE IF EXISTS archive.temp_reading_y2023m05 SET SCHEMA wh;
ALTER TABLE IF EXISTS archive.temp_reading_y2023m06 SET SCHEMA wh;
ALTER TABLE IF EXISTS archive.temp_reading_y2023m07 SET SCHEMA wh;
-- puts back the months that are standing alone, skips any still attached
SELECT format('ALTER TABLE wh.temp_reading ATTACH PARTITION wh.%I FOR VALUES FROM (%L) TO (%L)',
              m.name, m.lo, m.hi)
  FROM (VALUES ('temp_reading_y2023m05', '2023-05-01 00:00:00-05', '2023-06-01 00:00:00-05'),
               ('temp_reading_y2023m06', '2023-06-01 00:00:00-05', '2023-07-01 00:00:00-05'),
               ('temp_reading_y2023m07', '2023-07-01 00:00:00-05', '2023-08-01 00:00:00-05')) AS m(name, lo, hi)
  JOIN pg_class c ON c.relname = m.name AND c.relnamespace = 'wh'::regnamespace
 WHERE NOT c.relispartition
 ORDER BY m.name
\gexec
-- the CHECK that DETACH left behind is not needed any more
SELECT format('ALTER TABLE wh.%I DROP CONSTRAINT %I', c.relname, k.conname)
  FROM pg_constraint k JOIN pg_class c ON c.oid = k.conrelid
 WHERE k.contype = 'c' AND c.relnamespace = 'wh'::regnamespace
   AND c.relname IN ('temp_reading_y2023m05', 'temp_reading_y2023m06', 'temp_reading_y2023m07')
\gexec
COMMIT;
-- expect 3
SELECT count(*) AS months_back FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND c.relname IN ('temp_reading_y2023m05', 'temp_reading_y2023m06', 'temp_reading_y2023m07');
\endif

-- ----------------------------------------------------------------------
-- STEP 1   CR 26-033   only until September 1
-- There is hardly ever a reason to run this. Empty months do no harm, and
-- without September the gateway's readings fail from midnight on August 31.
-- If you do undo it, the months MUST go back in before then.
-- ----------------------------------------------------------------------
SELECT :step IN (0, 1) AS run_step \gset
\if :run_step
\echo
\echo BACKOUT STEP 1  CR 26-033
SELECT NOT EXISTS (SELECT FROM wh.temp_reading
                    WHERE read_at >= '2026-09-01 00:00:00-05') AS still_empty \gset
\if :still_empty
SET lock_timeout = 0;
SELECT format('ALTER TABLE wh.temp_reading DETACH PARTITION wh.%I %s', c.relname,
              CASE WHEN i.inhdetachpending THEN 'FINALIZE' ELSE 'CONCURRENTLY' END)
  FROM pg_inherits i JOIN pg_class c ON c.oid = i.inhrelid
 WHERE i.inhparent = 'wh.temp_reading'::regclass
   AND c.relname IN ('temp_reading_y2026m09', 'temp_reading_y2026m10', 'temp_reading_y2026m11')
 ORDER BY i.inhdetachpending DESC, c.relname
\gexec
SET lock_timeout = '5s';
BEGIN;
DROP TABLE IF EXISTS wh.temp_reading_y2026m09;
DROP TABLE IF EXISTS wh.temp_reading_y2026m10;
DROP TABLE IF EXISTS wh.temp_reading_y2026m11;
COMMIT;
\echo REMEMBER: September must be back in before midnight on August 31 or the gateway loses readings.
\else
\echo Too late to undo step 1: the new months have readings in them. Nothing changed.
\endif
-- expect 40 if step 2 is undone too, 37 if not
SELECT count(*) AS months_online FROM pg_inherits WHERE inhparent = 'wh.temp_reading'::regclass;
\endif
\echo
\echo BACKOUT DONE  2026-08
```

## 2026-08\_wms\_change.sql

[Open the file](output/2026-08_wms_change.sql) · SQL code, 24 KB

```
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
```

## 2026-08\_wms\_runsheet.docx

[Open the file](output/2026-08_wms_runsheet.docx) · Word document, 40 KB

Window: Sunday August 23, 2026, 1:30 to 5:00 am Database: wms on scc-db01 (PostgreSQL 16.14) Run by: Tyler Shaw

#### Before you start

- Nightly dump finished: log ends with DONE and tonight's date. \_\_\_\_\_\_ \_\_\_\_

- No session in a transaction longer than a minute: SELECT pid, usename, state, now() - xact_start FROM pg_stat_activity WHERE xact_start \< now() - interval '1 minute'; expect 0 rows. \_\_\_\_\_\_ \_\_\_\_

- Disk: df -h /var/lib/postgresql shows 15 GB or more under Avail. It was 75 GB on Monday and tonight uses about 6. \_\_\_\_\_\_ \_\_\_\_

- Go. If any check fails, wait 15 minutes and try again. If it is still failing at 3:30, call it off and leave a note for Selam. Say in the note that step 1 still has to go in before August 31. \_\_\_\_\_\_ \_\_\_\_

- **Latest time to start step 11, the long one: 3:45.** If you see STEP 11 come up after 3:45, press Ctrl-C and leave it for another night. Everything before it stays in.

#### Steps

psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -f 2026-08_wms_change.sql

It runs all 11 steps by itself and prints each step number with its start time. Steps 1 to 10 take about 8 minutes. Lines that say NOTICE are fine. ERROR means it has stopped there, and nothing after that point has run.

- **To start again at a step**, for example step 5, run the same command with -v from=5 in it. It goes on from there to the end. You never need to go back to an earlier step.

> psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -v from=5 -f 2026-08_wms_change.sql

- **“canceling statement due to lock timeout”**: someone else had the table and the step gave up so scans would not pile up. Wait a minute, then start again at the same step. After three tries, do what “If not” says for that step.

- **A step just sits there** (steps 2, 6, 7, 11): it is waiting for an open transaction to end. Scans and readings carry on. Run the second check above to see who it is, and give it ten minutes. The server closes idle ones after five.

| **Step** | **CR** | **What it does**                                                                                                                                | **Locks**                                                                                                                                                 | **Should take**                  | **You should see**                                                                                                                                                                  | **If not**                                                                                                                                                                                                    | **Manual**                                                | **Start** | **Finish** | **Init.** |
|----------|--------|-------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|-----------|------------|-----------|
| 1        | 26-033 | Adds September, October and November 2026 to temp_reading. Without them the gateway has nowhere to write on September 1.                        | SHARE UPDATE EXCLUSIVE on temp_reading and a brief lock on sensor, an instant. Readings carry on.                                                         | under 5 sec                      | months_online 40, then 43. newest …y2026m08, then …y2026m11                                                                                                                         | Nothing changed. Start again at step 1. After three tries start at step 2 and mark your note URGENT: the gateway fails on September 1 without these. The month counts in steps 2 and 11 will be 3 lower.      | 5.11.2.2, p. 1-2. ALTER TABLE, ATTACH, p. 6               |           |            |           |
| 2        | 26-033 | Takes May, June and July 2023 offline and moves them to archive.                                                                                | SHARE UPDATE EXCLUSIVE on temp_reading, ACCESS EXCLUSIVE on the old month only. Readings carry on.                                                        | under 10 sec                     | months_online 43, then 40. oldest …y2023m05, then …y2023m08. months_in_archive 3                                                                                                    | Start again at step 2. It finishes what was cut off. Still failing: start at step 3.                                                                                                                          | ALTER TABLE, DETACH and SET SCHEMA, p. 6                  |           |            |           |
| 3        | 26-028 | Lot numbers from 15 to 40 characters on lot and asn_line. Takes three views off and puts them back the same, for the same people.               | ACCESS EXCLUSIVE on lot, asn_line and the three views, an instant. A lot lookup could wait 5 sec at most.                                                 | under 10 sec                     | Five rows with max_len 15, then five with 40. Then can_read: v_lot_trace and v_on_hand: wms_app, wms_report. v_portal_inventory: wms_portal, wms_report                             | It rolls back by itself. Lock timeout: start again at step 3. Other error: start at step 4.                                                                                                                   | ALTER TABLE, SET DATA TYPE, p. 5, Notes, p. 7. 5.14, p. 2 |           |            |           |
| 4        | 26-029 | Adds pallet status recall_hold. **This one cannot be undone.**                                                                                  | None on any table                                                                                                                                         | under 1 sec                      | The status list, then the same list with recall_hold right after qa_hold                                                                                                            | Start at step 6. Step 5 cannot run without this one.                                                                                                                                                          | ALTER TYPE, Notes, p. 8                                   |           |            |           |
| 5        | 26-029 | On-hand screen and portal treat recall_hold like qa_hold. Moves the recalled pallets over. Old values saved in archive.bk_26_029_pallet.        | ACCESS EXCLUSIVE on v_on_hand, an instant. Row locks on the 43 pallets.                                                                                   | under 10 sec                     | recall_to_move 43, qa_hold_all 131, recall_hold_all 0. Then 0, 88, 43. A few more or less is fine. The recall_lots line reads the same before and after.                            | It rolls back by itself. Lock timeout: start again at step 5. Other error: start at step 6. recall_lots line changed: let the script finish, then run backout step 5.                                         | ALTER TYPE, Notes, p. 8. 13.3.1, p. 3                     |           |            |           |
| 6        | 26-032 | Index on scan_event (employee_id, scanned_at, with scan_type along) for the scans-by-person report.                                             | SHARE UPDATE EXCLUSIVE, scans carry on                                                                                                                    | about 4 min                      | index_exists 0, then the index listed, indisvalid t                                                                                                                                 | Start again at step 6, it clears away the bad one first. Fails twice: run backout step 6, then start at step 7.                                                                                               | CREATE INDEX, Building Indexes Concurrently, p. 8-9       |           |            |           |
| 7        | 26-032 | Drops ix_scan_event_device. Nothing has used it since it was built.                                                                             | SHARE UPDATE EXCLUSIVE, scans carry on                                                                                                                    | under 10 sec                     | idx_scan 0, then index_exists 0                                                                                                                                                     | Error: start again at step 7, then at step 8. idx_scan not 0: something has started using it. Let the script finish, then run backout step 7 and say so in your note.                                         | DROP INDEX, CONCURRENTLY, p. 9-10                         |           |            |           |
| 8        | 26-031 | Puts the 1,318 old agency scans under employee 900, saved in archive.bk_26_031_scan_event. Then new scans must have a real employee.            | SHARE ROW EXCLUSIVE on scan_event and employee, an instant. A scan could wait 5 sec at most.                                                              | under 1 min                      | 2031 = 611, 2044 = 498, 2052 = 209. Then saved 1318, now_on_900 1318                                                                                                                | Any other number in the list: it stops by itself, “not on the request”, nothing changed. Write the number down and start at step 10. Lock timeout: start again at step 8. Other error: start at step 10.      | ALTER TABLE, ADD … NOT VALID, p. 5-6, Notes, p. 7         |           |            |           |
| 9        | 26-031 | Checks the old scans against the employee table.                                                                                                | SHARE UPDATE EXCLUSIVE, scans carry on                                                                                                                    | about 1 min                      | convalidated f, then t                                                                                                                                                              | Lock timeout: start again at step 9. Other error: run backout step 8, then start at step 10.                                                                                                                  | ALTER TABLE, VALIDATE CONSTRAINT, p. 6                    |           |            |           |
| 10       | 26-030 | Every scan must have a pallet. The long read is done first, so the strong lock is only an instant.                                              | ACCESS EXCLUSIVE on scan_event twice, an instant each. SHARE UPDATE EXCLUSIVE for the read between them, scans carry on.                                  | about 30 sec                     | no_pallet 0. Then not_null t, leftover_check 0                                                                                                                                      | no_pallet not 0: it stops by itself, nothing changed. Start at step 11. Lock timeout: start again at step 10. Other error, or three tries: run backout step 10, then start at step 11.                        | ALTER TABLE, SET NOT NULL, p. 5, VALIDATE, p. 6           |           |            |           |
| 11       | 26-034 | Index on temp_reading (sensor_id, read_at), one month at a time, newest first. New months get it by themselves from now on. **Not after 3:45.** | SHARE on temp_reading, an instant. SHARE UPDATE EXCLUSIVE on one month at a time. ACCESS EXCLUSIVE on one index at a time, an instant. Readings carry on. | 30 to 65 min, 1 to 2 min a month | months_to_index 40 (fewer on a second try), a CREATE INDEX line for each month, then parent_valid t, months_attached 40. Last lines: invalid_indexes 0, unvalidated 0, DONE 2026-08 | Any error: start again at step 11, it only does the months still missing. Still going at 5:00: press Ctrl-C and leave it. The finished months stay good and the rest can be done another night. Leave a note. | 5.11.2.2, p. 2. CREATE INDEX, p. 8-9. ALTER INDEX, p. 10  |           |            |           |

#### Backing out

psql -X -v ON_ERROR_STOP=1 -U wms_owner -d wms -v step=11 -f 2026-08_wms_backout.sql

Same step numbers, one step each time. Always put the -v step= number in. Without it the script undoes the whole night. If you undo more than one, do the last one first.

- **Steps 5 to 11** can be undone any time. Step 5 puts everything on recall_hold back to qa_hold. Step 7 takes about 3 minutes to rebuild the old index. Step 9 has nothing of its own, undoing step 8 covers both.

- **Step 4 cannot be undone.** recall_hold stays in the list. It does no harm if nobody picks it.

- **Step 3** only until the first lot number over 15 characters is saved. The script checks and tells you.

- **Step 2** only until you drop the three tables from archive.

- **Step 1: leave it in.** Empty months do no harm. It cannot be undone once September readings come in.

#### Afterward

- Scans and readings are coming in: SELECT (SELECT max(read_at) FROM wh.temp_reading) AS last_reading, (SELECT max(scanned_at) FROM wh.scan_event) AS last_scan, now(); last_reading within 2 minutes of now. \_\_\_\_\_\_ \_\_\_\_

- From the office PC, open the on-hand screen, the customer portal and the lot trace report. All three should load and show lot numbers. A recalled lot still counts as on hand, not as available. \_\_\_\_\_\_ \_\_\_\_

- If anything was skipped or looked different, write down the step and the message for Selam. \_\_\_\_\_\_ \_\_\_\_
