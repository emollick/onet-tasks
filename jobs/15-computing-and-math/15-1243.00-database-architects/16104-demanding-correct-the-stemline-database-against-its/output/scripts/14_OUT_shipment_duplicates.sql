-- ============================================================================
-- 14_OUT_shipment_duplicates.sql
-- ============================================================================
-- Purpose      : Remove waybills that were loaded twice for the same flight,
--                stop it happening again, and store loaded_at as an instant.
-- Objects      : inbound.shipment, inbound.box, inbound.customs_entry,
--                inbound.usda_inspection, new table util.shipment_duplicate
-- Rules        : KY-03, IX-02, DT-01, DC-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; 212,480 rows, 0.04 GB
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/14_OUT_shipment_duplicates_backout.sql
-- Note         : A rerun of J-01 by hand loads a waybill a second time. The
--                first row is kept; boxes, customs entries and inspections on
--                the second are moved to it. A split arrival (same waybill,
--                another flight or date) and a waybill number the airline has
--                used again are real and stay, so the waybill number alone
--                cannot be unique: see the register, KY-03. J-01 must add ON
--                CONFLICT DO NOTHING before this script, or a rerun by hand
--                will fail.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 14_OUT_shipment_duplicates.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS shipments_before,
       set_config('chg.surplus', (count(*) - count(DISTINCT (awb_no, flight_no, flight_date)))::text, true) AS surplus_before
  FROM inbound.shipment;
SELECT (SELECT count(*) FROM inbound.customs_entry) AS customs_entries_before, (SELECT count(*) FROM inbound.usda_inspection) AS inspections_before;

-- History of the rows removed (KY-04 exempts such a table), enough to put them back.
CREATE TABLE util.shipment_duplicate (
    shipment_id         bigint PRIMARY KEY,
    kept_shipment_id    bigint NOT NULL,
    awb_no              text NOT NULL,
    carrier_id          smallint NOT NULL,
    flight_no           text NOT NULL,
    flight_date         date NOT NULL,
    origin_site         text NOT NULL,
    boxes_manifested    integer NOT NULL,
    arrived_at          timestamptz,
    loaded_at           timestamptz NOT NULL,
    created_at          timestamptz NOT NULL,
    moved_box_ids       bigint[] NOT NULL,
    moved_customs_ids   bigint[] NOT NULL,
    moved_inspection_ids bigint[] NOT NULL,
    removed_at          timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE util.shipment_duplicate IS 'One row per shipment row removed on 24 October 2026 because the same waybill had been loaded twice for the same flight and date.';

INSERT INTO util.shipment_duplicate (shipment_id, kept_shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at,
                                     moved_box_ids, moved_customs_ids, moved_inspection_ids)
SELECT s.shipment_id, s.kept, s.awb_no, s.carrier_id, s.flight_no, s.flight_date, s.origin_site, s.boxes_manifested, s.arrived_at, s.loaded_at AT TIME ZONE 'UTC', s.created_at,
       ARRAY(SELECT b.box_id FROM inbound.box b WHERE b.shipment_id = s.shipment_id),
       ARRAY(SELECT c.customs_entry_id FROM inbound.customs_entry c WHERE c.shipment_id = s.shipment_id),
       ARRAY(SELECT u.usda_inspection_id FROM inbound.usda_inspection u WHERE u.shipment_id = s.shipment_id)
  FROM (SELECT x.*, min(shipment_id) OVER (PARTITION BY awb_no, flight_no, flight_date) AS kept FROM inbound.shipment x) s
 WHERE s.shipment_id <> s.kept;

-- A pair must agree in every other column, or it is not a double load.
DO $$
DECLARE n bigint;
BEGIN
  SELECT count(*) INTO n FROM util.shipment_duplicate d JOIN inbound.shipment k ON k.shipment_id = d.kept_shipment_id
   WHERE (d.carrier_id, d.origin_site, d.boxes_manifested) <> (k.carrier_id, k.origin_site, k.boxes_manifested) OR d.arrived_at IS DISTINCT FROM k.arrived_at;
  IF n > 0 THEN RAISE EXCEPTION '% repeated waybills differ in other columns. Nothing was changed.', n; END IF;
END $$;

UPDATE inbound.box             b SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE b.shipment_id = d.shipment_id;
UPDATE inbound.customs_entry   c SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE c.shipment_id = d.shipment_id;
UPDATE inbound.usda_inspection u SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE u.shipment_id = d.shipment_id;
DELETE FROM inbound.shipment s USING util.shipment_duplicate d WHERE s.shipment_id = d.shipment_id;

ALTER TABLE inbound.shipment ADD CONSTRAINT uq_shipment_awb_flight UNIQUE (awb_no, flight_no, flight_date);
DROP INDEX inbound.ix_shipment_awb;    -- IX-02: now the leading part of the new unique index

-- DT-01. J-01 loads as etl_loader, whose sessions run in UTC. created_at is stamped in the same
-- moment and settles the rows that were loaded by hand from a session in Eastern time.
ALTER TABLE inbound.shipment
  ALTER COLUMN loaded_at DROP DEFAULT,
  ALTER COLUMN loaded_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'UTC' = loaded_at OR created_at AT TIME ZONE 'America/New_York' = loaded_at THEN created_at
         ELSE loaded_at AT TIME ZONE 'UTC' END,
  ALTER COLUMN loaded_at SET DEFAULT now();
COMMENT ON TABLE inbound.shipment IS 'One row per air waybill and flight. A split arrival has one row per flight, and an airline may use a waybill number again after some months.';
ANALYZE inbound.shipment;

DO $$
DECLARE n bigint; d bigint;
BEGIN
  SELECT count(*) INTO n FROM inbound.shipment;
  SELECT count(*) INTO d FROM util.shipment_duplicate;
  RAISE NOTICE 'shipments after: %, removed: %, boxes moved: %, customs entries moved: %, inspections moved: %', n, d,
    (SELECT coalesce(sum(cardinality(moved_box_ids)), 0) FROM util.shipment_duplicate),
    (SELECT coalesce(sum(cardinality(moved_customs_ids)), 0) FROM util.shipment_duplicate),
    (SELECT coalesce(sum(cardinality(moved_inspection_ids)), 0) FROM util.shipment_duplicate);
  IF d <> current_setting('chg.surplus')::bigint OR n <> current_setting('chg.rows')::bigint - d THEN
    RAISE EXCEPTION 'Expected to remove % of % shipments, removed %', current_setting('chg.surplus'), current_setting('chg.rows'), d;
  END IF;
END $$;
SELECT (SELECT count(*) FROM inbound.customs_entry) AS customs_entries_after, (SELECT count(*) FROM inbound.usda_inspection) AS inspections_after;

COMMIT;
