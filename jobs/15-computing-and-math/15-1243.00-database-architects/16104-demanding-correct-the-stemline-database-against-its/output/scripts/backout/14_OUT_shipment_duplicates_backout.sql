-- ============================================================================
-- 14_OUT_shipment_duplicates_backout.sql
-- ============================================================================
-- Purpose      : Put the removed shipment rows back and move their boxes,
--                customs entries and inspections back to them.
-- Objects      : As script 14.
-- Rules        : KY-03, IX-02, DT-01
-- Run          : Only if script 14 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 14_OUT_shipment_duplicates.sql again.
-- Note         : PostgreSQL will not alter a table that has foreign key checks
--                waiting in the same transaction, so this back-out uses two.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 14_OUT_shipment_duplicates_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.shipment DROP CONSTRAINT uq_shipment_awb_flight;
CREATE INDEX ix_shipment_awb ON inbound.shipment USING btree (awb_no);
INSERT INTO inbound.shipment (shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at)
SELECT shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at FROM util.shipment_duplicate;
UPDATE inbound.box             b SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE b.box_id = ANY (d.moved_box_ids);
UPDATE inbound.customs_entry   c SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE c.customs_entry_id = ANY (d.moved_customs_ids);
UPDATE inbound.usda_inspection u SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE u.usda_inspection_id = ANY (d.moved_inspection_ids);
COMMIT;

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL ROLE stemline_owner;
ALTER TABLE inbound.shipment
  ALTER COLUMN loaded_at DROP DEFAULT,
  ALTER COLUMN loaded_at TYPE timestamp USING loaded_at AT TIME ZONE 'UTC',
  ALTER COLUMN loaded_at SET DEFAULT now();
COMMENT ON TABLE inbound.shipment IS 'One row per air waybill arrival. A split arrival has one row per flight.';
DROP TABLE util.shipment_duplicate;
COMMIT;
