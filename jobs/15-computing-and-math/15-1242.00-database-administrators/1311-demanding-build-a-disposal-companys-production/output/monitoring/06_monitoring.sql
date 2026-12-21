-- 06_monitoring.sql        psql -d swdprod -f 06_monitoring.sql      (as postgres)
-- Every alarm, its level, and whether it is a TEXT or goes in the MORNING EMAIL,
-- is in the table dba.alarm_rule below. monitor.sh on BISTADM01 calls
-- dba.run_checks() every five minutes; morning_email.sh sends dba.morning_report().
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;

CREATE TABLE dba.alarm_rule (
    rule        text PRIMARY KEY,
    channel     text    NOT NULL CHECK (channel IN ('TEXT','EMAIL')),
    level       numeric NOT NULL,          -- alarm when the reading is at or above this
    unit        text    NOT NULL,
    in_a_row    int     NOT NULL DEFAULT 1, -- five-minute checks in a row before it counts
    why         text    NOT NULL
);
INSERT INTO dba.alarm_rule VALUES
-- ---- TEXT: cannot wait until morning --------------------------------------------------------
-- 'no_answer' is judged on BISTADM01 (the database cannot report its own death); level is for the record.
('no_answer',        'TEXT',     10, 'minutes',     2, 'Cannot log in and save a row. Drivers cannot open tickets, day or night.'),
('copies_stopped',   'TEXT',     60, 'minutes',     1, 'Nothing has reached the NAS. The Sunday 2:00 NAS update is back inside 45 minutes and never reaches 60.'),
('pgwal_full',       'TEXT',     22, 'GB of 32',    1, 'The database stops when /pgwal is full. From 22 GB there are about two days left.'),
('disk_critical',    'TEXT',     95, '% full',      1, 'Photos are trimmed at 85%, so 95% means something is running away.'),
('logins_exhausted', 'TEXT',    235, 'of 240',      2, 'The next phone or screen will be refused.'),
-- ---- MORNING EMAIL --------------------------------------------------------------------------
('disk_high',        'EMAIL',    88, '% full',      1, 'The automatic photo trim at 85% is not keeping up.'),
('pgwal_high',       'EMAIL',    12, 'GB of 32',    1, 'Files for the NAS are piling up.'),
('logins_high',      'EMAIL',   200, 'of 240',      2, 'All pools full comes to 180. Above 200 something is leaking connections.'),
('site_silent',      'EMAIL',    60, 'minutes',     1, 'Gateway not getting through. It stores about nine days, so nothing is lost overnight.'),
('cleanup_blocked',  'EMAIL',    60, 'minutes',     1, 'A forgotten transaction is stopping cleanup. This is what slowed the pilot board.'),
('board_leftovers',  'EMAIL', 50000, 'dead rows',   3, 'Same thing, seen from the dispatch table. Normal is under 25,000.'),
('board_slow',       'EMAIL',   500, 'ms',          3, 'What the dispatchers feel. Normal is a few ms; the pilot reached 4,000.'),
('full_backup_old',  'EMAIL',     8, 'days',        1, 'Saturday''s full backup did not finish.'),
('photos_not_copied','EMAIL',    48, 'hours',       1, 'Photos waiting for their NAS copy. None leave the screen until they have one.'),
('nightly_late',     'EMAIL',    26, 'hours',       1, 'nightly.sh did not finish, or one of its steps failed.'),
('disk_unmeasured',  'EMAIL',    30, 'minutes',     3, 'disk_sample.sh on BISTPG01 has stopped, so the disk alarms are blind.'),
('contract_short',   'EMAIL',     1, 'points',      1, 'Contract points under 99.9% this month ($150 each) unless late readings arrive.'),
('odd_readings',     'EMAIL',     1, 'kinds',       1, 'Readings with an unknown tag id, or dated in the future. Usually a typing slip in a gateway.'),
('tx_age',           'EMAIL', 1000000000, 'transactions', 1, 'Hard stop is near 2.1 billion; this gives about 100 days'' notice.');

CREATE TABLE dba.setting (name text PRIMARY KEY, value text NOT NULL);
INSERT INTO dba.setting VALUES ('watch_gateways_from', '2026-09-01');

CREATE TABLE dba.check_history (
    checked_at timestamptz NOT NULL DEFAULT now(),
    rule       text    NOT NULL,
    reading    numeric,
    bad        boolean NOT NULL,
    detail     text
);
CREATE INDEX ON dba.check_history (checked_at, rule);

