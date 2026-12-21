-- ============================================================================
-- 15_OUT_small_tables_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types, keys and columns.
-- Objects      : As script 15.
-- Rules        : As script 15.
-- Run          : Only if script 15 has to be reversed.
-- Expected time: about 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 15_OUT_small_tables.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 15_OUT_small_tables_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE procure.purchase_order
  ALTER COLUMN created_at DROP DEFAULT,
  ALTER COLUMN created_at TYPE timestamp USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at SET DEFAULT now(),
  ALTER COLUMN incoterm TYPE character(10);
ALTER TABLE procure.purchase_order_line ALTER COLUMN unit_cost TYPE double precision;
ALTER TABLE sales.price_list_item ALTER COLUMN unit_price TYPE real, DROP COLUMN created_at;
ALTER TABLE sales."tblCreditMemo" ALTER COLUMN memo_amount TYPE double precision;
ALTER TABLE inbound.customs_entry ALTER COLUMN duty_amount TYPE money, ALTER COLUMN mpf_amount TYPE money;
ALTER TABLE inbound.usda_inspection ALTER COLUMN result_code TYPE character(8), DROP COLUMN created_at;
SELECT last_value AS seq_last, is_called AS seq_called FROM sales.claim_photo_claim_photo_id_seq \gset
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id DROP IDENTITY;
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id TYPE integer;
CREATE SEQUENCE sales.claim_photo_claim_photo_id_seq AS integer OWNED BY sales.claim_photo.claim_photo_id;
SELECT setval('sales.claim_photo_claim_photo_id_seq', :seq_last, :'seq_called');
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id SET DEFAULT nextval('sales.claim_photo_claim_photo_id_seq');
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO etl_rw;
SELECT last_value AS seq_last, is_called AS seq_called FROM coldchain.probe_check_probe_check_id_seq \gset
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id DROP IDENTITY;
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id TYPE integer;
CREATE SEQUENCE coldchain.probe_check_probe_check_id_seq AS integer OWNED BY coldchain.probe_check.probe_check_id;
SELECT setval('coldchain.probe_check_probe_check_id_seq', :seq_last, :'seq_called');
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id SET DEFAULT nextval('coldchain.probe_check_probe_check_id_seq');
GRANT USAGE ON SEQUENCE coldchain.probe_check_probe_check_id_seq TO app_rw;
COMMIT;
