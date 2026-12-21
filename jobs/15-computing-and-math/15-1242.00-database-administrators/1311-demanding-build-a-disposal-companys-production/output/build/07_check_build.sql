-- 07_check_build.sql        psql -d swdprod -f 07_check_build.sql      (as postgres)
-- Last step. Changes nothing (the test readings are rolled back). Every line should say PASS.
\set ON_ERROR_STOP on
\pset footer off
BEGIN;
CREATE TEMP TABLE result (n serial, check_name text, ok boolean, found text);

INSERT INTO result (check_name, ok, found)
SELECT 'UTF-8 database, Central time', pg_encoding_to_char(encoding) = 'UTF8' AND current_setting('timezone') = 'America/Chicago',
       pg_encoding_to_char(encoding) || ', ' || current_setting('timezone') FROM pg_database WHERE datname = current_database();
INSERT INTO result (check_name, ok, found)
SELECT 'settings file loaded', current_setting('max_connections') = '250' AND current_setting('idle_in_transaction_session_timeout') = '10min'
       AND current_setting('archive_mode') = 'on',
       format('%s logins, %s shared memory', current_setting('max_connections'), current_setting('shared_buffers'));
INSERT INTO result (check_name, ok, found)
SELECT '56 sites, 800 tags, 236 contract points', (s, t, c) = (56, 800, 236), format('%s, %s, %s', s, t, c)
FROM (SELECT (SELECT count(*) FROM well_site) s, (SELECT count(*) FROM tag) t, (SELECT count(*) FROM dba.tag_policy WHERE keep_class = 'contract') c) x;
INSERT INTO result (check_name, ok, found)
SELECT 'every month to December 2030', count(*) = 162 AND max(month_end) = date '2031-01-01', format('%s pieces, to %s', count(*), max(month_end)) FROM dba.month_piece;

-- The gateway's own statement, with every kind of date it is known to send.
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-05:00', '192', '1184220.5', '1', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-05:00', '192', '1184220.5', '1', 't') ON CONFLICT (tag_id, reading_ts) DO NOTHING;  -- sent twice
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2026-11-01T01:30:00-06:00', '192', '1184221.5', '2', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;  -- clocks went back
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '1980-01-06T00:00:05-06:00', '192', '1', '3', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;          -- dead battery
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('1016', '2000-01-01T00:00:05-06:00', '192', '1', '4', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;
INSERT INTO telemetry_reading (tag_id, reading_ts, quality, value, gateway_seq, is_backfill)
VALUES ('9999', '2039-01-01T00:00:05-06:00', '12', NULL, '5', 'f') ON CONFLICT (tag_id, reading_ts) DO NOTHING;          -- wrong id, wrong date
INSERT INTO result (check_name, ok, found)
SELECT 'gateway statement: nothing rejected', count(*) = 5, count(*) || ' of 5 stored' FROM telemetry_reading WHERE tag_id IN (1016, 9999) AND gateway_seq <= 5;
INSERT INTO result (check_name, ok, found)
SELECT 'no outside extensions', count(*) = 0, coalesce(string_agg(extname, ','), 'none') FROM pg_extension WHERE extname NOT IN ('plpgsql', 'pg_stat_statements');
INSERT INTO result (check_name, ok, found)
SELECT 'monitor runs, alarm levels filled in', count(*) = 18 AND (SELECT count(*) = 19 FROM dba.alarm_rule), count(*) || ' checks answered' FROM dba.run_checks();

SELECT CASE WHEN ok THEN 'PASS' ELSE 'FAIL  <<<<' END AS result, check_name, found FROM result ORDER BY n;
DO $$ BEGIN IF EXISTS (SELECT 1 FROM result WHERE NOT ok) THEN RAISE EXCEPTION 'Build check failed. See the FAIL lines above.'; END IF; END $$;
ROLLBACK;
\echo '07 done: build is good. Next: first full backup, then the cron lines (README).'
