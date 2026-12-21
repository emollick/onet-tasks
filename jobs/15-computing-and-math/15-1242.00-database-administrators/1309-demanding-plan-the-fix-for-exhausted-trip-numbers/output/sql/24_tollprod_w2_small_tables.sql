-- 24  tollprod  Window 2. Widen the remaining tables in place (manual 7.2).
-- CHG0051877.  Run as postgres on tollprod-db1 after script 23. Planned 2 h 04 min in all.
-- Each table is its own transaction. Shortest first; audit.trip_change is last and writes 124 GB of WAL.
-- STOP RULE: audit.trip_change must start by 02:25 (it needs 1 h 16 min and the work has to end by 03:45), with the reporting backlog under 60 GB (checked below).
\set ON_ERROR_STOP on
\timing on
SET lock_timeout = '15s';
SET maintenance_work_mem = '8GB';
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM pg_stat_activity WHERE usename IN (SELECT rolname FROM chg_ctl.role_limit)) THEN RAISE EXCEPTION 'applications are connected'; END IF;
  IF (SELECT format_type(atttypid, atttypmod) FROM pg_attribute WHERE attrelid = 'billing.invoice_line'::regclass AND attname = 'invoice_line_id') <> 'bigint' THEN RAISE EXCEPTION 'script 23 has not run'; END IF;
END $$;

\echo '== enforcement.violation_case, planned 6 min 23 s'
BEGIN;
DROP VIEW enforcement.v_case_lead;
-- a domain cannot change its base type, so it is replaced by one of the same name
ALTER DOMAIN toll.trip_key RENAME TO trip_key_4byte;
CREATE DOMAIN toll.trip_key AS bigint CONSTRAINT trip_key_positive CHECK ((VALUE > 0));
ALTER DOMAIN toll.trip_key OWNER TO tollprod_owner;
COMMENT ON DOMAIN toll.trip_key IS 'Trip number where the trip row itself may have been written off';
ALTER TABLE enforcement.violation_case ALTER COLUMN lead_trip TYPE toll.trip_key USING lead_trip::bigint;
DROP DOMAIN toll.trip_key_4byte;
CREATE VIEW enforcement.v_case_lead AS
 SELECT c.case_id,
    c.stage,
    c.balance_cents,
    t.trip_id,
    t.trip_date,
    t.plaza_id
   FROM (enforcement.violation_case c
     LEFT JOIN toll.trip t ON ((t.trip_id = c.lead_trip)));
ALTER VIEW enforcement.v_case_lead OWNER TO tollprod_owner;
GRANT SELECT ON enforcement.v_case_lead TO ro_support;
GRANT SELECT, INSERT, UPDATE ON enforcement.v_case_lead TO app_enforcement;
COMMIT;
ANALYZE enforcement.violation_case;

\echo '== billing.dispute_item, planned 7 min 34 s'
ALTER TABLE billing.dispute_item ALTER COLUMN source_txn TYPE bigint, ALTER COLUMN source_line TYPE bigint;
ANALYZE billing.dispute_item;

\echo '== billing.line_credit, planned 13 min 49 s'
BEGIN;
ALTER TABLE billing.line_credit DROP CONSTRAINT line_credit_line_fk;
ALTER TABLE billing.line_credit ALTER COLUMN invoice_line_id TYPE bigint;
ALTER TABLE billing.line_credit ADD CONSTRAINT line_credit_line_fk FOREIGN KEY (invoice_line_id) REFERENCES billing.invoice_line(invoice_line_id) NOT VALID;
CREATE OR REPLACE VIEW billing.v_line_net AS
 SELECT l.invoice_line_id,
    l.invoice_id,
    (l.amount_cents - COALESCE(sum(c.credit_cents), (0)::bigint)) AS net_cents
   FROM (billing.invoice_line l
     LEFT JOIN billing.line_credit c USING (invoice_line_id))
  GROUP BY l.invoice_line_id;
ALTER VIEW billing.v_line_net OWNER TO tollprod_owner;
GRANT SELECT ON billing.v_line_net TO app_billing, ro_support;
COMMIT;
ANALYZE billing.line_credit;

\echo '== billing.statement_batch, planned 19 min 52 s'
ALTER TABLE billing.statement_batch ALTER COLUMN trip_list TYPE bigint[];
ANALYZE billing.statement_batch;

\echo '== time and backlog check. After 02:25 the script stops itself; run script 94 instead of the rewrite'
SELECT clock_timestamp()::timestamp(0) AS now;
DO $$ DECLARE gb numeric; BEGIN
  IF (clock_timestamp() AT TIME ZONE 'America/Chicago')::time BETWEEN '02:25' AND '05:00' THEN RAISE EXCEPTION 'after 02:25, too late to start the rewrite: run script 94'; END IF;
  SELECT pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn) / 1e9 INTO gb FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
  IF gb IS NULL OR gb > 60 THEN RAISE EXCEPTION 'reporting backlog is % GB; with 124 GB more it would pass the 200 GB limit. Run script 94 instead.', round(gb); END IF;
END $$;
\echo '== audit.trip_change, planned 1 h 16 min 19 s'
ALTER TABLE audit.trip_change ALTER COLUMN trip_id TYPE bigint;
ANALYZE audit.trip_change;
