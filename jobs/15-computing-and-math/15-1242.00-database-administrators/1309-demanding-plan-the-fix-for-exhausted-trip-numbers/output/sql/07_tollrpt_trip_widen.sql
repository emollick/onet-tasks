-- 07  tollrpt  Weekend 1. Stop the feed, widen toll.trip, refill mv_daily_revenue.
-- CHG0051877.  Run as postgres on tollrpt-db1 in tmux, Sat 24 Oct, once script 06 has finished on tollprod
-- and its last line shows the backlog under 1 GB. Planned 19 h 25 min (rehearsed 15 h 32 min). Latest start 18:30 Sat.
-- Needs 339 GB for the new copy; 5.1 floor on this server is 180 GB free.
-- To stop it: Ctrl-C. The ALTER is one transaction, so everything including the views comes back as it was.
-- Then run script 13 to restart the feed.
\set ON_ERROR_STOP on
\timing on
DO $$ BEGIN
  IF current_database() <> 'tollrpt' THEN RAISE EXCEPTION 'this is %, expected tollrpt', current_database(); END IF;
  IF (SELECT subbinary FROM pg_subscription WHERE subname = 'sub_rpt') THEN RAISE EXCEPTION 'feed is still binary, run script 02'; END IF;
  IF to_regclass('toll.trip_y2027m01') IS NULL THEN RAISE EXCEPTION 'January 2027 partition missing: did rpt-partition run at 02:15 on the 24th?'; END IF;
END $$;
\! df -BGB /pgdata 2>/dev/null || true
\echo '== analyst flags before'
SELECT count(*) AS flags, count(DISTINCT trip_id) AS trips, sum(trip_id::bigint) AS sum_trip_id FROM rpt.trip_flag;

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

BEGIN;
SET LOCAL lock_timeout = '60s';
SET LOCAL maintenance_work_mem = '8GB';
DROP VIEW rpt.v_dispute_rate, rpt.v_leakage, rpt.v_trip_detail;
DROP MATERIALIZED VIEW rpt.mv_daily_revenue;

ALTER TABLE toll.trip ALTER COLUMN trip_id TYPE bigint;

CREATE MATERIALIZED VIEW rpt.mv_daily_revenue AS
 SELECT trip_date,
    plaza_id,
    payment_kind,
    count(*) AS trips,
    sum(fare_cents) AS fares_cents,
    max(trip_id) AS high_trip
   FROM toll.trip
  GROUP BY trip_date, plaza_id, payment_kind
  WITH NO DATA;
CREATE UNIQUE INDEX mv_daily_revenue_uq ON rpt.mv_daily_revenue USING btree (trip_date, plaza_id, payment_kind);
ALTER MATERIALIZED VIEW rpt.mv_daily_revenue OWNER TO rpt_owner;
GRANT SELECT ON rpt.mv_daily_revenue TO rpt_analyst, rpt_board;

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

REFRESH MATERIALIZED VIEW rpt.mv_daily_revenue;
ANALYZE toll.trip;
ANALYZE rpt.mv_daily_revenue;
\echo '== now run script 13 to restart the feed'
