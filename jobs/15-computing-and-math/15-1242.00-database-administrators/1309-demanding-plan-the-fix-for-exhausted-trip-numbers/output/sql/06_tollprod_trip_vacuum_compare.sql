-- 06  tollprod  Vacuum and analyze the copy of toll.trip, compare it with the original, prebuild mv_plaza_month.
-- CHG0051877.  Run as postgres on tollprod-db1. Planned 2 h 01 min + 56 min + about 25 min. Online.
\set ON_ERROR_STOP on
\timing on
VACUUM (FREEZE, ANALYZE) chg_new.trip;

-- Each month is compared inside one statement, so both sides are read at the same instant.
-- The fingerprint ties each trip number to its own fare, status and account: a number that moved to a different trip changes it.
CREATE OR REPLACE PROCEDURE chg_ctl.compare_trip() LANGUAGE plpgsql AS $$
DECLARE p text; v_bad int;
BEGIN
  FOR p IN SELECT part FROM chg_ctl.progress WHERE tbl = 'toll.trip' ORDER BY part LOOP
    EXECUTE format($q$
      INSERT INTO chg_ctl.compare(tbl, part, rows_old, rows_new, cents_old, cents_new, fingerprint_old, fingerprint_new, ok)
      SELECT 'toll.trip', %1$L, o.n, w.n, o.c, w.c, o.f, w.f, (o.n, o.c, o.f) IS NOT DISTINCT FROM (w.n, w.c, w.f)
        FROM (SELECT count(*) n, sum(fare_cents) c, sum(hashint8extended(trip_id::bigint, fare_cents + 1000003 * ascii(trip_status) + coalesce(account_id, 0))::numeric) f FROM toll.%1$I) o,
             (SELECT count(*) n, sum(fare_cents) c, sum(hashint8extended(trip_id, fare_cents + 1000003 * ascii(trip_status) + coalesce(account_id, 0))::numeric) f FROM chg_new.%1$I) w
      ON CONFLICT (tbl, part) DO UPDATE SET rows_old = EXCLUDED.rows_old, rows_new = EXCLUDED.rows_new, cents_old = EXCLUDED.cents_old,
        cents_new = EXCLUDED.cents_new, fingerprint_old = EXCLUDED.fingerprint_old, fingerprint_new = EXCLUDED.fingerprint_new,
        ok = EXCLUDED.ok, checked_at = clock_timestamp()$q$, p);
    COMMIT;
  END LOOP;
  SELECT count(*) INTO v_bad FROM chg_ctl.compare WHERE tbl = 'toll.trip' AND NOT ok;
  IF v_bad > 0 THEN RAISE EXCEPTION '% months do not agree, see chg_ctl.compare. Do not swap.', v_bad; END IF;
END $$;
CALL chg_ctl.compare_trip();
SELECT count(*) AS months, count(*) FILTER (WHERE ok) AS agree, sum(rows_old) AS rows_old, sum(rows_new) AS rows_new FROM chg_ctl.compare WHERE tbl = 'toll.trip';

-- mv_plaza_month reads toll.trip, so it has to move with it. Filling it here saves about 20 minutes of the window.
DROP MATERIALIZED VIEW IF EXISTS chg_new.mv_plaza_month;
CREATE MATERIALIZED VIEW chg_new.mv_plaza_month AS
 SELECT plaza_id,
    (date_trunc('month'::text, (trip_date)::timestamp with time zone))::date AS month,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents
   FROM chg_new.trip
  GROUP BY plaza_id, ((date_trunc('month'::text, (trip_date)::timestamp with time zone))::date);
CREATE UNIQUE INDEX mv_plaza_month_uq ON chg_new.mv_plaza_month (plaza_id, month);
ALTER MATERIALIZED VIEW chg_new.mv_plaza_month OWNER TO tollprod_owner;
GRANT SELECT ON chg_new.mv_plaza_month TO ro_support;
ANALYZE chg_new.mv_plaza_month;
INSERT INTO chg_ctl.milestone(name) VALUES ('trip copy verified') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();

\echo '== GATE for script 07: the feed must be nearly level before it is stopped (under 1 GB)'
SELECT pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS reporting_backlog FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
