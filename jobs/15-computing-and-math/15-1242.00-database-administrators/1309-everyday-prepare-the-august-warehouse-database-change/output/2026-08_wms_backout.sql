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