CREATE TABLE dba.disk_sample (
    sampled_at timestamptz PRIMARY KEY DEFAULT now(),
    pgdata_pct numeric NOT NULL, pgdata_used_gb numeric NOT NULL, pgdata_free_gb numeric NOT NULL,
    pgwal_used_gb numeric NOT NULL, pgwal_free_gb numeric NOT NULL
);
CREATE TABLE dba.heartbeat (one boolean PRIMARY KEY DEFAULT true CHECK (one), beat_at timestamptz NOT NULL) WITH (fillfactor = 20);
INSERT INTO dba.heartbeat VALUES (true, now());

-- ---------------------------------------------------------------------------------------------
-- The small pieces that read the business tables run with the owner's rights, so the
-- monitor login needs no access to those tables.
-- ---------------------------------------------------------------------------------------------
CREATE FUNCTION dba.can_save() RETURNS boolean LANGUAGE sql SECURITY DEFINER SET search_path = dba, pg_temp AS
$$ UPDATE dba.heartbeat SET beat_at = clock_timestamp() RETURNING true $$;

-- Minutes since the newest reading at each live site (looks back ten days).
CREATE FUNCTION dba.site_lag() RETURNS TABLE (site_code text, site_name text, last_reading timestamptz, minutes numeric)
LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT s.site_code, s.site_name, l.ts, round(extract(epoch FROM now() - coalesce(l.ts, now() - interval '10 days')) / 60)
  FROM well_site s
  LEFT JOIN LATERAL (
    SELECT max(x.reading_ts) AS ts
    FROM tag t CROSS JOIN LATERAL (
      SELECT r.reading_ts FROM telemetry_reading r
      WHERE r.tag_id = t.tag_id AND r.reading_ts > now() - interval '10 days' AND r.reading_ts <= now() + interval '10 minutes'
      ORDER BY r.reading_ts DESC LIMIT 1) x
    WHERE t.site_code = s.site_code AND t.status = 'active') l ON true
  WHERE s.status = 'active'
    AND now() >= (SELECT value::timestamptz FROM dba.setting WHERE name = 'watch_gateways_from')
$$;

-- Runs the dispatchers' own query and times it.
CREATE FUNCTION dba.board_ms() RETURNS numeric LANGUAGE plpgsql SECURITY DEFINER SET search_path = public, pg_temp AS $$
DECLARE t0 timestamptz := clock_timestamp();
BEGIN
  PERFORM q.queue_id, q.site_code, q.bay, q.status, t.ticket_no, t.lease_name, c.name, d.full_name, q.heartbeat_at
  FROM dispatch_queue q JOIN run_ticket t ON t.ticket_id = q.ticket_id
       JOIN customer c ON c.customer_id = t.customer_id JOIN driver d ON d.driver_id = t.driver_id
  WHERE q.status IN ('waiting','on_pad','unloading') ORDER BY q.site_code, q.heartbeat_at;
  RETURN round(extract(epoch FROM clock_timestamp() - t0) * 1000, 1);
END $$;

CREATE FUNCTION dba.oldest_uncopied_photo_hours() RETURNS numeric LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT round(extract(epoch FROM now() - min(p.stored_at)) / 3600, 1) FROM ticket_photo p
  WHERE p.stored_at > now() - interval '30 days'
    AND NOT EXISTS (SELECT 1 FROM dba.photo_archive a WHERE a.photo_id = p.photo_id)
$$;

CREATE FUNCTION dba.future_readings() RETURNS bigint LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT count(*) FROM telemetry_reading WHERE reading_ts > now() + interval '1 day'
$$;

-- The last three days of tickets, for the five-minute safety copy on BISTADM01.
CREATE FUNCTION dba.recent_tickets() RETURNS SETOF public.run_ticket LANGUAGE sql STABLE SECURITY DEFINER SET search_path = public, pg_temp AS $$
  SELECT * FROM run_ticket WHERE ticket_id >= coalesce((SELECT max(ticket_id) FROM run_ticket), 0) - 6000
    AND created_at > now() - interval '3 days' ORDER BY ticket_id
$$;

-- ---------------------------------------------------------------------------------------------
-- All checks in one pass. Called by the monitor login (pg_monitor), which may see
-- everybody's sessions. Writes what it found to dba.check_history.
-- ---------------------------------------------------------------------------------------------
CREATE FUNCTION dba.run_checks() RETURNS TABLE (rule text, channel text, in_a_row int, bad boolean, reading numeric, detail text)
LANGUAGE plpgsql SET timezone = 'America/Chicago' AS $$
#variable_conflict use_column
DECLARE
  v jsonb := '{}';        -- rule -> {reading, detail}
  n numeric; txt text; r record; ds dba.disk_sample; arch pg_stat_archiver; waiting int;
