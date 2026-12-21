-- 04_partitions.sql        psql -d swdprod -f 04_partitions.sql      (as postgres)
-- Makes every month the server will need, July 2026 to December 2030, in one go.
-- There is no monthly "make next month" job to forget. Months begin and end at
-- midnight Central, as Exhibit C-4 requires.
\set ON_ERROR_STOP on
SET client_encoding = 'UTF8';
BEGIN;
SET ROLE bist_owner;
SET LOCAL timezone = 'America/Chicago';

DO $$
DECLARE
  m date := date '2026-07-01';
  last_m date := date '2030-12-01';
  p text; ids text;
  -- Readings are written once and never changed: tidy and freeze them as they
  -- come in, so the server never has to go back over 500 GB of old ones.
  opts text := 'WITH (autovacuum_freeze_min_age = 0, autovacuum_vacuum_insert_scale_factor = 0, '
            || 'autovacuum_vacuum_insert_threshold = 2000000, autovacuum_analyze_scale_factor = 0.1)';
BEGIN
  SELECT string_agg(tag_id::text, ',' ORDER BY tag_id) INTO ids FROM dba.tag_policy WHERE keep_class = 'ops';

  -- anything dated before July 2026: the 1980 and 2000 readings from dead clocks
  EXECUTE format('CREATE TABLE telemetry_reading_early PARTITION OF telemetry_reading FOR VALUES FROM (MINVALUE) TO (%L) %s',
                 m::timestamptz, opts);
  EXECUTE format('CREATE TABLE ticket_photo_early PARTITION OF ticket_photo FOR VALUES FROM (MINVALUE) TO (%L)', m::timestamptz);

  WHILE m <= last_m LOOP
    p := 'telemetry_reading_' || to_char(m, 'YYYY_MM');
    EXECUTE format('CREATE TABLE %I PARTITION OF telemetry_reading FOR VALUES FROM (%L) TO (%L) PARTITION BY LIST (tag_id)',
                   p, m::timestamptz, (m + interval '1 month')::date::timestamptz);
    EXECUTE format('CREATE TABLE %I PARTITION OF %I FOR VALUES IN (%s) %s', p || '_ops', p, ids, opts);
    -- every tag that is not on the ops list lands here, unknown ids included
    EXECUTE format('CREATE TABLE %I PARTITION OF %I DEFAULT %s', p || '_contract', p, opts);

    p := 'ticket_photo_' || to_char(m, 'YYYY_MM');
    EXECUTE format('CREATE TABLE %I PARTITION OF ticket_photo FOR VALUES FROM (%L) TO (%L)',
                   p, m::timestamptz, (m + interval '1 month')::date::timestamptz);
    -- JPEGs are already compressed; do not waste time trying again
    EXECUTE format('ALTER TABLE %I ALTER COLUMN jpeg SET STORAGE EXTERNAL', p);
    m := (m + interval '1 month')::date;
  END LOOP;

  EXECUTE format('CREATE TABLE telemetry_reading_late PARTITION OF telemetry_reading FOR VALUES FROM (%L) TO (MAXVALUE) %s',
                 m::timestamptz, opts);
  EXECUTE format('CREATE TABLE ticket_photo_late PARTITION OF ticket_photo FOR VALUES FROM (%L) TO (MAXVALUE)', m::timestamptz);
END $$;
ALTER TABLE ticket_photo ALTER COLUMN jpeg SET STORAGE EXTERNAL;
COMMIT;
RESET ROLE;
\echo '04 done: months July 2026 to December 2030 are ready.'
