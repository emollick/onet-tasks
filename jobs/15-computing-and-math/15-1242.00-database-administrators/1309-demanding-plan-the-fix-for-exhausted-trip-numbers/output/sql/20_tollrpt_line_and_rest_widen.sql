-- 20  tollrpt  Weekend 2. Stop the feed, widen billing.invoice_line and everything that is left.
-- CHG0051877.  Run as postgres on tollrpt-db1 in tmux, Sat 7 Nov 00:00. Planned 16 h 10 min (rehearsed 12 h 56 min).
-- Needs 262 GB for the new copy of invoice_line. Not before midnight, not while script 17, 18 or 19 is running on tollprod.
-- Each ALTER is its own transaction. If one is stopped, run the file again: widened columns are skipped quickly.
-- The analysts' flags (rpt.trip_flag) are altered where they stand, and counted before and after.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
  IF (SELECT subbinary FROM pg_subscription WHERE subname = 'sub_rpt') THEN RAISE EXCEPTION 'feed is still binary, run script 02'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true
CREATE TEMP TABLE flags_before AS SELECT count(*) AS n, sum(trip_id::bigint) AS s, sum(hashtextextended(flag_id || '/' || trip_id || '/' || flag || '/' || coalesce(flagged_by,''), 0)::numeric) AS h FROM rpt.trip_flag;

ALTER SUBSCRIPTION sub_rpt DISABLE;
DO $$ BEGIN
  FOR i IN 1..60 LOOP
    PERFORM pg_stat_clear_snapshot();
    EXIT WHEN NOT EXISTS (SELECT 1 FROM pg_stat_subscription WHERE subname = 'sub_rpt' AND pid IS NOT NULL);
    PERFORM pg_sleep(1);
    IF i = 60 THEN RAISE EXCEPTION 'apply worker still running'; END IF;
  END LOOP;
END $$;
SELECT pg_terminate_backend(pid) FROM pg_stat_activity
 WHERE datname = 'tollrpt' AND usename IN ('rpt_analyst','rpt_board','rpt_loader') AND pid <> pg_backend_pid();
SET lock_timeout = '60s';
SET maintenance_work_mem = '8GB';

-- the views stay down until the end of this script
DROP VIEW IF EXISTS rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail;

ALTER TABLE rpt.trip_flag ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE billing.dispute_item ALTER COLUMN source_txn TYPE bigint, ALTER COLUMN source_line TYPE bigint;
ALTER TABLE billing.line_credit ALTER COLUMN invoice_line_id TYPE bigint;
ALTER TABLE toll.trip_adjustment ALTER COLUMN trip_id TYPE bigint;
ALTER TABLE interop.away_trip ALTER COLUMN home_ref TYPE bigint;

-- a domain cannot change its base type, so it is replaced by one of the same name
DO $$ BEGIN
  IF (SELECT typbasetype FROM pg_type WHERE oid = 'toll.trip_key'::regtype) = 'integer'::regtype THEN
    ALTER DOMAIN toll.trip_key RENAME TO trip_key_4byte;
    CREATE DOMAIN toll.trip_key AS bigint;
    ALTER DOMAIN toll.trip_key OWNER TO rpt_owner;
    ALTER TABLE enforcement.violation_case ALTER COLUMN lead_trip TYPE toll.trip_key USING lead_trip::bigint;
    DROP DOMAIN toll.trip_key_4byte;
  END IF;
END $$;

-- both columns in one statement so the table is rewritten once
ALTER TABLE billing.invoice_line ALTER COLUMN invoice_line_id TYPE bigint, ALTER COLUMN trip_id TYPE bigint;

BEGIN;
CREATE VIEW rpt.v_dispute_rate AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS disputed
   FROM (billing.dispute_item d
     JOIN toll.trip t ON ((t.trip_id = d.source_txn)))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_leakage AS
 SELECT (date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    count(l.invoice_line_id) AS billed
   FROM (toll.trip t
     LEFT JOIN billing.invoice_line l ON (((l.trip_id = t.trip_id) AND (l.trip_date = t.trip_date))))
  GROUP BY ((date_trunc('month'::text, (t.trip_date)::timestamp with time zone))::date);
CREATE VIEW rpt.v_trip_detail AS
 SELECT t.trip_id,
    t.trip_date,
    p.name AS plaza,
    t.fare_cents,
    t.trip_status,
    f.flag
   FROM ((toll.trip t
     JOIN roadside.plaza p USING (plaza_id))
     LEFT JOIN rpt.trip_flag f USING (trip_id));
ALTER VIEW rpt.v_dispute_rate OWNER TO rpt_owner;
ALTER VIEW rpt.v_leakage OWNER TO rpt_owner;
ALTER VIEW rpt.v_trip_detail OWNER TO rpt_owner;
GRANT SELECT ON rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail TO rpt_analyst;
GRANT SELECT ON rpt.v_leakage TO rpt_board;
COMMIT;

ANALYZE rpt.trip_flag; ANALYZE billing.dispute_item; ANALYZE billing.line_credit; ANALYZE toll.trip_adjustment;
ANALYZE interop.away_trip; ANALYZE enforcement.violation_case; ANALYZE billing.invoice_line;

DO $$
DECLARE a record; b record; v text;
BEGIN
  SELECT n, s, h INTO b FROM flags_before;
  SELECT count(*) AS n, sum(trip_id) AS s, sum(hashtextextended(flag_id || '/' || trip_id || '/' || flag || '/' || coalesce(flagged_by,''), 0)::numeric) AS h INTO a FROM rpt.trip_flag;
  IF a IS DISTINCT FROM b THEN RAISE EXCEPTION 'analyst flags changed: before % after %', b, a; END IF;
  SELECT string_agg(a1.attrelid::regclass || '.' || a1.attname, ', ') INTO v FROM pg_attribute a1 JOIN pg_class c ON c.oid = a1.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind IN ('r','p','v','m') AND NOT c.relispartition AND a1.attnum > 0 AND NOT a1.attisdropped
     AND n.nspname IN ('billing','enforcement','interop','rpt','toll') AND a1.atttypid = 'integer'::regtype
     AND a1.attname ~ '^(trip_id|lead_trip|home_ref|source_txn|source_line|invoice_line_id|high_trip)$';
  IF v IS NOT NULL THEN RAISE EXCEPTION 'still 4-byte: %', v; END IF;
  RAISE NOTICE 'reporting database is fully widened, % analyst flags intact', a.n;
END $$;
\echo '== now run script 21'