BEGIN
  -- copies to the NAS
  SELECT * INTO arch FROM pg_stat_archiver;
  SELECT count(*) INTO waiting FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready';
  n := CASE WHEN waiting = 0 THEN 0
            ELSE round(extract(epoch FROM now() - coalesce(arch.last_archived_time, pg_postmaster_start_time())) / 60) END;
  v := v || jsonb_build_object('copies_stopped', jsonb_build_object('r', n, 'd',
         format('Copies to the NAS stopped %s min ago (%s files waiting). Tickets still work. Duane: check the NAS.', n, waiting)));

  SELECT round(sum(size) / 1073741824.0, 1) INTO n FROM pg_ls_waldir();
  v := v || jsonb_build_object('pgwal_full', jsonb_build_object('r', n, 'd',
         format('/pgwal is at %s of 32 GB. The database STOPS when it fills, in about 2 days. Duane: get the NAS taking files.', n)));
  v := v || jsonb_build_object('pgwal_high', jsonb_build_object('r', n, 'd',
         format('/pgwal is holding %s of 32 GB because files are not reaching the NAS fast enough.', n)));

  -- data disk, from disk_sample.sh on BISTPG01
  SELECT * INTO ds FROM dba.disk_sample ORDER BY sampled_at DESC LIMIT 1;
  IF FOUND THEN
    v := v || jsonb_build_object('disk_critical', jsonb_build_object('r', ds.pgdata_pct, 'd',
         format('Data disk is %s%% full, %s GB left. It should never pass 88%%. Duane: call the DBA now.', round(ds.pgdata_pct), round(ds.pgdata_free_gb))));
    v := v || jsonb_build_object('disk_high', jsonb_build_object('r', ds.pgdata_pct, 'd',
         format('Data disk is %s%% full (%s GB left). The photo trim should hold it at 85%%.', ds.pgdata_pct, round(ds.pgdata_free_gb))));
  END IF;
  v := v || jsonb_build_object('disk_unmeasured', jsonb_build_object(
         'r', coalesce(round(extract(epoch FROM now() - ds.sampled_at) / 60), 9999), 'd', 'disk_sample.sh on BISTPG01 is not reporting.'));

  -- logins
  SELECT count(*) INTO n FROM pg_stat_activity WHERE backend_type = 'client backend';
  SELECT string_agg(format('%s %s', usename, k), ', ') INTO txt FROM
     (SELECT usename, count(*) k FROM pg_stat_activity WHERE backend_type = 'client backend' GROUP BY 1 ORDER BY 2 DESC LIMIT 3) x;
  v := v || jsonb_build_object('logins_exhausted', jsonb_build_object('r', n, 'd',
         format('%s of 240 logins in use. Phones and screens are about to be refused. Top: %s', n, txt)));
  v := v || jsonb_build_object('logins_high', jsonb_build_object('r', n, 'd', format('%s of 240 logins in use. Top: %s', n, txt)));

  -- who is stopping cleanup: only sessions really holding an old snapshot, not every old transaction
  SELECT x.m, x.who INTO n, txt FROM (
    SELECT round(extract(epoch FROM now() - xact_start) / 60) AS m,
           format('%s, program "%s", from %s, %s since %s', usename, application_name, coalesce(client_addr::text, 'this server'),
                  state, to_char(xact_start, 'Dy HH24:MI')) AS who
    FROM pg_stat_activity
    WHERE (backend_xmin IS NOT NULL OR backend_xid IS NOT NULL) AND backend_type = 'client backend' AND pid <> pg_backend_pid()
    UNION ALL SELECT round(extract(epoch FROM now() - prepared) / 60), 'prepared transaction ' || gid FROM pg_prepared_xacts
    UNION ALL SELECT 9999, 'replication slot ' || slot_name FROM pg_replication_slots WHERE coalesce(xmin, catalog_xmin) IS NOT NULL
  ) x ORDER BY x.m DESC NULLS LAST LIMIT 1;
  v := v || jsonb_build_object('cleanup_blocked', jsonb_build_object('r', coalesce(n, 0), 'd', format('Cleanup held up %s min by %s.', n, txt)));

  SELECT n_dead_tup INTO n FROM pg_stat_all_tables WHERE schemaname = 'public' AND relname = 'dispatch_queue';
  v := v || jsonb_build_object('board_leftovers', jsonb_build_object('r', n, 'd', format('dispatch_queue is carrying %s dead rows.', n)));
  n := dba.board_ms();
  v := v || jsonb_build_object('board_slow', jsonb_build_object('r', n, 'd', format('The dispatch board took %s ms.', n)));

  -- gateways
  SELECT max(minutes), count(*) FILTER (WHERE minutes >= 60),
         string_agg(format('%s (%s)', site_name, coalesce('last ' || to_char(last_reading, 'Dy Mon DD HH24:MI'), 'nothing in 10 days')), '; ' ORDER BY minutes DESC)
           FILTER (WHERE minutes >= 60)
    INTO r FROM dba.site_lag();
  v := v || jsonb_build_object('site_silent', jsonb_build_object('r', coalesce(r.max, 0), 'd',
         CASE WHEN r.count > 10 THEN format('%s sites are not getting through; longest %s hours.', r.count, round(r.max / 60, 1))
              ELSE format('%s site(s) not getting through: %s.', r.count, r.string_agg) END || ' Gateways hold about 9 days.'));

  -- backups and nightly work
  SELECT round((extract(epoch FROM now() - max(modification)) / 86400)::numeric, 1) INTO n FROM pg_ls_waldir() WHERE name LIKE '%.backup';
  v := v || jsonb_build_object('full_backup_old', jsonb_build_object('r', coalesce(n, 9999), 'd',
         CASE WHEN n IS NULL THEN 'No full backup has been taken yet. Until there is one, nothing on the NAS can be restored.'
              ELSE format('The last full backup finished %s days ago. It should be weekly.', n) END));
  n := dba.oldest_uncopied_photo_hours();
  v := v || jsonb_build_object('photos_not_copied', jsonb_build_object('r', coalesce(n, 0), 'd', format('The oldest photo without a NAS copy has waited %s hours.', n)));
  SELECT round((extract(epoch FROM now() - max(finished_at) FILTER (WHERE job = 'nightly' AND ok)) / 3600)::numeric, 1) AS h,
         (SELECT string_agg(job || ': ' || coalesce(left(detail, 120), '?'), ' | ') FROM dba.job_log
           WHERE NOT ok AND finished_at > now() - interval '24 hours') AS failed
    INTO r FROM dba.job_log;
  v := v || jsonb_build_object('nightly_late', jsonb_build_object('r', CASE WHEN r.failed IS NOT NULL THEN 9999 ELSE coalesce(r.h, 9999) END, 'd',
         coalesce('A nightly step failed. ' || r.failed, 'The nightly job ' || coalesce('last finished ' || r.h || ' hours ago.', 'has never finished. Has it been put in cron?'))));

  -- contract and oddities
  SELECT count(*), string_agg(format('%s %s %s%%', site_code, point_code, pct_held), ', ' ORDER BY k) FILTER (WHERE k <= 8)
                   || CASE WHEN count(*) > 8 THEN format(' and %s more', count(*) - 8) ELSE '' END INTO n, txt
  FROM (SELECT *, row_number() OVER (ORDER BY pct_held, site_code, point_code) AS k FROM dba.contract_month
        WHERE below_99_9 AND month >= date_trunc('month', now() - interval '10 days')) x;
  v := v || jsonb_build_object('contract_short', jsonb_build_object('r', n, 'd',
         format('%s contract point(s) below 99.9%% this month: %s.', n, txt)));
  SELECT split_part(detail, 'UNKNOWN TAG IDS: ', 2) INTO txt FROM dba.job_log WHERE job = 'contract count' ORDER BY run_id DESC LIMIT 1;
  n := dba.future_readings();
  v := v || jsonb_build_object('odd_readings', jsonb_build_object('r', (n > 0)::int + (coalesce(txt, '') <> '')::int, 'd',
         concat_ws(' ', CASE WHEN coalesce(txt, '') <> '' THEN 'Unknown tag ids yesterday: ' || txt || '.' END,
                        CASE WHEN n > 0 THEN n || ' readings are dated in the future.' END)));
  SELECT age(datfrozenxid) INTO n FROM pg_database WHERE datname = current_database();
  v := v || jsonb_build_object('tx_age', jsonb_build_object('r', n, 'd', format('Oldest transaction age is %s.', n)));

  RETURN QUERY
  WITH res AS (
    SELECT a.rule, a.channel, a.in_a_row, (v -> a.rule ->> 'r')::numeric AS reading,
           coalesce((v -> a.rule ->> 'r')::numeric >= a.level, false) AS bad, v -> a.rule ->> 'd' AS detail
    FROM dba.alarm_rule a WHERE a.rule <> 'no_answer'),
  ins AS (INSERT INTO dba.check_history (rule, reading, bad, detail)
          SELECT res.rule, res.reading, res.bad, CASE WHEN res.bad THEN res.detail END FROM res)
  SELECT res.rule, res.channel, res.in_a_row, res.bad, res.reading, res.detail FROM res ORDER BY res.channel DESC, res.rule;
END $$;

-- ---------------------------------------------------------------------------------------------
-- The 6:00 email. Lines that start with "!" are things to look at.
-- An EMAIL rule is reported if it was bad for its full in_a_row count in the last 24 hours.
-- ---------------------------------------------------------------------------------------------
CREATE FUNCTION dba.morning_report() RETURNS SETOF text LANGUAGE plpgsql SET timezone = 'America/Chicago' AS $$
DECLARE r record; ds dba.disk_sample; s text;
BEGIN
  FOR r IN
    SELECT a.rule, a.channel, min(h.checked_at) FILTER (WHERE h.bad) AS first_bad, max(h.checked_at) FILTER (WHERE h.bad) AS last_bad,
           count(*) FILTER (WHERE h.bad) AS n_bad, a.in_a_row,
           (array_agg(h.detail ORDER BY h.checked_at DESC) FILTER (WHERE h.bad))[1] AS detail,
           (array_agg(h.bad ORDER BY h.checked_at DESC))[1] AS still
    FROM dba.alarm_rule a JOIN dba.check_history h USING (rule)
    WHERE h.checked_at > now() - interval '24 hours'
    GROUP BY a.rule ORDER BY a.channel DESC, a.rule
  LOOP
    IF r.n_bad >= r.in_a_row THEN
      RETURN NEXT format('! %s %s', r.detail,
        CASE WHEN r.still THEN '[since ' || to_char(r.first_bad, 'Dy HH24:MI') || ' or earlier, still going on]'
             ELSE '[' || to_char(r.first_bad, 'Dy HH24:MI') || ' to ' || to_char(r.last_bad, 'Dy HH24:MI') || ', now fine]' END);
    END IF;
  END LOOP;

  SELECT * INTO ds FROM dba.disk_sample ORDER BY sampled_at DESC LIMIT 1;
  RETURN NEXT format('Data disk: %s%% full, %s GB free.', ds.pgdata_pct, round(ds.pgdata_free_gb));
  SELECT to_char(min(month_start), 'FMMonth YYYY') INTO s FROM dba.month_piece WHERE kind = 'photo' AND has_rows;
  RETURN NEXT 'Photos on screen: ' || coalesce('from ' || s || ' to now.', 'none yet.');
  SELECT to_char(max(modification), 'Dy Mon DD HH24:MI') INTO s FROM pg_ls_waldir() WHERE name LIKE '%.backup';
  RETURN NEXT 'Last full backup: ' || coalesce(s, 'none') || '. Last file to the NAS: '
      || coalesce((SELECT to_char(last_archived_time, 'Dy HH24:MI') FROM pg_stat_archiver), 'none') || '.';
  SELECT format('Contract readings: %s of %s points at 99.9%% or better, %s.', count(*) FILTER (WHERE NOT below_99_9), count(*), to_char(m, 'FMMonth'))
    INTO s FROM (SELECT *, month AS m FROM dba.contract_month WHERE month = (SELECT max(month) FROM dba.contract_month)) x GROUP BY m;
  RETURN NEXT coalesce(s, 'Contract readings: counting starts September 1.');
  SELECT format('Dispatch board yesterday: %s ms typical, %s ms slowest.', round(percentile_cont(0.5) WITHIN GROUP (ORDER BY reading)::numeric), round(max(reading)))
    INTO s FROM dba.check_history WHERE rule = 'board_slow' AND checked_at > now() - interval '24 hours';
  RETURN NEXT s;
END $$;

GRANT USAGE ON SCHEMA dba TO monitor;
GRANT SELECT ON ALL TABLES IN SCHEMA dba TO monitor;
GRANT INSERT ON dba.check_history TO monitor;
COMMIT;
RESET ROLE;
\echo '06 done: monitoring ready.'
